from datetime import datetime, timedelta

import requests

url = f"https://brasilapi.com.br/api/feriados/v1/{datetime.now().year}"


def get_upcoming_holidays(days_ahead=2):
    upcoming_holidays = []
    try:
        response = requests.get(url)
        response.raise_for_status()
        today = datetime.now().date()

        for f in response.json():
            date = datetime.strptime(f["date"], "%Y-%m-%d").date()
            if today <= date <= today + timedelta(days_ahead):
                upcoming_holidays.append(f)

        return upcoming_holidays
    except Exception as e:
      print("Error processing holidays: ", e)
      
    return upcoming_holidays
