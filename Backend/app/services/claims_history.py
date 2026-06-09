"""Internal claims and policy lookup (Stage 3 enrichment)."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.entities import MotorApplication


async def lookup_customer_history(
    session: AsyncSession,
    id_number: str,
    vehicle_reg: str,
) -> dict:
    """Simulate PAS/claims lookup from Phoenix book."""
    prior_apps = await session.execute(
        select(func.count()).select_from(MotorApplication).where(MotorApplication.id_number == id_number)
    )
    prior_count = prior_apps.scalar() or 0

    same_vehicle = await session.execute(
        select(func.count())
        .select_from(MotorApplication)
        .where(
            MotorApplication.vehicle_reg == vehicle_reg,
            MotorApplication.id_number != id_number,
        )
    )
    other_owners = same_vehicle.scalar() or 0

    # Mock external claims bureau signal
    bureau_claims = min(prior_count * 2, 8) if prior_count else 0

    return {
        "prior_applications_on_book": prior_count,
        "vehicle_other_owner_applications": other_owners,
        "bureau_claims_last_5y": bureau_claims,
        "existing_phoenix_customer": prior_count > 0,
        "loyalty_discount_eligible": prior_count >= 2,
    }
