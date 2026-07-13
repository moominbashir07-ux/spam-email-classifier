import time
from fastapi import APIRouter, Depends
from backend.schemas.prediction import PredictionRequest, PredictionResponse, BatchPredictionRequest, BatchPredictionResponse
from backend.services.prediction_service import PredictionService
from backend.dependencies import get_prediction_service
from backend.core.logging import logger

router = APIRouter(tags=["Prediction"])

@router.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest, service: PredictionService = Depends(get_prediction_service)):
    """
    Classify a single email text as Spam or Ham.
    """
    logger.info("Received prediction request.")
    return service.predict(request.text)

@router.post("/predict/batch", response_model=BatchPredictionResponse)
def predict_batch(request: BatchPredictionRequest, service: PredictionService = Depends(get_prediction_service)):
    """
    Classify a batch of email texts.
    """
    logger.info(f"Received batch prediction request for {len(request.texts)} items.")
    t0 = time.time()
    results = service.predict_batch(request.texts)
    total_latency = (time.time() - t0) * 1000
    
    return BatchPredictionResponse(
        results=results,
        total_latency_ms=total_latency,
        batch_size=len(request.texts)
    )
