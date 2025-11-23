import google.generativeai as genai
import os
from system_prompt import system_instruction

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "AIzaSyBY27gE5EngqpOUYVkvfjaBBCJb8jYEjlQ")
genai.configure(api_key=GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

def get_gemini_response(prompt: str) -> str:
    try:
        full_prompt = f"{system_instruction.strip()}\n\nUser: {prompt.strip()}"
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"[Error from Gemini API: {str(e)}]"
