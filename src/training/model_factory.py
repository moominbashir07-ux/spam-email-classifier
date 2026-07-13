from src.training.naive_bayes_model import NaiveBayesModel
from src.training.logistic_regression_model import LogisticRegressionModel
from src.training.linear_svm_model import LinearSVMModel
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ModelFactory:
    """Factory to instantiate models based on string configuration."""
    
    @staticmethod
    def create_model(model_type: str, **kwargs):
        logger.info(f"Instantiating model of type: {model_type} with parameters: {kwargs}")
        model_type = model_type.lower()
        
        if model_type == "naive_bayes":
            return NaiveBayesModel(**kwargs)
        elif model_type == "logistic_regression":
            return LogisticRegressionModel(**kwargs)
        elif model_type == "linear_svm":
            return LinearSVMModel(**kwargs)
        else:
            raise ValueError(f"Unsupported model type: {model_type}")
