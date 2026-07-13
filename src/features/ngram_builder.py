from src.utils.logger import get_logger

logger = get_logger(__name__)

class NGramBuilder:
    """Helper class to configure N-Gram ranges based on textual requirements."""
    
    @staticmethod
    def get_ngram_range(ngram_type: str) -> tuple:
        """
        Returns the appropriate tuple for ngram_range.
        
        Args:
            ngram_type (str): Key describing the ngram range (e.g., 'unigram', 'bigram', 'unigram_bigram').
            
        Returns:
            tuple: Corresponding (min_n, max_n) range.
        """
        mapping = {
            "unigram": (1, 1),
            "bigram": (2, 2),
            "trigram": (3, 3),
            "unigram_bigram": (1, 2),
            "unigram_bigram_trigram": (1, 3)
        }
        
        if ngram_type not in mapping:
            logger.warning(f"Unknown ngram_type '{ngram_type}'. Defaulting to unigram (1, 1).")
            return (1, 1)
            
        logger.info(f"Resolved ngram_type '{ngram_type}' to {mapping[ngram_type]}")
        return mapping[ngram_type]
