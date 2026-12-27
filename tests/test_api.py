from fastapi.testclient import TestClient
import pytest
from app.main import app
from app.routers.ask import get_llm_service
from app.schemas.ai import AIResponse

client = TestClient(app)

def test_ask_question():
    response = client.post(
        "/ask/",
        json={"question": "What is RAG?", "temperature": 0.7}
    )

    assert response.status_code == 200

    data = response.json()
    assert "answer" in data
    assert data["model"] == "dummy-model"
    assert "What is RAG?" in data["answer"]

def test_ask_question_no_input_answer():
    response = client.post(
        "/ask/",
        json={"temperature": 0.7}
    )

    assert response.status_code == 422

def test_ask_question_bad_temperature():
    response = client.post(
        "/ask/",
        json={"question": "What is RAG?", "temperature": "not-a-number"}
    )

    assert response.status_code == 422

async def fake_generated_answer(question: str, temperature: float):
    return AIResponse(
        answer=f"Fake answer for question: {question}",
        model="dummy-model"
    )

@pytest.fixture
def mock_llm_service():
    app.dependency_overrides[get_llm_service] = lambda: fake_generated_answer

    yield

    app.dependency_overrides.pop(get_llm_service, None)

def test_fake_generated_answer(mock_llm_service):
    try:
        response = client.post(
            "/ask/",
            json={"question": "What is RAG?", "temperature": 0.7}
        )
        assert response.status_code == 200
        data = response.json()
        assert "answer" in data
        assert data["model"] == "dummy-model"
        assert "What is RAG?" in data["answer"]
    finally:
        app.dependency_overrides.clear()