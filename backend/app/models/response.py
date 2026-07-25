from pydantic import BaseModel
from typing import Optional

class AuditResponse(BaseModel):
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