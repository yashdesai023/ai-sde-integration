from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Initialize app
app = FastAPI(title="Titanic Survival Prediction API", version="1.0")

# --- Load Model ---
# Make sure 'titanic_model.pkl' is in the same directory!
try:
    model = joblib.load("titanic_model.pkl")
except FileNotFoundError:
    print("ERROR: 'titanic_model.pkl' not found. Please ensure the model file is in the root directory.")
    model = None
except Exception as e:
    print(f"ERROR: Could not load model. {e}")
    model = None


# Define input schema
class Passenger(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    Fare: float


@app.get("/")
def read_root():
    return {"message": "🚀 Titanic ML Model API is running!"}


@app.post("/predict")
def predict_survival(data: Passenger):
    if model is None:
        return {"error": "Model not loaded. Please check server logs."}, 500

    # Encode Sex
    sex_encoded = 1 if data.Sex.lower() == "male" else 0

    # Prepare input for model
    features = np.array([[data.Pclass, sex_encoded, data.Age, data.Fare]])

    # Make prediction
    pred = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    # Get the probability for the predicted class (1 or 0)
    prob_of_outcome = probability[int(pred)]

    result = {
        "Survived": bool(pred),
        "Probability": round(float(prob_of_outcome), 3),
        "Input": data.dict()
    }
    return result
