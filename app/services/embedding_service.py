import httpx

from app.core.exceptions import LLMRateLimitError, LLMTimeoutError, LLMProviderError
from app.core.settings import settings

async def generate_embedding(text: str) -> list[float]:

    headers = {"Authorization": f"Bearer {settings.llm_api_key}"}
    payload = {"model": settings.llm_embedding_model, "input": text, "encoding_format": "float"}
    url = f"{settings.llm_base_url}/v1/embeddings"
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                url,
                headers=headers,
                json=payload,
            )
            response.raise_for_status()
            return response.json()["data"][0]["embedding"]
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