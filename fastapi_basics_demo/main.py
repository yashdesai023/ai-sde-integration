# main.py
from fastapi import FastAPI
from pydantic import BaseModel

# Initialize app
app = FastAPI(title="FastAPI Basics Demo", description="First AI Backend API", version="1.0")

@app.get("/")
def read_root():
    return {"message": "🚀 Welcome to FastAPI Basics Demo!"}

class UserInput(BaseModel):
    name: str
    age: int
    country: str

@app.post("/userinfo")
def get_user_info(data: UserInput):
    # Example logic (like a tiny AI inference)
    response = {
        "greeting": f"Hello {data.name} 👋",
        "age_category": "Adult" if data.age >= 18 else "Minor",
        "country": data.country,
        "message": f"Data processed successfully for {data.name}!"
    }
    return response
