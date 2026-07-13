import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
import re
from typing import List
from src.utils.logger import get_logger
from src.preprocessing.exceptions import TokenizerError

logger = get_logger(__name__)

class Tokenizer:
    """Handles tokenization using NLTK or RegEx."""
    
    def __init__(self):
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
            nltk.download('punkt_tab', quiet=True)

    @staticmethod
    def word_tokenize(text: str) -> List[str]:
        """Word tokenization captures nuanced terms accurately but is slower."""
        try:
            return word_tokenize(text)
        except Exception as e:
            logger.error(f"Word tokenization failed: {e}")
            raise TokenizerError(f"Word tokenization failed: {e}")

    @staticmethod
    def sentence_tokenize(text: str) -> List[str]:
        """Splits sentences. Less useful for general bag-of-words spam classification."""
        try:
            return sent_tokenize(text)
        except Exception as e:
            raise TokenizerError(f"Sentence tokenization failed: {e}")

    @staticmethod
    def custom_regex_tokenize(text: str) -> List[str]:
        """Regex tokenization is faster and highly customizable, but less context-aware."""
        try:
            return re.findall(r'\b\w+\b', text)
        except Exception as e:
            raise TokenizerError(f"Regex tokenization failed: {e}")
