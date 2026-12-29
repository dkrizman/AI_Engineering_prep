import pytest
from app.services.document_service import chunk_document

def test_chunk_document():
    content = "This is a test document."
    chunks = chunk_document(content, 5, 2)
    assert chunks == ['This ', 's is ', 's a t', ' test', 'st do', 'docum', 'ument', 'nt.']

def test_chunk_document_invalid_chunk_size():
    content = "This is a test document."
    with pytest.raises(ValueError, match="chunk_size must be positive"):
        chunk_document(content, 0, 2)

def test_chunk_document_invalid_overlap():
    content = "This is a test document."
    with pytest.raises(ValueError, match="overlap must be non-negative and smaller than chunk_size"):
        chunk_document(content, 5, 5)

def test_chunk_document_negative_overlap():
    content = "This is a test document."
    with pytest.raises(ValueError, match="overlap must be non-negative and smaller than chunk_size"):
        chunk_document(content, 5, -1)  