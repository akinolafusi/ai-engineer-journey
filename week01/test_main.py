from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_echo():
    response = client.post("/echo", json={"message": "hello"})
    assert response.status_code == 200
    assert response.json() == {"message": "hello"}


def test_echo_invalid():
    for payload in ({}, {"wrong": "hello"}, {"message": 123}):
        response = client.post("/echo", json=payload)
        assert response.status_code == 422
