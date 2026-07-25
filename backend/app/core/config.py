from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    REQUEST_TIMEOUT: int = 10
    MAX_REDIRECTS: int = 5
    USER_AGENT: str = (
        "PagePulse/1.0 (+https://digitalheroesco.com)"
    )

settings = Settings()