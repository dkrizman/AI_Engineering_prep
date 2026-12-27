from fastapi import APIRouter
from fastapi import Depends
from app.schemas.ai import AIRequest, AIResponse
from app.services.llm_service import generate_answer

router = APIRouter(
    prefix="/ask",
    tags=["ask"]
)

async def get_llm_service():
    return generate_answer

@router.post("/", response_model=AIResponse)
async def ask_question(request: AIRequest, llm_service = Depends(get_llm_service)) -> AIResponse:
    return await llm_service(request.question, request.temperature)