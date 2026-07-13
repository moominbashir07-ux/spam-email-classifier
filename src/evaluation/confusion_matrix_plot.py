import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
from pathlib import Path
from src.utils.logger import get_logger
from src.evaluation.exceptions import VisualizationError

logger = get_logger(__name__)

class ConfusionMatrixPlotter:
    """Generates and saves confusion matrix heatmaps."""
    
    def __init__(self, save_dir: str = "reports/figures"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def plot(self, y_true, y_pred, model_name: str, normalize: bool = False):
        """
        Plots the confusion matrix.
        
        Args:
            y_true: True labels.
            y_pred: Predicted labels.
            model_name: Name of the model for the title and filename.
            normalize: Whether to normalize the matrix.
        """
        try:
            cm = confusion_matrix(y_true, y_pred, normalize='true' if normalize else None)
            plt.figure(figsize=(6, 5))
            sns.heatmap(cm, annot=True, fmt='.2f' if normalize else 'd', cmap='Blues',
                        xticklabels=['Ham', 'Spam'], yticklabels=['Ham', 'Spam'])
            
            title = f"Confusion Matrix - {model_name}" + (" (Normalized)" if normalize else "")
            plt.title(title)
            plt.ylabel('True Label')
            plt.xlabel('Predicted Label')
            
            filename = f"confusion_matrix_{model_name.replace(' ', '_').lower()}"
            filename += "_norm.png" if normalize else ".png"
            filepath = self.save_dir / filename
            
            plt.tight_layout()
            plt.savefig(filepath)
            plt.close()
            logger.info(f"Confusion matrix saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to plot confusion matrix for {model_name}: {e}")
            raise VisualizationError(f"Confusion matrix plot failed: {e}")
