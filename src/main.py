import os
import time
import random
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from agent import (
    generate_message,
    generate_second_message_prompt,
    send_generated_message,
)
from apis.news_api import send_news_link
from contacts import CONTACTS
from context import get_daily_context

load_dotenv()


def main():
    options = webdriver.ChromeOptions()
    profile_path = os.path.join(os.getcwd(), "wpp_chrome_profile")
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_argument("--headless=new")

    print("Launching browser...")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 120)

    try:
        print("Gathering daily context (Weather, Holidays)...")
        context = get_daily_context()

        for contact in CONTACTS:
            name = contact.name
            print(f"\n--- Processing contact: {name} ---")

            # Open direct chat with the contact
            driver.get(f"https://web.whatsapp.com/send?phone={contact.phone}")

            print(f"Chat loaded for {name}. Generating messages...")

            first_message = generate_message(contact, context)
            second_message = generate_message(
                contact,
                context,
                generate_second_message_prompt(first_message, contact, context),
            )

            # Wait for the main text input box to load.
            print("Waiting for WhatsApp input box... (Scan QR code if needed)")
            input_box = wait.until(
                EC.presence_of_element_located(
                    (
                        By.CSS_SELECTOR,
                        "div[contenteditable='true'][data-tab='10']",
                    )
                )
            )

            print(f"Sending messages to {name}...")
            send_generated_message(first_message, input_box)
            send_generated_message(second_message, input_box)

            if random.randint(0, 1):
                print(f"Adding a news link for {name}...")
                send_news_link(input_box)

            print(f"Successfully finished with {name}.")

            # Small pause before moving to the next contact to avoid looking like a spam bot
            time.sleep(5)

        print("\nAll messages sent successfully to all contacts!")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        # Give the browser a few seconds to finish the final network requests before closing
        time.sleep(5)
        driver.quit()


if __name__ == "__main__":
    main()
