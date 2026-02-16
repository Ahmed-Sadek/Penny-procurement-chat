from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse, HealthResponse
from app.agent import handle_message

app = FastAPI(title="AI Procurement Assistant")


@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(status="ok")


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    return ChatResponse(reply="reply")
# reply = handle_message(request.message)