from fastapi.testclient import TestClient

from assessment_platform.main import create_app


def test_health_endpoint():
    client = TestClient(create_app())
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "version" in body


def test_api_v1_curriculum_placeholder():
    client = TestClient(create_app())
    response = client.get("/api/v1/curriculum/")
    assert response.status_code == 200
    assert response.json()["status"] == "placeholder"


def test_config_loads():
    from assessment_platform.core.config import get_settings

    settings = get_settings()
    assert settings.api_v1_prefix == "/api/v1"