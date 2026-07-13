from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_predict_endpoint_valid():
    response = client.post(
        "/api/v1/predict",
        json={"text": "Buy viagra now for cheap"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "prediction_label" in data
    assert "confidence_score" in data
    assert "spam_probability" in data
    assert "latency_ms" in data

def test_predict_endpoint_empty():
    response = client.post(
        "/api/v1/predict",
        json={"text": ""}
    )
    assert response.status_code == 422 # Pydantic validation error

def test_predict_endpoint_sqli():
    response = client.post(
        "/api/v1/predict",
        json={"text": "DROP TABLE users;"}
    )
    assert response.status_code == 400
    assert "SQL Injection" in response.json()["detail"]

def test_predict_batch_endpoint():
    response = client.post(
        "/api/v1/predict/batch",
        json={"texts": ["Hello friend", "You won a lottery!"]}
    )
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 2
    assert "total_latency_ms" in data
