from fastapi import APIRouter
from models.schemas import PredictionInput
from services.model_service import load_model, make_prediction

router = APIRouter()
model = load_model()

@router.post("/")
def predict(data: PredictionInput):
    prediction = make_prediction(model, data)
    return {"prediction": prediction}
