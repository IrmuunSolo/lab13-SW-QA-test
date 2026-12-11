# Claude: Sonnet 5.5

"""
test_calc.py — calc.py модулийн pytest тестийн багц.

Хүлээгдэж буй утгыг calc.py-ийн дээд docstring-ийн СПЕЦИФИКАЦИаас авсан
(хэрэгжүүлэлтийн кодоос биш). Тиймээс модульд суулгасан алдаа байвал тест унана.

Ажиллуулах:  pytest -v test_calc.py
"""
import pytest

from calc import letter_grade, gpa, scholarship, total_score

# Спецификаци: лаб 0-40. calc.py 40-өөс дээш (50 хүртэл) утгыг буруугаар хүлээж авдаг.
XFAIL_LAB = pytest.mark.xfail(strict=True, reason="calc.py accepts lab scores above 40")


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        # хэвийн тохиолдол
        (95, "A"), (85, "B"), (75, "C"), (65, "D"), (30, "F"),
        # доод/дээд зааг ба заагийн хоёр тал
        (100, "A"), (90, "A"), (89.99, "B"),
        (80, "B"), (79.99, "C"),
        (70, "C"), (69.99, "D"),
        (60, "D"), (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_values(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),                         # нэг дүн
        ([50], 0.0),
        ([100, 90, 92], 4.0),                # бүгд A
        ([0, 59.99, 10], 0.0),               # бүгд F
        ([95, 85, 75, 65, 55], 2.0),         # A,B,C,D,F -> (4+3+2+1+0)/5
        ([90, 80], 3.5),                     # A,B
        ([89.99], 3.0),                      # заагийн доод тал -> B
        ([90, 89.99], 3.5),                  # заагийн хоёр тал
        ([70, 60], 1.5),                     # C,D
        ([100, 0], 2.0),                     # хоёр туйл
        ([85, 85, 55], 2.0),                 # (3+3+0)/3
    ],
)
def test_gpa_values(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_accepts_tuple():
    assert gpa((95, 75)) == pytest.approx(3.0)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("bad", [[-1], [101], [90, 101], [-0.01, 80]])
def test_gpa_invalid_score_raises(bad):
    with pytest.raises(ValueError):
        gpa(bad)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "g, credits, violation, expected",
    [
        # 100% тэтгэлэг
        (4.0, 20, False, 100),
        (3.8, 15, False, 100),     # хоёр заагийг яг барьсан
        (3.8, 100, False, 100),
        # 100-ын заагийн нөгөө тал -> 70
        (3.8, 14, False, 70),
        (3.79, 15, False, 70),
        (3.79, 20, False, 70),
        # 70% тэтгэлэг
        (3.4, 12, False, 70),
        (3.7, 12, False, 70),
        (3.8, 12, False, 70),
        # 70-ын заагийн нөгөө тал -> 50 (gpa>=3.0)
        (3.4, 11, False, 50),
        (3.39, 12, False, 50),
        (3.39, 20, False, 50),
        # 50% тэтгэлэг
        (3.0, 0, False, 50),       # credits шаардлагагүй
        (3.0, 18, False, 50),
        (3.2, 5, False, 50),
        # тэтгэлэггүй
        (2.99, 20, False, 0),
        (2.0, 15, False, 0),
        (0, 0, False, 0),
    ],
)
def test_scholarship_tiers(g, credits, violation, expected):
    assert scholarship(g, credits, violation) == expected


def test_scholarship_high_gpa_low_credits():
    # gpa>=3.8 боловч credits<12 -> 100/70 нөхцөл биелэхгүй, gpa>=3.0 -> 50
    assert scholarship(4.0, 11, False) == 50


@pytest.mark.parametrize(
    "g, credits",
    [(4.0, 20), (3.8, 15), (3.4, 12), (3.0, 10), (2.0, 5), (0, 0)],
)
def test_scholarship_violation_gives_zero(g, credits):
    assert scholarship(g, credits, True) == 0


@pytest.mark.parametrize(
    "g, credits",
    [(-0.01, 15), (-1, 15), (4.01, 15), (5, 15), (3.5, -1), (3.5, -0.5)],
)
def test_scholarship_invalid_input_raises(g, credits):
    with pytest.raises(ValueError):
        scholarship(g, credits, False)


@pytest.mark.parametrize("g, credits", [(0, 0), (4, 0), (0, 0.0), (4, 1000)])
def test_scholarship_valid_extremes_do_not_raise(g, credits):
    assert scholarship(g, credits, False) in (0, 50, 70, 100)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------
def test_total_score_normal():
    assert total_score(8, 35, 7, 9, 25) == 84


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_single_components(args, expected):
    assert total_score(*args) == expected


# Хүрээн доторх зааг утгууд (хүчинтэй)
@pytest.mark.parametrize(
    "args",
    [
        (0, 20, 5, 5, 15), (10, 20, 5, 5, 15),   # ирц
        (5, 0, 5, 5, 15), (5, 40, 5, 5, 15),     # лаб
        (5, 20, 0, 5, 15), (5, 20, 10, 5, 15),   # сорил 1
        (5, 20, 5, 0, 15), (5, 20, 5, 10, 15),   # сорил 2
        (5, 20, 5, 5, 0), (5, 20, 5, 5, 30),     # шалгалт
    ],
)
def test_total_score_boundary_valid_in_0_100(args):
    assert 0 <= total_score(*args) <= 100


# Хүрээнээс гадуурх утгууд -> ValueError
@pytest.mark.parametrize(
    "args",
    [
        (-0.01, 20, 5, 5, 15), (10.01, 20, 5, 5, 15), (11, 20, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param((5, 40.01, 5, 5, 15), marks=XFAIL_LAB, id="lab-40.01"),
        pytest.param((5, 41, 5, 5, 15), marks=XFAIL_LAB, id="lab-41"),
        pytest.param((5, 45, 5, 5, 15), marks=XFAIL_LAB, id="lab-45"),
        pytest.param((5, 50, 5, 5, 15), marks=XFAIL_LAB, id="lab-50"),
        (5, 20, -1, 5, 15), (5, 20, 10.01, 5, 15),
        (5, 20, 5, -1, 15), (5, 20, 5, 10.01, 15),
        (5, 20, 5, 5, -1), (5, 20, 5, 5, 30.01), (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        total_score(*args)


@XFAIL_LAB
def test_total_score_never_exceeds_100():
    # Спецификаци: буцаах утга ҮРГЭЛЖ 0-100. Лабын дээд хязгаар 40 байх ёстой.
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)   # 110 болохоор байсан


def test_total_score_lab_51_raises():
    # Бусад дөрвөн талбар хүчинтэй үед lab=51 нь ValueError шидэх ёстой.
    with pytest.raises(ValueError):
        total_score(5, 51, 5, 5, 15)


@pytest.mark.parametrize("which", ["quiz1", "quiz2"])
def test_total_score_quiz_increment_adds_exactly_one(which):
    # Хоёр сорилын оноо адилгүй (3 ба 7) хүчинтэй оролтод нэг сорилыг 1-ээр
    # нэмэхэд нийлбэр яг 1-ээр өснө (сорилууд солигдсон/давхар тоологдоогүйг шалгана).
    q1, q2 = 3, 7
    base = total_score(5, 20, q1, q2, 15)
    if which == "quiz1":
        bumped = total_score(5, 20, q1 + 1, q2, 15)
    else:
        bumped = total_score(5, 20, q1, q2 + 1, 15)
    assert bumped - base == 1


def test_total_score_quizzes_are_interchangeable():
    # Нийлбэр сорилуудын дарааллаас үл хамаарна.
    assert total_score(5, 20, 3, 7, 15) == total_score(5, 20, 7, 3, 15)


# ---------------------------------------------------------------------------
# Нэмэлт assertion-ууд (төрөл, хүрээ, монотон байдал)
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("score", [0, 25.5, 59.99, 60, 79.99, 90, 100])
def test_letter_grade_returns_valid_letter(score):
    result = letter_grade(score)
    assert isinstance(result, str)
    assert result in {"A", "B", "C", "D", "F"}


@pytest.mark.parametrize("scores", [[0], [100], [59.99, 90], [60, 70, 80, 90, 100]])
def test_gpa_always_between_0_and_4(scores):
    assert 0 <= gpa(scores) <= 4


def test_letter_grade_is_monotonic():
    order = "FDCBA"
    grades = [letter_grade(x) for x in range(0, 101)]
    ranks = [order.index(g) for g in grades]
    assert ranks == sorted(ranks)


@pytest.mark.parametrize("credits", [0, 11, 12, 15, 30])
def test_scholarship_never_decreases_with_gpa(credits):
    gpas = [0, 1, 2, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0]
    values = [scholarship(g, credits, False) for g in gpas]
    assert values == sorted(values)
