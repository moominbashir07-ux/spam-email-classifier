import nltk
from nltk.corpus import stopwords
from typing import List, Set
from src.utils.logger import get_logger

logger = get_logger(__name__)

class StopwordHandler:
    """Configurable stopword removal mechanism."""
    
    def __init__(self, language: str = 'english', keep_words: List[str] = None, add_words: List[str] = None):
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords', quiet=True)
        
        self.stopwords: Set[str] = set(stopwords.words(language))
        
        # Keep words critical to context (e.g., negations)
        default_keep = ['not', 'no', 'nor', 'against']
        keep_words = keep_words or default_keep
        for w in keep_words:
            self.stopwords.discard(w)
            
        if add_words:
            self.stopwords.update(add_words)

    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """Filters out stopwords from a token list."""
        return [t for t in tokens if t.lower() not in self.stopwords]
