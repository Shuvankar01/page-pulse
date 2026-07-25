from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app
from app.core.exceptions import FetchTimeoutError, InvalidContentTypeError, DNSFailureError, RedirectLoopError

client = TestClient(app)

def test_audit_invalid_url():
    response = client.post("/api/audit", json={"url": "invalid-url"})
    assert response.status_code == 422
    assert response.json()["detail"] == "Invalid URL provided."

@patch("app.api.audit.fetch_page")
def test_audit_timeout(mock_fetch_page):
    mock_fetch_page.side_effect = FetchTimeoutError()
    response = client.post("/api/audit", json={"url": "https://example.com"})
    assert response.status_code == 504
    assert response.json()["detail"] == "Website request timed out."

@patch("app.api.audit.fetch_page")
def test_audit_invalid_content(mock_fetch_page):
    mock_fetch_page.side_effect = InvalidContentTypeError()
    response = client.post("/api/audit", json={"url": "https://example.com"})
    assert response.status_code == 415
    assert response.json()["detail"] == "URL does not return an HTML page."

@patch("app.api.audit.fetch_page")
def test_audit_dns_failure(mock_fetch_page):
    mock_fetch_page.side_effect = DNSFailureError()
    response = client.post("/api/audit", json={"url": "https://example.com"})
    assert response.status_code == 502
    assert response.json()["detail"] == "DNS resolution failed or connection refused."
