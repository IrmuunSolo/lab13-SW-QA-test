#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.gpa(scores=[60])
    assert var_0 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_2():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_3 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_3 == 0


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1aX\xad\x96er\x14\xaf\xab\xba\xac\x05B")


def test_4():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-73.77)


def test_5():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_95 = calc_.total_score(
        att=False, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_95 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-420,
            lab=set(),
            quiz1=b"/\xea\xa5\x0f\x9dm\xd8\xb2\x8d\xd9\xf9\x90A\xe9\x8fo\xd8/",
            quiz2=set(),
            exam={},
        )


def test_7():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_3 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=[])
    assert var_3 == 0
    var_50 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_3, quiz2=False, exam=var_3
    )
    assert var_50 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_52 = bool
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1268.46, credits=var_52, has_violation=var_52)


def test_8():
    var_0 = calc_.gpa(scores=[60])
    assert var_0 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-116.47, has_violation=var_0)


def test_9():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_3 = calc_.scholarship(gpa_val=var_0, credits=1069, has_violation=-4740)
    assert var_3 == 0
    var_50 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_3, quiz2=False, exam=var_3
    )
    assert var_50 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_10():
    var_0 = calc_.gpa(scores=b"ZL")
    assert var_0 == pytest.approx(3.0, abs=0.01, rel=0.01)


def test_11():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-3000,
            credits=[],
            has_violation=b"\xef\x9f\xcfE\xea\x96\xdb\x9e\xd2\x17<;5;\xf5p\xdc\x9d4",
        )


def test_12():
    var_0 = calc_.gpa(scores=[60])
    assert var_0 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_45 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1162.98, lab=var_45, quiz1=var_0, quiz2=[-2268.98, var_45], exam=var_45
        )


def test_13():
    var_0 = calc_.gpa(scores=b"ZL")
    assert var_0 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_39 = repr
    var_40 = set
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=-1487.07, quiz1=var_40, quiz2=var_40, exam=var_39
        )


def test_14():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_62 = calc_.scholarship(gpa_val=2, credits=True, has_violation=var_0)
    assert var_62 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_62,
            lab=var_0,
            quiz1=1207.24,
            quiz2=set(),
            exam={-4191.74, var_0, var_62},
        )


def test_15():
    var_0 = calc_.gpa(scores=b"ZL")
    assert var_0 == pytest.approx(3.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=3802.81,
            quiz1=b"\xe1\xbdlM\x13\xb0V\xe1\xd9\xa9>(\x01\xb0",
            quiz2={},
            exam=bytes,
        )


def test_16():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_3 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_3 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_3, lab=var_0, quiz1=var_3, quiz2=882.16, exam=var_0)


def test_17():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-3300.43, quiz2=var_0, exam=var_0)


def test_18():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_3 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_3 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_3,
            quiz1=var_3,
            quiz2=-1243.88,
            exam=complex(1026.6, -574.0),
        )


def test_19():
    var_0 = calc_.gpa(scores=(False,))
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_62 = calc_.scholarship(gpa_val=2, credits=True, has_violation=var_0)
    assert var_62 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_62, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1184)
