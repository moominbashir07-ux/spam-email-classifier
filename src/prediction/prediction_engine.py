import time
from typing import Dict, Any, List
from src.utils.logger import get_logger
from src.prediction.base_predictor import BasePredictor
from src.prediction.confidence_estimator import ConfidenceEstimator

logger = get_logger(__name__)

class PredictionEngine(BasePredictor):
    """Core prediction logic execution."""
    
    def __init__(self, model, vectorizer, preprocessor=None, threshold: float = 0.5):
        """
        Initializes the engine with injected dependencies.
        
        Args:
            model: Fitted machine learning model with `predict_proba`.
            vectorizer: Fitted vectorizer (e.g., TfidfVectorizer).
            preprocessor: Optional text preprocessing pipeline.
            threshold: Probability threshold for Spam classification.
        """
        if not hasattr(model, "predict_proba"):
            raise ValueError("Model must support predict_proba() for confidence estimation.")
            
        self.model = model
        self.vectorizer = vectorizer
        self.preprocessor = preprocessor
        self.threshold = threshold

    def predict(self, text: str) -> Dict[str, Any]:
        """Runs the actual transformation and inference for a single string."""
        # 1. Preprocessing (Optional)
        processed_text = text
        if self.preprocessor:
            # Assuming preprocessor has a clean or process method
            if hasattr(self.preprocessor, "transform"):
                processed_text = self.preprocessor.transform([text])[0]
            elif callable(self.preprocessor):
                processed_text = self.preprocessor(text)
                
        # 2. Vectorization
        features = self.vectorizer.transform([processed_text])
        
        # 3. Model Inference (Probabilities)
        # Class 1 is assumed to be 'Spam', Class 0 'Ham'
        proba = self.model.predict_proba(features)[0]
        spam_prob = float(proba[1]) if len(proba) > 1 else float(proba[0])
        
        # 4. Confidence Estimation
        result = ConfidenceEstimator.estimate(spam_prob, self.threshold)
        return result

    def predict_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        """Runs inference on a batch of texts."""
        processed_texts = texts
        if self.preprocessor:
            if hasattr(self.preprocessor, "transform"):
                processed_texts = self.preprocessor.transform(texts)
            elif callable(self.preprocessor):
                processed_texts = [self.preprocessor(t) for t in texts]
                
        features = self.vectorizer.transform(processed_texts)
        probas = self.model.predict_proba(features)
        
        results = []
        for proba in probas:
            spam_prob = float(proba[1]) if len(proba) > 1 else float(proba[0])
            results.append(ConfidenceEstimator.estimate(spam_prob, self.threshold))
            
        return results
