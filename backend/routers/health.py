import time
from fastapi import APIRouter, Depends, Response, status
from backend.schemas.health import HealthResponse
from backend.services.model_service import ModelService
from backend.dependencies import get_model_service
from backend.utils.helpers import get_memory_usage_mb
from backend.config import settings

router = APIRouter(tags=["System"])
START_TIME = time.time()

@router.get("/health", response_model=HealthResponse)
def get_health(model_service: ModelService = Depends(get_model_service)):
    """
    Check the overall health status of the API and model.
    """
    is_loaded = model_service.is_loaded()
    
    return HealthResponse(
        status="healthy" if is_loaded else "degraded",
        model_loaded=model_service.model is not None,
        vectorizer_loaded=model_service.vectorizer is not None,
        memory_usage_mb=get_memory_usage_mb(),
        uptime_seconds=time.time() - START_TIME,
        version=settings.VERSION
    )

@router.get("/health/liveness")
def get_liveness():
    """
    Kubernetes Liveness Probe: Checks if the application is running.
    """
    return {"status": "alive"}

@router.get("/health/readiness")
def get_readiness(response: Response, model_service: ModelService = Depends(get_model_service)):
    """
    Kubernetes Readiness Probe: Checks if the application is ready to accept traffic.
    """
    if model_service.is_loaded():
        return {"status": "ready"}
    
    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "not_ready", "reason": "Model not loaded"}
