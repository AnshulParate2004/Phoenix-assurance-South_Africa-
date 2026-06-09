"""Stage 2 validation — SA ID, vehicle, POPIA."""

import re
from datetime import datetime

from app.config import get_settings
from app.schemas.application import MotorApplicationCreate


class ValidationError(Exception):
    def __init__(self, errors: list[str]):
        self.errors = errors
        super().__init("; ".join(errors))


def _validate_sa_id_checksum(id_number: str) -> bool:
    """Luhn-style validation for 13-digit South African ID."""
    if len(id_number) != 13 or not id_number.isdigit():
        return False
    digits = [int(d) for d in id_number]
    total = 0
    for i, d in enumerate(digits[:-1]):
        if i % 2 == 0:
            total += d
        else:
            doubled = d * 2
            total += doubled // 10 + doubled % 10
    check = (10 - (total % 10)) % 10
    return check == digits[-1]


def validate_application(payload: MotorApplicationCreate) -> None:
    errors: list[str] = []

    if not payload.popia_consent:
        errors.append("POPIA consent is required before processing personal data")

    settings = get_settings()
    if not settings.debug and not _validate_sa_id_checksum(payload.id_number):
        errors.append("Invalid South African ID number (checksum failed)")
    elif settings.debug and len(payload.id_number) != 13:
        errors.append("SA ID must be 13 digits")

    current_year = datetime.now().year
    vehicle_age = current_year - payload.vehicle_year
    if vehicle_age > 25:
        errors.append("Vehicle age exceeds maximum insurable age (25 years)")

    if payload.sum_insured < 50_000:
        errors.append("Sum insured below minimum threshold (ZAR 50,000)")

    reg = payload.vehicle_reg.upper().replace(" ", "")
    if not re.match(r"^[A-Z]{2,3}\s?\d{3,6}[A-Z]{0,2}$", reg.replace(" ", "")) and not re.match(
        r"^[A-Z0-9]{5,10}$", reg
    ):
        errors.append("Vehicle registration format appears invalid")

    if payload.prior_claims_count > 5 and payload.ncb_years > 3:
        errors.append("NCB years inconsistent with prior claims history")

    if errors:
        raise ValidationError(errors)
