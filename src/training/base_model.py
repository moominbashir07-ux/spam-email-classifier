from abc import ABC, abstractmethod
from typing import Any
import joblib
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from src.utils.logger import get_logger

logger = get_logger(__name__)

class BaseModel(ABC):
    """Abstract base class for all machine learning models in the pipeline."""
    
    def __init__(self):
        self.model: Any = None
        self.is_fitted: bool = False

    @abstractmethod
    def fit(self, X, y):
        """Trains the model on the provided data."""
        pass

    @abstractmethod
    def predict(self, X):
        """Predicts class labels for samples in X."""
        pass

    @abstractmethod
    def predict_proba(self, X):
        """Predicts class probabilities for samples in X."""
        pass

    def evaluate(self, X_test, y_test) -> dict:
        """Evaluates the model and returns performance metrics."""
        if not self.is_fitted:
            raise ValueError("Model must be fitted before evaluation.")
        
        y_pred = self.predict(X_test)
        metrics = {
            "accuracy": float(accuracy_score(y_test, y_pred)),
            "precision": float(precision_score(y_test, y_pred, average='weighted', zero_division=0)),
            "recall": float(recall_score(y_test, y_pred, average='weighted', zero_division=0)),
            "f1_score": float(f1_score(y_test, y_pred, average='weighted', zero_division=0))
        }
        logger.info(f"Evaluation metrics: {metrics}")
        return metrics

    def save(self, filepath: str):
        """Serializes the fitted model to disk."""
        if not self.is_fitted:
            raise ValueError("Cannot save an unfitted model.")
        try:
            joblib.dump(self.model, filepath)
            logger.info(f"Model successfully saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving model: {e}")
            raise

    def load(self, filepath: str):
        """Loads a serialized model from disk."""
        try:
            self.model = joblib.load(filepath)
            self.is_fitted = True
            logger.info(f"Model successfully loaded from {filepath}")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
