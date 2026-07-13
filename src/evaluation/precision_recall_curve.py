import matplotlib.pyplot as plt
from sklearn.metrics import precision_recall_curve, average_precision_score
from pathlib import Path
from src.utils.logger import get_logger
from src.evaluation.exceptions import VisualizationError

logger = get_logger(__name__)

class PrecisionRecallCurvePlotter:
    """Generates and saves Precision-Recall curves."""
    
    def __init__(self, save_dir: str = "reports/figures"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def plot(self, y_true, y_proba, model_name: str):
        """Plots the Precision-Recall curve for a single model."""
        try:
            precision, recall, _ = precision_recall_curve(y_true, y_proba)
            ap = average_precision_score(y_true, y_proba)
            
            plt.figure(figsize=(7, 6))
            plt.plot(recall, precision, color='blue', lw=2, label=f'PR curve (AP = {ap:.3f})')
            plt.xlim([0.0, 1.0])
            plt.ylim([0.0, 1.05])
            plt.xlabel('Recall')
            plt.ylabel('Precision')
            plt.title(f'Precision-Recall Curve - {model_name}')
            plt.legend(loc="lower left")
            
            filepath = self.save_dir / f"pr_curve_{model_name.replace(' ', '_').lower()}.png"
            plt.tight_layout()
            plt.savefig(filepath)
            plt.close()
            logger.info(f"PR curve saved to {filepath}")
        except Exception as e:
            logger.error(f"Failed to plot PR curve for {model_name}: {e}")
            raise VisualizationError(f"PR curve plot failed: {e}")
