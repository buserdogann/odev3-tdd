# Rapor Tabloları

Grup numarası: 5  
Public GitHub deposu: https://github.com/buserdogann/odev3-tdd  
Ortam: macOS; Python 3.13.7; Django 5.2.19; pytest 8.4.2; pytest-django 4.14.0; Selenium 4.52.0; Google Chrome 158.0.8127.108  
Son test komutu: `python -m pytest -v` (sunucu ayrı terminalde `python manage.py runserver 127.0.0.1:8000` ile açıkken), main `ce88fdb` üzerinde: 24 passed

Teslim edilen kod ve testler, GitHub'daki projeyle uyumludur. Görseller ve açıklamalar `rapor.pdf` içindedir.

## 1. Senaryolar, testler ve son durum

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | Form ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_has_search_form`, `test_s1_shows_prompt_message`, `test_s1_has_no_result_card` / pytest-django; `test_s1_initial_page` / Selenium | Geçti (5/5) |
| S2 | `20260001` için Ada Deniz ve numarası görünür. | `test_s2_finds_ada_deniz` / pytest; `test_s2_shows_ada_deniz` / pytest-django; `test_s2_search_shows_ada_deniz` / Selenium | Geçti (3/3). Tarayıcı testi ilk çalışmada geçti. |
| S3 | `20260002` için Ege Kaya görünür. | `test_s3_finds_ege_kaya` / pytest; `test_s3_shows_ege_kaya` / pytest-django | Geçti (2/2) |
| S4 | `99999999` için `None`; bulunamadı mesajı, sonuç kartı yok. | `test_s4_unknown_number_returns_none` / pytest; `test_s4_unknown_number_shows_not_found` / pytest-django; `test_s4_unknown_number_shows_not_found` / Selenium | Geçti (3/3). Birim testi ilk çalışmada geçti. |
| S5 | `2026` tam numarayla eşleşmez; `None`. | `test_s5_partial_number_does_not_match` (`2026`, `0001`, `2026000`) / pytest | Geçti (3/3). İlk çalışmada geçti. |
| S6 | Boş sorgu için `None`; numara girme mesajı, sonuç kartı yok. | `test_s6_empty_query_returns_none` / pytest; `test_s6_empty_query_shows_prompt` / pytest-django | Geçti (2/2). İlk çalışmada geçti. |
| S7 | Aynı tarayıcıda `20260001 → 20260002 → 99999999`; sonuç yenilenir, son adımda eski kart kalmaz. | `test_s7_consecutive_searches` / Selenium | Geçti (1/1). İlk çalışmada geçti. |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; tekrar sorgu aynı sonucu verir. | `test_s8_queries_do_not_change_source`, `test_s8_same_query_same_result`, `test_s8_modifying_result_does_not_change_source` / pytest | Geçti (3/3). İlk çalışmada geçti. |
| E1 | Dış boşluklar temizlenir: ` 20260001 ` için Ada Deniz bulunur; yalnız boşluk boş sorgu sayılır. | `test_e1_trims_spaces`, `test_e1_only_spaces_is_empty_query` / pytest-django | Geçti (2/2). RED'de 2 failed, 18 passed. |

## 2. İki RED–GREEN döngüsü

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | [0597b2b](https://github.com/buserdogann/odev3-tdd/commit/0597b2b) — Sayfada "Başlangıç sayfası" başlığı vardı; form, öğrenci numarası alanı, Ara düğmesi ve yönlendirme mesajı yoktu. 4 failed, 1 passed (`test_s1_has_no_result_card` RED'de de geçti, çünkü sonuç kartı zaten yoktu). | [505121f](https://github.com/buserdogann/odev3-tdd/commit/505121f) — `search.html`'e "Öğrenci Sorgulama" başlığı, GET formu (`student-no`, `search-button`) ve `search-message` eklendi; sonuç kartı eklenmedi. 5 passed. |
| S2 | [cb7d9be](https://github.com/buserdogann/odev3-tdd/commit/cb7d9be) — `find_student` henüz yazılmamıştı ve `NotImplementedError` veriyordu; `20260001` için kayıt döndürülemedi. 1 failed, 4 passed. | [22db6a3](https://github.com/buserdogann/odev3-tdd/commit/22db6a3) — `find_student` Ada Deniz kaydını döndürecek şekilde yazıldı. 5 passed. |

## 3. Üyeler, GitHub hesapları ve katkılar

Her senaryoda sorumlu üye sürücü (testi ve kodu yazan, commit'i atan), PR'ı inceleyen üye gözlemci (testin doğru davranışı sınadığını ve RED'in eksik davranıştan kaynaklandığını onaylayan) rolündedir.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Pelin Başıbüyük | 230229032 | pelinbasibuyuk | Sürücü: S1 görünüm ve Selenium testleri, başlangıç ekranı (`search.html`), PR #1. Gözlemci: Ceyda'nın S7 (#5) ve E1 (#7), Buse'nin S4 düzeltmesi (#8) PR'ları. RED–GREEN ve son test görselleri. | [S1 RED](https://github.com/buserdogann/odev3-tdd/commit/0597b2b), [S1 GREEN](https://github.com/buserdogann/odev3-tdd/commit/505121f) |
| Elif Nur Gürtaş | 240229042 | gurtaselifnur | Sürücü: S2 ve S3 birim, görünüm ve tarayıcı testleri, `find_student` ve sonuç kartı, PR #2. Gözlemci: Pelin'in S1 PR'ı (#1). Uygulama ekran görüntüsü. | [S2 RED](https://github.com/buserdogann/odev3-tdd/commit/cb7d9be), [S3 GREEN](https://github.com/buserdogann/odev3-tdd/commit/088e344) |
| Busenaz Erdoğan | 230229064 | buserdogann | Depo kurulumu. Sürücü: S4 ve S5 testleri ve bulunamadı mesajı, PR #3; S4 tarayıcı testindeki kararsız beklemenin düzeltilmesi, PR #8. Gözlemci: Elif'in S2/S3 PR'ı (#2). Uygulama açıklaması. | [S4 RED](https://github.com/buserdogann/odev3-tdd/commit/b434ef2), [S4 GREEN](https://github.com/buserdogann/odev3-tdd/commit/791f511) |
| Arzu Bingül | 230229056 | arzubingul | Sürücü: S6 (PR #4) ve S8 (PR #6) testleri. Gözlemci: Buse'nin S4/S5 PR'ı (#3). Raporun derlenmesi ve tabloların doğrulanması. | [S6](https://github.com/buserdogann/odev3-tdd/commit/ee34ee4), [S8](https://github.com/buserdogann/odev3-tdd/commit/12c17ae) |
| Ceyda Kırmızıbayrak | 260229085 | Ceyda111 | Sürücü: S7 ardışık sorgular tarayıcı testi (PR #5), E1 testleri ve görünüm değişikliği (PR #7). Gözlemci: Arzu'nun S6 (#4) ve S8 (#6) PR'ları. E1 açıklaması. | [S7](https://github.com/buserdogann/odev3-tdd/commit/be1ab75), [E1 RED](https://github.com/buserdogann/odev3-tdd/commit/b33823d), [E1 GREEN](https://github.com/buserdogann/odev3-tdd/commit/0898111) |

Tablolar `rapor.pdf` içindeki uygulama görüntüsü, S1 RED–GREEN karşılaştırması ve son toplu test çıktısıyla desteklenir.