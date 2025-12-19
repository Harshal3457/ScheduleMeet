from datetime import datetime, timedelta
from googleapiclient.discovery import build
from services.google_auth import load_credentials
import pytz

IST = pytz.timezone("Asia/Kolkata")

def get_calendar_service():
    creds = load_credentials()
    return build("calendar", "v3", credentials=creds)


def get_events_for_date(date_str: str):
    service = get_calendar_service()

    date_obj = datetime.fromisoformat(date_str).date()

    start = IST.localize(datetime.combine(date_obj, datetime.min.time()))
    end = start + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=start.isoformat(),
        timeMax=end.isoformat(),
        singleEvents=True,
        orderBy="startTime",
        timeZone="Asia/Kolkata"
    ).execute()

    return events_result.get("items", [])
