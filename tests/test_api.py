from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Hello AI Engineering"}

def test_documents():
    response = client.get("/documents/1")
    assert response.status_code == 200
    assert response.json() == {
        "document_id": 1,
        "title": "Introduction to RAG"
    }

def test_documents_not_found():
    response = client.get("/documents/2")
    assert response.status_code == 404
    assert response.json() == {"detail": "Document not found"}