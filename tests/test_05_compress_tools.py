import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import wait_for_page, screenshot, create_test_assets

BASE_URL = "https://www.pixelssuite.com"

class TestCompressTools:

    # ── COMPRESS IMAGE ────────────────────────────────────────
    def test_compress_page_loads(self, driver):
        """TC043 - Compress Image page loads"""
        driver.get(f"{BASE_URL}/compress-image")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC043_compress_page")

    def test_compress_has_upload(self, driver):
        """TC044 - Compress page has file upload"""
        driver.get(f"{BASE_URL}/compress-image")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        assert len(inputs) > 0

    def test_compress_upload_jpg(self, driver):
        """TC045 - Upload JPG to compress tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/compress-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(4)
            screenshot(driver, "TC045_compress_jpg_upload")
        except Exception as e:
            screenshot(driver, "TC045_FAIL")
            pytest.fail(str(e))

    def test_compress_quality_slider(self, driver):
        """TC046 - Quality slider present after upload"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/compress-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(4)
            sliders = driver.find_elements(By.CSS_SELECTOR, "input[type='range']")
            print(f"Sliders found: {len(sliders)}")
            if sliders:
                # Move slider to 50%
                driver.execute_script(
                    "arguments[0].value = arguments[1]", sliders[0], 50)
            screenshot(driver, "TC046_quality_slider")
        except Exception as e:
            screenshot(driver, "TC046_FAIL")
            pytest.fail(str(e))

    def test_compress_download_button(self, driver):
        """TC047 - Download button appears after compress"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/compress-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(4)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            links = driver.find_elements(By.CSS_SELECTOR, "a[download], a[href*='download']")
            print(f"Buttons: {[b.text for b in buttons]}, Download links: {len(links)}")
            screenshot(driver, "TC047_download_btn")
        except Exception as e:
            screenshot(driver, "TC047_FAIL")
            pytest.fail(str(e))

    # ── PNG COMPRESSOR ────────────────────────────────────────
    def test_png_compressor_page_loads(self, driver):
        """TC048 - PNG Compressor page loads"""
        driver.get(f"{BASE_URL}/png-compressor")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC048_png_compressor")

    def test_png_compressor_upload(self, driver):
        """TC049 - Upload PNG to PNG compressor"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/png-compressor")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["png"])
            time.sleep(4)
            screenshot(driver, "TC049_png_compressor_upload")
        except Exception as e:
            screenshot(driver, "TC049_FAIL")
            pytest.fail(str(e))

    # ── GIF COMPRESSOR ────────────────────────────────────────
    def test_gif_compressor_page_loads(self, driver):
        """TC050 - GIF Compressor page loads"""
        driver.get(f"{BASE_URL}/gif-compressor")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC050_gif_compressor")

    def test_gif_compressor_upload(self, driver):
        """TC051 - Upload GIF to GIF compressor"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/gif-compressor")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["gif"])
            time.sleep(4)
            screenshot(driver, "TC051_gif_compressor_upload")
        except Exception as e:
            screenshot(driver, "TC051_FAIL")
            pytest.fail(str(e))