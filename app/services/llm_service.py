import asyncio

from app.schemas.ai import AIResponse

async def generate_answer(question: str, temperature: float = 0.7) -> AIResponse:
    await asyncio.sleep(1)  # Simulate async operation
    response = AIResponse(answer=f"Answer to '{question}'", model="dummy-model")
    return response