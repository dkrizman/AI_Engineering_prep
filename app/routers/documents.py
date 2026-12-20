from fastapi import APIRouter, HTTPException
from app.services.doc_service import get_document

router = APIRouter(
    prefix="/documents",
    tags=["documents"]
)

@router.get("/{document_id}")
async def get_document_endpoint(document_id: int):
    document = get_document(document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document

@router.get("/")
async def search_documents(query: str, limit: int = 10):
    return {
        "query": query,
        "limit": limit
    }