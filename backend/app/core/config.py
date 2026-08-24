"""
Page Pulse — Website Intelligence Platform
Core application settings loaded from environment variables.
"""
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings.
    Values can be overridden via environment variables or a .env file.
    """
    APP_NAME: str = "Page Pulse"
    APP_VERSION: str = "2.0.0"
    APP_DESCRIPTION: str = "Website Intelligence Platform — deep SEO, security, and performance analysis."

    REQUEST_TIMEOUT: int = 15
    MAX_REDIRECTS: int = 10
    USER_AGENT: str = "PagePulse/2.0 (Website Intelligence Platform; +https://github.com/pagepulse)"

    # CORS — comma-separated list of allowed origins
    CORS_ORIGINS: str = "http://localhost:5173,http://127.0.0.1:5173"

    # Database — defaults to SQLite in the backend directory
    DATABASE_URL: str = "sqlite+aiosqlite:///./pagepulse.db"

    # Log level: DEBUG, INFO, WARNING, ERROR
    LOG_LEVEL: str = "INFO"

    @property
    def allowed_origins(self) -> list[str]:
        return [o.strip() for o in self.CORS_ORIGINS.split(",")]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()