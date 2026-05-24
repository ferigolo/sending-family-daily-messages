import os
import requests
from dotenv import load_dotenv
from collections import defaultdict

load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
city_woeid = os.getenv("CITY_WOEID")
base_url = "https://api.hgbrasil.com/weather"

required_result_fields = (
    "temp",
    "description",
    "humidity",
    "cloudiness",
    "rain",
    "wind_speedy",
    "forecast",
    "date",
    "min",
    "max",
    "rain_probability",
)


def get_weather_info():
    response = requests.get(
        base_url, params={"woeid": city_woeid, "key": api_key}
    )  # Florianópolis,SC
    data: dict = response.json()
    results: dict | None = data.get("results")
    if not results:
        return None

    data = defaultdict()
    for key in required_result_fields:
        value = results.get(key)
        if not value:
            continue
        if isinstance(value, list):
            data[key] = [
                {k: v for k, v in d.items() if k in required_result_fields}
                for d in value
            ]
            continue
        data[key] = value

    return data
