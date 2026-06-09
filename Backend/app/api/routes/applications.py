"""Motor application CRUD, documents, and assessment (Stages 1–5)."""

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import verify_api_key
from app.models.entities import ApplicationDocument, MotorApplication, RiskAssessment
from app.models.enums import ApplicationChannel, ApplicationStatus, DocumentType
from app.schemas.application import (
    ApplicationDetailResponse,
    MotorApplicationCreate,
    MotorApplicationResponse,
    RiskAssessmentResponse,
    RiskExplanation,
)
from app.services.audit import log_event
from app.services.document_intelligence import mock_extract_document
from app.services.underwriting_pipeline import run_assessment
from app.services.validation import ValidationError

router = APIRouter(prefix="/applications", tags=["Applications"])


def _reference_number() -> str:
    ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S")
    return f"PHX-MOT-{ts}"


@router.post("", response_model=MotorApplicationResponse, status_code=status.HTTP_201_CREATED)
async def create_application(
    payload: MotorApplicationCreate,
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    app = MotorApplication(
        reference_number=_reference_number(),
        status=ApplicationStatus.SUBMITTED.value,
        channel=payload.channel.value,
        id_number=payload.id_number,
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email,
        phone=payload.phone,
        date_of_birth=payload.date_of_birth,
        province=payload.province,
        city=payload.city,
        licence_years=payload.licence_years,
        prior_claims_count=payload.prior_claims_count,
        ncb_years=payload.ncb_years,
        vehicle_make=payload.vehicle_make,
        vehicle_model=payload.vehicle_model,
        vehicle_year=payload.vehicle_year,
        vehicle_reg=payload.vehicle_reg.upper(),
        vin=payload.vin,
        sum_insured=payload.sum_insured,
        annual_mileage_km=payload.annual_mileage_km,
        usage=payload.usage,
        broker_code=payload.broker_code,
        popia_consent=payload.popia_consent,
    )
    session.add(app)
    await session.flush()
    await log_event(session, "application_created", app.id, payload={"reference": app.reference_number})
    return app


@router.get("", response_model=list[MotorApplicationResponse])
async def list_applications(
    status_filter: ApplicationStatus | None = None,
    limit: int = 50,
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    q = select(MotorApplication).order_by(MotorApplication.created_at.desc()).limit(min(limit, 100))
    if status_filter:
        q = q.where(MotorApplication.status == status_filter.value)
    result = await session.execute(q)
    return list(result.scalars().all())


@router.get("/{application_id}", response_model=ApplicationDetailResponse)
async def get_application(
    application_id: str,
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    from app.api.deps import get_application_or_404

    app = await get_application_or_404(session, application_id)
    doc_count = await session.execute(
        select(func.count()).select_from(ApplicationDocument).where(
            ApplicationDocument.application_id == application_id
        )
    )
    assessment_row = await session.execute(
        select(RiskAssessment).where(RiskAssessment.application_id == application_id)
    )
    assessment = assessment_row.scalar_one_or_none()
    assessment_resp = None
    if assessment:
        assessment_resp = RiskAssessmentResponse(
            application_id=assessment.application_id,
            risk_score=assessment.risk_score,
            risk_band=assessment.risk_band,
            routing_action=assessment.routing_action,
            fraud_score=assessment.fraud_score,
            fraud_flags=assessment.fraud_flags,
            risk_indicators=assessment.risk_indicators,
            explanations=[RiskExplanation(**e) for e in assessment.explanations],
            recommended_premium_zar=assessment.recommended_premium_zar,
            technical_premium_zar=assessment.technical_premium_zar,
            model_version=assessment.model_version,
            pricing_model_version=assessment.pricing_model_version,
            assessed_at=assessment.assessed_at,
        )
    return ApplicationDetailResponse(
        **MotorApplicationResponse.model_validate(app).model_dump(),
        assessment=assessment_resp,
        documents_count=doc_count.scalar() or 0,
    )


@router.post("/{application_id}/documents")
async def upload_document(
    application_id: str,
    document_type: DocumentType = Form(...),
    file: UploadFile = File(...),
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    from app.api.deps import get_application_or_404

    app = await get_application_or_404(session, application_id)
    payload = MotorApplicationCreate(
        id_number=app.id_number,
        first_name=app.first_name,
        last_name=app.last_name,
        email=app.email,
        phone=app.phone,
        date_of_birth=app.date_of_birth,
        province=app.province,
        city=app.city,
        licence_years=app.licence_years,
        prior_claims_count=app.prior_claims_count,
        ncb_years=app.ncb_years,
        vehicle_make=app.vehicle_make,
        vehicle_model=app.vehicle_model,
        vehicle_year=app.vehicle_year,
        vehicle_reg=app.vehicle_reg,
        vin=app.vin,
        sum_insured=app.sum_insured,
        annual_mileage_km=app.annual_mileage_km,
        usage=app.usage,
        channel=ApplicationChannel(app.channel),
        broker_code=app.broker_code,
        popia_consent=app.popia_consent,
    )
    extracted = mock_extract_document(document_type, file.filename or "upload.pdf", payload)
    doc = ApplicationDocument(
        application_id=application_id,
        document_type=document_type.value,
        file_name=file.filename or "unknown",
        extracted_data=extracted,
        validation_status="validated",
    )
    session.add(doc)
    await log_event(session, "document_uploaded", application_id, payload={"type": document_type.value})
    return {"id": doc.id, "document_type": document_type.value, "extracted_data": extracted}


@router.post("/{application_id}/assess", response_model=RiskAssessmentResponse)
async def assess_application(
    application_id: str,
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    """Run full AI underwriting pipeline: validate → score → price → route."""
    from app.api.deps import get_application_or_404

    app = await get_application_or_404(session, application_id)
    payload = MotorApplicationCreate(
        id_number=app.id_number,
        first_name=app.first_name,
        last_name=app.last_name,
        email=app.email,
        phone=app.phone,
        date_of_birth=app.date_of_birth,
        province=app.province,
        city=app.city,
        licence_years=app.licence_years,
        prior_claims_count=app.prior_claims_count,
        ncb_years=app.ncb_years,
        vehicle_make=app.vehicle_make,
        vehicle_model=app.vehicle_model,
        vehicle_year=app.vehicle_year,
        vehicle_reg=app.vehicle_reg,
        vin=app.vin,
        sum_insured=app.sum_insured,
        annual_mileage_km=app.annual_mileage_km,
        usage=app.usage,
        channel=ApplicationChannel(app.channel),
        broker_code=app.broker_code,
        popia_consent=app.popia_consent,
    )
    try:
        return await run_assessment(session, app, payload)
    except ValidationError as e:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=e.errors) from e
