from fastapi import APIRouter
from services.llm_service import chat_with_llm

router = APIRouter()

@router.post("/")
def chat(prompt: str):
    reply = chat_with_llm(prompt)
    return {"reply": reply}
