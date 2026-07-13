from pydantic import BaseModel, Field, constr
from typing import List

class PredictionRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=50000, description="The email text to classify.")

class PredictionResponse(BaseModel):
    prediction_label: str
    confidence_score: float
    spam_probability: float
    entropy_score: float
    latency_ms: float
    timestamp: str

class BatchPredictionRequest(BaseModel):
    texts: List[str] = Field(..., min_length=1, max_length=1000, description="List of texts to classify.")

class BatchPredictionResponse(BaseModel):
    results: List[PredictionResponse]
    total_latency_ms: float
    batch_size: int
