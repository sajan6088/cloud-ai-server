from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai
import os

app = FastAPI()

# Load API key from environment variable
genai.configure(api_key=os.getenv("AIzaSyDSq0fkOKmD6II_EEyXPDz9mHqqE-Swn40"))

model = genai.GenerativeModel("gemini-1.5-flash")

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {"status": "Server Running"}

@app.post("/ask")
def ask_ai(q: Question):
    response = model.generate_content(q.question)
    return {"answer": response.text}
