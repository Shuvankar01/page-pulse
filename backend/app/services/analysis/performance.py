"""
Performance analysis module.
Estimates page size, compression, and resource counts from the HTTP response.
"""
from __future__ import annotations
import httpx


def analyze_performance(response: httpx.Response, html: str) -> dict:
    """
    Analyse page performance characteristics from the HTTP response.
    """
    # Raw HTML size in bytes
    page_size_bytes = len(html.encode("utf-8"))

    # Check if the server sent compressed content
    content_encoding = response.headers.get("content-encoding", "").lower()
    compressed = bool(content_encoding and content_encoding in ("gzip", "br", "deflate", "zstd"))

    # Transfer size is the compressed size (approximated from Content-Length if available)
    transfer_size_bytes = _get_transfer_size(response)

    # Estimate load time (very rough: assume 10 Mbps effective throughput)
    estimated_load_seconds = round(page_size_bytes / (10 * 1024 * 1024 / 8), 2)

    return {
        "page_size_bytes": page_size_bytes,
        "page_size_kb": round(page_size_bytes / 1024, 1),
        "transfer_size_bytes": transfer_size_bytes,
        "compression_enabled": compressed,
        "content_encoding": content_encoding or None,
        "estimated_load_seconds": estimated_load_seconds,
        "cache_control": response.headers.get("cache-control"),
        "etag": response.headers.get("etag"),
        "last_modified": response.headers.get("last-modified"),
    }


def _get_transfer_size(response: httpx.Response) -> int:
    """
    Attempt to read Content-Length from headers as transfer size.
    Falls back to the raw content length.
    """
    cl = response.headers.get("content-length")
    if cl and cl.isdigit():
        return int(cl)
    return len(response.content)
