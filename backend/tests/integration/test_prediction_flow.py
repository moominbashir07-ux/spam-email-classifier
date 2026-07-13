from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_single_prediction():
    payload = {"text": "Congratulations! You've won a $1,000 gift card. Click here to claim your prize now!"}
    response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction_label" in data
    assert data["prediction_label"] in ["Spam", "Ham"]
    assert "confidence_score" in data
    assert "latency_ms" in data

def test_batch_prediction():
    payload = {
        "texts": [
            "Hey, are we still on for the meeting tomorrow at 10 AM?",
            "URGENT: Your account has been suspended. Please log in immediately to verify your identity."
        ]
    }
    response = client.post("/api/v1/predict/batch", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "results" in data
    assert len(data["results"]) == 2
    assert "total_latency_ms" in data
