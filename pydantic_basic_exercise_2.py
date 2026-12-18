from pydantic import BaseModel


class Source(BaseModel):
    document: str
    page: int

class AIResponse(BaseModel):
    answer: str
    sources: list[Source]

response = AIResponse(
    answer="The capital of France is Paris.",
    sources=[
        {"document": "Document 1", "page": 1},
        {"document": "Document 2", "page": 2}
    ]
)

data = response.model_dump_json()

response_back = AIResponse.model_validate_json(data)
print(data)
print(type(data))
print(response_back)
print(type(response_back))