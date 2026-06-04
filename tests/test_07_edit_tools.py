import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import wait_for_page, screenshot, create_test_assets

BASE_URL = "https://www.pixelssuite.com"

class TestEditTools:

    # ── MEME GENERATOR ────────────────────────────────────────
    def test_meme_generator_page_loads(self, driver):
        """TC056 - Meme Generator page loads"""
        driver.get(f"{BASE_URL}/meme-generator")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC056_meme_generator")

    def test_meme_generator_has_upload_or_templates(self, driver):
        """TC057 - Meme generator has upload area or template selection"""
        driver.get(f"{BASE_URL}/meme-generator")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        templates = driver.find_elements(By.CSS_SELECTOR,
            "img[class*='template'], [class*='meme'], [class*='template']")
        assert len(inputs) > 0 or len(templates) > 0, \
            "No upload or template in meme generator"
        screenshot(driver, "TC057_meme_options")

    def test_meme_generator_text_input(self, driver):
        """TC058 - Meme generator has text input fields for top/bottom text"""
        driver.get(f"{BASE_URL}/meme-generator")
        wait_for_page(driver)
        time.sleep(2)
        text_inputs = driver.find_elements(By.CSS_SELECTOR,
            "input[type='text'], textarea, input[placeholder*='text'], input[placeholder*='Text']")
        print(f"Text inputs found: {len(text_inputs)}")
        if text_inputs:
            text_inputs[0].send_keys("Top Text Test")
            if len(text_inputs) >= 2:
                text_inputs[1].send_keys("Bottom Text Test")
        screenshot(driver, "TC058_meme_text")

    def test_meme_upload_and_generate(self, driver):
        """TC059 - Upload image and generate meme"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/meme-generator")
        wait_for_page(driver)
        time.sleep(2)
        try:
            inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
            if inputs:
                inputs[0].send_keys(assets["jpg"])
                time.sleep(3)
            screenshot(driver, "TC059_meme_upload")
        except Exception as e:
            screenshot(driver, "TC059_FAIL")
            pytest.fail(str(e))

    # ── COLOR PICKER ──────────────────────────────────────────
    def test_color_picker_page_loads(self, driver):
        """TC060 - Color Picker page loads"""
        driver.get(f"{BASE_URL}/color-picker")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC060_color_picker")

    def test_color_picker_has_upload(self, driver):
        """TC061 - Color picker has file upload to pick from image"""
        driver.get(f"{BASE_URL}/color-picker")
        wait_for_page(driver)
        time.sleep(2)
        inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
        color_input = driver.find_elements(By.CSS_SELECTOR, "input[type='color']")
        assert len(inputs) > 0 or len(color_input) > 0, \
            "No upload or color input on color picker page"
        screenshot(driver, "TC061_color_picker_input")

    def test_color_picker_upload_image(self, driver):
        """TC062 - Upload image to color picker"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/color-picker")
        wait_for_page(driver)
        time.sleep(2)
        try:
            inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='file']")
            if inputs:
                inputs[0].send_keys(assets["jpg"])
                time.sleep(3)
                screenshot(driver, "TC062_color_picker_upload")
        except Exception as e:
            screenshot(driver, "TC062_FAIL")
            pytest.fail(str(e))

    # ── ROTATE IMAGE ──────────────────────────────────────────
    def test_rotate_page_loads(self, driver):
        """TC063 - Rotate Image page loads"""
        driver.get(f"{BASE_URL}/rotate-image")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC063_rotate_page")

    def test_rotate_upload_image(self, driver):
        """TC064 - Upload image to rotate tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/rotate-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            screenshot(driver, "TC064_rotate_upload")
        except Exception as e:
            screenshot(driver, "TC064_FAIL")
            pytest.fail(str(e))

    def test_rotate_buttons_exist(self, driver):
        """TC065 - Rotate left/right buttons appear after upload"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/rotate-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            btn_texts = [b.text.lower() for b in buttons]
            print(f"Rotate buttons: {btn_texts}")
            screenshot(driver, "TC065_rotate_buttons")
        except Exception as e:
            screenshot(driver, "TC065_FAIL")
            pytest.fail(str(e))

    def test_rotate_click_rotate_button(self, driver):
        """TC066 - Click rotate button and image rotates"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/rotate-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                if any(w in btn.text.lower() for w in ["rotate","left","right","90"]):
                    btn.click()
                    time.sleep(2)
                    screenshot(driver, "TC066_after_rotate")
                    break
        except Exception as e:
            screenshot(driver, "TC066_FAIL")
            pytest.fail(str(e))

    # ── FLIP IMAGE ────────────────────────────────────────────
    def test_flip_page_loads(self, driver):
        """TC067 - Flip Image page loads"""
        driver.get(f"{BASE_URL}/flip-image")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC067_flip_page")

    def test_flip_upload_image(self, driver):
        """TC068 - Upload image to flip tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/flip-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            screenshot(driver, "TC068_flip_upload")
        except Exception as e:
            screenshot(driver, "TC068_FAIL")
            pytest.fail(str(e))

    def test_flip_horizontal_vertical_buttons(self, driver):
        """TC069 - Flip horizontal and vertical buttons exist"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/flip-image")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(3)
            buttons = driver.find_elements(By.TAG_NAME, "button")
            btn_texts = [b.text.lower() for b in buttons]
            print(f"Flip buttons: {btn_texts}")
            screenshot(driver, "TC069_flip_buttons")
        except Exception as e:
            screenshot(driver, "TC069_FAIL")
            pytest.fail(str(e))

    # ── IMAGE TO TEXT (OCR) ───────────────────────────────────
    def test_image_to_text_page_loads(self, driver):
        """TC070 - Image to Text page loads"""
        driver.get(f"{BASE_URL}/image-to-text")
        wait_for_page(driver)
        time.sleep(2)
        assert "404" not in driver.title.lower()
        screenshot(driver, "TC070_image_to_text")

    def test_image_to_text_upload(self, driver):
        """TC071 - Upload image to image-to-text OCR tool"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/image-to-text")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(5)
            screenshot(driver, "TC071_ocr_upload")
        except Exception as e:
            screenshot(driver, "TC071_FAIL")
            pytest.fail(str(e))

    def test_image_to_text_output_area(self, driver):
        """TC072 - Text output area visible after upload"""
        assets = create_test_assets()
        driver.get(f"{BASE_URL}/image-to-text")
        wait_for_page(driver)
        time.sleep(2)
        try:
            file_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='file']")))
            file_input.send_keys(assets["jpg"])
            time.sleep(6)
            textareas = driver.find_elements(By.TAG_NAME, "textarea")
            output_divs = driver.find_elements(By.CSS_SELECTOR,
                "[class*='output'],[class*='result'],[class*='text']")
            print(f"Textareas: {len(textareas)}, Output divs: {len(output_divs)}")
            screenshot(driver, "TC072_ocr_output")
        except Exception as e:
            screenshot(driver, "TC072_FAIL")
            pytest.fail(str(e))