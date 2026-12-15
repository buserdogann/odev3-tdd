"""Hazır ilk adım: S1'in yalnızca sayfa başlığı beklentisi.

S1'in diğer kontrollerini ve sonraki senaryoların testlerini siz ekleyiniz.
"""

def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")

def test_s1_has_search_form(client):
    html = client.get("/").content.decode("utf-8")
    assert "<form" in html
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert "required" not in html
    assert 'id="search-button"' in html

def test_s1_shows_prompt_message(client):
    html = client.get("/").content.decode("utf-8")
    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html

def test_s1_has_no_result_card(client):
    html = client.get("/").content.decode("utf-8")
    assert 'id="student-result"' not in html

def test_s2_shows_ada_deniz(client):
    response = client.get("/", {"student_no": "20260001"})
    assert response.status_code == 200
    html = response.content.decode("utf-8")
    assert 'id="search-message">Öğrenci bulundu.<' in html
    assert 'id="student-result"' in html
    assert 'id="result-student-no">20260001<' in html
    assert 'id="result-full-name">Ada Deniz<' in html   

def test_s3_shows_ege_kaya(client):
    html = client.get("/", {"student_no": "20260002"}).content.decode("utf-8")
    assert 'id="result-student-no">20260002<' in html
    assert 'id="result-full-name">Ege Kaya<' in html

def test_s4_unknown_number_shows_not_found(client):
    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html    
def test_s6_empty_query_shows_prompt(client):
    response = client.get("/", {"student_no": ""})
    html = response.content.decode()
    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html




def test_e1_trims_spaces(client):
    response = client.get("/", {"student_no": " 20260001 "})
    html = response.content.decode()
    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert "Ada Deniz" in html


def test_e1_only_spaces_is_empty_query(client):
    response = client.get("/", {"student_no": "   "})
    html = response.content.decode()
    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html
