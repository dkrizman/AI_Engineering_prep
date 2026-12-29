from pydantic import BaseModel

class DocumentResponse(BaseModel):
    filename: str
    content: str
    character_count: int
    chunks: list[str]

class DocumentChunk(BaseModel):
    document_id: str
    chunk_index: int
    content: str
    embedding: list[float] | None = None