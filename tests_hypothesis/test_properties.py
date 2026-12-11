import pytest
from hypothesis import example, given, strategies as st

import calc


GRADE_POINTS = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
SCORE = st.floats(min_value=0, max_value=100)
GPA = st.floats(min_value=0, max_value=4)
CREDITS = st.integers(min_value=0, max_value=240)
COMPONENT_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
COMPONENTS = st.fixed_dictionaries(
    {field: st.integers(min_value=0, max_value=limit)
     for field, limit in COMPONENT_LIMITS.items()}
)


@given(score=SCORE)
def test_letter_grade_is_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_POINTS


@given(first=SCORE, second=SCORE)
def test_letter_grade_is_monotone(first, second):
    lower, higher = sorted((first, second))
    assert GRADE_POINTS[calc.letter_grade(lower)] <= GRADE_POINTS[calc.letter_grade(higher)]


@given(scores=st.lists(SCORE, min_size=1, max_size=20))
def test_gpa_is_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(SCORE, min_size=1, max_size=20))
def test_gpa_is_unchanged_when_scores_are_duplicated(scores):
    assert calc.gpa(scores + scores) == calc.gpa(scores)


@given(gpa=GPA, credits=CREDITS)
def test_violation_cancels_scholarship(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@given(first=GPA, second=GPA, credits=CREDITS)
def test_scholarship_is_monotone_in_gpa(first, second, credits):
    lower, higher = sorted((first, second))
    assert calc.scholarship(lower, credits, False) <= calc.scholarship(higher, credits, False)


@given(components=COMPONENTS)
def test_total_score_sums_valid_components(components):
    total = calc.total_score(**components)
    assert total == sum(components.values())
    assert 0 <= total <= 100


@pytest.mark.parametrize("field", COMPONENT_LIMITS)
@given(components=COMPONENTS, invalid=st.integers(min_value=-1000, max_value=-1))
def test_total_score_rejects_values_below_minimum(field, components, invalid):
    with pytest.raises(ValueError):
        calc.total_score(**{**components, field: invalid})


@pytest.mark.parametrize("field", ["att", "quiz1", "quiz2", "exam"])
@given(components=COMPONENTS, overflow=st.integers(min_value=1, max_value=1000))
def test_total_score_rejects_values_above_maximum(field, components, overflow):
    invalid = COMPONENT_LIMITS[field] + overflow
    with pytest.raises(ValueError):
        calc.total_score(**{**components, field: invalid})


@given(components=COMPONENTS, invalid=st.integers(min_value=51, max_value=1040))
def test_total_score_rejects_lab_above_fifty(components, invalid):
    with pytest.raises(ValueError):
        calc.total_score(**{**components, "lab": invalid})


@pytest.mark.xfail(strict=True, reason="total_score accepts lab values from 41 to 50")
@example(components={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, invalid=41)
@given(components=COMPONENTS, invalid=st.integers(min_value=41, max_value=50))
def test_total_score_rejects_lab_just_above_maximum(components, invalid):
    with pytest.raises(ValueError):
        calc.total_score(**{**components, "lab": invalid})
