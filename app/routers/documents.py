from fastapi import APIRouter, HTTPException

router = APIRouter()
admin_router = APIRouter()

@router.get("/documents/{document_id}")
async def get_document(document_id: int):
    if document_id != 1:
        raise HTTPException(status_code=404, detail="Document not found")
    return {
        "document_id": document_id,
        "title": "Introduction to RAG"
    }

@admin_router.get("/documents")
async def search_documents(query: str, limit: int = 10):
    return {
        "query": query,
        "limit": limit
    }