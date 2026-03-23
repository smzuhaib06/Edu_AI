# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from ai_tutor_core import ask
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Tutor Tamil (Hybrid)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For demo only. Restrict in production.
    allow_methods=["*"],
    allow_headers=["*"],
)

class AskRequest(BaseModel):
    question: str
    lang: str = "ta"

@app.post("/ask")
def ask_endpoint(req: AskRequest):
    res = ask(req.question, lang=req.lang)
    return res

@app.get("/health")
def health():
    return {"status": "ok"}