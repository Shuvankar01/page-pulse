class AuditError(Exception):
    """Base exception for all audit errors."""

class InvalidContentTypeError(AuditError):
    """Response is not HTML."""

class FetchTimeoutError(AuditError):
    """Request timed out."""

class FetchFailedError(AuditError):
    """Website could not be fetched."""

class SSLError(AuditError):
    """SSL verification failed."""

class RedirectLoopError(AuditError):
    """Too many redirects (redirect loop)."""

class DNSFailureError(AuditError):
    """DNS resolution failed."""