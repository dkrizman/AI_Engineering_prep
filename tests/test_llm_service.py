import asyncio

import httpx
import pytest
import respx
from fastapi import HTTPException

from app.core.exceptions import LLMRateLimitError, LLMTimeoutError, LLMProviderError
from app.services.llm_service import generate_answer

def test_generate_answer_rate_limit():
    with respx.mock:
        route = respx.post(
            "https://openrouter.ai/api/v1/chat/completions"
        ).mock(
            return_value=httpx.Response(429)
        )

        with pytest.raises(LLMRateLimitError) as exc_info:
            asyncio.run(generate_answer("What is RAG?"))
        assert route.called
        assert str(exc_info.value) == "The AI provider is rate limiting requests"

def test_generate_answer_timeout():
    with respx.mock:
        route = respx.post(
            "https://openrouter.ai/api/v1/chat/completions"
        ).mock(
            side_effect=httpx.TimeoutException("Timeout")
        )

        
        with pytest.raises(LLMTimeoutError) as exc_info:
            asyncio.run(generate_answer("What is RAG?"))
        assert str(exc_info.value) == "The AI provider timed out"

def test_generate_answer_http_error():
    with respx.mock:
        route = respx.post(
            "https://openrouter.ai/api/v1/chat/completions"
        ).mock(
            return_value=httpx.Response(500)
        )

        with pytest.raises(LLMProviderError) as exc_info:
            asyncio.run(generate_answer("What is RAG?"))
        assert str(exc_info.value) == "The AI provider returned an error"


def test_generate_answer_success():
    with respx.mock:
        route = respx.post(
            "https://openrouter.ai/api/v1/chat/completions"
        ).mock(
            return_value=httpx.Response(
                200,
                json={
                    "choices": [
                        {"message": {"content": "RAG stands for Retrieval-Augmented Generation"}}
                    ],
                    "model": "test-model"
                }
            )
        )

        response = asyncio.run(generate_answer("What is RAG?"))
        assert response.answer == "RAG stands for Retrieval-Augmented Generation"
        assert response.model == "test-model"
        assert route.called