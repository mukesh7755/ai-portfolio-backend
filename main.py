from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openrouter import ask_ai
import os

app = FastAPI()

# ✅ Allow both local + production frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",      # local frontend
        "https://ai-portfolio-frontend-upaz.vercel.app/"  # replace with your real Vercel URL
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Safe file loading (won't crash Railway if file missing)
resume_context = ""

try:
    with open("resume_context.txt", "r", encoding="utf-8") as f:
        resume_context = f.read()
except FileNotFoundError:
    resume_context = "Resume context not found."

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "Mukesh AI Backend Running 🚀"}

@app.get("/health")
def health_check():
    return {"message": "Backend healthy ✅"}

@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        reply = ask_ai(request.message, resume_context)
        return {"reply": reply}
    except Exception as e:
        return {"error": str(e)}