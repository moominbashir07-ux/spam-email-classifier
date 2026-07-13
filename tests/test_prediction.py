import pytest
import numpy as np
from src.prediction.exceptions import ValidationError
from src.prediction.input_validator import InputValidator
from src.prediction.confidence_estimator import ConfidenceEstimator
from src.prediction.prediction_cache import PredictionCache
from src.prediction.prediction_engine import PredictionEngine

# --- Mock Classes for Testing ---
class MockModel:
    def predict_proba(self, X):
        # Return probability array where class 1 is prob 0.8
        return np.array([[0.2, 0.8] for _ in range(X.shape[0])])

class MockVectorizer:
    def transform(self, texts):
        return np.zeros((len(texts), 10)) # Mock feature matrix

def test_input_validator_valid():
    assert InputValidator.validate("Hello world") == "Hello world"

def test_input_validator_empty():
    with pytest.raises(ValidationError):
        InputValidator.validate("   ")

def test_input_validator_sqli():
    with pytest.raises(ValidationError):
        InputValidator.validate("DROP TABLE users;")

def test_confidence_estimator():
    result = ConfidenceEstimator.estimate(0.8, threshold=0.5)
    assert result["prediction_label"] == "Spam"
    assert result["spam_probability"] == 0.8
    assert result["confidence_score"] == pytest.approx(0.6) # |0.8 - 0.5| * 2 = 0.6
    assert result["entropy_score"] > 0.0

def test_prediction_cache():
    cache = PredictionCache(capacity=2)
    cache.set("msg1", {"label": "Spam"})
    cache.set("msg2", {"label": "Ham"})
    assert cache.get("msg1") == {"label": "Spam"}
    
    # Eviction test
    cache.set("msg3", {"label": "Spam"})
    assert cache.get("msg2") is None # msg2 should be evicted (msg1 was recently accessed)

def test_prediction_engine():
    engine = PredictionEngine(model=MockModel(), vectorizer=MockVectorizer(), threshold=0.5)
    result = engine.predict("Buy viagra now")
    
    assert result["prediction_label"] == "Spam"
    assert result["spam_probability"] == 0.8

def test_prediction_engine_batch():
    engine = PredictionEngine(model=MockModel(), vectorizer=MockVectorizer(), threshold=0.5)
    results = engine.predict_batch(["msg1", "msg2"])
    
    assert len(results) == 2
    assert results[0]["prediction_label"] == "Spam"
