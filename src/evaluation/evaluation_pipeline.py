import yaml
import time
from pathlib import Path
from src.utils.logger import get_logger
from src.evaluation.metrics import MetricsCalculator
from src.evaluation.confusion_matrix_plot import ConfusionMatrixPlotter
from src.evaluation.roc_curve import ROCCurvePlotter
from src.evaluation.precision_recall_curve import PrecisionRecallCurvePlotter
from src.evaluation.learning_curve import LearningCurvePlotter
from src.evaluation.error_analysis import ErrorAnalyzer
from src.evaluation.classification_report import ClassificationReporter

logger = get_logger(__name__)

class EvaluationPipeline:
    """Orchestrates model evaluation, metrics generation, and visualizations."""
    
    def __init__(self, config_path: str = "config/evaluation.yaml"):
        self.config = self._load_config(config_path)

    def _load_config(self, config_path: str) -> dict:
        path = Path(config_path)
        if not path.exists():
            logger.warning(f"Config {config_path} not found. Using defaults.")
            return {"visualizations": {"confusion_matrix": True, "roc_curve": True}}
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def evaluate_model(self, model, X_test, y_test, model_name: str, raw_texts: list = None):
        """Runs the full evaluation suite on a single model."""
        logger.info(f"Starting evaluation pipeline for {model_name}...")
        
        t0 = time.time()
        y_pred = model.predict(X_test)
        inference_time = time.time() - t0
        
        y_proba = None
        try:
            # Assumes binary classification, positive class at index 1
            y_proba = model.predict_proba(X_test)[:, 1]
        except (NotImplementedError, AttributeError):
            logger.warning(f"Model {model_name} does not support predict_proba. ROC/PR curves will be skipped.")

        # 1. Calculate Metrics
        metrics = MetricsCalculator.calculate_all(y_test, y_pred, y_proba)
        metrics["inference_time"] = inference_time
        
        # 2. Classification Report
        cls_report = ClassificationReporter.generate(y_test, y_pred)
        logger.info(f"Classification Report for {model_name}:\n{cls_report}")
        
        # 3. Visualizations
        vis_config = self.config.get("visualizations", {})
        if vis_config.get("confusion_matrix", True):
            cm_plotter = ConfusionMatrixPlotter()
            cm_plotter.plot(y_test, y_pred, model_name, normalize=False)
            cm_plotter.plot(y_test, y_pred, model_name, normalize=True)
            
        if y_proba is not None:
            if vis_config.get("roc_curve", True):
                ROCCurvePlotter().plot(y_test, y_proba, model_name)
            if vis_config.get("pr_curve", True):
                PrecisionRecallCurvePlotter().plot(y_test, y_proba, model_name)
                
        # 4. Error Analysis
        if raw_texts is not None and len(raw_texts) == len(y_test):
            analyzer = ErrorAnalyzer()
            analyzer.analyze(raw_texts, y_test, y_pred, y_proba, model_name)
            
        logger.info(f"Evaluation completed for {model_name}")
        return metrics
