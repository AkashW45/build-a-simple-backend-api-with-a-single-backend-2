import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from quotes import QUOTES, get_random_quote

def test_quotes_list_has_minimum_size():
    """The quotes list should contain at least 5 quotes as per requirement."""
    assert len(QUOTES) >= 5, "The QUOTES list must have at least 5 inspirational quotes."

def test_get_random_quote_returns_string():
    """get_random_quote should return a non-empty string."""
    quote = get_random_quote()
    assert isinstance(quote, str)
    assert len(quote) > 0

def test_get_random_quote_returns_expected_quotes():
    """Any quote returned by get_random_quote() must be present in the QUOTES list."""
    # Run multiple times to reduce chance of false positive
    for _ in range(100):
        quote = get_random_quote()
        assert quote in QUOTES, f"Quote '{quote}' not found in QUOTES list."

def test_get_random_quote_no_exception():
    """The function should not raise any exceptions under normal operation."""
    try:
        get_random_quote()
    except Exception as e:
        pytest.fail(f"get_random_quote() raised an unexpected exception: {e}")