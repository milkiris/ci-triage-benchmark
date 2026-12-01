from src.utils import classify_status, generate_number


def test_generate_number():
    assert generate_number() == 2


def test_classify_success():
    assert classify_status(200) == "success"


def test_classify_unauthorized():
    assert classify_status(401) == "unauthorized"


def test_classify_unknown():
    assert classify_status(500) == "unknown"
