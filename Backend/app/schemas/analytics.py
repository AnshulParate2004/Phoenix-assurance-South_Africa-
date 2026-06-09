"""Analytics / governance KPI schemas (Stage 7)."""

from pydantic import BaseModel


class UnderwritingKPIs(BaseModel):
    total_applications: int
    stp_count: int
    stp_rate_percent: float
    pending_review_count: int
    pending_investigation_count: int
    approved_count: int
    declined_count: int
    average_risk_score: float
    average_premium_zar: float
    fraud_flagged_count: int
    model_version: str
