import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ModelComparator:
    """Compares multiple models across predefined metrics and generates bar charts."""
    
    def __init__(self, output_dir: str = "reports/figures"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def compare(self, models_metrics: dict):
        """
        Takes a dictionary of {model_name: metrics_dict} and generates comparison artifacts.
        """
        logger.info("Comparing models...")
        df = pd.DataFrame.from_dict(models_metrics, orient='index')
        
        # Save tabular comparison
        csv_path = self.output_dir.parent / "model_comparison.csv"
        df.to_csv(csv_path)
        
        # Generate Bar Charts for key metrics
        metrics_to_plot = ["accuracy", "precision", "recall", "f1_score", "training_time", "inference_time"]
        
        for metric in metrics_to_plot:
            if metric in df.columns:
                self._plot_bar_chart(df, metric)
                
        logger.info(f"Model comparison saved to {csv_path} and figures generated.")
        return df

    def _plot_bar_chart(self, df: pd.DataFrame, metric: str):
        plt.figure(figsize=(8, 5))
        df[metric].sort_values().plot(kind='barh', color='teal')
        plt.title(f"Model Comparison - {metric.replace('_', ' ').title()}")
        plt.xlabel("Score / Time")
        plt.ylabel("Model")
        plt.tight_layout()
        filepath = self.output_dir / f"comparison_{metric}.png"
        plt.savefig(filepath)
        plt.close()
