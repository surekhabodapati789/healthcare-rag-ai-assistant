from fastapi import FastAPI, HTTPException
from backend.app.schemas import ChatRequest, ChatResponse
from backend.app.rag_chain import answer_question

app = FastAPI(title="Healthcare RAG AI Assistant")


@app.get("/")
def home():
    return {"message": "Healthcare RAG AI Assistant is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        result = answer_question(request.question)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))