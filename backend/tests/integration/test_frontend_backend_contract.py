from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_frontend_prediction_contract():
    payload = {"text": "Test email content"}
    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    
    # Contract: The frontend expects these exact keys
    expected_keys = {
        "prediction_label",
        "confidence_score",
        "spam_probability",
        "entropy_score",
        "latency_ms",
        "timestamp"
    }
    assert expected_keys.issubset(data.keys())
    assert isinstance(data["prediction_label"], str)
    assert isinstance(data["confidence_score"], float)
    assert isinstance(data["latency_ms"], float)

def test_middleware_headers_contract():
    response = client.get("/api/v1/health")
    assert "X-Request-ID" in response.headers
    assert "X-Correlation-ID" in response.headers
    assert response.headers["X-Content-Type-Options"] == "nosniff"
