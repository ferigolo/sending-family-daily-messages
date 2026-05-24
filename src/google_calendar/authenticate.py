from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import Resource
from googleapiclient.discovery import build

# If you need to write events too, change '.readonly' to just 'calendar'
SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


def get_authenticated_service() -> Resource:
    creds = None

    # 1. Check if we already have a valid token.json
    token_path = Path("src/google_calendar/token.json")
    if token_path.exists():
        try:
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        except ValueError:
            print("token.json is corrupted. Deleting and re-authenticating...")
            token_path.unlink(True)
            creds = None

    # 2. If no valid credentials, force the user to log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # IMPORTANT: This looks for the credentials.json you downloaded from Google Cloud!
            path = Path("src/google_calendar/credentials.json")
            if not path.exists():
                raise FileNotFoundError(
                    "You are missing credentials.json! Download it from Google Cloud Console."
                )

            flow = InstalledAppFlow.from_client_secrets_file(path, SCOPES)
            creds = flow.run_local_server(port=0)

        # 3. Save the newly generated token for the next time you run the script
        with token_path.open("w") as token:
            token.write(creds.to_json())

    # Build and return the service
    return build("calendar", "v3", credentials=creds)
