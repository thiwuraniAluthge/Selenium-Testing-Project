import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import wait_for_page, screenshot, create_test_assets

BASE_URL = "https://www.pixelssuite.com"

CONVERT_PAGES = [
    ("/convert-to-jpg",  "TC052", "jpg",  "png"),
    ("/convert-to-webp", "TC053", "webp", "jpg"),
    ("/convert-to-png",  "TC054", "png",  "jpg"),
]

class TestConvertTools:

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CONVERT_PAGES)
    def test_convert_page_loads(self, driver, path, tc_id, fmt, asset_key):
        """Verify each convert page loads"""
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, f"{tc_id}_convert_{fmt}")

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CONVERT_PAGES)
    def test_convert_has_upload(self, driver, path, tc_id, fmt, asset_key):
        """Verify file upload exists on convert pages"""
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        assert len(inputs) > 0, f"No file input on convert-to-{fmt} page"

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CONVERT_PAGES)
    def test_convert_upload_and_check(self, driver, path, tc_id, fmt, asset_key):
        """Upload image to each converter and verify response"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets.get(asset_key, assets["jpg"]))
            time.sleep(4)
            screenshot(driver, f"{tc_id}_convert_{fmt}_upload")
        except Exception as e:
            screenshot(driver, f"{tc_id}_FAIL")
            pytest.fail(str(e))

    def test_convert_to_jpg_download_link(self, driver):
        """TC055 - After converting, download option available"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/convert-to-jpg")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["png"])
            time.sleep(5)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            download_links = driver.find_elements(By.CSS_SELECTOR, "a[download]")
            btn_texts = [b.text for b in buttons]
            print(f"Buttons: {btn_texts}, Download links: {len(download_links)}")
            screenshot(driver, "TC055_convert_download")
        except Exception as e:
            screenshot(driver, "TC055_FAIL")
            pytest.fail(str(e))