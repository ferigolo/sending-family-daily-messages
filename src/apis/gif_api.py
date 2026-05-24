from datetime import datetime
import os
from zoneinfo import ZoneInfo
import pyperclip
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait

from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv("GIPHY_API_KEY")
base_url = "https://api.giphy.com/v1/gifs/random"


def get_day_period_message(tz_name="America/Sao_Paulo"):
    # Set the timezone
    hour = datetime.now(ZoneInfo(tz_name)).hour
    if 5 <= hour < 12:
        return "Bom dia"
    if 12 <= hour < 17:
        return "Boa tarde"
    return "Boa noite"


def get_dynamic_gif(search_term=get_day_period_message()):
    """Fetches a random GIF from Giphy and saves it locally."""
    try:
        print("Requesting GIF...")
        response = requests.get(
            base_url, {"tag": search_term, "rating": "g", "api_key": api_key}
        )
        data = response.json()
        gif_url = data["data"]["images"]["original"]["url"]

        print("Downloading GIF...")
        gif_data = requests.get(gif_url).content

        temp_filename = "temp_daily.gif"
        with open(temp_filename, "wb") as handler:
            handler.write(gif_data)

        return os.path.abspath(temp_filename)

    except Exception as e:
        print(f"Failed to fetch GIF: {e}")
        return None


def send_gif(driver: WebDriver, wait: WebDriverWait):
    downloaded_gif_path = get_dynamic_gif()
    if not downloaded_gif_path:
        return
    pyperclip.copy(downloaded_gif_path)

    attach_icon_locator = By.CSS_SELECTOR, 'button[aria-label="Anexar"]'
    wait.until(EC.presence_of_element_located(attach_icon_locator))

    try:
        # Send the downloaded file to the hidden input
        media_input = driver.find_element(
            By.CSS_SELECTOR,
            'input[accept="image/*"]',
        )
        media_input.send_keys(pyperclip.paste())
        print("GIF loaded. Waiting for preview window...")

        send_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//span[@data-icon="send"]'))
        )
        send_button.click()
    finally:
        if "downloaded_gif_path" in locals() and os.path.exists(downloaded_gif_path):
            os.remove(downloaded_gif_path)
            print("Cleaned up temporary GIF file.")
