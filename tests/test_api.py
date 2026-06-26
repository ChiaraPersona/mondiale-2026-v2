from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_simulate_endpoint():
    response = client.post("/api/simulate")
    assert response.status_code == 200


def test_scrape_run_endpoint():
    response = client.post("/api/scrape/run")
    assert response.status_code == 200
    data = response.json()
    assert "rankings" in data


def test_scrape_status_endpoint():
    response = client.get("/api/scrape/status")
    assert response.status_code == 200


def test_scrape_logs_endpoint():
    response = client.get("/api/scrape/logs")
    assert response.status_code == 200
