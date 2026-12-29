import asyncio
from unittest.mock import patch

import httpx
import pytest
import respx

from app.core.exceptions import LLMRateLimitError, LLMTimeoutError, LLMProviderError
from app.services.embedding_service import generate_embedding

@respx.mock
def test_generate_embedding_success():
    route = respx.post(
        "https://openrouter.ai/api/v1/embeddings"
        ).mock(
            return_value=httpx.Response(
                200,
                json={"data": [{"embedding": [0.1] * 1024}]},
            )
        )

    with (
        patch("app.services.embedding_service.settings.llm_base_url",
              "https://openrouter.ai/api"),
        patch("app.services.embedding_service.settings.llm_embedding_model",
              "test-model"),
        patch("app.services.embedding_service.settings.llm_api_key",
              "test-key"),
    ):
        embedding = asyncio.run(generate_embedding("What is RAG?"))

    assert embedding == [0.1] * 1024
    assert len(embedding) == 1024
    assert route.called

def test_generate_embedding_timeout():
    with respx.mock:
        route = respx.post(
            "https://openrouter.ai/api/v1/embeddings"
        ).mock(
            side_effect=httpx.TimeoutException("Timeout")
        )

        
        with pytest.raises(LLMTimeoutError) as exc_info:
            asyncio.run(generate_embedding("What is RAG?"))
        assert str(exc_info.value) == "The AI provider timed out"

@respx.mock
def test_generate_embedding_connection_error():
    request = httpx.Request(
        "POST",
        "https://openrouter.ai/api/v1/embeddings",
    )

    respx.post(request.url).mock(
        side_effect=httpx.ConnectError(
            "Connection failed",
            request=request,
        )
    )

    with pytest.raises(LLMProviderError) as exc_info:
        asyncio.run(generate_embedding("What is RAG?"))

    assert str(exc_info.value) == "Could not connect to the AI provider"

@respx.mock
def test_generate_embedding_rate_limit():
    respx.post(
        "https://openrouter.ai/api/v1/embeddings"
    ).mock(return_value=httpx.Response(429))

    with pytest.raises(LLMRateLimitError):
        asyncio.run(generate_embedding("What is RAG?"))
