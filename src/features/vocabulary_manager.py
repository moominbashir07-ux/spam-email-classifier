import json
from pathlib import Path
from typing import Dict, Any
from src.utils.logger import get_logger

logger = get_logger(__name__)

class VocabularyManager:
    """Manages vocabulary extraction, storage, and statistics."""
    
    def __init__(self, vocabulary: Dict[str, int] = None):
        """
        Initializes the manager.
        
        Args:
            vocabulary (Dict[str, int], optional): Token to index mapping.
        """
        self.vocabulary = vocabulary or {}
        self.reverse_vocab = {v: k for k, v in self.vocabulary.items()} if self.vocabulary else {}

    def load(self, filepath: str):
        """Loads vocabulary from JSON file."""
        path = Path(filepath)
        if path.exists():
            with open(path, 'r', encoding='utf-8') as f:
                self.vocabulary = json.load(f)
            self.reverse_vocab = {v: k for k, v in self.vocabulary.items()}
            logger.info(f"Loaded vocabulary of size {len(self.vocabulary)} from {filepath}")
        else:
            logger.error(f"Vocabulary file {filepath} not found.")
            raise FileNotFoundError(f"File {filepath} not found.")

    def save(self, filepath: str):
        """Saves vocabulary to JSON file."""
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self.vocabulary, f, ensure_ascii=False, indent=2)
        logger.info(f"Saved vocabulary to {filepath}")

    def get_statistics(self) -> Dict[str, Any]:
        """Calculates basic vocabulary statistics."""
        return {
            "size": len(self.vocabulary)
        }
