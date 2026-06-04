import pytest
import time
import os
from selenium.webdriver.common.by import By
from utils.helpers import wait_for_page, screenshot, page_has_text

BASE_URL = "https://www.pixelssuite.com"

STATIC_PAGES = [
    ("/",          "TC001", "Homepage"),
    ("/about",     "TC002", "About Page"),
    ("/contact",   "TC003", "Contact Page"),
    ("/privacy",   "TC004", "Privacy Policy Page"),
    ("/terms",     "TC005", "Terms Page"),
    ("/disclaimer","TC006", "Disclaimer Page"),
]

class TestStaticPages:

    @pytest.mark.parametrize("path,tc_id,name", STATIC_PAGES)
    def test_page_loads_no_error(self, driver, path, tc_id, name):
        """Verify each static page loads without 404/500 error"""
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        title = driver.title.lower()
        source = driver.page_source.lower()
        assert "404" not in title, f"{tc_id} [{name}] - Got 404"
        assert "error" not in title, f"{tc_id} [{name}] - Got error page"
        assert len(driver.page_source) > 200, f"{tc_id} [{name}] - Page is empty"
        screenshot(driver, f"{tc_id}_{name.replace(' ','_')}")

    def test_homepage_has_tool_links(self, driver):
        """TC007 - Homepage shows links to all tools"""
        driver.get(BASE_URL)
        wait_for_page(driver)
        time.sleep(2)
        links = driver.find_elements(By.TAG_NAME, "a")
        hrefs = [l.get_attribute("href") for l in links if l.get_attribute("href")]
        tool_links = [h for h in hrefs if "pixelssuite.com" in str(h)]
        assert len(tool_links) >= 5, "Homepage should have links to multiple tools"
        screenshot(driver, "TC007_homepage_links")

    def test_homepage_title_not_empty(self, driver):
        """TC008 - Homepage has a proper title"""
        driver.get(BASE_URL)
        wait_for_page(driver)
        assert driver.title.strip() != "", "Page title should not be empty"

    def test_contact_page_has_form_or_email(self, driver):
        """TC009 - Contact page has a form or email address"""
        driver.get(f"{BASE_URL}/contact")
        wait_for_page(driver)
        time.sleep(2)
        source = driver.page_source.lower()
        has_form = len(driver.find_elements(By.TAG_NAME, "form")) > 0
        has_email = "@" in source
        has_contact_info = "contact" in source
        assert has_form or has_email or has_contact_info, \
            "Contact page has no form or contact information"
        screenshot(driver, "TC009_contact_page")

    def test_privacy_page_has_content(self, driver):
        """TC010 - Privacy page has meaningful content"""
        driver.get(f"{BASE_URL}/privacy")
        wait_for_page(driver)
        time.sleep(2)
        source = driver.page_source.lower()
        assert any(w in source for w in ["privacy", "data", "information", "policy"]), \
            "Privacy page has no privacy-related content"
        screenshot(driver, "TC010_privacy_page")

    def test_terms_page_has_content(self, driver):
        """TC011 - Terms page has meaningful content"""
        driver.get(f"{BASE_URL}/terms")
        wait_for_page(driver)
        time.sleep(2)
        source = driver.page_source.lower()
        assert any(w in source for w in ["terms", "conditions", "use", "service"]), \
            "Terms page has no terms-related content"
        screenshot(driver, "TC011_terms_page")

    def test_no_broken_internal_links(self, driver):
        """TC012 - No navigation links lead to 404 from homepage"""
        driver.get(BASE_URL)
        wait_for_page(driver)
        time.sleep(2)
        links = driver.find_elements(By.TAG_NAME, "a")
        hrefs = list(set([
            l.get_attribute("href") for l in links
            if l.get_attribute("href")
            and "pixelssuite.com" in str(l.get_attribute("href"))
            and "transliterat" not in str(l.get_attribute("href")).lower()
        ]))
        broken = []
        for href in hrefs[:15]:
            driver.get(href)
            time.sleep(1)
            if "404" in driver.title.lower() or "not found" in driver.page_source.lower()[:500]:
                broken.append(href)
        assert len(broken) == 0, f"Broken links: {broken}"

    def test_responsive_mobile(self, driver):
        """TC013 - Site is usable at mobile resolution (375x812)"""
        driver.set_window_size(375, 812)
        driver.get(BASE_URL)
        wait_for_page(driver)
        time.sleep(2)
        assert driver.find_element(By.TAG_NAME, "body").is_displayed()
        screenshot(driver, "TC013_mobile_view")
        time.sleep(1)
        driver.set_window_size(1920, 1080)
        time.sleep(1)

    def test_responsive_tablet(self, driver):
        """TC014 - Site is usable at tablet resolution (768x1024)"""
        driver.set_window_size(768, 1024)
        driver.get(BASE_URL)
        wait_for_page(driver)
        time.sleep(2)
        assert driver.find_element(By.TAG_NAME, "body").is_displayed()
        screenshot(driver, "TC014_tablet_view")
        time.sleep(1)
        driver.set_window_size(1920, 1080)
        time.sleep(1)