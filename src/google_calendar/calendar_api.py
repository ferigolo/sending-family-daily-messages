from datetime import datetime, timezone
from .authenticate import get_authenticated_service

service = get_authenticated_service()


def get_next_calendar_events():
    events_result: dict = (
        service.events()
        .list(
            calendarId="ferigolochielleenzo@gmail.com",
            timeMin=datetime.now(timezone.utc).isoformat(),
            maxResults=5,
            singleEvents=True,
            orderBy="startTime",
        )
        .execute()
    )
    for item in events_result["items"]:
        print(item)
