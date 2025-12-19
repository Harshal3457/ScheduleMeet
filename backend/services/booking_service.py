from googleapiclient.discovery import build
from datetime import datetime
from services.google_auth import load_credentials

def create_meet_event(name, email, date, slot):
    creds = load_credentials()
    service = build("calendar", "v3", credentials=creds)

    start_str, end_str = slot.split(" - ")

    start_dt = datetime.fromisoformat(f"{date}T{start_str}:00")
    end_dt = datetime.fromisoformat(f"{date}T{end_str}:00")

    event = {
        "summary": f"Appointment with {name}",
        "description": "Booked via Appointment App",
        "start": {
            "dateTime": start_dt.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
        "end": {
            "dateTime": end_dt.isoformat(),
            "timeZone": "Asia/Kolkata",
        },
        "attendees": [
            {"email": email}
        ],
        "conferenceData": {
            "createRequest": {
                "requestId": f"{date}-{start_str}"
            }
        }
    }

    created_event = service.events().insert(
        calendarId="primary",
        body=event,
        conferenceDataVersion=1
    ).execute()

    meet_link = created_event["conferenceData"]["entryPoints"][0]["uri"]
    return meet_link
