import pytest
from hypothesis import example, given, strategies as st

import calc


VALID_SCORE = st.integers(min_value=0, max_value=100)
INVALID_SCORE = st.one_of(
    st.integers(min_value=-100, max_value=-1),
    st.integers(min_value=101, max_value=200),
)

TOTAL_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
VALID_TOTAL_INPUTS = st.fixed_dictionaries({
    field: st.integers(min_value=0, max_value=limit)
    for field, limit in TOTAL_LIMITS.items()
})


@given(score=VALID_SCORE)
def test_letter_grade_returns_allowed_grade(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(score=INVALID_SCORE)
def test_letter_grade_rejects_out_of_range_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_stays_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_is_unchanged_when_all_scores_repeat(scores):
    assert calc.gpa(scores * 2) == pytest.approx(calc.gpa(scores))


@given(
    first=st.integers(min_value=0, max_value=400),
    second=st.integers(min_value=0, max_value=400),
    credits=st.integers(min_value=0, max_value=30),
)
def test_scholarship_does_not_decrease_when_gpa_increases(first, second, credits):
    lower, higher = sorted((first, second))
    assert calc.scholarship(lower / 100, credits, False) <= calc.scholarship(
        higher / 100, credits, False
    )


@given(scores=VALID_TOTAL_INPUTS)
def test_total_score_stays_in_range(scores):
    assert 0 <= calc.total_score(**scores) <= 100


@pytest.mark.parametrize(
    ("field", "side"),
    [
        (field, side)
        for field in TOTAL_LIMITS
        for side in ("below", "above")
        if (field, side) != ("lab", "above")
    ],
)
@given(scores=VALID_TOTAL_INPUTS, distance=st.integers(min_value=1, max_value=100))
def test_total_score_rejects_one_out_of_range_field(field, side, scores, distance):
    invalid_value = -distance if side == "below" else TOTAL_LIMITS[field] + distance
    invalid_scores = {**scores, field: invalid_value}

    with pytest.raises(ValueError):
        calc.total_score(**invalid_scores)


@pytest.mark.xfail(strict=True, reason="total_score accepts lab values above 40")
@given(scores=VALID_TOTAL_INPUTS, distance=st.integers(min_value=1, max_value=100))
@example(scores={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, distance=1)
def test_total_score_rejects_lab_above_limit(scores, distance):
    invalid_scores = {**scores, "lab": TOTAL_LIMITS["lab"] + distance}

    with pytest.raises(ValueError):
        calc.total_score(**invalid_scores)