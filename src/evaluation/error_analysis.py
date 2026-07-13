import pandas as pd
import numpy as np
from pathlib import Path
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ErrorAnalyzer:
    """Analyzes and exports misclassified samples for debugging."""
    
    def __init__(self, output_dir: str = "reports/error_analysis"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def analyze(self, raw_texts: list, y_true: np.ndarray, y_pred: np.ndarray, y_proba: np.ndarray, model_name: str):
        """
        Identifies false positives and false negatives, computes confidences.
        """
        logger.info(f"Performing Error Analysis for {model_name}...")
        
        df = pd.DataFrame({
            "text": raw_texts,
            "true_label": y_true,
            "predicted_label": y_pred
        })
        
        if y_proba is not None:
            # y_proba is prob of positive class (1 = Spam)
            df["spam_probability"] = y_proba
            df["confidence"] = np.where(y_pred == 1, y_proba, 1 - y_proba)
        
        # False Positives: True=0, Pred=1
        fp_df = df[(df["true_label"] == 0) & (df["predicted_label"] == 1)]
        # False Negatives: True=1, Pred=0
        fn_df = df[(df["true_label"] == 1) & (df["predicted_label"] == 0)]
        
        # Sort by confidence if available, to see most confident errors
        if y_proba is not None:
            fp_df = fp_df.sort_values(by="confidence", ascending=False)
            fn_df = fn_df.sort_values(by="confidence", ascending=False)
            
        fp_path = self.output_dir / f"{model_name}_false_positives.csv"
        fn_path = self.output_dir / f"{model_name}_false_negatives.csv"
        
        fp_df.to_csv(fp_path, index=False)
        fn_df.to_csv(fn_path, index=False)
        
        logger.info(f"Error analysis complete. Exported {len(fp_df)} FPs and {len(fn_df)} FNs.")
        return {
            "false_positives_count": len(fp_df),
            "false_negatives_count": len(fn_df)
        }
