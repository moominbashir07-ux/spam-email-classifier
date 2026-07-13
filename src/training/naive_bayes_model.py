import time
from sklearn.naive_bayes import MultinomialNB
from src.training.base_model import BaseModel
from src.utils.logger import get_logger

logger = get_logger(__name__)

class NaiveBayesModel(BaseModel):
    """Multinomial Naive Bayes implementation for text classification."""

    def __init__(self, alpha: float = 1.0, fit_prior: bool = True, class_prior=None):
        super().__init__()
        self.model = MultinomialNB(alpha=alpha, fit_prior=fit_prior, class_prior=class_prior)

    def fit(self, X, y):
        logger.info("Training Naive Bayes model...")
        t0 = time.time()
        self.model.fit(X, y)
        self.is_fitted = True
        logger.info(f"Naive Bayes trained in {time.time() - t0:.4f}s")
        return self

    def predict(self, X):
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction.")
        return self.model.predict(X)

    def predict_proba(self, X):
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction.")
        return self.model.predict_proba(X)
