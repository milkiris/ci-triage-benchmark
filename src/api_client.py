import requests


def build_request(url: str):
    return requests.Request(method="GET", url=url).prepare()
