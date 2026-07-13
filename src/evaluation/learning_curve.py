import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import learning_curve
from pathlib import Path
from src.utils.logger import get_logger
from src.evaluation.exceptions import VisualizationError

logger = get_logger(__name__)

class LearningCurvePlotter:
    """Generates learning curves to diagnose bias and variance."""
    
    def __init__(self, save_dir: str = "reports/figures"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def plot(self, estimator, X, y, model_name: str, cv=5, n_jobs=-1):
        """Plots the learning curve."""
        try:
            train_sizes, train_scores, test_scores = learning_curve(
                estimator, X, y, cv=cv, n_jobs=n_jobs, 
                train_sizes=np.linspace(0.1, 1.0, 5),
                scoring='f1'
            )
            
            train_scores_mean = np.mean(train_scores, axis=1)
            train_scores_std = np.std(train_scores, axis=1)
            test_scores_mean = np.mean(test_scores, axis=1)
            test_scores_std = np.std(test_scores, axis=1)
            
            plt.figure(figsize=(8, 6))
            plt.fill_between(train_sizes, train_scores_mean - train_scores_std,
                             train_scores_mean + train_scores_std, alpha=0.1, color="r")
            plt.fill_between(train_sizes, test_scores_mean - test_scores_std,
                             test_scores_mean + test_scores_std, alpha=0.1, color="g")
            plt.plot(train_sizes, train_scores_mean, 'o-', color="r", label="Training score (F1)")
            plt.plot(train_sizes, test_scores_mean, 'o-', color="g", label="Cross-validation score (F1)")
            
            plt.title(f'Learning Curve - {model_name}')
            plt.xlabel('Training examples')
            plt.ylabel('F1 Score')
            plt.legend(loc="best")
            
            filepath = self.save_dir / f"learning_curve_{model_name.replace(' ', '_').lower()}.png"
            plt.tight_layout()
            plt.savefig(filepath)
            plt.close()
            logger.info(f"Learning curve saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to plot learning curve for {model_name}: {e}")
            raise VisualizationError(f"Learning curve plot failed: {e}")
