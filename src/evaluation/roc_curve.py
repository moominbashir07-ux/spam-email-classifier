import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, auc
from pathlib import Path
from src.utils.logger import get_logger
from src.evaluation.exceptions import VisualizationError

logger = get_logger(__name__)

class ROCCurvePlotter:
    """Generates and saves Receiver Operating Characteristic (ROC) curves."""
    
    def __init__(self, save_dir: str = "reports/figures"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def plot(self, y_true, y_proba, model_name: str):
        """Plots the ROC curve for a single model."""
        try:
            fpr, tpr, _ = roc_curve(y_true, y_proba)
            roc_auc = auc(fpr, tpr)
            
            plt.figure(figsize=(7, 6))
            plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (area = {roc_auc:.3f})')
            plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
            plt.xlim([0.0, 1.0])
            plt.ylim([0.0, 1.05])
            plt.xlabel('False Positive Rate')
            plt.ylabel('True Positive Rate')
            plt.title(f'ROC Curve - {model_name}')
            plt.legend(loc="lower right")
            
            filepath = self.save_dir / f"roc_curve_{model_name.replace(' ', '_').lower()}.png"
            plt.tight_layout()
            plt.savefig(filepath)
            plt.close()
            logger.info(f"ROC curve saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to plot ROC curve for {model_name}: {e}")
            raise VisualizationError(f"ROC curve plot failed: {e}")

    def plot_comparison(self, models_data: dict):
        """
        Plots ROC curve comparison for multiple models.
        
        Args:
            models_data (dict): Dictionary mapping model_name to (y_true, y_proba)
        """
        try:
            plt.figure(figsize=(8, 7))
            for model_name, (y_true, y_proba) in models_data.items():
                fpr, tpr, _ = roc_curve(y_true, y_proba)
                roc_auc = auc(fpr, tpr)
                plt.plot(fpr, tpr, lw=2, label=f'{model_name} (AUC = {roc_auc:.3f})')

            plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
            plt.xlim([0.0, 1.0])
            plt.ylim([0.0, 1.05])
            plt.xlabel('False Positive Rate')
            plt.ylabel('True Positive Rate')
            plt.title('ROC Curve Comparison')
            plt.legend(loc="lower right")
            
            filepath = self.save_dir / "roc_curve_comparison.png"
            plt.tight_layout()
            plt.savefig(filepath)
            plt.close()
            logger.info(f"ROC curve comparison saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to plot ROC comparison: {e}")
            raise VisualizationError(f"ROC comparison plot failed: {e}")
