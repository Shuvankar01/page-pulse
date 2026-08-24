"""
Scoring engine.
Computes SEO, Security, Accessibility, and Performance scores (0-100)
and an overall letter grade (A–F).
"""
from __future__ import annotations


def compute_scores(
    seo: dict,
    security: dict,
    assets: dict,
    performance: dict,
    word_count: int,
    response_time_ms: float,
    h1_count: int,
    meta_description: str,
    title: str,
) -> dict:
    """
    Compute individual and overall quality scores.
    All scores are 0–100. Grade is A (≥85), B (≥70), C (≥55), D (≥40), F (<40).
    """
    seo_score = _score_seo(seo, h1_count, meta_description, title, word_count)
    security_score = _score_security(security)
    accessibility_score = _score_accessibility(assets)
    performance_score = _score_performance(performance, response_time_ms)

    overall = round((seo_score + security_score + accessibility_score + performance_score) / 4)

    return {
        "seo_score": seo_score,
        "security_score": security_score,
        "accessibility_score": accessibility_score,
        "performance_score": performance_score,
        "overall_score": overall,
        "overall_grade": _score_to_grade(overall),
    }


def _score_seo(seo: dict, h1_count: int, meta_desc: str, title: str, word_count: int) -> int:
    score = 100
    if not title:
        score -= 20
    if not meta_desc:
        score -= 20
    if h1_count == 0:
        score -= 15
    elif h1_count > 1:
        score -= 5  # Multiple H1s is a minor issue
    if not seo.get("canonical_url"):
        score -= 10
    if not seo.get("viewport"):
        score -= 10
    if word_count < 100:
        score -= 10
    og = seo.get("open_graph", {})
    if not og.get("title") and not og.get("description"):
        score -= 15
    return max(0, score)


def _score_security(security: dict) -> int:
    score = 100
    if not security.get("https"):
        score -= 30  # HTTPS is critical
    headers = security.get("headers", {})
    penalties = {
        "strict-transport-security": 15,
        "content-security-policy": 20,
        "x-frame-options": 10,
        "x-content-type-options": 10,
        "referrer-policy": 10,
        "permissions-policy": 5,
    }
    for header, penalty in penalties.items():
        check = headers.get(header, {})
        if not check.get("present", False):
            score -= penalty
    return max(0, score)


def _score_accessibility(assets: dict) -> int:
    score = 100
    images = assets.get("images", {})
    total_images = images.get("total", 0)
    missing_alt = images.get("missing_alt", 0)
    if total_images > 0:
        missing_ratio = missing_alt / total_images
        score -= int(missing_ratio * 50)
    if not assets.get("favicon_detected", False):
        score -= 10
    return max(0, score)


def _score_performance(performance: dict, response_time_ms: float) -> int:
    score = 100
    # Response time penalty
    if response_time_ms > 3000:
        score -= 30
    elif response_time_ms > 1500:
        score -= 15
    elif response_time_ms > 800:
        score -= 5
    # Page size penalty
    size_kb = performance.get("page_size_kb", 0)
    if size_kb > 5000:
        score -= 30
    elif size_kb > 2000:
        score -= 15
    elif size_kb > 1000:
        score -= 5
    # Reward compression
    if not performance.get("compression_enabled", False):
        score -= 10
    # Reward caching
    if not performance.get("cache_control"):
        score -= 10
    return max(0, score)


def _score_to_grade(score: int) -> str:
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 55:
        return "C"
    elif score >= 40:
        return "D"
    return "F"
