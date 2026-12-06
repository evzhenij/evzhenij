from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_weak_password():
    response = client.post("/api/password/check", json={"password": "123"})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] == 0 
    assert len(data["suggestions"]) > 0 

def test_strong_password():
    response = client.post("/api/password/check", json={"password": "SuperSecretP@ssw0rd2026forsaintninja"})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] >= 3