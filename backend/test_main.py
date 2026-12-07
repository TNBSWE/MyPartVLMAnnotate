from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_login_correct_password():
    # ACT
    response = client.post("/api/v1/auth/login",
                           json={"email": "tariq@test.dev", "password": "testpass123"})
    # ASSERT
    assert response.status_code == 200
    assert response.json()["detail"] == "signed in"

def test_login_wrong_password():
    response = client.post("/api/v1/auth/login",
                           json={"email": "tariq@test.dev", "password": "nope"})
    assert response.status_code == 401

def test_login_unknown_email():
    response = client.post("/api/v1/auth/login",
                           json={"email": "ghost@test.dev", "password": "whatever"})
    assert response.status_code == 401
