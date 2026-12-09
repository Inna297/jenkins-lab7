import pytest
from app import add, subtract, divide


def test_add():
    assert add(2, 3) == 6


def test_add_negative():
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)