from datetime import datetime

from apis.brazil_api import get_upcoming_holidays
from apis.weather_api import get_weather_info


def get_daily_context():
    context = {}
    context["Today"] = datetime.today().date().isoformat()

    weather_info = get_weather_info()
    if weather_info:
        context["Weather"] = dict(weather_info)

    upcoming_holidays = get_upcoming_holidays()
    if upcoming_holidays:
        context["Upcoming holidays"] = upcoming_holidays

    return context