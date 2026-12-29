from fastapi import APIRouter, HTTPException, UploadFile, File
from app.schemas.documents import DocumentResponse
from app.services.document_service import chunk_document

router = APIRouter(
    prefix="/documents",
    tags=["documents"]
)

@router.post("/", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)) -> DocumentResponse:
    if not file.filename.endswith(".md"):
        raise HTTPException(status_code=400, detail="Only markdown files are allowed")

    content = await file.read()
    document = DocumentResponse(
        filename=file.filename,
        content=content.decode("utf-8"),
        character_count=len(content.decode("utf-8")),
        chunks=chunk_document(content.decode("utf-8"), 200, 20)
    )
    return document