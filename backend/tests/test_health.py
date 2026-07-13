from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] in ["healthy", "degraded"]
    assert "model_loaded" in data
    assert "memory_usage_mb" in data

def test_metrics_endpoint():
    # Make a prediction first to populate metrics
    client.post("/api/v1/predict", json={"text": "Hello"})
    
    response = client.get("/api/v1/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "prediction_count" in data
    assert data["prediction_count"] >= 1
    assert "average_latency_ms" in data
    assert "cache_hit_ratio" in data
