from pydantic import BaseModel, Field

class User(BaseModel):
    age: int
    name: str
    email: str

# user = User(age="twenty five", name="John Doe", email="john.doe@example.com")

# print(user)
# print(user.age)
# print(user.name)
# print(user.email)

class AIRequest(BaseModel):
    question: str = Field(min_length=1)
    max_tokens: int = Field(default=500, ge=1)
    temperature: float = Field(default=0.7, ge=0, le=1)

class AIResponse(BaseModel):
    answer: str
    confidence: float = Field(default=1.0, ge=0, le=1)
    model: str
    tokens_used: int



req = AIRequest(question="What is the capital of France?", max_tokens=100, temperature=0.5)

print(req.max_tokens)
print(req.temperature)