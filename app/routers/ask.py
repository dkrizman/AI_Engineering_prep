from fastapi import APIRouter
from fastapi import Depends
from app.schemas.ai import AIRequest, AIResponse
from app.services.llm_service import generate_answer

from app.core.exceptions import (
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)
from fastapi import HTTPException

router = APIRouter(
    prefix="/ask",
    tags=["ask"]
)

async def get_llm_service():
    return generate_answer

@router.post("/", response_model=AIResponse)
async def ask_question(request: AIRequest, llm_service = Depends(get_llm_service)) -> AIResponse:
    try:
        return await llm_service(request.question, request.temperature)
    
    except LLMRateLimitError:
        raise HTTPException(
            status_code=503,
            detail="The AI provider is rate limiting requests"
        )

    except LLMTimeoutError:
        raise HTTPException(
            status_code=504,
            detail="The AI provider timed out"
        )

    except LLMProviderError:
        raise HTTPException(
            status_code=502,
            detail="The AI provider returned an error"
        )