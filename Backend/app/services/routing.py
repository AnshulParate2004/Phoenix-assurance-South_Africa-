"""Stage 4 — Route by risk band to STP, underwriter, or investigation."""

from app.config import get_settings
from app.models.enums import RiskBand, RoutingAction


def route_application(risk_score: float, fraud_score: float, fraud_flags: list[str]) -> tuple[RiskBand, RoutingAction]:
    settings = get_settings()

    if fraud_score >= 60 or len(fraud_flags) >= 3:
        return RiskBand.HIGH, RoutingAction.FRAUD_INVESTIGATION

    if risk_score < settings.risk_threshold_stp:
        return RiskBand.LOW, RoutingAction.STP_BIND

    if risk_score >= settings.risk_threshold_investigation:
        return RiskBand.HIGH, RoutingAction.FRAUD_INVESTIGATION

    return RiskBand.MEDIUM, RoutingAction.UNDERWRITER_REVIEW
