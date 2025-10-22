import google.generativeai as genai
import os

GEMINI_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GEMINI_KEY)


            
            

def chat_with_llm(prompt: str):
    
    response = genai.Chat.Completion.create(
        model = genai.GenerativeModel("gemini-2.0-flash"),
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response["choices"][0]["message"]["content"]
