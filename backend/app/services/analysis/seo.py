"""
SEO analysis module.
Extracts structured SEO metadata from parsed HTML.
"""
from __future__ import annotations
from bs4 import BeautifulSoup
from typing import Optional


def analyze_seo(soup: BeautifulSoup, base_url: str) -> dict:
    """
    Analyse SEO-relevant elements from parsed HTML.
    Returns a structured dictionary of SEO metadata.
    """
    return {
        "canonical_url": _get_canonical(soup),
        "robots_meta": _get_robots_meta(soup),
        "viewport": _get_viewport(soup),
        "open_graph": _get_open_graph(soup),
        "twitter_card": _get_twitter_card(soup),
        "headings": _get_headings(soup),
        "reading_time_minutes": _estimate_reading_time(soup),
        "language": _get_language(soup),
        "schema_org_detected": _detect_schema_org(soup),
        "json_ld_detected": _detect_json_ld(soup),
    }


def _get_canonical(soup: BeautifulSoup) -> Optional[str]:
    tag = soup.find("link", rel="canonical")
    if tag:
        return tag.get("href", "").strip() or None
    return None


def _get_robots_meta(soup: BeautifulSoup) -> Optional[str]:
    tag = soup.find("meta", attrs={"name": "robots"})
    if tag:
        return tag.get("content", "").strip() or None
    return None


def _get_viewport(soup: BeautifulSoup) -> Optional[str]:
    tag = soup.find("meta", attrs={"name": "viewport"})
    if tag:
        return tag.get("content", "").strip() or None
    return None


def _get_open_graph(soup: BeautifulSoup) -> dict:
    """Extract Open Graph meta tags as a key-value dict."""
    og = {}
    for tag in soup.find_all("meta", property=lambda p: p and p.startswith("og:")):
        prop = tag.get("property", "").replace("og:", "")
        content = tag.get("content", "").strip()
        if prop and content:
            og[prop] = content
    return og


def _get_twitter_card(soup: BeautifulSoup) -> dict:
    """Extract Twitter Card meta tags."""
    tc = {}
    for tag in soup.find_all("meta", attrs={"name": lambda n: n and n.startswith("twitter:")}):
        name = tag.get("name", "").replace("twitter:", "")
        content = tag.get("content", "").strip()
        if name and content:
            tc[name] = content
    return tc


def _get_headings(soup: BeautifulSoup) -> dict:
    """Count headings at each level and return their text."""
    result = {}
    for level in range(1, 7):
        tags = soup.find_all(f"h{level}")
        result[f"h{level}"] = {
            "count": len(tags),
            "texts": [t.get_text(strip=True) for t in tags[:5]],  # first 5 only
        }
    return result


def _estimate_reading_time(soup: BeautifulSoup) -> int:
    """Estimate reading time in minutes (200 wpm average)."""
    text = soup.get_text(separator=" ", strip=True)
    word_count = len(text.split())
    return max(1, round(word_count / 200))


def _get_language(soup: BeautifulSoup) -> Optional[str]:
    html_tag = soup.find("html")
    if html_tag:
        return html_tag.get("lang", "").strip() or None
    return None


def _detect_schema_org(soup: BeautifulSoup) -> bool:
    """Check for Schema.org microdata attributes."""
    return bool(soup.find(attrs={"itemtype": True}))


def _detect_json_ld(soup: BeautifulSoup) -> bool:
    """Check for JSON-LD structured data blocks."""
    return bool(soup.find("script", type="application/ld+json"))
