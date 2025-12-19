from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.booking import router as booking_router
from routes.auth import router as auth_router

app = FastAPI(title="Appointment Booking API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 👇 THESE TWO LINES ARE CRITICAL
app.include_router(booking_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {"message": "Backend is running"}
