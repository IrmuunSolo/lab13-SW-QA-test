Deepseek: DeepSeek-V4.1-Flash-1017

prompt: Хавсаргасан calc.py модулийн дээд хэсгийн docstring-ийг спецификаци гэж үзээд,
pytest ашиглан тестийн багц үүсгэ. letter_grade, gpa, scholarship, total_score
функц бүрийн хэвийн тохиолдол, зааг утга, алдаа шидэх нөхцөлийг шалга.
Хүлээгдэж буй үр дүнг спецификациас тогтоо. Ижил дүрэмтэй олон оролтод
pytest.mark.parametrize ашиглаж болно. calc.py-г өөрчлөхгүйгээр test_calc.py
файлын бүтэн кодыг өг.

Answer:
Энд `calc.py` модулийн спецификацийн дагуу бүрэн тестийн багц байна. Модульд зориуд суулгасан алдаа байгааг анхаарна уу: `total_score` функцэд `lab`-ийн дээд хязгаарыг 40 гэж заасан ч шалгалт нь 50 болгож буруу шалгаж байна. Тестүүд энэ алдааг илрүүлэх болно.

```python
"""
calc.py модулийн тестийн багц.
Спецификаци: calc.py-ийн docstring.
"""

import pytest
from calc import letter_grade, gpa, scholarship, total_score


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("score, expected", [
    # Хэвийн тохиолдол
    (95, "A"),
    (85, "B"),
    (75, "C"),
    (65, "D"),
    (30, "F"),
    # Зааг утгууд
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
])
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 150])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("scores, expected", [
    # Хэвийн тохиолдол
    ([90, 80, 70, 60], 2.5),          # A,B,C,D -> (4+3+2+1)/4
    ([100, 100], 4.0),                 # A,A
    ([50, 50, 50], 0.0),               # F,F,F
    ([95, 85, 75, 65, 55], 2.0),       # A,B,C,D,F -> 10/5
    # Зааг утгууд
    ([90], 4.0),
    ([89.99], 3.0),
    ([80], 3.0),
    ([79.99], 2.0),
    ([70], 2.0),
    ([69.99], 1.0),
    ([60], 1.0),
    ([59.99], 0.0),
    ([0], 0.0),
])
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, -5], [90, 150]])
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("gpa_val, credits, has_violation, expected", [
    # Хэвийн тохиолдол
    (4.0, 20, False, 100),
    (3.5, 15, False, 70),
    (3.1, 5, False, 50),
    (2.5, 20, False, 0),
    # Зөрчилтэй — бусад бүх нөхцөл хангагдсан ч 0
    (4.0, 20, True, 0),
    (3.9, 18, True, 0),
    (3.5, 15, True, 0),
    # Зааг утгууд
    (3.8, 15, False, 100),
    (3.8, 14, False, 70),
    (3.79, 15, False, 70),
    (3.4, 12, False, 70),
    (3.4, 11, False, 50),
    (3.39, 12, False, 50),
    (3.0, 0, False, 50),
    (2.99, 100, False, 0),
    (0.0, 0, False, 0),
    (4.0, 0, False, 50),
])
def test_scholarship_valid(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.01, 10),
    (4.01, 10),
    (5.0, 10),
    (3.5, -1),
    (-1, -1),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam, expected", [
    # Хэвийн тохиолдол
    (10, 40, 10, 10, 30, 100),
    (0, 0, 0, 0, 0, 0),
    (5, 20, 5, 5, 15, 50),
    (8, 35, 7, 6, 25, 81),
    # Зааг утгууд
    (10, 40, 10, 10, 30, 100),   # бүх дээд хязгаар
    (0, 0, 0, 0, 0, 0),          # бүх доод хязгаар
    (10, 0, 0, 0, 0, 10),
    (0, 40, 0, 0, 0, 40),
    (0, 0, 10, 10, 0, 20),
    (0, 0, 0, 0, 30, 30),
    (10, 40, 10, 10, 0, 70),
])
def test_total_score_valid(att, lab, quiz1, quiz2, exam, expected):
    assert total_score(att, lab, quiz1, quiz2, exam) == pytest.approx(expected)


def test_total_score_result_within_0_100():
    """Спецификаци: буцаах утга ҮРГЭЛЖ 0-100 хооронд байна."""
    result = total_score(10, 40, 10, 10, 30)
    assert 0 <= result <= 100


@pytest.mark.parametrize("att, lab, quiz1, quiz2, exam", [
    # Ирц гадуур
    (-0.01, 20, 5, 5, 15),
    (10.01, 20, 5, 5, 15),
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    # Лаб гадуур (спецификаци: 0-40)
    (5, -0.01, 5, 5, 15),
    (5, 40.01, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 41, 5, 5, 15),
    # Сорил 1 гадуур
    (5, 20, -0.01, 5, 15),
    (5, 20, 10.01, 5, 15),
    (5, 20, -1, 5, 15),
    (5, 20, 11, 5, 15),
    # Сорил 2 гадуур
    (5, 20, 5, -0.01, 15),
    (5, 20, 5, 10.01, 15),
    (5, 20, 5, -1, 15),
    (5, 20, 5, 11, 15),
    # Шалгалт гадуур
    (5, 20, 5, 5, -0.01),
    (5, 20, 5, 5, 30.01),
    (5, 20, 5, 5, -1),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
```

**Тайлбар:**

- **`letter_grade`** — 15 хэвийн/зааг утга, 5 гадуур утга.
- **`gpa`** — 13 хэвийн/зааг утга (зааг утгууд нь `letter_grade`-ийн заагтай давхцана), хоосон жагсаалт болон буруу оноотой жагсаалтууд.
- **`scholarship`** — 17 тохиолдол (зөрчил, зааг утгууд орно), 5 буруу оролт.
- **`total_score`** — 11 хэвийн/зааг утга, 20 гадуур утга (талбар тус бүрээр доод/дээд хязгаарыг шалгана).

**Анхаар:** `total_score`-ийн тестүүд нь `calc.py`-д зориуд суулгасан алдааг илрүүлнэ — `lab > 40` (жишээ нь `lab=41`) утга нь спецификацийн дагуу `ValueError` шидэх ёстой ч модульд `lab > 50` гэж шалгадаг тул `lab=41`-д алдаа шидэхгүй, тест бүтэлгүйтнэ.