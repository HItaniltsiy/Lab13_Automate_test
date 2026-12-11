"""Specification-based tests for calc.py (Lab 13, independent AI2 suite)."""

import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected_grade"),
    [
        # Lower and upper ends of the valid score range.
        (0, "F"),
        (0.01, "F"),
        (59.99, "F"),
        # D boundary and values on either side.
        (59.99, "F"),
        (60, "D"),
        (60.01, "D"),
        # C boundary and values on either side.
        (69.99, "D"),
        (70, "C"),
        (70.01, "C"),
        # B boundary and values on either side.
        (79.99, "C"),
        (80, "B"),
        (80.01, "B"),
        # A boundary and values on either side.
        (89.99, "B"),
        (90, "A"),
        (90.01, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_returns_grade_at_range_ends_and_grade_boundaries(
    score, expected_grade
):
    assert calc.letter_grade(score) == expected_grade


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_rejects_scores_outside_zero_to_one_hundred(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([55], 0.0),
        ([95, 95, 95], 4.0),
        ([55, 55, 55], 0.0),
        ([95, 85, 75, 65, 55], 2.0),
        # Weighted by the number of scores: (4 + 4 + 3 + 3 + 2 + 1) / 6.
        ([100, 90, 89.99, 80, 70, 60], 17 / 6),
    ],
)
def test_gpa_averages_grade_points_from_the_specification_table(scores, expected_gpa):
    assert calc.gpa(scores) == pytest.approx(expected_gpa)


def test_gpa_rejects_an_empty_score_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-0.01],
        [100.01],
        [95, -0.01],
        [95, 100.01],
    ],
)
def test_gpa_rejects_a_list_containing_an_invalid_score(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected_amount"),
    [
        # Every scholarship amount in the specification.
        (3.8, 15, False, 100),
        (3.4, 12, False, 70),
        (3.0, 0, False, 50),
        (2.99, 15, False, 0),
        (3.8, 15, True, 0),
        # GPA and credit thresholds, changing one condition at a time.
        (3.8, 15, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.0, 12, False, 50),
        (2.99, 12, False, 0),
        # Violation overrides otherwise qualifying GPA and credits.
        (4.0, 20, True, 0),
    ],
)
def test_scholarship_returns_specified_amount_for_eligibility_conditions(
    gpa_val, credits, has_violation, expected_amount
):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected_amount


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 15),
        (4.01, 15),
        (3.8, -1),
        (0, -0.01),
    ],
)
def test_scholarship_rejects_gpa_outside_zero_to_four_or_negative_credits(
    gpa_val, credits
):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("parts", "expected_total"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((3, 17, 6, 2, 21), 49),
        ((0.5, 12.5, 3.25, 4.75, 8), 29),
    ],
)
def test_total_score_sums_valid_components_within_specified_total_range(
    parts, expected_total
):
    assert calc.total_score(*parts) == pytest.approx(expected_total)


@pytest.mark.parametrize(
    ("invalid_field", "invalid_value"),
    [
        # Attendance: one step below and above its specified range.
        ("att", -1),
        ("att", 11),
        # Lab: one step below and above its specified range (0–40).
        ("lab", -1),
        pytest.param(
            "lab",
            41,
            marks=pytest.mark.xfail(
                strict=True,
                reason="lab=41 exceeds 0-40; expected ValueError, but no exception was raised.",
            ),
        ),
        # Quiz 1: one step below and above its specified range.
        ("quiz1", -1),
        ("quiz1", 11),
        # Quiz 2: one step below and above its specified range.
        ("quiz2", -1),
        ("quiz2", 11),
        # Exam: one step below and above its specified range.
        ("exam", -1),
        ("exam", 31),
    ],
)
def test_total_score_rejects_each_component_outside_its_range(
    invalid_field, invalid_value
):
    # Keep the other four components valid for every individual invalid case.
    parts = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    parts[invalid_field] = invalid_value
    with pytest.raises(ValueError):
        calc.total_score(
            parts["att"],
            parts["lab"],
            parts["quiz1"],
            parts["quiz2"],
            parts["exam"],
        )


def test_total_score_counts_each_component_just_below_its_upper_bound():
    upper_bounds = (10, 40, 10, 10, 30)
    for index in range(len(upper_bounds)):
        parts = list(upper_bounds)
        parts[index] -= 1
        assert calc.total_score(*parts) == 99
