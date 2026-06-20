from fastapi import FastAPI, HTTPException
from backend.app.schemas import ChatRequest, ChatResponse
from backend.app.memory import clear_chat_history
from backend.app.rag_chain import answer_question
from backend.app.agent import get_agent_response

app = FastAPI(title="Healthcare RAG AI Assistant")


@app.get("/")
def home():
    return {"message": "Healthcare RAG AI Assistant is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        return answer_question(request.question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/agent")
def agent_chat(request: ChatRequest):
    try:
        response = get_agent_response(request.question)
        return {
            "answer": response.content,
            "tool_calls": response.tool_calls
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/chat/history")
def clear_history():
    return clear_chat_history()