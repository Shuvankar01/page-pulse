"""
Security header analysis module.
Inspects HTTP response headers for common security hardening practices.
"""
from __future__ import annotations
import httpx


# Security headers to check and their descriptions
SECURITY_HEADERS = {
    "strict-transport-security": "HSTS",
    "content-security-policy": "Content-Security-Policy",
    "x-frame-options": "X-Frame-Options",
    "x-content-type-options": "X-Content-Type-Options",
    "x-xss-protection": "X-XSS-Protection",
    "referrer-policy": "Referrer-Policy",
    "permissions-policy": "Permissions-Policy",
}


def analyze_security(response: httpx.Response) -> dict:
    """
    Analyse HTTP security headers and HTTPS status.
    Returns a structured security report.
    """
    headers = {k.lower(): v for k, v in response.headers.items()}
    final_url = str(response.url)

    header_checks = {}
    for header_key, label in SECURITY_HEADERS.items():
        value = headers.get(header_key)
        header_checks[header_key] = {
            "label": label,
            "present": value is not None,
            "value": value,
        }

    return {
        "https": final_url.startswith("https://"),
        "headers": header_checks,
        "server_header": headers.get("server"),
        "x_powered_by": headers.get("x-powered-by"),
        "missing_headers_count": sum(
            1 for v in header_checks.values() if not v["present"]
        ),
    }
