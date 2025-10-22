# main.py
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
import joblib, numpy as np

from auth import create_access_token, verify_access_token

# FastAPI app
app = FastAPI(title="Auth Middleware Demo", version="1.0")

# Load ML model (Titanic)
model = joblib.load("titanic_model.pkl")

# Fake user database
fake_users = {
    "yash": {"username": "yash", "password": "12345"}  # keep simple for demo
}

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")


# -------------------------------
# LOGIN ROUTE
# -------------------------------
@app.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_users.get(form_data.username)
    if not user or user["password"] != form_data.password:
        raise HTTPException(status_code=400, detail="Invalid username or password")

    token = create_access_token(data={"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}


# -------------------------------
# Input Schema for Prediction
# -------------------------------
class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    Fare: float


# -------------------------------
# Protected Route (Requires Token)
# -------------------------------
@app.post("/predict")
def predict_survival(data: Passenger, token: str = Depends(oauth2_scheme)):
    # Verify JWT
    username = verify_access_token(token)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    sex_encoded = 1 if data.Sex.lower() == "male" else 0
    features = np.array([[data.Pclass, sex_encoded, data.Age, data.Fare]])

    pred = model.predict(features)[0]
    prob = model.predict_proba(features)[0][1]

    return {
        "user": username,
        "Survived": bool(pred),
        "Probability": round(float(prob), 3),
        "Input": data.dict()
    }


# -------------------------------
# Root Route
# -------------------------------
@app.get("/")
def home():
    return {"message": "🚀 Auth + ML API running!"}
