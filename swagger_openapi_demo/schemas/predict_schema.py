from pydantic import BaseModel, Field

class Passenger(BaseModel):
    Pclass: int = Field(..., ge=1, le=3, description="Passenger class (1, 2, or 3)")
    Sex: str = Field(..., pattern="^(male|female)$", description="Gender of passenger")
    Age: float = Field(..., gt=0, description="Age of passenger in years")
    Fare: float = Field(..., ge=0, description="Ticket fare amount")
    Embarked: str = Field(..., pattern="^(C|Q|S)$", description="Port of embarkation")

    class Config:
        schema_extra = {
            "example": {
                "Pclass": 2,
                "Sex": "female",
                "Age": 25,
                "Fare": 80.5,
                "Embarked": "C"
            }
        }
