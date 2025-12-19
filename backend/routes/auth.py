from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from services.google_auth import get_flow, save_token
from google.oauth2.credentials import Credentials

router = APIRouter()


@router.get("/auth/login")
def login():
    flow = get_flow()
    auth_url, _ = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent"
    )
    return RedirectResponse(auth_url)


@router.get("/auth/callback")
def callback(code: str):
    flow = get_flow()
    flow.fetch_token(code=code)

    credentials: Credentials = flow.credentials
    save_token(credentials)

    return {
        "status": "success",
        "message": "Google authentication successful. Token saved."
    }
