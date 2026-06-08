import pytest
from quotes import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home_returns_html_200(client):
    """Happy path: root / returns HTML with expected content and status 200"""
    res = client.get('/')
    assert res.status_code == 200
    assert 'text/html' in res.content_type
    html = res.data.decode()
    assert '<div id="quote">' in html
    assert 'New Quote' in html
    assert 'fetch(\'/quote\')' in html

def test_quote_returns_valid_json(client):
    """Happy path: /quote returns JSON with quote key and a known quote"""
    res = client.get('/quote')
    assert res.status_code == 200
    data = res.get_json()
    assert 'quote' in data
    # The quote should be one of the hardcoded values
    from quotes import QUOTES  # import here to access original list
    assert data['quote'] in QUOTES

def test_health_returns_ok(client):
    """Happy path: /health returns 200 and expected JSON"""
    res = client.get('/health')
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}

def test_quote_returns_specific_quote_when_mocked(client, monkeypatch):
    """Edge case: mocking random.choice gives a deterministic quote"""
    expected = "Test quote - mocking"
    import quotes
    monkeypatch.setattr(quotes.random, 'choice', lambda x: expected)
    res = client.get('/quote')
    assert res.status_code == 200
    data = res.get_json()
    assert data['quote'] == expected

def test_quote_always_returns_from_list(client):
    """Edge case: multiple calls always return a quote from the hardcoded list"""
    from quotes import QUOTES
    for _ in range(20):
        res = client.get('/quote')
        assert res.status_code == 200
        data = res.get_json()
        assert data['quote'] in QUOTES

def test_quote_internal_error_returns_500(client, monkeypatch):
    """Error path: when random.choice raises an exception, endpoint returns 500"""
    def raise_exception(_):
        raise RuntimeError("Simulated failure")
    import quotes
    monkeypatch.setattr(quotes.random, 'choice', raise_exception)
    res = client.get('/quote')
    assert res.status_code == 500


def test_quote_returns_different_quotes_over_multiple_calls(client):
    """Verifies that over many calls, at least two different quotes are returned, ensuring randomness."""
    quotes_set = set()
    for _ in range(50):
        res = client.get('/quote')
        assert res.status_code == 200
        data = res.get_json()
        quotes_set.add(data['quote'])
    assert len(quotes_set) >= 2, "Expected at least two different quotes after 50 calls"