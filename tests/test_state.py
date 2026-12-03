from src.state import VALUES


def test_update():
    VALUES.append("item")
    assert VALUES == ["item"]
    VALUES.clear()


def test_initial():
    assert VALUES == []
