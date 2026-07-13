import time
from sklearn.feature_selection import SelectKBest, chi2, mutual_info_classif, VarianceThreshold
from src.features.exceptions import FeatureSelectionError
from src.utils.logger import get_logger

logger = get_logger(__name__)

class FeatureSelector:
    """Selects best features using statistical tests."""
    def __init__(self, method: str = 'chi2', k: int = 1000):
        self.method = method
        self.k = k
        self.selector = None

    def fit(self, X, y):
        """Fits the feature selector on data X and target y."""
        t0 = time.time()
        if self.method == 'chi2':
            # Chi-square: Good for non-negative features like BoW or TF-IDF
            self.selector = SelectKBest(score_func=chi2, k=self.k)
        elif self.method == 'mutual_info':
            # Mutual Info: Good for capturing non-linear dependencies
            self.selector = SelectKBest(score_func=mutual_info_classif, k=self.k)
        elif self.method == 'variance':
            # VarianceThreshold: Removes all low-variance features
            self.selector = VarianceThreshold()
        else:
            raise FeatureSelectionError(f"Unsupported selection method: {self.method}")
        
        try:
            self.selector.fit(X, y)
        except Exception as e:
            raise FeatureSelectionError(f"Feature selection fit failed: {e}")
            
        logger.info(f"Feature selection ({self.method}) fitted in {time.time()-t0:.4f}s")
        return self

    def transform(self, X):
        """Reduces X to the selected features."""
        if self.selector is None:
            raise FeatureSelectionError("Selector must be fitted first.")
        
        t0 = time.time()
        X_new = self.selector.transform(X)
        logger.info(f"Features reduced from {X.shape[1]} to {X_new.shape[1]} in {time.time()-t0:.4f}s")
        return X_new

    def fit_transform(self, X, y):
        """Fits the selector and transforms X."""
        self.fit(X, y)
        return self.transform(X)
