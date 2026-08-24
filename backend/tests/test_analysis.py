"""
Tests for the SEO, security, assets, performance, and scoring analysis modules.
"""
from bs4 import BeautifulSoup
from unittest.mock import MagicMock

from app.services.analysis.seo import analyze_seo
from app.services.analysis.security import analyze_security
from app.services.analysis.assets import analyze_assets
from app.services.analysis.performance import analyze_performance
from app.services.analysis.scores import compute_scores, _score_to_grade


# ── SEO Analysis ─────────────────────────────────────────────────────────────

HTML_FULL = """
<html lang="en">
<head>
    <title>Test Page</title>
    <meta name="description" content="A test page">
    <link rel="canonical" href="https://example.com/page">
    <meta name="robots" content="index, follow">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta property="og:title" content="OG Title">
    <meta property="og:description" content="OG Description">
    <meta name="twitter:card" content="summary">
    <script type="application/ld+json">{"@type": "Article"}</script>
</head>
<body>
    <h1>Main Heading</h1>
    <h2>Sub Heading</h2>
    <p>This is the body text.</p>
</body>
</html>
"""


def test_seo_canonical_url():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["canonical_url"] == "https://example.com/page"


def test_seo_viewport():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["viewport"] is not None


def test_seo_open_graph():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["open_graph"]["title"] == "OG Title"


def test_seo_twitter_card():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["twitter_card"]["card"] == "summary"


def test_seo_headings():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["headings"]["h1"]["count"] == 1
    assert result["headings"]["h2"]["count"] == 1


def test_seo_json_ld():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["json_ld_detected"] is True


def test_seo_language():
    soup = BeautifulSoup(HTML_FULL, "lxml")
    result = analyze_seo(soup, "https://example.com")
    assert result["language"] == "en"


# ── Security Analysis ─────────────────────────────────────────────────────────

def _make_mock_response(headers: dict, url: str = "https://example.com"):
    mock = MagicMock()
    mock.headers = headers
    mock.url = url
    return mock


def test_security_https_detected():
    mock = _make_mock_response({
        "strict-transport-security": "max-age=31536000",
    }, url="https://example.com")
    result = analyze_security(mock)
    assert result["https"] is True


def test_security_http_not_secure():
    mock = _make_mock_response({}, url="http://example.com")
    result = analyze_security(mock)
    assert result["https"] is False


def test_security_hsts_present():
    mock = _make_mock_response({
        "strict-transport-security": "max-age=31536000; includeSubDomains",
    })
    result = analyze_security(mock)
    hsts = result["headers"]["strict-transport-security"]
    assert hsts["present"] is True


def test_security_missing_headers_counted():
    mock = _make_mock_response({}, url="https://example.com")
    result = analyze_security(mock)
    assert result["missing_headers_count"] == len(result["headers"])


# ── Asset Analysis ─────────────────────────────────────────────────────────────

HTML_ASSETS = """
<html>
<head>
    <link rel="stylesheet" href="style.css">
    <link rel="icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
</head>
<body>
    <img src="local.jpg" alt="local">
    <img src="https://cdn.example.org/image.jpg">
    <img src="noalt.jpg">
    <a href="/internal">Internal</a>
    <a href="https://external.com">External</a>
    <script src="app.js"></script>
    <script src="vendor.js"></script>
</body>
</html>
"""


def test_assets_image_counts():
    soup = BeautifulSoup(HTML_ASSETS, "lxml")
    result = analyze_assets(soup, "https://example.com")
    assert result["images"]["total"] == 3
    assert result["images"]["missing_alt"] == 2
    assert result["images"]["external"] == 1


def test_assets_link_counts():
    soup = BeautifulSoup(HTML_ASSETS, "lxml")
    result = analyze_assets(soup, "https://example.com")
    assert result["links"]["internal"] == 1
    assert result["links"]["external"] == 1


def test_assets_css_js_count():
    soup = BeautifulSoup(HTML_ASSETS, "lxml")
    result = analyze_assets(soup, "https://example.com")
    assert result["css_count"] == 1
    assert result["js_count"] == 2


def test_assets_favicon_detected():
    soup = BeautifulSoup(HTML_ASSETS, "lxml")
    result = analyze_assets(soup, "https://example.com")
    assert result["favicon_detected"] is True


def test_assets_manifest_detected():
    soup = BeautifulSoup(HTML_ASSETS, "lxml")
    result = analyze_assets(soup, "https://example.com")
    assert result["manifest_detected"] is True


# ── Scoring ─────────────────────────────────────────────────────────────────

def test_grade_a():
    assert _score_to_grade(90) == "A"
    assert _score_to_grade(85) == "A"


def test_grade_b():
    assert _score_to_grade(70) == "B"
    assert _score_to_grade(84) == "B"


def test_grade_f():
    assert _score_to_grade(0) == "F"
    assert _score_to_grade(39) == "F"


def test_compute_scores_returns_all_keys():
    seo = {"canonical_url": "https://example.com", "viewport": "width=device-width",
           "open_graph": {"title": "t", "description": "d"}}
    security = {"https": True, "headers": {
        "strict-transport-security": {"present": True},
        "content-security-policy": {"present": True},
        "x-frame-options": {"present": True},
        "x-content-type-options": {"present": True},
        "referrer-policy": {"present": True},
        "permissions-policy": {"present": True},
    }}
    assets = {"images": {"total": 2, "missing_alt": 0}, "favicon_detected": True}
    performance = {"page_size_kb": 100, "compression_enabled": True, "cache_control": "max-age=3600"}
    scores = compute_scores(
        seo=seo, security=security, assets=assets, performance=performance,
        word_count=500, response_time_ms=300, h1_count=1,
        meta_description="A description", title="A Title",
    )
    assert "seo_score" in scores
    assert "security_score" in scores
    assert "accessibility_score" in scores
    assert "performance_score" in scores
    assert "overall_score" in scores
    assert "overall_grade" in scores
    assert scores["overall_grade"] in ("A", "B", "C", "D", "F")
