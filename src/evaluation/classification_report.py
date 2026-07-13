from sklearn.metrics import classification_report
from src.utils.logger import get_logger

logger = get_logger(__name__)

class ClassificationReporter:
    """Generates standard classification reports."""
    
    @staticmethod
    def generate(y_true, y_pred, target_names=['Ham', 'Spam']):
        """Returns string representation of sklearn classification report."""
        report = classification_report(y_true, y_pred, target_names=target_names)
        logger.info("Classification report generated.")
        return report
