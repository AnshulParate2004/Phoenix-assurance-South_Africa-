"""Premium recommendation engine (Stage 3) — technical + commercial."""

from app.schemas.application import MotorApplicationCreate


BASE_RATE_PERCENT = 0.045  # 4.5% of sum insured baseline
MIN_PREMIUM_ZAR = 450.0
MAX_PREMIUM_ZAR = 120_000.0


def calculate_premium(
    app: MotorApplicationCreate,
    risk_score: float,
    indicators: dict,
    history: dict,
) -> tuple[float, float, float]:
    """
    Returns (technical_premium, recommended_premium, base_rate).
    technical = actuarial; recommended includes loadings/discounts.
    """
    sum_insured = app.sum_insured
    base_rate = BASE_RATE_PERCENT

    risk_multiplier = 0.7 + (risk_score / 100) * 0.8
    experience_adj = 1.0 + indicators["driver_experience_factor"] * 0.15
    territory_adj = 0.9 + indicators["territory_risk"] * 0.25

    technical = sum_insured * base_rate * risk_multiplier * experience_adj * territory_adj
    technical = max(MIN_PREMIUM_ZAR, min(technical, MAX_PREMIUM_ZAR))

    # Commercial loadings / discounts
    broker_loading = 1.05 if app.broker_code else 1.0
    loyalty_discount = 0.95 if history.get("loyalty_discount_eligible") else 1.0
    ncb_discount = 1.0 - min(0.25, app.ncb_years * 0.05)

    recommended = technical * broker_loading * loyalty_discount * ncb_discount
    recommended = round(max(MIN_PREMIUM_ZAR, min(recommended, MAX_PREMIUM_ZAR)), 2)
    technical = round(technical, 2)

    return technical, recommended, base_rate
