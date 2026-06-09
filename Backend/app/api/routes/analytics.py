"""Stage 7 — Analytics and governance KPIs."""

from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import get_settings
from app.core.database import get_db
from app.core.security import verify_api_key
from app.models.entities import MotorApplication, RiskAssessment
from app.models.enums import ApplicationStatus
from app.schemas.analytics import UnderwritingKPIs

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/kpis", response_model=UnderwritingKPIs)
async def underwriting_kpis(
    session: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key),
):
    settings = get_settings()
    total = await session.execute(select(func.count()).select_from(MotorApplication))
    total_n = total.scalar() or 0

    stp = await session.execute(
        select(func.count()).select_from(MotorApplication).where(
            MotorApplication.status == ApplicationStatus.ISSUED.value
        )
    )
    issued = stp.scalar() or 0

    pending_review = await session.execute(
        select(func.count()).select_from(MotorApplication).where(
            MotorApplication.status == ApplicationStatus.PENDING_REVIEW.value
        )
    )
    pending_inv = await session.execute(
        select(func.count()).select_from(MotorApplication).where(
            MotorApplication.status == ApplicationStatus.PENDING_INVESTIGATION.value
        )
    )
    approved = await session.execute(
        select(func.count()).select_from(MotorApplication).where(
            MotorApplication.status == ApplicationStatus.APPROVED.value
        )
    )
    declined = await session.execute(
        select(func.count()).select_from(MotorApplication).where(
            MotorApplication.status == ApplicationStatus.DECLINED.value
        )
    )

    avg_risk = await session.execute(select(func.avg(RiskAssessment.risk_score)))
    avg_prem = await session.execute(select(func.avg(RiskAssessment.recommended_premium_zar)))
    fraud_n = await session.execute(
        select(func.count()).select_from(RiskAssessment).where(RiskAssessment.fraud_score >= 40)
    )

    stp_issued = issued  # includes STP + manual approve paths to issued
    stp_rate = (stp_issued / total_n * 100) if total_n else 0.0

    return UnderwritingKPIs(
        total_applications=total_n,
        stp_count=stp_issued,
        stp_rate_percent=round(stp_rate, 2),
        pending_review_count=pending_review.scalar() or 0,
        pending_investigation_count=pending_inv.scalar() or 0,
        approved_count=approved.scalar() or 0,
        declined_count=declined.scalar() or 0,
        average_risk_score=round(float(avg_risk.scalar() or 0), 2),
        average_premium_zar=round(float(avg_prem.scalar() or 0), 2),
        fraud_flagged_count=fraud_n.scalar() or 0,
        model_version=settings.model_version,
    )
