from fastapi import APIRouter, Depends
from backend.schemas.health import MetricsResponse
from backend.services.prediction_service import PredictionService
from backend.services.cache_service import CacheService
from backend.dependencies import get_prediction_service, get_cache_service
from backend.utils.helpers import get_memory_usage_mb

router = APIRouter(tags=["System"])

@router.get("/metrics", response_model=MetricsResponse)
def get_metrics(
    prediction_service: PredictionService = Depends(get_prediction_service),
    cache_service: CacheService = Depends(get_cache_service)
):
    """
    Retrieve operational metrics of the prediction engine.
    """
    return MetricsResponse(
        prediction_count=prediction_service.prediction_count,
        average_latency_ms=prediction_service.get_average_latency(),
        cache_hit_ratio=cache_service.get_hit_ratio(),
        memory_usage_mb=get_memory_usage_mb(),
        model_version="1.0.0" # Mock for now
    )
