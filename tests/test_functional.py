"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page(self):
        self.browser.get(self.base_url)
        self.assertEqual(self.browser.find_element(By.TAG_NAME, "h1").text, "Öğrenci Sorgulama")
        self.browser.find_element(By.ID, "student-no")
        self.browser.find_element(By.ID, "search-button")
        self.assertEqual(self.browser.find_element(By.ID, "search-message").text, "Öğrenci numarası giriniz.")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def test_s2_search_shows_ada_deniz(self):
        self.browser.get(self.base_url)
        self.browser.find_element(By.ID, "student-no").send_keys("20260001")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(lambda b: b.find_elements(By.ID, "student-result"))
        self.assertEqual(self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu.")
        self.assertEqual(self.browser.find_element(By.ID, "result-student-no").text, "20260001")
        self.assertEqual(self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz")

    def test_s4_unknown_number_shows_not_found(self):
        self.browser.get(self.base_url)
        self.browser.find_element(By.ID, "student-no").send_keys("99999999")
        self.browser.find_element(By.ID, "search-button").click()
        self.wait.until(
            EC.text_to_be_present_in_element((By.ID, "search-message"), "Öğrenci bulunamadı.")
        )
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])

    def test_s7_consecutive_searches(self):
        self.browser.get(self.base_url)

        def search(student_no):
            box = self.browser.find_element(By.ID, "student-no")
            box.clear()
            box.send_keys(student_no)
            button = self.browser.find_element(By.ID, "search-button")
            button.click()
            self.wait.until(EC.staleness_of(button))
            self.wait.until(EC.presence_of_element_located((By.ID, "search-message")))

        def text(element_id):
            return self.browser.find_element(By.ID, element_id).text

        search("20260001")
        self.assertEqual(text("result-full-name"), "Ada Deniz")

        search("20260002")
        self.assertEqual(text("result-full-name"), "Ege Kaya")
        self.assertNotIn("Ada Deniz", self.browser.page_source)

        search("99999999")
        self.assertEqual(text("search-message"), "Öğrenci bulunamadı.")
        self.assertEqual(self.browser.find_elements(By.ID, "student-result"), [])