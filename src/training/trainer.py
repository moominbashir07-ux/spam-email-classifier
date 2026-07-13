import time
from src.utils.logger import get_logger

logger = get_logger(__name__)

class Trainer:
    """Handles the model training execution block."""
    
    def __init__(self, model):
        self.model = model

    def train(self, X_train, y_train):
        """Trains the internal model with the provided sparse matrix and labels."""
        logger.info("Trainer initiating model training...")
        start_time = time.time()
        self.model.fit(X_train, y_train)
        duration = time.time() - start_time
        logger.info(f"Trainer completed training in {duration:.4f} seconds.")
        return self.model

    def evaluate(self, X_test, y_test):
        """Evaluates the model and returns metrics."""
        logger.info("Trainer initiating evaluation...")
        return self.model.evaluate(X_test, y_test)
        
    def save_model(self, filepath: str):
        """Persists the trained model."""
        self.model.save(filepath)
