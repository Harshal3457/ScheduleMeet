from datetime import datetime, time, timedelta
from services.calendar_service import get_events_for_date

WORK_START = time(10, 0)
WORK_END = time(14, 0)
SLOT_DURATION = 60  # minutes


def generate_all_slots():
    slots = []
    current = datetime.combine(datetime.today(), WORK_START)
    end = datetime.combine(datetime.today(), WORK_END)

    while current < end:
        slot_end = current + timedelta(minutes=SLOT_DURATION)
        slots.append((current.time(), slot_end.time()))
        current = slot_end

    return slots


def get_available_slots(date_str: str):
    events = get_events_for_date(date_str)
    busy_slots = []

    for event in events:
        start = event["start"].get("dateTime")
        end = event["end"].get("dateTime")

        if start and end:
            busy_slots.append((
                datetime.fromisoformat(start).time(),
                datetime.fromisoformat(end).time()
            ))

    available = []
    for s, e in generate_all_slots():
        if not any(bs <= s < be for bs, be in busy_slots):
            available.append(f"{s.strftime('%H:%M')} - {e.strftime('%H:%M')}")

    return available
