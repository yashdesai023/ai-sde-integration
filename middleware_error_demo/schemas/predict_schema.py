from pydantic import BaseModel, Field

class Passenger(BaseModel):
    Pclass: int = Field(..., ge=1, le=3, description="Passenger class (1,2,3)")
    Sex: str = Field(..., pattern="^(male|female)$")
    Age: float = Field(..., gt=0, description="Passenger age")
    Fare: float = Field(..., ge=0, description="Ticket fare")
    Embarked: str = Field(..., pattern="^(C|Q|S)$", description="Port of embarkation")
