from src.api_client import build_request


def test_build_request():
    request = build_request("https://example.com/api")
    assert request.method == "GET"
    assert request.url == "https://example.com/api"
