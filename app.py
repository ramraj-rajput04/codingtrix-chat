from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

app = FastAPI()

# Allow frontend domain
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ideally your frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatMessage(BaseModel):
    message: str

@app.post("/chat")
def chat(msg: ChatMessage):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content": msg.message}]
    )
    return {"reply": response.choices[0].message.content}

@app.get("/")
def root():
    return {"status": "CodingTrix AI Chatbot Backend is live!"}
