from pydantic import BaseModel
from typing import Dict, Any

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    vectorizer_loaded: bool
    memory_usage_mb: float
    uptime_seconds: float
    version: str

class MetricsResponse(BaseModel):
    prediction_count: int
    average_latency_ms: float
    cache_hit_ratio: float
    memory_usage_mb: float
    model_version: str
