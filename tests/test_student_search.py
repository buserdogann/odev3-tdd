"""find_student için birim testlerini senaryo sırasıyla buraya yazınız.

İlgili senaryonun beklentisini testte kurduktan sonra student_search.py
dosyasındaki uygulamayı geliştiriniz. Bu dosyada henüz test yoktur.
"""
from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada_deniz():
    assert find_student(STUDENTS, "20260001") == {"student_no": "20260001", "full_name": "Ada Deniz"}

def test_s3_finds_ege_kaya():
    assert find_student(STUDENTS, "20260002") == {"student_no": "20260002", "full_name": "Ege Kaya"}

def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None    