"""Stage 6 — Policy Admin System integration (mock for Phase 1)."""

import logging
from typing import Any

logger = logging.getLogger(__name__)


async def issue_policy_to_pas(
    application_id: str,
    reference_number: str,
    premium_zar: float,
    applicant: dict[str, Any],
) -> dict:
    """
    Push bind request to external PAS.
    Returns mock policy number until PAS API is connected.
    """
    logger.info("PAS bind: ref=%s premium=%.2f", reference_number, premium_zar)
    return {
        "success": True,
        "policy_number": f"PHX-MOT-{reference_number[-8:]}",
        "pas_reference": f"PAS-{application_id[:8].upper()}",
        "premium_zar": premium_zar,
        "status": "bound",
    }
