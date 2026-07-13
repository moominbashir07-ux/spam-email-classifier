import time
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV
from src.utils.logger import get_logger
from src.evaluation.exceptions import HyperparameterOptimizationError

logger = get_logger(__name__)

class HyperparameterOptimizer:
    """Performs Hyperparameter Optimization using Grid or Randomized Search."""
    
    def __init__(self, method: str = "grid", cv: int = 5, n_iter: int = 10, scoring: str = "f1", n_jobs: int = -1, random_state: int = 42):
        self.method = method
        self.cv = cv
        self.n_iter = n_iter
        self.scoring = scoring
        self.n_jobs = n_jobs
        self.random_state = random_state

    def optimize(self, model, param_space: dict, X, y):
        """
        Runs the optimizer.
        """
        logger.info(f"Starting Hyperparameter Optimization ({self.method}) for {model.__class__.__name__}")
        t0 = time.time()
        
        try:
            if self.method == "grid":
                search = GridSearchCV(
                    estimator=model,
                    param_grid=param_space,
                    cv=self.cv,
                    scoring=self.scoring,
                    n_jobs=self.n_jobs,
                    verbose=1
                )
            elif self.method == "randomized":
                search = RandomizedSearchCV(
                    estimator=model,
                    param_distributions=param_space,
                    n_iter=self.n_iter,
                    cv=self.cv,
                    scoring=self.scoring,
                    n_jobs=self.n_jobs,
                    random_state=self.random_state,
                    verbose=1
                )
            else:
                raise ValueError(f"Unknown optimization method: {self.method}")
                
            search.fit(X, y)
            duration = time.time() - t0
            logger.info(f"Optimization completed in {duration:.2f}s.")
            logger.info(f"Best parameters: {search.best_params_}")
            logger.info(f"Best score ({self.scoring}): {search.best_score_:.4f}")
            
            return search.best_estimator_, search.best_params_, search.best_score_
            
        except Exception as e:
            logger.error(f"Hyperparameter optimization failed: {e}")
            raise HyperparameterOptimizationError(f"Optimization failed: {e}")
