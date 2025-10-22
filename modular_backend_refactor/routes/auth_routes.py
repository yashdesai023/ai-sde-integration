from fastapi import APIRouter, HTTPException
from auth.jwt_handler import create_jwt

router = APIRouter()

FAKE_USER = {"username": "admin", "password": "1234"}

@router.post("/login")
def login(username: str, password: str):
    if username == FAKE_USER["username"] and password == FAKE_USER["password"]:
        token = create_jwt(username)
        return {"access_token": token}
    raise HTTPException(status_code=401, detail="Invalid credentials")
