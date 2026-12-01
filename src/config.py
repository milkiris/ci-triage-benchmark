import os


def get_api_key() -> str:
    api_key = os.getenv("APP_API_KEY")
    if not api_key:
        raise RuntimeError("APP_API_KEY is missing")
    return api_key
