# HTTP status codes represent login outcomes.
def login(username: str, password: str) -> int:
    if username == "admin" and password == "correct123":
        return 200
    return 401
