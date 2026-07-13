import yaml
import time
from pathlib import Path
from src.utils.logger import get_logger
from src.training.model_factory import ModelFactory
from src.training.trainer import Trainer
from src.training.cross_validation import CrossValidator
from src.training.metrics_logger import MetricsLogger

logger = get_logger(__name__)

class TrainingPipeline:
    """Orchestrates the entire machine learning model training process."""
    
    def __init__(self, config_path: str = "config/model_config.yaml"):
        self.config = self._load_config(config_path)
        
    def _load_config(self, config_path: str) -> dict:
        path = Path(config_path)
        if not path.exists():
            logger.warning(f"Model config not found at {config_path}. Using defaults.")
            return {
                "model": {"type": "naive_bayes", "params": {}},
                "cross_validation": {"enabled": True, "n_splits": 5},
                "paths": {"save_dir": "models", "model_name": "best_model.joblib"}
            }
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
            
    def run(self, X_train, y_train, X_test=None, y_test=None):
        """Executes the training pipeline."""
        logger.info("Starting Training Pipeline...")
        
        # 1. Initialize Model via Factory
        model_type = self.config["model"]["type"]
        model_params = self.config["model"].get("params", {})
        model = ModelFactory.create_model(model_type, **model_params)
        
        # 2. Cross Validation (Optional)
        cv_config = self.config.get("cross_validation", {})
        cv_metrics = {}
        if cv_config.get("enabled", False):
            cv = CrossValidator(n_splits=cv_config.get("n_splits", 5), 
                                random_state=cv_config.get("random_state", 42))
            cv_metrics = cv.evaluate(model, X_train, y_train)
            
        # 3. Train final model on full training set
        trainer = Trainer(model)
        t0 = time.time()
        trainer.train(X_train, y_train)
        training_time = time.time() - t0
        
        # 4. Evaluate on Test Set
        test_metrics = {}
        inference_time = None
        if X_test is not None and y_test is not None:
            t_inf = time.time()
            test_metrics = trainer.evaluate(X_test, y_test)
            inference_time = time.time() - t_inf
            
        # 5. Log Metrics
        metrics_logger = MetricsLogger()
        combined_metrics = {"test": test_metrics, "cv": cv_metrics}
        metrics_logger.log_metrics(model_type, combined_metrics, training_time, inference_time)
        
        # 6. Save Model
        save_dir = Path(self.config["paths"].get("save_dir", "models"))
        save_dir.mkdir(parents=True, exist_ok=True)
        model_path = save_dir / self.config["paths"].get("model_name", "best_model.joblib")
        trainer.save_model(str(model_path))
        
        logger.info("Training Pipeline completed successfully.")
        return model
