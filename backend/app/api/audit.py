"""
Main audit API endpoint.
Orchestrates fetching, parsing, and all analysis modules.
Preserves the original POST /api/audit contract exactly.
"""
import logging
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from bs4 import BeautifulSoup

from app.models.request import AuditRequest
from app.models.response import AuditResponse

from app.services.fetcher import fetch_page
from app.services.parser import parse_html
from app.utils.validators import validate_url

from app.services.analysis.seo import analyze_seo
from app.services.analysis.security import analyze_security
from app.services.analysis.network import analyze_network
from app.services.analysis.assets import analyze_assets
from app.services.analysis.performance import analyze_performance
from app.services.analysis.scores import compute_scores

from app.repositories.audit_repository import AuditRepository
from app.database.engine import get_db

from app.core.exceptions import (
    InvalidContentTypeError,
    FetchFailedError,
    FetchTimeoutError,
    RedirectLoopError,
    DNSFailureError,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["Audit"])


@router.post(
    "/audit",
    response_model=AuditResponse,
    summary="Audit a website",
    description="Fetches a URL and returns a full intelligence report including SEO, security, network, assets, performance, and scores.",
)
async def audit(
    request: AuditRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Main audit endpoint. Preserves the original API contract while adding
    new analysis sections as optional response fields.
    """
    url_str = str(request.url)

    if not validate_url(url_str):
        raise HTTPException(status_code=422, detail="Invalid URL provided.")

    logger.info(f"Auditing URL: {url_str}")

    try:
        response, elapsed, redirected, redirect_count, final_url, content_type = await fetch_page(url_str)
        html = response.text

        # ── Original parsing (always runs) ────────────────────────────────
        report = parse_html(html)

        # ── Extended analysis (parse HTML once, share the soup) ───────────
        soup = BeautifulSoup(html, "lxml")

        seo = analyze_seo(soup, final_url)
        security = analyze_security(response)
        network = analyze_network(response)
        assets = analyze_assets(soup, final_url)
        performance = analyze_performance(response, html)

        scores = compute_scores(
            seo=seo,
            security=security,
            assets=assets,
            performance=performance,
            word_count=report["word_count"],
            response_time_ms=elapsed,
            h1_count=report["h1_count"],
            meta_description=report["meta_description"],
            title=report["title"],
        )

        audit_result = AuditResponse(
            # Original fields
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
            content_type=content_type,
            # New fields
            seo=seo,
            security=security,
            network=network,
            assets=assets,
            performance=performance,
            scores=scores,
        )

        # ── Persist to database ────────────────────────────────────────────
        try:
            repo = AuditRepository(db)
            await repo.save(audit_result.model_dump())
        except Exception as db_err:
            # Database errors must not fail the response
            logger.warning(f"Failed to persist audit to DB: {db_err}")

        return audit_result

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