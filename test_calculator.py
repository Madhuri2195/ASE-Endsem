import pytest

from calculator import calculate_grade


def test_grade_a():
    assert calculate_grade(95) == "A"


def test_grade_b():
    assert calculate_grade(85) == "B"


def test_grade_fail():
    assert calculate_grade(30) == "F"


def test_invalid_marks():
    with pytest.raises(ValueError):
        calculate_grade(110)
