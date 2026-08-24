"""
Asset analysis module.
Analyses images, links, CSS/JS files, and page resource structure.
"""
from __future__ import annotations
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup


def analyze_assets(soup: BeautifulSoup, base_url: str) -> dict:
    """
    Analyse page assets: images, links, scripts, stylesheets, and metadata files.
    """
    base_domain = _get_domain(base_url)

    images = _analyze_images(soup, base_url, base_domain)
    links = _analyze_links(soup, base_url, base_domain)

    return {
        "images": images,
        "links": links,
        "css_count": len(soup.find_all("link", rel="stylesheet")),
        "js_count": len(soup.find_all("script", src=True)),
        "favicon_detected": _detect_favicon(soup, base_url),
        "sitemap_link_detected": _detect_sitemap_link(soup),
        "manifest_detected": _detect_manifest(soup),
    }


def _get_domain(url: str) -> str:
    return urlparse(url).netloc


def _analyze_images(soup: BeautifulSoup, base_url: str, base_domain: str) -> dict:
    images = soup.find_all("img")
    total = len(images)
    missing_alt = 0
    external = 0

    for img in images:
        alt = img.get("alt", "")
        if not alt or not alt.strip():
            missing_alt += 1
        src = img.get("src", "")
        if src and _is_external(src, base_domain):
            external += 1

    return {
        "total": total,
        "missing_alt": missing_alt,
        "external": external,
    }


def _analyze_links(soup: BeautifulSoup, base_url: str, base_domain: str) -> dict:
    links = soup.find_all("a", href=True)
    internal = 0
    external = 0

    for link in links:
        href = link["href"].strip()
        if not href or href.startswith(("#", "javascript:", "mailto:", "tel:")):
            continue
        if _is_external(href, base_domain):
            external += 1
        else:
            internal += 1

    return {
        "total": len(links),
        "internal": internal,
        "external": external,
    }


def _is_external(href: str, base_domain: str) -> bool:
    """Returns True if the URL belongs to a different domain."""
    parsed = urlparse(href)
    if not parsed.netloc:
        return False  # relative URL
    return parsed.netloc != base_domain


def _detect_favicon(soup: BeautifulSoup, base_url: str) -> bool:
    """Check for favicon in <link> tags."""
    favicon = soup.find("link", rel=lambda r: r and "icon" in r)
    return favicon is not None


def _detect_sitemap_link(soup: BeautifulSoup) -> bool:
    """Check for sitemap link in <link> tags."""
    sitemap = soup.find("link", rel="sitemap")
    return sitemap is not None


def _detect_manifest(soup: BeautifulSoup) -> bool:
    """Check for a web app manifest link."""
    manifest = soup.find("link", rel="manifest")
    return manifest is not None
