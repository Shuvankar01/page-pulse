import time
import httpx

from app.core.config import settings
from app.core.exceptions import (
    FetchFailedError,
    FetchTimeoutError,
    InvalidContentTypeError,
    RedirectLoopError,
    DNSFailureError,
)

async def fetch_page(url: str):
    """
    Fetches the HTML content of a URL and tracks redirects, response time, and errors.
    """
    headers = {
        "User-Agent": settings.USER_AGENT
    }

    start = time.perf_counter()

    try:
        async with httpx.AsyncClient(
            timeout=settings.REQUEST_TIMEOUT,
            follow_redirects=True,
            max_redirects=settings.MAX_REDIRECTS,
            verify=False, # We don't fail hard on SSL for basic audits
        ) as client:
            response = await client.get(url, headers=headers)

        elapsed = round((time.perf_counter() - start) * 1000, 2)

        content_type = response.headers.get("content-type", "").lower()
        if "text/html" not in content_type:
            raise InvalidContentTypeError()

        redirect_count = len(response.history)
        redirected = redirect_count > 0
        final_url = str(response.url)

        return response, elapsed, redirected, redirect_count, final_url, content_type

    except httpx.TooManyRedirects:
        raise RedirectLoopError()
    except httpx.ConnectTimeout:
        raise FetchTimeoutError()
    except httpx.ReadTimeout:
        raise FetchTimeoutError()
    except httpx.ConnectError:
        raise DNSFailureError()
    except httpx.TimeoutException:
        raise FetchTimeoutError()
    except httpx.HTTPError:
        raise FetchFailedError()