import numpy as np
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, average_precision_score, matthews_corrcoef,
    balanced_accuracy_score, cohen_kappa_score
)
from src.utils.logger import get_logger
from src.evaluation.exceptions import MetricCalculationError

logger = get_logger(__name__)

class MetricsCalculator:
    """Calculates a comprehensive suite of classification metrics."""
    
    @staticmethod
    def calculate_all(y_true: np.ndarray, y_pred: np.ndarray, y_proba: np.ndarray = None) -> dict:
        """
        Calculates all standard classification metrics.
        
        Args:
            y_true (np.ndarray): Ground truth labels.
            y_pred (np.ndarray): Predicted labels.
            y_proba (np.ndarray, optional): Predicted probabilities for positive class.
            
        Returns:
            dict: Dictionary containing calculated metrics.
        """
        try:
            metrics = {
                "accuracy": float(accuracy_score(y_true, y_pred)),
                "precision": float(precision_score(y_true, y_pred, average='binary', zero_division=0)),
                "recall": float(recall_score(y_true, y_pred, average='binary', zero_division=0)),
                "f1_score": float(f1_score(y_true, y_pred, average='binary', zero_division=0)),
                "mcc": float(matthews_corrcoef(y_true, y_pred)),
                "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
                "cohen_kappa": float(cohen_kappa_score(y_true, y_pred))
            }
            
            if y_proba is not None:
                metrics["roc_auc"] = float(roc_auc_score(y_true, y_proba))
                metrics["pr_auc"] = float(average_precision_score(y_true, y_proba))
                
            logger.info(f"Successfully calculated {len(metrics)} metrics.")
            return metrics
        except Exception as e:
            logger.error(f"Error calculating metrics: {e}")
            raise MetricCalculationError(f"Metric calculation failed: {e}")
