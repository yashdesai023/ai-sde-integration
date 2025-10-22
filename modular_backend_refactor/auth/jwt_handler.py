import jwt
from datetime import datetime, timedelta

SECRET_KEY = "secretkey123"
ALGORITHM = "HS256"

def create_jwt(user_id: str):
    payload = {"sub": user_id, "exp": datetime.utcnow() + timedelta(hours=1)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_jwt(token: str):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded["sub"]
    except jwt.ExpiredSignatureError:
        return None
