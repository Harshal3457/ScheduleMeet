from googleapiclient.discovery import build
from datetime import datetime, timedelta
from services.google_auth import load_credentials

def get_calendar_service():
    creds = load_credentials()
    if not creds:
        raise Exception("User not authenticated with Google")
    return build("calendar", "v3", credentials=creds)


def get_events_for_date(date_str: str):
    service = get_calendar_service()

    start = datetime.fromisoformat(date_str)
    end = start + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat() + "Z",
        timeMax=end.isoformat() + "Z",
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    return events_result.get("items", [])
