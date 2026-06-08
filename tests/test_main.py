from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_quote_returns_valid_quote():
    """Happy path: /quote returns a dict with a valid quote string."""
    response = client.get("/quote")
    assert response.status_code == 200
    data = response.json()
    assert "quote" in data
    assert isinstance(data["quote"], str)
    assert len(data["quote"]) > 0

def test_quote_returns_different_quotes():
    """Edge case: Multiple calls return different quotes (randomness)."""
    quotes_seen = set()
    # Call many times to ensure variation
    for _ in range(20):
        response = client.get("/quote")
        assert response.status_code == 200
        quote = response.json()["quote"]
        quotes_seen.add(quote)
    # At least two distinct quotes should appear with high probability
    assert len(quotes_seen) > 1, f"Expected >1 distinct quotes, got {len(quotes_seen)}: {quotes_seen}"

def test_health_returns_ok():
    """Happy path: /health returns status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_home_returns_html():
    """Happy path: / returns HTML page."""
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Inspirational Quotes" in response.text
    assert "New Quote" in response.text

def test_undefined_endpoint_returns_404():
    """Error path: Accessing an undefined endpoint returns 404."""
    response = client.get("/nonexistent")
    assert response.status_code == 404