from fastapi import APIRouter, HTTPException

from app.models.request import AuditRequest
from app.models.response import AuditResponse

from app.services.fetcher import fetch_page
from app.services.parser import parse_html
from app.utils.validators import validate_url

from app.core.exceptions import (
    InvalidContentTypeError,
    FetchFailedError,
    FetchTimeoutError,
    RedirectLoopError,
    DNSFailureError,
)

router = APIRouter(prefix="/api", tags=["Audit"])


@router.post(
    "/audit",
    response_model=AuditResponse,
)
async def audit(request: AuditRequest):
    url_str = str(request.url)
    
    if not validate_url(url_str):
        raise HTTPException(status_code=422, detail="Invalid URL provided.")

    try:
        response, elapsed, redirected, redirect_count, final_url, content_type = await fetch_page(url_str)
        report = parse_html(response.text)

        return AuditResponse(
            url=url_str,
            status=response.status_code,
            response_time_ms=elapsed,
            title=report["title"],
            meta_description=report["meta_description"],
            h1_count=report["h1_count"],
            images_missing_alt=report["images_missing_alt"],
            word_count=report["word_count"],
            final_url=final_url,
            redirected=redirected,
            redirect_count=redirect_count,
            content_type=content_type
        )

    except InvalidContentTypeError:
        raise HTTPException(
            status_code=415,
            detail="URL does not return an HTML page.",
        )
    except FetchTimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Website request timed out.",
        )
    except RedirectLoopError:
        raise HTTPException(
            status_code=508,
            detail="Website has too many redirects.",
        )
    except DNSFailureError:
        raise HTTPException(
            status_code=502,
            detail="DNS resolution failed or connection refused.",
        )
    except FetchFailedError:
        raise HTTPException(
            status_code=502,
            detail="Unable to fetch website.",
        )