


def get_document(document_id: int):
    if document_id != 1:
        return None
    return {
        "document_id": document_id,
        "title": "Introduction to RAG"
    }