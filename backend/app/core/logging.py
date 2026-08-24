"""
Structured logging configuration for Page Pulse.
"""
import logging
import sys
from app.core.config import settings


def setup_logging() -> None:
    """Configure root logger with a clean, structured format."""
    level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%dT%H:%M:%S",
        )
    )
    logging.basicConfig(level=level, handlers=[handler], force=True)


# Module-level logger for use in other modules
def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
