"""Stage 2 — Document intelligence (OCR stub for Phase 1)."""

from app.models.enums import DocumentType
from app.schemas.application import MotorApplicationCreate


def mock_extract_document(
    document_type: DocumentType,
    file_name: str,
    application: MotorApplicationCreate,
) -> dict:
    """Simulate OCR extraction — replace with Azure/AWS in production."""
    base = {
        "source_file": file_name,
        "confidence": 0.92,
        "language": "en",
    }
    if document_type == DocumentType.SA_ID:
        return {
            **base,
            "id_number": application.id_number,
            "full_name": f"{application.first_name} {application.last_name}",
        }
    if document_type == DocumentType.DRIVERS_LICENCE:
        return {**base, "licence_years": application.licence_years, "code": "B"}
    if document_type == DocumentType.VEHICLE_REGISTRATION:
        return {
            **base,
            "registration": application.vehicle_reg,
            "vin": application.vin,
            "make": application.vehicle_make,
            "model": application.vehicle_model,
        }
    return {**base, "note": "generic document processed"}
