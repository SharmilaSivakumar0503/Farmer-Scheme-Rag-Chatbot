from fastapi import FastAPI
from pydantic import BaseModel

from app.rag.rag_service import ask_question


app = FastAPI(
    title="Farmer Schemes RAG API"
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Farmer Schemes RAG API is running"}


@app.post("/chat")
def chat(request: ChatRequest):

    response = ask_question(request.question)

    return response