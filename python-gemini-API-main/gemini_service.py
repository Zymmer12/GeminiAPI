import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")  # ดึงจาก .env

genai.configure(api_key=api_key)

model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")

def generate_text(prompt):
    response = model.generate_content(prompt)
    return response.text.strip()