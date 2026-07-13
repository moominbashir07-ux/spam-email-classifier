import csv
from typing import List, Dict, Any
from pathlib import Path
from src.utils.logger import get_logger
from src.prediction.base_predictor import BasePredictor

logger = get_logger(__name__)

class BatchPredictor:
    """Handles batch predictions from lists or files."""
    
    def __init__(self, predictor: BasePredictor):
        self.predictor = predictor
        
    def predict_from_list(self, texts: List[str]) -> List[Dict[str, Any]]:
        """Predicts a batch directly from memory."""
        logger.info(f"Running batch prediction on {len(texts)} items.")
        return self.predictor.predict_batch(texts)
        
    def predict_from_csv(self, filepath: str, text_column: str = "text") -> List[Dict[str, Any]]:
        """Reads a CSV file, extracts text, and runs predictions."""
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"Batch file {filepath} not found.")
            
        texts = []
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                if text_column in row:
                    texts.append(row[text_column])
                else:
                    logger.warning(f"Row {i} missing text column '{text_column}'")
                    texts.append("")
                    
        results = self.predict_from_list(texts)
        return results
