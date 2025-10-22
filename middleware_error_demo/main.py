from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import time
import joblib
from schemas.predict_schema import Passenger

app = FastAPI(title="Middleware & Error Handling Demo")

# Load your trained model (optional)
try:
    model = joblib.load("models/titanic_model.joblib")
except:
    model = None
    print("⚠️ No model found. Prediction route will be mocked.")

# --- Middleware for Logging ---
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = round(time.time() - start_time, 3)
    print(f"➡️ {request.method} {request.url.path} completed in {duration}s")
    response.headers["X-Process-Time"] = str(duration)
    return response

# --- Custom Error Handler ---
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail, "path": request.url.path},
    )

# --- Routes ---
@app.get("/")
def home():
    return {"message": "Server running with middleware & error handling!"}

@app.post("/predict")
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
