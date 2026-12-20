from fastapi.testclient import TestClient
from fast_api_app_main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Hello AI Engineering"}