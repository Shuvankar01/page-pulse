"""
Network analysis module.
Extracts server, CDN, redirect chain, and IP information.
"""
from __future__ import annotations
import socket
from typing import Optional
import httpx

# Common CDN signatures in response headers
CDN_SIGNATURES = {
    "Cloudflare": ["cf-ray", "cf-cache-status"],
    "AWS CloudFront": ["x-amz-cf-id", "x-amz-cf-pop"],
    "Fastly": ["x-fastly-request-id", "x-served-by"],
    "Akamai": ["x-akamai-request-id", "x-check-cacheable"],
    "Varnish": ["x-varnish"],
    "Netlify": ["x-nf-request-id"],
    "Vercel": ["x-vercel-id"],
    "GitHub Pages": ["x-github-request-id"],
    "Bunny CDN": ["bunnycdn-cache-status"],
}

# Common technology fingerprints
TECH_FINGERPRINTS = {
    "server": {
        "nginx": "Nginx",
        "apache": "Apache",
        "iis": "IIS",
        "cloudflare": "Cloudflare",
        "litespeed": "LiteSpeed",
        "gunicorn": "Gunicorn",
        "uvicorn": "Uvicorn",
    },
    "x-powered-by": {
        "php": "PHP",
        "asp.net": "ASP.NET",
        "express": "Express.js",
        "next.js": "Next.js",
        "django": "Django",
        "rails": "Ruby on Rails",
    },
}


def analyze_network(response: httpx.Response) -> dict:
    """
    Analyse redirect chain, server technology, CDN detection, and IP resolution.
    """
    headers = {k.lower(): v for k, v in response.headers.items()}
    final_url = str(response.url)

    # Extract hostname for IP resolution
    try:
        from urllib.parse import urlparse
        hostname = urlparse(final_url).hostname or ""
        ip_address = _resolve_ip(hostname)
    except Exception:
        hostname = ""
        ip_address = None

    # Build redirect chain
    redirect_chain = [str(r.url) for r in response.history]
    if redirect_chain:
        redirect_chain.append(final_url)

    return {
        "ip_address": ip_address,
        "hostname": hostname,
        "cdn_detected": _detect_cdn(headers),
        "server_technology": _detect_technology(headers),
        "redirect_chain": redirect_chain,
        "response_headers": dict(response.headers),
    }


def _resolve_ip(hostname: str) -> Optional[str]:
    """Resolve hostname to IP address."""
    try:
        return socket.gethostbyname(hostname)
    except (socket.gaierror, OSError):
        return None


def _detect_cdn(headers: dict) -> Optional[str]:
    """Return the name of the detected CDN, or None."""
    for cdn_name, signature_headers in CDN_SIGNATURES.items():
        if any(h in headers for h in signature_headers):
            return cdn_name
    return None


def _detect_technology(headers: dict) -> dict:
    """Detect server technology from response headers."""
    detected = {}
    for header_name, fingerprints in TECH_FINGERPRINTS.items():
        value = headers.get(header_name, "").lower()
        for pattern, label in fingerprints.items():
            if pattern in value:
                detected[header_name] = label
                break
    return detected
