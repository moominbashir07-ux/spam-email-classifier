from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BasePredictor(ABC):
    """Abstract base class for Prediction Engines."""
    
    @abstractmethod
    def predict(self, text: str) -> Dict[str, Any]:
        """Predicts the class of a single text string."""
        pass
        
    @abstractmethod
    def predict_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        """Predicts the classes of a batch of text strings."""
        pass
