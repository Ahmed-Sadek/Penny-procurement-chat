from fastapi import FastAPI
from app.schemas import ChatRequest, ChatResponse, HealthResponse

app = FastAPI(title="AI Procurement Assistant")


@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(status="ok")


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # Placeholder: echo the message until the agent is wired up
    reply = f"[echo] {request.message}"
    return ChatResponse(reply=reply)
