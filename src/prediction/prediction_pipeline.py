import yaml
import time
from typing import Dict, Any, List
from pathlib import Path

from src.utils.logger import get_logger
from src.prediction.exceptions import ValidationError, ModelLoadError
from src.prediction.input_validator import InputValidator
from src.prediction.prediction_cache import PredictionCache
from src.prediction.prediction_logger import PredictionLogger
from src.prediction.model_loader import ModelLoader
from src.prediction.prediction_engine import PredictionEngine

logger = get_logger(__name__)

class PredictionPipeline:
    """
    Orchestrates the entire prediction lifecycle:
    Input -> Validation -> Cache Check -> Preprocessing -> Vectorization -> Inference -> Output
    """
    
    def __init__(self, config_path: str = "config/prediction.yaml", model=None, vectorizer=None, preprocessor=None):
        self.config = self._load_config(config_path)
        
        # Load artifacts if not explicitly injected
        try:
            self.model = model or ModelLoader.load_artifact(self.config.get("model_path", "models/best_model.joblib"))
            self.vectorizer = vectorizer or ModelLoader.load_artifact(self.config.get("vectorizer_path", "models/vectorizer.joblib"))
        except ModelLoadError as e:
            logger.warning(f"Could not load physical artifacts, assuming mock/test environment: {e}")
            self.model = model
            self.vectorizer = vectorizer
            
        self.preprocessor = preprocessor
        self.threshold = self.config.get("threshold", 0.5)
        
        # Internal subsystems
        self.engine = PredictionEngine(self.model, self.vectorizer, self.preprocessor, self.threshold) if self.model and self.vectorizer else None
        self.cache = PredictionCache(capacity=self.config.get("cache_capacity", 5000))
        self.use_cache = self.config.get("enable_caching", True)
        self.p_logger = PredictionLogger()

    def _load_config(self, config_path: str) -> dict:
        path = Path(config_path)
        if not path.exists():
            logger.warning(f"Prediction config not found at {config_path}. Using defaults.")
            return {"threshold": 0.5, "enable_caching": True, "cache_capacity": 1000}
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            return data.get("prediction", {}) if data else {}

    def predict(self, text: str) -> Dict[str, Any]:
        """Executes a single prediction workflow."""
        t0 = time.time()
        text_length = len(str(text)) if text else 0
        
        try:
            # 1. Validation
            valid_text = InputValidator.validate(text)
            
            # 2. Cache Check
            if self.use_cache:
                cached_result = self.cache.get(valid_text)
                if cached_result:
                    latency = (time.time() - t0) * 1000
                    self.p_logger.log(text_length, latency, cached_result, is_cached=True)
                    return cached_result
                    
            # 3. Engine Inference
            if not self.engine:
                raise RuntimeError("PredictionEngine is not initialized properly (missing model or vectorizer).")
                
            result = self.engine.predict(valid_text)
            
            # 4. Update Cache & Log
            if self.use_cache:
                self.cache.set(valid_text, result)
                
            latency = (time.time() - t0) * 1000
            self.p_logger.log(text_length, latency, result, is_cached=False)
            return result
            
        except ValidationError as e:
            self.p_logger.log_error(text_length, str(e))
            raise
        except Exception as e:
            self.p_logger.log_error(text_length, f"System error: {str(e)}")
            raise

    def predict_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        """Executes a batch prediction workflow, bypassing cache for throughput."""
        # Validation
        valid_texts = []
        for i, t in enumerate(texts):
            try:
                valid_texts.append(InputValidator.validate(t))
            except ValidationError as e:
                logger.warning(f"Validation failed for index {i}: {e}. Replacing with empty string.")
                valid_texts.append("") # Neutral string
                
        if not self.engine:
            raise RuntimeError("PredictionEngine is not initialized properly.")
            
        t0 = time.time()
        results = self.engine.predict_batch(valid_texts)
        latency = (time.time() - t0) * 1000
        
        # Log aggregated batch stats
        logger.info(f"Batch prediction completed. {len(texts)} items in {latency:.2f}ms.")
        return results
