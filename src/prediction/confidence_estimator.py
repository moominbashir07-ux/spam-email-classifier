import math
from typing import Dict, Any

class ConfidenceEstimator:
    """Estimates confidence, entropy, and assigns threshold-based labels."""
    
    @staticmethod
    def estimate(probability: float, threshold: float = 0.5) -> Dict[str, Any]:
        """
        Calculates confidence metrics based on the predicted probability.
        
        Args:
            probability (float): The predicted probability of the positive class (Spam).
            threshold (float): The decision threshold.
            
        Returns:
            dict: Contains label, probability, confidence, entropy, and threshold.
        """
        label = "Spam" if probability >= threshold else "Ham"
        
        # Confidence scaled 0.0 to 1.0 (distance from 0.5 decision boundary)
        # 0.5 -> 0.0 confidence, 1.0 -> 1.0 confidence, 0.0 -> 1.0 confidence
        confidence = abs(probability - 0.5) * 2.0
        
        # Shannon Entropy calculation: H = -p log2(p) - (1-p) log2(1-p)
        # Constrain p to avoid log(0)
        p = max(min(probability, 0.99999), 0.00001)
        entropy = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
        
        return {
            "prediction_label": label,
            "spam_probability": float(probability),
            "confidence_score": float(confidence),
            "entropy_score": float(entropy),
            "threshold_used": float(threshold)
        }
