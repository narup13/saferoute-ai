
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_project_information():
    response = client.get("/api/v1/project")
    assert response.status_code == 200
    assert response.json()["name"] == "SafeRoute AI"


def test_project_features():
    response = client.get("/api/v1/features")
    assert response.status_code == 200
    assert "implemented" in response.json()
    assert "planned" in response.json()


def test_invalid_endpoint():
    response = client.get("/invalid")
    assert response.status_code == 404
