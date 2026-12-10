import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any

app = FastAPI(title="JARVIS Backend")

# JARVIS V3.0 browser app can call this endpoint.
# For production, replace "*" with your app's exact origin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, Any]] = []

@app.get("/")
def home():
    return {"status": "online", "service": "JARVIS Backend"}

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/api/chat")
def chat(body: ChatRequest):
    # Safe starter response: no API key is needed yet.
    # Connect an AI provider later using a server-side environment variable.
    message = body.message.strip()
    if not message:
        return {"reply": "कृपया अपना संदेश लिखें।"}
    return {
        "reply": (
            "JARVIS Backend ऑनलाइन है। अभी AI API कनेक्ट नहीं हुई है। "
            "आपका संदेश मिला: " + message
        )
    }
