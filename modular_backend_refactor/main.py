from fastapi import FastAPI
from routes import predict_routes, auth_routes, chat_routes

app = FastAPI(title="Modular AI Backend", version="1.0")

# Include routes from other modules
app.include_router(auth_routes.router, prefix="/auth", tags=["Authentication"])
app.include_router(predict_routes.router, prefix="/predict", tags=["Prediction"])
app.include_router(chat_routes.router, prefix="/chat", tags=["Chat / LLM"])

@app.get("/")
def home():
    return {"message": "Welcome to Modular AI Backend!"}
