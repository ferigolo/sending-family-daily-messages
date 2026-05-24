import json
import os
import random
from time import sleep
from selenium.webdriver.remote.webelement import WebElement
from dotenv import load_dotenv
import pyperclip
import requests
from selenium.webdriver import Keys

load_dotenv()

api_key = os.getenv("NEWS_API_KEY")

categories = (
    "world",
    "nation",
    "business",
    "technology",
    "science",
    "health",
)

base_url = "https://gnews.io/api/v4/top-headlines"


def get_news_link(category: str = random.choice(categories)):
    category = category.lower()
    assert category in categories

    response = requests.get(
        base_url, {"category": category, "lang": "pt", "max": 1, "apikey": api_key}
    )
    return response.json()["articles"][0]["url"]


def send_news_link(input_box: WebElement):
    print("Sending news...")
    for c in get_news_link():
        input_box.send_keys(c)
    sleep(10)  # wait for banner to load
    input_box.send_keys(Keys.ENTER)
    sleep(2)
