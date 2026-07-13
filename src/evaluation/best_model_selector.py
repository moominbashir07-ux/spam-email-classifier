from typing import Tuple, Any
import pandas as pd
from src.utils.logger import get_logger

logger = get_logger(__name__)

class BestModelSelector:
    """Selects the best model based on predefined criteria."""
    
    @staticmethod
    def select(comparison_df: pd.DataFrame, primary_metric: str = "f1_score", tie_breaker_metric: str = "recall") -> Tuple[str, dict]:
        """
        Selects the best model.
        
        Args:
            comparison_df: DataFrame containing metrics for all evaluated models.
            primary_metric: Main metric to sort by (descending).
            tie_breaker_metric: Secondary metric to sort by (descending).
            
        Returns:
            Tuple of (best_model_name, best_model_metrics_dict)
        """
        logger.info(f"Selecting best model based on {primary_metric} (Tie-breaker: {tie_breaker_metric})...")
        
        if primary_metric not in comparison_df.columns:
            raise ValueError(f"Primary metric '{primary_metric}' not found in comparison data.")
            
        # Sort by primary, then tie breaker descending
        # Exception: if tie_breaker is time, ascending might be better, but assuming recall for now
        sorted_df = comparison_df.sort_values(by=[primary_metric, tie_breaker_metric], ascending=[False, False])
        
        best_model_name = sorted_df.index[0]
        best_metrics = sorted_df.iloc[0].to_dict()
        
        logger.info(f"Best model selected: {best_model_name} with {primary_metric}: {best_metrics.get(primary_metric, 0):.4f}")
        return best_model_name, best_metrics
