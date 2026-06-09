"""Seed demo motor applications and run assessments."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.core.database import AsyncSessionLocal, init_db
from app.models.entities import MotorApplication
from app.models.enums import ApplicationChannel, ApplicationStatus
from app.schemas.application import MotorApplicationCreate
from app.services.underwriting_pipeline import run_assessment


DEMO_APPLICANTS = [
    {
        "id_number": "9001015800085",
        "first_name": "Thabo",
        "last_name": "Mokoena",
        "province": "Gauteng",
        "city": "Johannesburg",
        "licence_years": 12,
        "prior_claims_count": 0,
        "ncb_years": 5,
        "vehicle_make": "Toyota",
        "vehicle_model": "Corolla",
        "vehicle_year": 2020,
        "vehicle_reg": "CA123456",
        "sum_insured": 320000,
    },
    {
        "id_number": "8506154800083",
        "first_name": "Sarah",
        "last_name": "Naidoo",
        "province": "Western Cape",
        "city": "Cape Town",
        "licence_years": 3,
        "prior_claims_count": 2,
        "ncb_years": 1,
        "vehicle_make": "BMW",
        "vehicle_model": "320i",
        "vehicle_year": 2023,
        "vehicle_reg": "CY987654",
        "sum_insured": 650000,
    },
    {
        "id_number": "7803125800087",
        "first_name": "Pieter",
        "last_name": "Van Wyk",
        "province": "KwaZulu-Natal",
        "city": "Durban",
        "licence_years": 1,
        "prior_claims_count": 4,
        "ncb_years": 0,
        "vehicle_make": "Mercedes",
        "vehicle_model": "C-Class",
        "vehicle_year": 2024,
        "vehicle_reg": "ND555777",
        "sum_insured": 950000,
    },
]


async def seed() -> None:
    await init_db()
    async with AsyncSessionLocal() as session:
        for i, data in enumerate(DEMO_APPLICANTS):
            payload = MotorApplicationCreate(
                **data,
                email=f"demo{i}@example.co.za",
                popia_consent=True,
                channel=ApplicationChannel.DIRECT_DIGITAL,
            )
            app = MotorApplication(
                reference_number=f"PHX-SEED-{i + 1:03d}",
                status=ApplicationStatus.SUBMITTED.value,
                channel=payload.channel.value,
                id_number=payload.id_number,
                first_name=payload.first_name,
                last_name=payload.last_name,
                email=payload.email,
                province=payload.province,
                city=payload.city,
                licence_years=payload.licence_years,
                prior_claims_count=payload.prior_claims_count,
                ncb_years=payload.ncb_years,
                vehicle_make=payload.vehicle_make,
                vehicle_model=payload.vehicle_model,
                vehicle_year=payload.vehicle_year,
                vehicle_reg=payload.vehicle_reg,
                sum_insured=payload.sum_insured,
                popia_consent=True,
            )
            session.add(app)
            await session.flush()
            result = await run_assessment(session, app, payload)
            print(
                f"{app.reference_number} | score={result.risk_score} | "
                f"route={result.routing_action} | premium=R{result.recommended_premium_zar:,.2f} | status={app.status}"
            )
        await session.commit()
    print("Seed complete.")


if __name__ == "__main__":
    asyncio.run(seed())
