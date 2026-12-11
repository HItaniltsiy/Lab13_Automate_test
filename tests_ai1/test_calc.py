"""Лаб 13, C хэсэг: calc.py-ийн бие даасан pytest багц.

Хүлээгдэх утгыг calc.py-ийн эхний docstring дэх СПЕЦИФИКАЦИ-аас авсан.
Implementation-ийн буцаасан утгыг үнэн гэж үзээгүй. Санамсаргүй өгөгдөл,
файл, цаг ашиглаагүй тул тест бүр бие даасан, давтан ажиллахад ижил үр дүнтэй.
"""
import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_returns_expected_letter_at_each_threshold_and_valid_edge(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [95, 85, 75, 65, 30])
def test_letter_grade_returns_letter_for_value_inside_each_band(score):
    expected = {95: "A", 85: "B", 75: "C", 65: "D", 30: "F"}[score]
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_rejects_score_outside_0_to_100(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
    ],
)
def test_gpa_of_single_score_equals_grade_points_of_its_letter(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95, 95], 4.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([100, 100, 0], 8 / 3),
        ([90, 89.99], 3.5),
        ([60, 59.99], 0.5),
    ],
)
def test_gpa_averages_grade_points_across_multiple_scores(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "scores",
    [[101], [-1], [95, 101], [95, 85, -0.01], [100.01, 90]],
)
def test_gpa_rejects_list_containing_invalid_score(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 20, 100),
        (3.8, 15, 100),
        (3.8, 14, 70),   # кредит 1-ээр дутуу -> 100-аас 70 руу
        (3.79, 15, 70),  # GPA бага зэрэг дутуу -> 70
        (3.8, 12, 70),
        (3.8, 11, 50),   # хоёр нөхцөл хоёулаа 70-ийн кредитийн босгоос доош
        (3.4, 12, 70),
        (3.4, 11, 50),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (3.0, 20, 50),
        (2.99, 20, 0),
        (0.0, 0, 0),
        (2.0, 15, 0),
    ],
)
def test_scholarship_amount_follows_gpa_and_credit_thresholds(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, amount_without_violation",
    [
        (3.9, 18, 100),
        (3.5, 13, 70),
        (3.1, 5, 50),
        (2.0, 10, 0),
    ],
)
def test_scholarship_violation_gives_zero_only_when_flag_is_set(gpa_val, credits, amount_without_violation):
    assert scholarship(gpa_val, credits, False) == amount_without_violation
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("gpa_val", [-0.01, -1, 4.01, 5])
def test_scholarship_rejects_gpa_outside_0_to_4(gpa_val):
    with pytest.raises(ValueError):
        scholarship(gpa_val, 15, False)


@pytest.mark.parametrize("credits", [-1, -15])
def test_scholarship_rejects_negative_credits(credits):
    with pytest.raises(ValueError):
        scholarship(3.5, credits, False)


# ----------------------------------------------------------------- total_score
def test_total_score_of_all_minimum_fields_is_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_of_all_maximum_fields_is_one_hundred():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_sums_mixed_valid_fields():
    assert total_score(5, 20, 3, 7, 15) == 50


@pytest.mark.parametrize(
    "fields, expected",
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
    ],
)
def test_total_score_accepts_each_field_at_its_upper_limit(fields, expected):
    assert total_score(*fields) == expected


# Нэг талбарыг хязгаараас нэг алхам зөрчиж, бусад дөрвийг хүчинтэй байлгана.
_VALID = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("att", -1),
        ("att", 11),
        ("lab", -1),
        pytest.param(
            "lab",
            41,
            marks=pytest.mark.xfail(
                strict=True,
                reason="total_score(5, 41, 5, 5, 15): spec says lab is 0-40 -> "
                "expected ValueError, actual returns 71 (code checks lab > 50)",
            ),
        ),
        ("quiz1", -1),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", 31),
    ],
)
def test_total_score_rejects_single_field_one_step_outside_its_range(field, bad_value):
    args = dict(_VALID)
    args[field] = bad_value
    with pytest.raises(ValueError):
        total_score(**args)


# ------------------------------------------- Хамралтын давталтаар нэмсэн тестүүд
# Эхний хамралт 100% (мөр 39/39, салаа 30/30) байсан тул дутуу мөр байгаагүй.
# Доорх тестүүд мөр/салаа бус, спецификацийн дутуу заагийг нөхнө.
@pytest.mark.xfail(
    strict=True,
    reason="total_score(5, 50, 5, 5, 15): spec says lab is 0-40 -> expected "
    "ValueError, actual returns 80 (code accepts lab up to 50)",
)
def test_total_score_rejects_lab_score_at_fifty_far_above_its_limit():
    with pytest.raises(ValueError):
        total_score(5, 50, 5, 5, 15)


def test_total_score_rejects_input_when_two_fields_are_invalid_at_once():
    with pytest.raises(ValueError):
        total_score(11, 20, 5, 5, 31)


@pytest.mark.parametrize("credits", [0, 11])
def test_scholarship_at_maximum_gpa_with_credits_below_every_credit_threshold_gives_fifty(credits):
    assert scholarship(4.0, credits, False) == 50
