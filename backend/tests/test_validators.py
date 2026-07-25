import pytest
from app.utils.validators import validate_url

def test_validate_url_valid():
    assert validate_url("https://example.com") is True
    assert validate_url("http://example.com/path?param=1") is True

def test_validate_url_invalid():
    assert validate_url("ftp://example.com") is False
    assert validate_url("example.com") is False
    assert validate_url("") is False
    assert validate_url("http://") is False
