import json
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)

class PredictionLogger:
    """Logs individual predictions and latency metrics to a JSON Lines file."""
    
    def __init__(self, log_dir: str = "logs/predictions"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = self.log_dir / "predictions.jsonl"
        
    def log(self, text_length: int, latency_ms: float, result: dict, is_cached: bool = False):
        """
        Logs a successful prediction.
        """
        log_entry = {
            "text_length": text_length,
            "latency_ms": round(latency_ms, 2),
            "is_cached": is_cached,
            "prediction_label": result.get("prediction_label"),
            "spam_probability": result.get("spam_probability"),
            "confidence_score": result.get("confidence_score")
        }
        
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            logger.error(f"Failed to write prediction log: {e}")
            
    def log_error(self, text_length: int, error_msg: str):
        """Logs a failed prediction attempt."""
        log_entry = {
            "text_length": text_length,
            "error": error_msg,
            "status": "failed"
        }
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
        except Exception as e:
            logger.error(f"Failed to write error log: {e}")
