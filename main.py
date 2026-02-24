from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Message(BaseModel):
    text: str

@app.get("/")
def home():
    return {"status": "Server Running"}

@app.post("/chat")
def chat(msg: Message):
    return {"response": f"You said: {msg.text}"}