from fastapi import APIRouter
from services.slot_service import get_available_slots
from services.booking_service import create_meet_event

router = APIRouter()   # 👈 NO prefix here

@router.get("/available-slots")
def available_slots(date: str):
    return {
        "date": date,
        "slots": get_available_slots(date)
    }

@router.post("/book")
def book_appointment(data: dict):
    meet_link = create_meet_event(
        name=data["name"],
        email=data["email"],
        date=data["date"],
        slot=data["slot"]
    )

    return {
        "status": "success",
        "message": "Appointment booked successfully",
        "meet_link": meet_link
    }
