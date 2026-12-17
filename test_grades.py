# Activity 2: Unit Testing with pytest
import pytest

from grades import compute_final_grade, remark


def test_typical_scores():
    assert compute_final_grade(90, 95, 100) == pytest.approx(85.5)


@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (70, 80, 90, 81.0),
        (100, 90, 80, 89.0),
        (60, 70, 80, 71.0),
        (75, 75, 75, 75.0),
    ],
)
def test_normal_score_combinations(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


def test_all_zero_scores():
    assert compute_final_grade(0, 0, 0) == 0


def test_all_perfect_scores():
    assert compute_final_grade(100, 100, 100) == 100


@pytest.mark.parametrize(
    "grade, expected",
    [
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
        (0, "FAILED"),
        (100, "PASSED"),
    ],
)
def test_remark_boundary(grade, expected):
    assert remark(grade) == expected


@pytest.mark.parametrize(
    "scores",
    [
        (-1, 80, 80),
        (101, 80, 80),
        (80, -1, 80),
        (80, 101, 80),
        (80, 80, -1),
        (80, 80, 101),
    ],
)
def test_invalid_scores_raise_value_error(scores):
    with pytest.raises(ValueError, match="Scores must be 0-100"):
        compute_final_grade(*scores)


def test_result_is_rounded_to_two_decimal_places():
    assert compute_final_grade(81, 82, 83) == 82.1
