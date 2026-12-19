from fastapi import FastAPI
from pydantic_basic_exercise import AIRequest, AIResponse

app = FastAPI()

@app.get("/")
async def root():
    return {"Message": "Hello AI Engineering"}

@app.post("/ask")
async def ai_request(request: AIRequest):
    response = AIResponse(
        answer="This is a mock answer",
        confidence=0.9,
        model="mock-model",
        tokens_used=42
    )
    return response

@app.get("/documents/{document_id}")
async def get_document(document_id: int):
    return {
        "document_id": document_id,
        "title": "Introduction to RAG"
    }

@app.get("/documents")
async def search_documents(query: str, limit: int = 10):
    return {
        "query": query,
        "limit": limit
    }