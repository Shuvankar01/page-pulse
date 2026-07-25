from urllib.parse import urlparse

def validate_url(url: str) -> bool:
    """Validates that a URL is well-formed with a valid scheme and domain."""
    parsed = urlparse(url)
    return (
        parsed.scheme in ("http", "https")
        and parsed.netloc != ""
    )