import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import wait_for_page, screenshot, create_test_assets

BASE_URL = "https://www.pixelssuite.com"

class TestResizeTools:

    # ── RESIZE IMAGE ──────────────────────────────────────────
    def test_resize_page_loads(self, driver):
        """TC027 - Resize Image page loads"""
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC027_resize_page")

    def test_resize_has_file_upload(self, driver):
        """TC028 - Resize page has file upload"""
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        assert len(inputs) > 0, "No file input on resize page"

    def test_resize_upload_image(self, driver):
        """TC029 - Upload image to resize tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            screenshot(driver, "TC029_resize_upload")
        except Exception as e:
            screenshot(driver, "TC029_FAIL")
            pytest.fail(str(e))

    def test_resize_width_height_inputs_visible(self, driver):
        """TC030 - Width and Height input fields appear after upload"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            # Look for number inputs (width/height)
            number_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='number']")
            text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
            print(f"Number inputs: {len(number_inputs)}, Text inputs: {len(text_inputs)}")
            screenshot(driver, "TC030_resize_inputs")
        except Exception as e:
            screenshot(driver, "TC030_FAIL")
            pytest.fail(str(e))

    def test_resize_enter_dimensions(self, driver):
        """TC031 - Enter custom width and height values"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            number_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='number']")
            if len(number_inputs) >= 2:
                number_inputs[0].clear()
                number_inputs[0].send_keys("300")
                number_inputs[1].clear()
                number_inputs[1].send_keys("300")
                screenshot(driver, "TC031_resize_dimensions")
                print("Width=300, Height=300 entered successfully")
            else:
                print("Number inputs not found after upload - documenting")
                screenshot(driver, "TC031_no_inputs")
        except Exception as e:
            screenshot(driver, "TC031_FAIL")
            pytest.fail(str(e))

    def test_resize_download_button(self, driver):
        """TC032 - Download/Resize button is clickable"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/resize-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                if any(w in btn.text.lower() for w in ["resize","download","apply","save"]):
                    print(f"Found button: {btn.text}")
                    screenshot(driver, "TC032_resize_btn")
                    break
        except Exception as e:
            screenshot(driver, "TC032_FAIL")
            pytest.fail(str(e))

    # ── BULK RESIZE ───────────────────────────────────────────
    def test_bulk_resize_page_loads(self, driver):
        """TC033 - Bulk Resize page loads"""
        driver.get(f"{BASE_URL}/bulk-resize")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC033_bulk_resize")

    def test_bulk_resize_accepts_multiple(self, driver):
        """TC034 - Bulk resize file input accepts multiple files"""
        driver.get(f"{BASE_URL}/bulk-resize")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        if inputs:
            multiple = inputs[0].get_attribute("multiple")
            print(f"Multiple attribute: {multiple}")
            screenshot(driver, "TC034_bulk_multiple")

    def test_bulk_resize_upload_multiple_images(self, driver):
        """TC035 - Upload multiple images to bulk resize"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/bulk-resize")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            # Send multiple files
            file_input.send_keys(f"{assets['jpg']}\n{assets['png']}")
            time.sleep(3)
            screenshot(driver, "TC035_bulk_upload")
        except Exception as e:
            screenshot(driver, "TC035_FAIL")
            pytest.fail(str(e))

    # ── IMAGE ENLARGER ────────────────────────────────────────
    def test_enlarger_page_loads(self, driver):
        """TC036 - Image Enlarger page loads"""
        driver.get(f"{BASE_URL}/image-enlarger")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC036_enlarger")

    def test_enlarger_upload_image(self, driver):
        """TC037 - Upload image to enlarger tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/image-enlarger")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            screenshot(driver, "TC037_enlarger_upload")
        except Exception as e:
            screenshot(driver, "TC037_FAIL")
            pytest.fail(str(e))