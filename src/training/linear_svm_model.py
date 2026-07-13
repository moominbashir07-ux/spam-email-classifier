import time
from sklearn.svm import LinearSVC
from src.training.base_model import BaseModel
from src.utils.logger import get_logger

logger = get_logger(__name__)

class LinearSVMModel(BaseModel):
    """
    Linear SVM implementation. 
    Preferred over kernel SVM for high-dimensional sparse text data (TF-IDF) 
    due to O(N) training complexity compared to O(N^2) or O(N^3) for kernel SVMs.
    """

    def __init__(self, penalty: str = 'l2', loss: str = 'squared_hinge', C: float = 1.0, 
                 class_weight=None, max_iter: int = 1000, random_state: int = 42):
        super().__init__()
        self.model = LinearSVC(
            penalty=penalty,
            loss=loss,
            C=C,
            class_weight=class_weight,
            max_iter=max_iter,
            random_state=random_state,
            dual=False # Recommended when n_samples > n_features, but for text usually n_features is large.
                       # Assuming liblinear is used, dual=False often works well.
        )

    def fit(self, X, y):
        logger.info(f"Training Linear SVM model (C={self.model.C})...")
        t0 = time.time()
        self.model.fit(X, y)
        self.is_fitted = True
        logger.info(f"Linear SVM trained in {time.time() - t0:.4f}s")
        return self

    def predict(self, X):
        if not self.is_fitted:
            raise ValueError("Model must be fitted before prediction.")
        return self.model.predict(X)

    def predict_proba(self, X):
        """LinearSVC does not natively support predict_proba."""
        logger.warning("predict_proba is not directly supported by LinearSVC. Use decision_function or CalibratedClassifierCV instead.")
        raise NotImplementedError("LinearSVC does not support probability estimates.")
