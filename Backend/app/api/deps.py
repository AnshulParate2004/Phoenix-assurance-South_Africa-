"""Shared API dependencies."""

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.entities import MotorApplication, RiskAssessment


async def get_application_or_404(session: AsyncSession, application_id: str) -> MotorApplication:
    result = await session.execute(
        select(MotorApplication).where(MotorApplication.id == application_id)
    )
    app = result.scalar_one_or_none()
    if not app:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Application not found")
    return app


async def get_assessment_or_404(session: AsyncSession, application_id: str) -> RiskAssessment:
    result = await session.execute(
        select(RiskAssessment).where(RiskAssessment.application_id == application_id)
    )
    assessment = result.scalar_one_or_none()
    if not assessment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assessment not found")
    return assessment
