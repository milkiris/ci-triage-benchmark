from src.config import get_api_key


def test_get_api_key():
    assert get_api_key() == "test-key"
