"""Pydantic schemas for motor applications and assessments."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field, field_validator

from app.models.enums import ApplicationChannel, ApplicationStatus, DocumentType, UnderwriterDecision


class MotorApplicationCreate(BaseModel):
    id_number: str = Field(..., min_length=13, max_length=13, description="South African ID (13 digits)")
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: str | None = None
    phone: str | None = None
    date_of_birth: str | None = Field(None, pattern=r"^\d{4}-\d{2}-\d{2}$")
    province: str
    city: str
    licence_years: int = Field(ge=0, le=70)
    prior_claims_count: int = Field(ge=0, default=0)
    ncb_years: int = Field(ge=0, le=10, default=0)
    vehicle_make: str
    vehicle_model: str
    vehicle_year: int = Field(ge=1990, le=2030)
    vehicle_reg: str
    vin: str | None = Field(None, min_length=11, max_length=17)
    sum_insured: float = Field(gt=0)
    annual_mileage_km: int = Field(ge=0, default=15000)
    usage: str = "private"
    channel: ApplicationChannel = ApplicationChannel.DIRECT_DIGITAL
    broker_code: str | None = None
    popia_consent: bool = False

    @field_validator("id_number")
    @classmethod
    def id_must_be_numeric(cls, v: str) -> str:
        if not v.isdigit():
            raise ValueError("SA ID must contain only digits")
        return v


class MotorApplicationResponse(BaseModel):
    id: str
    reference_number: str
    status: ApplicationStatus
    channel: ApplicationChannel
    id_number: str
    first_name: str
    last_name: str
    province: str
    city: str
    vehicle_make: str
    vehicle_model: str
    vehicle_year: int
    vehicle_reg: str
    sum_insured: float
    popia_consent: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class DocumentUploadMeta(BaseModel):
    document_type: DocumentType


class RiskExplanation(BaseModel):
    factor: str
    impact: str
    weight: float


class RiskAssessmentResponse(BaseModel):
    application_id: str
    risk_score: float
    risk_band: str
    routing_action: str
    fraud_score: float
    fraud_flags: list[str]
    risk_indicators: dict[str, Any]
    explanations: list[RiskExplanation]
    recommended_premium_zar: float
    technical_premium_zar: float
    model_version: str
    pricing_model_version: str
    assessed_at: datetime

    model_config = {"from_attributes": True}


class ApplicationDetailResponse(MotorApplicationResponse):
    assessment: RiskAssessmentResponse | None = None
    documents_count: int = 0


class UnderwriterDecisionRequest(BaseModel):
    decision: UnderwriterDecision
    reason_code: str = Field(..., min_length=3, max_length=64)
    notes: str | None = None
    adjusted_premium_zar: float | None = Field(None, gt=0)
    approver_id: str = Field(..., min_length=2, max_length=64)


class WorkbenchQueueItem(BaseModel):
    application_id: str
    reference_number: str
    applicant_name: str
    risk_score: float
    risk_band: str
    routing_action: str
    recommended_premium_zar: float
    fraud_flags: list[str]
    status: ApplicationStatus
    submitted_at: datetime
