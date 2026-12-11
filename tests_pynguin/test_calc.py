#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc
calc_ = sys.modules['calc']
def test_0():
    var_54 = calc_.letter_grade(score = 12)
    assert var_54 == 'F'
def test_1():
    var_37 = calc_.gpa(scores = [False, True])
    assert var_37 == pytest.approx(0.0, abs=0.01, rel=0.01)
def test_2():
    var_2 = calc_.scholarship(gpa_val = False, credits = 2, has_violation = ())
    assert var_2 == 0
def test_3():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    var_56 = calc_.total_score(att = var_2, lab = var_2, quiz1 = var_2, quiz2 = var_2, exam = var_2)
    assert var_56 == 0
def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores = b'a\x10Q\xb2P\x0f\x0eu\xda')
def test_5():
    with pytest.raises(ValueError):
        calc_.total_score(att = -1896.65, lab = b'\x0c\xac\xb8H\xdc', quiz1 = None, quiz2 = lambda *args, **kwargs: "C(U'&Up_xn}lA=p", exam = list)
def test_6():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val = True, credits = -3043, has_violation = bytes)
def test_7():
    var_2 = calc_.scholarship(gpa_val = 3.4, credits = 15, has_violation = set())
    assert var_2 == 70
    with pytest.raises(ValueError):
        calc_.gpa(scores = [])
def test_8():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val = 576, credits = [-2681.89, 'a'], has_violation = -5043)
def test_9():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val = -1, credits = {False, True, True}, has_violation = ())
def test_10():
    with pytest.raises(ValueError):
        calc_.letter_grade(score = -959.64)
def test_11():
    var_2 = calc_.scholarship(gpa_val = True, credits = 3.8, has_violation = (-1, True, 2737))
    assert var_2 == 0
    var_56 = calc_.total_score(att = var_2, lab = var_2, quiz1 = var_2, quiz2 = var_2, exam = var_2)
    assert var_56 == 0
def test_12():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att = 70, lab = var_0, quiz1 = var_0, quiz2 = hash, exam = var_0)
def test_13():
    var_2 = calc_.scholarship(gpa_val = False, credits = 2, has_violation = ())
    assert var_2 == 0
    var_34 = hash
    with pytest.raises(ValueError):
        calc_.total_score(att = var_2, lab = 2215, quiz1 = {var_34, var_2}, quiz2 = bytes, exam = var_34)
def test_14():
    var_2 = calc_.scholarship(gpa_val = 3.4, credits = 15, has_violation = set())
    assert var_2 == 70
    var_60 = calc_.letter_grade(score = var_2)
    assert var_60 == 'C'
def test_15():
    var_2 = calc_.scholarship(gpa_val = 3.4, credits = 15, has_violation = set())
    assert var_2 == 70
def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores = b'@\xdc6I\x03\xf9')
def test_17():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    var_55 = tuple
    with pytest.raises(ValueError):
        calc_.total_score(att = False, lab = -1876.96, quiz1 = var_55, quiz2 = var_55, exam = var_2)
def test_18():
    var_2 = calc_.scholarship(gpa_val = 3.8, credits = True, has_violation = set())
    assert var_2 == 50
def test_19():
    var_2 = calc_.scholarship(gpa_val = 3.8, credits = True, has_violation = set())
    assert var_2 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att = False, lab = var_2, quiz1 = var_2, quiz2 = lambda *args, **kwargs: True, exam = var_2)
def test_20():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att = 3.0, lab = var_2, quiz1 = var_2, quiz2 = 2211.1, exam = var_2)
def test_21():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att = var_2, lab = var_2, quiz1 = -1272.42, quiz2 = set(), exam = var_2)
def test_22():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    var_56 = calc_.total_score(att = var_2, lab = var_2, quiz1 = var_2, quiz2 = var_2, exam = var_2)
    assert var_56 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att = var_2, lab = var_2, quiz1 = var_56, quiz2 = -1627, exam = var_56)
def test_23():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    var_56 = calc_.total_score(att = var_2, lab = var_2, quiz1 = var_2, quiz2 = var_2, exam = var_2)
    assert var_56 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att = var_2, lab = var_2, quiz1 = False, quiz2 = var_2, exam = 406)
def test_24():
    var_2 = {}
    var_65 = calc_.scholarship(gpa_val = 3.8, credits = 1642, has_violation = var_2)
    assert var_65 == 100
def test_25():
    var_2 = calc_.scholarship(gpa_val = True, credits = True, has_violation = [])
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att = var_2, lab = var_2, quiz1 = var_2, quiz2 = var_2, exam = -3125)
