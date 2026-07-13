import time
from sklearn.linear_model import LogisticRegression
from src.training.base_model import BaseModel
from src.utils.logger import get_logger

logger = get_logger(__name__)

class LogisticRegressionModel(BaseModel):
    """Logistic Regression implementation for text classification."""

    def __init__(self, penalty: str = 'l2', C: float = 1.0, solver: str = 'lbfgs', max_iter: int = 100, random_state: int = 42):
        super().__init__()
        self.model = LogisticRegression(
            penalty=penalty, 
            C=C, 
            solver=solver, 
            max_iter=max_iter, 
            random_state=random_state,
            n_jobs=-1
        )

    def fit(self, X, y):
        logger.info(f"Training Logistic Regression model (C={self.model.C}, solver={self.model.solver})...")
        t0 = time.time()
        self.model.fit(X, y)
        self.is_fitted = True
        logger.info(f"Logistic Regression trained in {time.time() - t0:.4f}s")
        return self

    def predict(self, X):
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction.")
        return self.model.predict(X)

    def predict_proba(self, X):
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction.")
        return self.model.predict_proba(X)
