from pydantic import BaseModel

class PredictionInput(BaseModel):
    age: float
    sex: int
    fare: float
    embarked: int
