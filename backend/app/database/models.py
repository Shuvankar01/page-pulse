"""
ORM model for persisted audit records.
"""
import json
from datetime import datetime, timezone
from sqlalchemy import Integer, String, Float, Boolean, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from app.database.engine import Base


class AuditRecord(Base):
    """
    Stores the result of each website audit.
    The full JSON response is stored in the `data` column for flexibility.
    """
    __tablename__ = "audit_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    url: Mapped[str] = mapped_column(String(2048), nullable=False, index=True)
    status: Mapped[int] = mapped_column(Integer, nullable=False)
    response_time_ms: Mapped[float] = mapped_column(Float, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=True)
    word_count: Mapped[int] = mapped_column(Integer, nullable=True)
    redirected: Mapped[bool] = mapped_column(Boolean, default=False)
    overall_grade: Mapped[str] = mapped_column(String(2), nullable=True)
    # Full serialized AuditResponse JSON
    data: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    def to_summary(self) -> dict:
        """Returns a lightweight summary for list views."""
        return {
            "id": self.id,
            "url": self.url,
            "status": self.status,
            "response_time_ms": self.response_time_ms,
            "title": self.title,
            "word_count": self.word_count,
            "redirected": self.redirected,
            "overall_grade": self.overall_grade,
            "created_at": self.created_at.isoformat(),
        }

    def to_full(self) -> dict:
        """Returns the full audit data."""
        return json.loads(self.data)
