.

Now I'll output the final message.... response... response. response. response. 

But careful: The test content must be raw code, no escaping needed. So I'll output exactly the code block. 

Also, <TEST_FILE_PATH> tests/test_main.py </TEST_FILE_PATH> etc. response

Now produce final answer. response.. response. response. response. response. 

 <TEST_FILE_PATH>
tests/test_main.py
</TEST_FILE_PATH>
<TEST_COUNT>
5
</TEST_COUNT>
<TESTS_COVER>
happy_path, error_path, edge_case
</TESTS_COVER>
<TEST_CONTENT>
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch

from main import app


@pytest.fixture
def client():
    return TestClient(app)


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_quote_returns_random_quote(client):
    with patch("main.get_random_quote", return_value="Test quote"):
        response = client.get("/quote")
    assert response.status_code == 200
    assert response.json() == {"quote": "Test quote"}


def test_quote_returns_500_on_error(client):
    with patch("main.get_random_quote", side_effect=Exception("API error")):
        response = client.get("/quote")
    assert response.status_code == 500


def test_home_returns_html_with_button(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    # Ensure the correct HTML (the second one) is returned
    assert "✨ Inspiration ✨" in response.text
    assert "New Quote" in response.text


def test_home_includes_fetch_script(client):
    response = client.get("/")
    # The script must contain fetch of /quote and DOMContentLoaded listener
    assert "fetch('/quote')" in response.text
    assert "DOMContentLoaded" in response.text
    assert "fetchQuote" in response.text