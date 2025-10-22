from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from openai import OpenAI
import google.generativeai as genai

app = FastAPI(
    title="LLM API Integration Demo 🤖",
    description="This backend connects FastAPI with OpenAI or Gemini APIs for text generation.",
    version="1.0.0",
)

# --- Clients Setup ---
OPENAI_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_KEY = os.getenv("GOOGLE_API_KEY")

if OPENAI_KEY:
    openai_client = OpenAI(api_key=OPENAI_KEY)

if GEMINI_KEY:
    genai.configure(api_key=GEMINI_KEY)

# --- Request Schema ---
class ChatRequest(BaseModel):
    model: str = "gemini"  # "openai" or "gemini"
    prompt: str

# --- Routes ---
@app.get("/", summary="Root", description="API health check")
def home():
    return {"message": "LLM API Integration Demo is live!"}


@app.post("/chat", summary="Chat with AI", description="Send a prompt to OpenAI or Gemini and get a response")
def chat(request: ChatRequest):
    try:
        if request.model == "openai":
            if not OPENAI_KEY:
                raise HTTPException(status_code=500, detail="OpenAI API key missing")
            completion = openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": request.prompt}],
                max_tokens=100
            )
            reply = completion.choices[0].message.content

        elif request.model == "gemini":
            if not GEMINI_KEY:
                raise HTTPException(status_code=500, detail="Gemini API key missing")
            model = genai.GenerativeModel("gemini-2.0-flash")
            response = model.generate_content(request.prompt)
            reply = response.text

        else:
            raise HTTPException(status_code=400, detail="Invalid model type — use 'openai' or 'gemini'")

        return {"model": request.model, "prompt": request.prompt, "response": reply}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
