"""
Repository for audit record persistence and retrieval.
Provides a clean abstraction over the database layer.
"""
import json
from typing import Optional
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models import AuditRecord


class AuditRepository:
    """Data access object for AuditRecord operations."""

    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, audit_data: dict) -> AuditRecord:
        """Persist a new audit result to the database."""
        scores = audit_data.get("scores") or {}
        record = AuditRecord(
            url=audit_data["url"],
            status=audit_data["status"],
            response_time_ms=audit_data["response_time_ms"],
            title=audit_data.get("title", ""),
            word_count=audit_data.get("word_count"),
            redirected=audit_data.get("redirected", False),
            overall_grade=scores.get("overall_grade"),
            data=json.dumps(audit_data),
        )
        self.session.add(record)
        await self.session.commit()
        await self.session.refresh(record)
        return record

    async def get_all(self, limit: int = 20, offset: int = 0) -> list[AuditRecord]:
        """Return paginated audit records, newest first."""
        result = await self.session.execute(
            select(AuditRecord)
            .order_by(desc(AuditRecord.created_at))
            .limit(limit)
            .offset(offset)
        )
        return list(result.scalars().all())

    async def get_by_id(self, record_id: int) -> Optional[AuditRecord]:
        """Return a single audit record by ID, or None."""
        result = await self.session.execute(
            select(AuditRecord).where(AuditRecord.id == record_id)
        )
        return result.scalar_one_or_none()

    async def count(self) -> int:
        """Return total number of stored audits."""
        from sqlalchemy import func
        result = await self.session.execute(
            select(func.count()).select_from(AuditRecord)
        )
        return result.scalar_one()
