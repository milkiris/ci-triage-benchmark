import requests
from urllib3.util.ssl_ import DEFAULT_CIPHERS


def cipher_policy() -> str:
    return DEFAULT_CIPHERS


def build_request(url: str):
    return requests.Request(method="GET", url=url).prepare()
