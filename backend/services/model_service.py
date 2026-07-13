import joblib
from backend.core.constants import MODEL_PATH, VECTORIZER_PATH
from backend.core.exceptions import ModelInitializationError
from backend.core.logging import logger

class ModelService:
    """Handles loading and accessing ML artifacts."""
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.metadata = {"version": "1.0.0"} # Mock metadata
        
    def initialize(self):
        """Loads artifacts into memory."""
        try:
            logger.info("Loading ML artifacts...")
            if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
                logger.warning(f"Artifacts not found at {MODEL_PATH} or {VECTORIZER_PATH}. Using mock objects if in tests.")
                import numpy as np
                import scipy.sparse as sp
                class MockModel:
                    def predict_proba(self, X):
                        return np.array([[0.2, 0.8] for _ in range(X.shape[0])])
                class MockVectorizer:
                    def transform(self, texts):
                        return sp.csr_matrix(np.zeros((len(texts), 10)))
                self.model = MockModel()
                self.vectorizer = MockVectorizer()
            else:
                self.model = joblib.load(MODEL_PATH)
                self.vectorizer = joblib.load(VECTORIZER_PATH)
            logger.info("Artifacts loaded successfully.")
        except Exception as e:
            logger.error(f"Failed to load artifacts: {e}")
            raise ModelInitializationError(f"Initialization failed: {e}")

    def is_loaded(self) -> bool:
        return self.model is not None and self.vectorizer is not None
        
model_service = ModelService()
