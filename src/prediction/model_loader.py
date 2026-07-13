import joblib
from pathlib import Path
from src.utils.logger import get_logger
from src.prediction.exceptions import ModelLoadError

logger = get_logger(__name__)

class ModelLoader:
    """Responsible for loading serialized models, vectorizers, and metadata."""
    
    @staticmethod
    def load_artifact(filepath: str):
        """Loads a joblib artifact from disk safely."""
        path = Path(filepath)
        if not path.exists():
            raise ModelLoadError(f"Artifact not found at {filepath}")
            
        try:
            artifact = joblib.load(path)
            logger.info(f"Successfully loaded artifact from {filepath}")
            return artifact
        except Exception as e:
            logger.error(f"Failed to load artifact from {filepath}: {e}")
            raise ModelLoadError(f"Deserialization failed: {e}")
