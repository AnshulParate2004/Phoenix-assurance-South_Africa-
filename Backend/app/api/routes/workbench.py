"""Stage 4 — Human-in-the-loop underwriter workbench."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_application_or_404, get_assessment_or_404
from app.core.database import get_db
from app.core.security import verify_api_key
from app.models.entities import MotorApplication, RiskAssessment, UnderwriterDecisionRecord
from app.models.enums import ApplicationStatus, RoutingAction, UnderwriterDecision
from app.schemas.application import UnderwriterDecisionRequest, WorkbenchQueueItem
from app.services.audit import log_event
from app.services.pas_integration import issue_policy_to_pas

router = APIRouter(prefix="/workbench", tags=["Underwriter Workbench"])


@router.get("/queue", response_model=list[WorkbenchQueueItem])
async def review_queue(
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    """Applications pending underwriter or fraud investigation."""
    statuses = [
        ApplicationStatus.PENDING_REVIEW.value,
        ApplicationStatus.PENDING_INVESTIGATION.value,
    ]
    result = await session.execute(
        select(MotorApplication, RiskAssessment)
        .join(RiskAssessment, RiskAssessment.application_id == MotorApplication.id)
        .where(MotorApplication.status.in_(statuses))
        .order_by(RiskAssessment.risk_score.desc())
    )
    items = []
    for app, assessment in result.all():
        items.append(
            WorkbenchQueueItem(
                application_id=app.id,
                reference_number=app.reference_number,
                applicant_name=f"{app.first_name} {app.last_name}",
                risk_score=assessment.risk_score,
                risk_band=assessment.risk_band,
                routing_action=assessment.routing_action,
                recommended_premium_zar=assessment.recommended_premium_zar,
                fraud_flags=assessment.fraud_flags,
                status=ApplicationStatus(app.status),
                submitted_at=app.created_at,
            )
        )
    return items


@router.post("/{application_id}/decide")
async def underwriter_decide(
    application_id: str,
    body: UnderwriterDecisionRequest,
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    app = await get_application_or_404(session, application_id)
    assessment = await get_assessment_or_404(session, application_id)

    if app.status not in (
        ApplicationStatus.PENDING_REVIEW.value,
        ApplicationStatus.PENDING_INVESTIGATION.value,
    ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Application not in reviewable state: {app.status}",
        )

    premium = body.adjusted_premium_zar or assessment.recommended_premium_zar
    record = UnderwriterDecisionRecord(
        application_id=application_id,
        decision=body.decision.value,
        reason_code=body.reason_code,
        notes=body.notes,
        adjusted_premium_zar=body.adjusted_premium_zar,
        approver_id=body.approver_id,
    )
    session.add(record)

    if body.decision == UnderwriterDecision.APPROVE:
        app.status = ApplicationStatus.APPROVED.value
        pas = await issue_policy_to_pas(
            app.id,
            app.reference_number,
            premium,
            {"id_number": app.id_number, "approver": body.approver_id},
        )
        app.status = ApplicationStatus.ISSUED.value
        await log_event(
            session, "underwriter_approved", application_id, body.approver_id, {"pas": pas}
        )
        return {"status": app.status, "policy": pas, "premium_zar": premium}

    if body.decision == UnderwriterDecision.DECLINE:
        app.status = ApplicationStatus.DECLINED.value
        await log_event(session, "underwriter_declined", application_id, body.approver_id, {"reason": body.reason_code})
        return {"status": app.status, "reason_code": body.reason_code}

    app.status = ApplicationStatus.REFERRED.value
    await log_event(session, "underwriter_referred", application_id, body.approver_id, {"notes": body.notes})
    return {"status": app.status, "routing_action": RoutingAction.UNDERWRITER_REVIEW.value}
