from fastapi import FastAPI
from pydantic import BaseModel
from app.gemini_chatbot import ask_gemini_with_context

app = FastAPI()

class ChatInput(BaseModel):
    message: str

@app.post("/chat")
def chat(input: ChatInput):
    try:
        print(f"Received: {input.message}")
        reply = ask_gemini_with_context(input.message)
        return {"reply": reply}
    except Exception as e:
        print(f"Error: {e}")
        return {"reply": "Maaf, terjadi kesalahan saat memproses pertanyaanmu."}