"""SQLAlchemy entities — applications, assessments, audit."""

from datetime import datetime
from typing import Any
from uuid import uuid4

from sqlalchemy import JSON, DateTime, Float, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.models.enums import (
    ApplicationChannel,
    ApplicationStatus,
    DocumentType,
    RiskBand,
    RoutingAction,
    UnderwriterDecision,
)


def _uuid() -> str:
    return str(uuid4())


class MotorApplication(Base):
    __tablename__ = "motor_applications"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    reference_number: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    status: Mapped[str] = mapped_column(String(32), default=ApplicationStatus.DRAFT.value)
    channel: Mapped[str] = mapped_column(String(32))

    # Applicant
    id_number: Mapped[str] = mapped_column(String(13), index=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str | None] = mapped_column(String(255), nullable=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    date_of_birth: Mapped[str | None] = mapped_column(String(10), nullable=True)
    province: Mapped[str] = mapped_column(String(50))
    city: Mapped[str] = mapped_column(String(100))

    # Driving
    licence_years: Mapped[int] = mapped_column(Integer, default=0)
    prior_claims_count: Mapped[int] = mapped_column(Integer, default=0)
    ncb_years: Mapped[int] = mapped_column(Integer, default=0)

    # Vehicle
    vehicle_make: Mapped[str] = mapped_column(String(50))
    vehicle_model: Mapped[str] = mapped_column(String(50))
    vehicle_year: Mapped[int] = mapped_column(Integer)
    vehicle_reg: Mapped[str] = mapped_column(String(15), index=True)
    vin: Mapped[str | None] = mapped_column(String(17), nullable=True)
    sum_insured: Mapped[float] = mapped_column(Float)
    annual_mileage_km: Mapped[int] = mapped_column(Integer, default=15000)
    usage: Mapped[str] = mapped_column(String(32), default="private")

    # Broker (optional)
    broker_code: Mapped[str | None] = mapped_column(String(32), nullable=True)
    popia_consent: Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class ApplicationDocument(Base):
    __tablename__ = "application_documents"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    application_id: Mapped[str] = mapped_column(String(36), index=True)
    document_type: Mapped[str] = mapped_column(String(32))
    file_name: Mapped[str] = mapped_column(String(255))
    extracted_data: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    validation_status: Mapped[str] = mapped_column(String(32), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class RiskAssessment(Base):
    __tablename__ = "risk_assessments"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    application_id: Mapped[str] = mapped_column(String(36), unique=True, index=True)

    risk_score: Mapped[float] = mapped_column(Float)
    risk_band: Mapped[str] = mapped_column(String(16))
    routing_action: Mapped[str] = mapped_column(String(32))

    fraud_score: Mapped[float] = mapped_column(Float, default=0.0)
    fraud_flags: Mapped[list[Any]] = mapped_column(JSON, default=list)
    risk_indicators: Mapped[dict[str, Any]] = mapped_column(JSON, default=dict)
    explanations: Mapped[list[Any]] = mapped_column(JSON, default=list)

    recommended_premium_zar: Mapped[float] = mapped_column(Float)
    technical_premium_zar: Mapped[float] = mapped_column(Float)
    base_rate: Mapped[float] = mapped_column(Float)

    model_version: Mapped[str] = mapped_column(String(32))
    pricing_model_version: Mapped[str] = mapped_column(String(32))
    input_hash: Mapped[str] = mapped_column(String(64))

    assessed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class UnderwriterDecisionRecord(Base):
    __tablename__ = "underwriter_decisions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    application_id: Mapped[str] = mapped_column(String(36), index=True)
    decision: Mapped[str] = mapped_column(String(32))
    reason_code: Mapped[str] = mapped_column(String(64))
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    adjusted_premium_zar: Mapped[float | None] = mapped_column(Float, nullable=True)
    approver_id: Mapped[str] = mapped_column(String(64))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    application_id: Mapped[str | None] = mapped_column(String(36), nullable=True, index=True)
    event_type: Mapped[str] = mapped_column(String(64))
    actor_id: Mapped[str] = mapped_column(String(64), default="system")
    payload: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
