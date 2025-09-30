import os
from dotenv import load_dotenv
import google.generativeai as genai
from app.rag_helper import get_top_k_context

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-pro")

def ask_gemini_with_context(prompt: str) -> str:
    context = "\n".join(get_top_k_context(prompt))
    full_prompt = f"""
You are a course recommendation assistant.

Here are some relevant courses:
{context}

User question: {prompt}
"""
    response = model.generate_content(full_prompt)
    return response.text.strip()
