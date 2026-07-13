from nltk.stem import PorterStemmer, SnowballStemmer
from typing import List
from src.utils.logger import get_logger

logger = get_logger(__name__)

class Stemmer:
    """Handles stemming operations. Snowball is preferred for modern English."""
    
    def __init__(self, method: str = 'snowball'):
        self.method = method.lower()
        if self.method == 'porter':
            self.stemmer = PorterStemmer()
        elif self.method == 'snowball':
            self.stemmer = SnowballStemmer('english')
        else:
            raise ValueError("Unsupported stemmer. Use 'porter' or 'snowball'.")

    def stem(self, tokens: List[str]) -> List[str]:
        """Reduces tokens to their root stems."""
        return [self.stemmer.stem(t) for t in tokens]
