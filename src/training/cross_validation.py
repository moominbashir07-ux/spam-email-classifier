import time
import numpy as np
from sklearn.model_selection import StratifiedKFold
from src.utils.logger import get_logger
import copy

logger = get_logger(__name__)

class CrossValidator:
    """Performs Stratified K-Fold Cross Validation on the dataset."""
    
    def __init__(self, n_splits: int = 5, random_state: int = 42, shuffle: bool = True):
        self.n_splits = n_splits
        self.random_state = random_state
        self.shuffle = shuffle
        self.cv = StratifiedKFold(n_splits=self.n_splits, shuffle=self.shuffle, random_state=self.random_state)

    def evaluate(self, model, X, y):
        """Runs Cross Validation and returns aggregated metrics."""
        logger.info(f"Starting {self.n_splits}-fold Stratified Cross-Validation.")
        
        metrics = {"accuracy": [], "precision": [], "recall": [], "f1_score": []}
        fold = 1
        
        t0 = time.time()
        for train_idx, val_idx in self.cv.split(X, y):
            logger.info(f"Processing Fold {fold}/{self.n_splits}...")
            
            # Sparse matrix compatible slicing
            X_train, X_val = X[train_idx], X[val_idx]
            y_train, y_val = y[train_idx], y[val_idx]
            
            # Deepcopy to avoid fitting the same model instance consecutively without reset
            fold_model = copy.deepcopy(model)
            fold_model.fit(X_train, y_train)
            
            fold_metrics = fold_model.evaluate(X_val, y_val)
            for k, v in fold_metrics.items():
                metrics[k].append(v)
            
            fold += 1
            
        duration = time.time() - t0
        
        avg_metrics = {k: float(np.mean(v)) for k, v in metrics.items()}
        std_metrics = {f"{k}_std": float(np.std(v)) for k, v in metrics.items()}
        
        logger.info(f"Cross-Validation completed in {duration:.4f}s.")
        logger.info(f"CV Avg Metrics: {avg_metrics}")
        
        return {**avg_metrics, **std_metrics}
