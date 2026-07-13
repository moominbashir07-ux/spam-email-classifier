import joblib
from pathlib import Path
from src.utils.logger import get_logger
from src.features.exceptions import SerializationError

logger = get_logger(__name__)

class ModelSerializer:
    """Serializes fitted models, vectorizers, and selectors using Joblib."""
    
    @staticmethod
    def save(obj, filepath: str):
        """Saves a Python object to disk."""
        try:
            path = Path(filepath)
            path.parent.mkdir(parents=True, exist_ok=True)
            joblib.dump(obj, path)
            logger.info(f"Object saved successfully to {filepath}")
        except Exception as e:
            logger.error(f"Failed to save object to {filepath}: {e}")
            raise SerializationError(f"Serialization failed: {e}")

    @staticmethod
    def load(filepath: str):
        """Loads a Python object from disk."""
        try:
            path = Path(filepath)
            if not path.exists():
                raise FileNotFoundError(f"File {filepath} not found.")
            obj = joblib.load(path)
            logger.info(f"Object loaded successfully from {filepath}")
            return obj
        except Exception as e:
            logger.error(f"Failed to load object from {filepath}: {e}")
            raise SerializationError(f"Deserialization failed: {e}")
