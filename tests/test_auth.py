from src.auth import login


def test_login_success():
    assert login("admin", "correct123") == 200


def test_login_invalid_password():
    assert login("admin", "wrong_password") == 401


def test_login_invalid_username():
    assert login("unknown", "correct123") == 401
