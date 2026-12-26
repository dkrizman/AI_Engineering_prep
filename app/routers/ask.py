from fastapi import APIRouter

from app.schemas.ai import AIRequest, AIResponse
from app.services.llm_service import generate_answer

router = APIRouter(
    prefix="/ask",
    tags=["ask"]
)

@router.post("/", response_model=AIResponse)
async def ask_question(request: AIRequest) -> AIResponse:
    return await generate_answer(request.question, request.temperature)