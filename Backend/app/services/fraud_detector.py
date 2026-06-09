"""Anomaly / fraud detection — rules + scoring (FRISS/Shift-style stub)."""

from app.schemas.application import MotorApplicationCreate


def detect_fraud_signals(
    app: MotorApplicationCreate,
    history: dict,
    risk_indicators: dict,
) -> tuple[float, list[str]]:
    """
    Returns fraud score 0-100 and human-readable flags.
    Phase 1: rule-based; Phase 2: ML / FRISS integration.
    """
    score = 0.0
    flags: list[str] = []

    if history.get("vehicle_other_owner_applications", 0) > 0:
        score += 25
        flags.append("Vehicle previously associated with another applicant")

    if app.prior_claims_count >= 3:
        score += 20
        flags.append("Elevated prior claims count")

    if app.licence_years < 2 and app.vehicle_year >= 2022:
        score += 15
        flags.append("Inexperienced driver with high-value recent vehicle")

    if history.get("bureau_claims_last_5y", 0) >= 4:
        score += 20
        flags.append("High external bureau claims frequency")

    if risk_indicators.get("territory_risk", 0) > 0.7 and app.ncb_years >= 5:
        score += 10
        flags.append("NCB inconsistent with high-risk territory")

    if app.sum_insured > 800_000 and app.licence_years < 5:
        score += 15
        flags.append("High sum insured relative to driving experience")

    return min(score, 100.0), flags
