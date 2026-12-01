import pytest

from src.calculator import calculate_discount, calculate_total


def test_calculate_discount():
    assert calculate_discount(100, 0.2) == 80


def test_calculate_total():
    assert calculate_total(100, 3) == 300


def test_calculate_total_invalid_quantity():
    with pytest.raises(ValueError):
        calculate_total(100, -1)
