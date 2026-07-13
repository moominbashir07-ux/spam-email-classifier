import nltk
from nltk.stem import WordNetLemmatizer
from typing import List
from src.utils.logger import get_logger

logger = get_logger(__name__)

class Lemmatizer:
    """WordNet Lemmatization provides dictionary-based root mapping."""
    
    def __init__(self):
        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet', quiet=True)
            nltk.download('omw-1.4', quiet=True)
        self.lemmatizer = WordNetLemmatizer()

    def lemmatize(self, tokens: List[str]) -> List[str]:
        """Lemmatizes tokens. Slower than stemming but preserves semantics better."""
        # Simple lemmatization without POS tagging for speed
        return [self.lemmatizer.lemmatize(t) for t in tokens]
