"""find_student için birim testlerini senaryo sırasıyla buraya yazınız.

İlgili senaryonun beklentisini testte kurduktan sonra student_search.py
dosyasındaki uygulamayı geliştiriniz. Bu dosyada henüz test yoktur.
"""
import pytest
import copy

from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada_deniz():
    assert find_student(STUDENTS, "20260001") == {"student_no": "20260001", "full_name": "Ada Deniz"}

def test_s3_finds_ege_kaya():
    assert find_student(STUDENTS, "20260002") == {"student_no": "20260002", "full_name": "Ege Kaya"}

def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


@pytest.mark.parametrize("partial", ["2026", "0001", "2026000"])
def test_s5_partial_number_does_not_match(partial):
    assert find_student(STUDENTS, partial) is None
def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None



def test_s8_queries_do_not_change_source():
    students = copy.deepcopy(STUDENTS)
    before = copy.deepcopy(students)
    for student_no in ["20260001", "20260002", "99999999", "", "2026"]:
        find_student(students, student_no)
    assert students == before


def test_s8_same_query_same_result():
    assert find_student(STUDENTS, "20260003") == find_student(STUDENTS, "20260003")


def test_s8_modifying_result_does_not_change_source():
    students = copy.deepcopy(STUDENTS)
    before = copy.deepcopy(students)
    result = find_student(students, "20260001")
    result["full_name"] = "Değişti"
    assert students == before