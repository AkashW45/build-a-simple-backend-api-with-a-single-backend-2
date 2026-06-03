import pytest
from fastapi.testclient import TestClient
from main import app
from unittest.mock import patch

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_read_random_quote_happy():
    response = client.get("/quote")
    assert response.status_code == 200
    data = response.json()
    assert "quote" in data
    assert isinstance(data["quote"], str)
    assert len(data["quote"]) > 0

def test_read_random_quote_error():
    with patch("main.get_random_quote", side_effect=Exception("DB error")):
        response = client.get("/quote")
    assert response.status_code == 500

def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert response.headers["content-type"] == "text/html; charset=utf-8"
    content = response.text
    assert "<title>Inspirational Quotes</title>" in content
    assert '<div id="quote"' in content
    assert '<button id="new-quote-btn"' in content
    assert "fetch('/quote')" in content