import os
import time
from PIL import Image
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.pixelssuite.com"

def wait_for_page(driver, timeout=15):
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script("return document.readyState") == "complete"
    )

def screenshot(driver, name):
    os.makedirs("screenshots", exist_ok=True)
    driver.save_screenshot(f"screenshots/{name}.png")
    print(f"  Screenshot saved: screenshots/{name}.png")

def page_has_text(driver, text):
    return text.lower() in driver.page_source.lower()

def create_test_assets():
    os.makedirs("test_assets", exist_ok=True)

    jpg_path = "test_assets/sample.jpg"
    if not os.path.exists(jpg_path):
        img = Image.new("RGB", (400, 300), color=(255, 100, 50))
        img.save(jpg_path, "JPEG")
        print("  Created sample.jpg")

    png_path = "test_assets/sample.png"
    if not os.path.exists(png_path):
        img = Image.new("RGBA", (400, 300), color=(50, 100, 255, 255))
        img.save(png_path, "PNG")
        print("  Created sample.png")

    gif_path = "test_assets/sample.gif"
    if not os.path.exists(gif_path):
        img = Image.new("RGB", (200, 200), color=(100, 200, 100))
        img.save(gif_path, "GIF")
        print("  Created sample.gif")

    return {
        "jpg": os.path.abspath(jpg_path),
        "png": os.path.abspath(png_path),
        "gif": os.path.abspath(gif_path),
    }