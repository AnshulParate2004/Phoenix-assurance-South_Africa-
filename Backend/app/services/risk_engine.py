"""Risk indicator engine and composite score (Stage 3)."""

from datetime import datetime

from app.schemas.application import MotorApplicationCreate


# Territory risk weights (illustrative — replace with actuarial tables)
PROVINCE_RISK = {
    "Gauteng": 0.55,
    "Western Cape": 0.45,
    "KwaZulu-Natal": 0.60,
    "Eastern Cape": 0.65,
    "Mpumalanga": 0.58,
    "Limpopo": 0.62,
    "North West": 0.57,
    "Free State": 0.50,
    "Northern Cape": 0.48,
}


def compute_risk_indicators(app: MotorApplicationCreate, history: dict) -> dict:
    current_year = datetime.now().year
    vehicle_age = current_year - app.vehicle_year
    territory = PROVINCE_RISK.get(app.province, 0.55)

    driver_experience_factor = max(0, 1 - (app.licence_years / 20))
    claims_factor = min(1.0, app.prior_claims_count * 0.15)
    vehicle_age_factor = min(1.0, vehicle_age / 15)
    mileage_factor = min(1.0, app.annual_mileage_km / 40_000)
    ncb_discount = max(0, 1 - app.ncb_years * 0.08)

    return {
        "territory_risk": round(territory, 3),
        "driver_experience_factor": round(driver_experience_factor, 3),
        "claims_factor": round(claims_factor, 3),
        "vehicle_age_factor": round(vehicle_age_factor, 3),
        "mileage_factor": round(mileage_factor, 3),
        "ncb_discount": round(ncb_discount, 3),
        "vehicle_age_years": vehicle_age,
        "existing_customer": history.get("existing_phoenix_customer", False),
    }


def compute_risk_score(indicators: dict, fraud_score: float) -> tuple[float, list[dict]]:
    """Composite 0-100 risk score with explainability payload."""
    base = (
        indicators["territory_risk"] * 25
        + indicators["driver_experience_factor"] * 20
        + indicators["claims_factor"] * 25
        + indicators["vehicle_age_factor"] * 10
        + indicators["mileage_factor"] * 10
        + fraud_score * 0.10
    )
    score = min(100.0, max(0.0, base - indicators["ncb_discount"] * 15))

    explanations = [
        {"factor": "Territory (" + str(indicators.get("territory_risk", 0)) + ")", "impact": "high" if indicators["territory_risk"] > 0.55 else "medium", "weight": round(indicators["territory_risk"] * 25, 2)},
        {"factor": "Driver experience", "impact": "high" if indicators["driver_experience_factor"] > 0.6 else "low", "weight": round(indicators["driver_experience_factor"] * 20, 2)},
        {"factor": "Claims history", "impact": "high" if indicators["claims_factor"] > 0.3 else "low", "weight": round(indicators["claims_factor"] * 25, 2)},
        {"factor": "Fraud signals", "impact": "high" if fraud_score > 40 else "low", "weight": round(fraud_score * 0.10, 2)},
        {"factor": "No-claims bonus", "impact": "positive", "weight": round(-indicators["ncb_discount"] * 15, 2)},
    ]
    return round(score, 2), explanations
