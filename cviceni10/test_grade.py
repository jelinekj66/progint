import pytest
from grade_calculator import calculate_grade


@pytest.mark.parametrize(
    "score, expected",
    [
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
    ],
)
def test_typical_grades(score, expected):
    assert calculate_grade(score) == expected


@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),
        (89, "B"),
        (80, "B"),
        (79, "C"),
        (70, "C"),
        (69, "D"),
        (60, "D"),
        (59, "F"),
        (0, "F"),
    ],
)
def test_boundary_grades(score, expected):
    assert calculate_grade(score) == expected


def test_negative_score_raises_value_error():
    with pytest.raises(ValueError):
        calculate_grade(-1)


def test_score_above_hundred_raises_value_error():
    with pytest.raises(ValueError):
        calculate_grade(101)


def test_float_score_raises_value_error():
    with pytest.raises(ValueError):
        calculate_grade(85.5)


def test_string_score_raises_value_error():
    with pytest.raises(ValueError):
        calculate_grade("90")


def test_none_score_raises_value_error():
    with pytest.raises(ValueError):
        calculate_grade(None)