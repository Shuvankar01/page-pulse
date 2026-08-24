"""
Audit history API endpoints.
Provides paginated access to stored audit records.
"""
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.audit_repository import AuditRepository
from app.models.response import PaginatedAudits, AuditSummary
from app.database.engine import get_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["History"])


@router.get(
    "/audits",
    response_model=PaginatedAudits,
    summary="List audit history",
    description="Returns a paginated list of past audit results, newest first.",
)
async def list_audits(
    limit: int = 20,
    offset: int = 0,
    db: AsyncSession = Depends(get_db),
):
    """Return paginated audit history."""
    if limit > 100:
        raise HTTPException(status_code=400, detail="Limit cannot exceed 100.")

    repo = AuditRepository(db)
    records = await repo.get_all(limit=limit, offset=offset)
    total = await repo.count()

    return PaginatedAudits(
        total=total,
        limit=limit,
        offset=offset,
        results=[AuditSummary(**r.to_summary()) for r in records],
    )


@router.get(
    "/audits/{record_id}",
    summary="Get audit by ID",
    description="Returns the full audit result for a specific record.",
)
async def get_audit(
    record_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Return a single full audit record by ID."""
    repo = AuditRepository(db)
    record = await repo.get_by_id(record_id)

    if not record:
        raise HTTPException(status_code=404, detail=f"Audit record {record_id} not found.")

    return record.to_full()
