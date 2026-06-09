"""Orchestrates full motor underwriting workflow per Plan."""

import hashlib
import json
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.models.entities import MotorApplication, RiskAssessment
from app.models.enums import ApplicationStatus, RoutingAction
from app.schemas.application import MotorApplicationCreate, RiskAssessmentResponse, RiskExplanation
from app.services.audit import log_event
from app.services.claims_history import lookup_customer_history
from app.services.fraud_detector import detect_fraud_signals
from app.services.pas_integration import issue_policy_to_pas
from app.services.pricing_engine import calculate_premium
from app.services.risk_engine import compute_risk_indicators, compute_risk_score
from app.services.routing import route_application
from app.services.validation import ValidationError, validate_application


def _input_hash(payload: MotorApplicationCreate) -> str:
    data = payload.model_dump(mode="json")
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


async def run_assessment(
    session: AsyncSession,
    application: MotorApplication,
    payload: MotorApplicationCreate,
) -> RiskAssessmentResponse:
    """Execute Stages 2-4: validate → enrich → score → price → route."""
    settings = get_settings()

    validate_application(payload)
    application.status = ApplicationStatus.ASSESSING.value

    history = await lookup_customer_history(session, payload.id_number, payload.vehicle_reg)
    indicators = compute_risk_indicators(payload, history)
    fraud_score, fraud_flags = detect_fraud_signals(payload, history, indicators)
    risk_score, explanations = compute_risk_score(indicators, fraud_score)
    technical, recommended, base_rate = calculate_premium(payload, risk_score, indicators, history)
    risk_band, routing = route_application(risk_score, fraud_score, fraud_flags)

    input_hash = _input_hash(payload)

    existing = await session.execute(
        select(RiskAssessment).where(RiskAssessment.application_id == application.id)
    )
    assessment = existing.scalar_one_or_none()
    if assessment:
        await session.delete(assessment)
        await session.flush()

    assessment = RiskAssessment(
        application_id=application.id,
        risk_score=risk_score,
        risk_band=risk_band.value,
        routing_action=routing.value,
        fraud_score=fraud_score,
        fraud_flags=fraud_flags,
        risk_indicators={**indicators, **history},
        explanations=explanations,
        recommended_premium_zar=recommended,
        technical_premium_zar=technical,
        base_rate=base_rate,
        model_version=settings.model_version,
        pricing_model_version=settings.pricing_model_version,
        input_hash=input_hash,
        assessed_at=datetime.now(timezone.utc),
    )
    session.add(assessment)

    if routing == RoutingAction.STP_BIND:
        application.status = ApplicationStatus.STP_APPROVED.value
        pas_result = await issue_policy_to_pas(
            application.id,
            application.reference_number,
            recommended,
            {"id_number": payload.id_number, "name": f"{payload.first_name} {payload.last_name}"},
        )
        application.status = ApplicationStatus.ISSUED.value
        await log_event(
            session,
            "policy_issued_stp",
            application.id,
            payload={"pas": pas_result, "premium": recommended},
        )
    elif routing == RoutingAction.FRAUD_INVESTIGATION:
        application.status = ApplicationStatus.PENDING_INVESTIGATION.value
    else:
        application.status = ApplicationStatus.PENDING_REVIEW.value

    await log_event(
        session,
        "risk_assessment_completed",
        application.id,
        payload={
            "risk_score": risk_score,
            "routing": routing.value,
            "model_version": settings.model_version,
            "input_hash": input_hash,
        },
    )

    return RiskAssessmentResponse(
        application_id=application.id,
        risk_score=risk_score,
        risk_band=risk_band.value,
        routing_action=routing.value,
        fraud_score=fraud_score,
        fraud_flags=fraud_flags,
        risk_indicators=assessment.risk_indicators,
        explanations=[RiskExplanation(**e) for e in explanations],
        recommended_premium_zar=recommended,
        technical_premium_zar=technical,
        model_version=settings.model_version,
        pricing_model_version=settings.pricing_model_version,
        assessed_at=assessment.assessed_at,
    )
