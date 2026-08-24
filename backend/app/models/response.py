"""
Response schemas for the Page Pulse API.
All existing fields are preserved. New analysis sections are added as optional nested objects.
"""
from pydantic import BaseModel
from typing import Optional, Any


# ── Core Audit Response (existing fields preserved) ────────────────────────

class AuditResponse(BaseModel):
    # Original fields — unchanged
    url: str
    status: int
    response_time_ms: float
    title: str
    meta_description: str
    h1_count: int
    images_missing_alt: int
    word_count: int
    final_url: Optional[str] = None
    redirected: Optional[bool] = None
    redirect_count: Optional[int] = None
    content_type: Optional[str] = None

    # New extended analysis sections
    seo: Optional[dict[str, Any]] = None
    security: Optional[dict[str, Any]] = None
    network: Optional[dict[str, Any]] = None
    assets: Optional[dict[str, Any]] = None
    performance: Optional[dict[str, Any]] = None
    scores: Optional[dict[str, Any]] = None


# ── History / Pagination Responses ────────────────────────────────────────

class AuditSummary(BaseModel):
    """Lightweight summary for list views."""
    id: int
    url: str
    status: int
    response_time_ms: float
    title: Optional[str] = None
    word_count: Optional[int] = None
    redirected: Optional[bool] = None
    overall_grade: Optional[str] = None
    created_at: str


class PaginatedAudits(BaseModel):
    """Paginated list of audit summaries."""
    total: int
    limit: int
    offset: int
    results: list[AuditSummary]


# ── Utility Responses ──────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    version: str


class VersionResponse(BaseModel):
    name: str
    version: str
    description: str