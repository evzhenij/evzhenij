from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

@patch("app.api.password.check_pwned")
def test_weak_password(mock_check_pwned):
    mock_check_pwned.return_value = 0
    response = client.post("/api/password/check", json={"password": "123"})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] == 0 
    assert len(data["suggestions"]) > 0 

@patch("app.api.password.check_pwned")
def test_strong_password(mock_check_pwned):
    mock_check_pwned.return_value = 0
    response = client.post("/api/password/check", json={"password": "SuperSecretP@ssw0rd2026forsaintninja"})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] >= 3

@patch("app.api.password.check_pwned")
def test_pwned_password(mock_check_pwned):
    mock_check_pwned.return_value = 1500
    response = client.post("/api/password/check", json={"password": "password123"})
    assert response.status_code == 200
    data = response.json()
    assert data["score"] == 0 
    assert data["pwned_count"] == 1500
    assert "утечек" in data["warning"].lower()