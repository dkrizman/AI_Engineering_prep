import httpx
from app.core.settings import settings
from app.schemas.ai import AIResponse
from app.core.exceptions import (
    LLMProviderError,
    LLMRateLimitError,
    LLMTimeoutError,
)

async def generate_answer(question: str, temperature: float = 0.7) -> AIResponse:
    if settings.llm_api_key is None:
        raise ValueError("LLM API Key is not set")

    headers = {
        "Authorization": f"Bearer {settings.llm_api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": settings.llm_model,
        "messages": [
            {"role": "user", "content": question}
        ],
        "temperature": temperature
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{settings.llm_base_url}/v1/chat/completions",
                headers=headers,
                json=payload
            )

            response.raise_for_status()

        response_data = response.json()
    except httpx.TimeoutException:
        raise LLMTimeoutError("The AI provider timed out")

    except httpx.HTTPStatusError as e:
        if e.response.status_code == 429:
            raise LLMRateLimitError(
                "The AI provider is rate limiting requests"
            )
        raise LLMProviderError("The AI provider returned an error")

    except httpx.RequestError:
        raise LLMProviderError("Could not connect to the AI provider")
    return AIResponse(
        answer=response_data["choices"][0]["message"]["content"],
        model=response_data.get("model", settings.llm_model)
    )