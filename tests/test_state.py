from src.state import VALUES


def test_update():
    VALUES.append("item")
    assert VALUES == ["item"]


def test_initial():
    assert VALUES == []
