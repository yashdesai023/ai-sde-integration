from fastapi import FastAPI, HTTPException
from schemas.predict_schema import Passenger
import joblib

app = FastAPI(
    title="Swagger & OpenAPI Demo 🚀",
    description="This API serves Titanic survival predictions using FastAPI's auto-generated documentation.",
    version="1.0.0",
    contact={
        "name": "Yash Desai",
        "url": "https://github.com/yashdesai-ai",
        "email": "yash@example.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Load model (optional)
try:
    model = joblib.load("models/titanic_model.joblib")
except:
    model = None
    print("⚠️ Model not found — using dummy logic.")

@app.get("/", summary="Root endpoint", description="Check if the API is live.")
def home():
    return {"message": "Swagger & OpenAPI demo is running!"}


@app.post(
    "/predict",
    summary="Predict survival",
    description="Provide passenger details and get survival prediction using ML model.",
    response_description="Prediction result with survival probability",
    response_model=dict
)
def predict(passenger: Passenger):
    try:
        data = [[
            passenger.Pclass,
            1 if passenger.Sex == "male" else 0,
            passenger.Age,
            passenger.Fare,
            {"C": 0, "Q": 1, "S": 2}[passenger.Embarked]
        ]]

        if model:
            prediction = model.predict(data)[0]
        else:
            prediction = 1 if passenger.Age < 18 else 0

        return {"survived": bool(prediction)}

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction failed: {str(e)}")
