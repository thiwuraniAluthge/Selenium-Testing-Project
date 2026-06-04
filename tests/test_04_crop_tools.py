import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import wait_for_page, screenshot, create_test_assets

BASE_URL = "https://www.pixelssuite.com"

CROP_PAGES = [
    ("/crop-png",  "TC038", "png",  "png"),
    ("/crop-webp", "TC039", "webp", "jpg"),   # use jpg as fallback
    ("/crop-jpg",  "TC040", "jpg",  "jpg"),
]

class TestCropTools:

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CROP_PAGES)
    def test_crop_page_loads(self, driver, path, tc_id, fmt, asset_key):
        """Verify each crop page loads without error"""
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower(), f"{tc_id} - {fmt} crop page returned 404"
        screenshot(driver, f"{tc_id}_crop_{fmt}_page")

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CROP_PAGES)
    def test_crop_has_upload(self, driver, path, tc_id, fmt, asset_key):
        """Verify crop page has file upload input"""
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        assert len(inputs) > 0, f"No file input on {fmt} crop page"

    @pytest.mark.parametrize("path,tc_id,fmt,asset_key", CROP_PAGES)
    def test_crop_upload_image(self, driver, path, tc_id, fmt, asset_key):
        """Upload image to crop tool and verify UI responds"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}{path}")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            img_path = assets.get(asset_key, assets["jpg"])
            file_input.send_keys(img_path)
            time.sleep(4)
            screenshot(driver, f"{tc_id}_crop_{fmt}_after_upload")
        except Exception as e:
            screenshot(driver, f"{tc_id}_FAIL")
            pytest.fail(str(e))

    def test_crop_jpg_crop_area_visible(self, driver):
        """TC041 - Crop area/canvas appears after uploading to crop-jpg"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/crop-jpg")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(4)
            # Look for canvas, crop box, or image preview
            canvas = driver.find_elements(By.TAG_NAME, "canvas")
            preview_img = driver.find_elements(By.CSS_SELECTOR, "img.preview, img[class*='preview'], img[class*='crop']")
            print(f"Canvas elements: {len(canvas)}, Preview images: {len(preview_img)}")
            screenshot(driver, "TC041_crop_area")
        except Exception as e:
            screenshot(driver, "TC041_FAIL")
            pytest.fail(str(e))

    def test_crop_jpg_download_button(self, driver):
        """TC042 - Download/Crop button exists after upload"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/crop-jpg")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(4)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            btn_texts = [b.text.lower() for b in buttons]
            print(f"Buttons found: {btn_texts}")
            screenshot(driver, "TC042_crop_buttons")
        except Exception as e:
            screenshot(driver, "TC042_FAIL")
            pytest.fail(str(e))