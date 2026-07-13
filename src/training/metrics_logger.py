import json
import os
from pathlib import Path
from typing import Dict, Any
from src.utils.logger import get_logger

logger = get_logger(__name__)

class MetricsLogger:
    """Logs evaluation and cross-validation metrics to a JSON file."""
    
    def __init__(self, log_dir: str = "reports"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.filepath = self.log_dir / "training_metrics.json"

    def log_metrics(self, model_name: str, metrics: Dict[str, Any], training_time: float, inference_time: float = None):
        """Appends a new metrics entry to the JSON report."""
        entry = {
            "model_type": model_name,
            "training_time_seconds": training_time,
            "inference_time_seconds": inference_time,
            "metrics": metrics
        }
        
        all_metrics = []
        if self.filepath.exists():
            try:
                with open(self.filepath, 'r', encoding='utf-8') as f:
                    all_metrics = json.load(f)
            except json.JSONDecodeError:
                logger.warning(f"Failed to parse existing JSON in {self.filepath}. Starting fresh.")
                
        all_metrics.append(entry)
        
        with open(self.filepath, 'w', encoding='utf-8') as f:
            json.dump(all_metrics, f, indent=4)
            
        logger.info(f"Metrics successfully logged to {self.filepath}")
