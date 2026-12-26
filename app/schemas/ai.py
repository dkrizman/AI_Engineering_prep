from pydantic import BaseModel, Field

class AIResponse(BaseModel):
    answer: str = Field(..., description="The AI's response")
    model: str = Field(..., description="The model used by the AI")

class AIRequest(BaseModel):
    question: str = Field(..., description="The question posed to the AI")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="The temperature for the AI's response")