"""Stage 7 — Immutable audit logging."""

from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.entities import AuditLog


async def log_event(
    session: AsyncSession,
    event_type: str,
    application_id: str | None = None,
    actor_id: str = "system",
    payload: dict[str, Any] | None = None,
) -> None:
    session.add(
        AuditLog(
            application_id=application_id,
            event_type=event_type,
            actor_id=actor_id,
            payload=payload,
        )
    )
