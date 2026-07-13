import re
from typing import List
from src.utils.logger import get_logger
from src.preprocessing.exceptions import NormalizationError

logger = get_logger(__name__)

class Normalizer:
    """Pattern-based textual normalizations."""
    
    @staticmethod
    def normalize_repeated_chars(text: str) -> str:
        """Truncates excessively repeated characters (e.g. loooove -> loove)."""
        try:
            return re.sub(r'(.)\1{2,}', r'\1\1', text)
        except Exception as e:
            raise NormalizationError(f"Failed to normalize repeated chars: {e}")

    @staticmethod
    def normalize_numbers(text: str) -> str:
        """Replaces standalone digits/numbers with <NUM>."""
        try:
            return re.sub(r'\b\d+\b', '<NUM>', text)
        except Exception as e:
            raise NormalizationError(f"Failed to normalize numbers: {e}")
