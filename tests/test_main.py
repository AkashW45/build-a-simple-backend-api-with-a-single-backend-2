import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_random_quote_returns_json(monkeypatch):
    """Happy path: endpoint returns JSON with the mocked quote."""
    def mock_get_random_quote():
        return "The only limit is your mind."
    monkeypatch.setattr("quotes.get_random_quote", mock_get_random_quote)
    
    response = client.get("/quote")
    assert response.status_code == 200
    data = response.json()
    assert "quote" in data
    assert data["quote"] == "The only limit is your mind."

def test_read_random_quote_different_quotes(monkeypatch):
    """Edge case: two calls return different quotes, verifying randomness is called."""
    quotes_list = ["Believe in yourself.", "Never give up."]
    def mock_get_random_quote():
        return quotes_list.pop(0) if quotes_list else "Fallback quote."
    monkeypatch.setattr("quotes.get_random_quote", mock_get_random_quote)
    
    response1 = client.get("/quote")
    response2 = client.get("/quote")
    assert response1.status_code == 200
    assert response2.status_code == 200
    quote1 = response1.json()["quote"]
    quote2 = response2.json()["quote"]
    assert quote1 != quote2
    assert quote1 == "Believe in yourself."
    assert quote2 == "Never give up."

def test_read_random_quote_error_handling(monkeypatch):
    """Error path: if get_random_quote raises an exception, endpoint returns 500."""
    def mock_get_random_quote():
        raise RuntimeError("Quote generation failed")
    monkeypatch.setattr("quotes.get_random_quote", mock_get_random_quote)
    
    response = client.get("/quote")
    assert response.status_code == 500