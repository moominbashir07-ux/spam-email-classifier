from backend.services.model_service import model_service
from backend.services.cache_service import cache_service
from backend.services.prediction_service import PredictionService
from backend.config import settings

# Initialize a singleton PredictionService
prediction_service_instance = PredictionService(
    model_service=model_service,
    cache_service=cache_service,
    threshold=settings.THRESHOLD
)

def get_prediction_service() -> PredictionService:
    return prediction_service_instance

def get_model_service():
    return model_service

def get_cache_service():
    return cache_service
