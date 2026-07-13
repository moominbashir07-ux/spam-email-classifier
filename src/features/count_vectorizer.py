import time
from sklearn.feature_extraction.text import CountVectorizer
from src.features.vectorizer import BaseVectorizer
from src.features.exceptions import NotFittedError
from src.utils.logger import get_logger

logger = get_logger(__name__)

class SpamCountVectorizer(BaseVectorizer):
    """
    Bag-of-Words implementation.
    Counts the frequency of tokens in each document.
    """
    def __init__(self, max_features=None, min_df=1, max_df=1.0, binary=False, ngram_range=(1, 1), 
                 stop_words=None, lowercase=True):
        self.vectorizer = CountVectorizer(
            max_features=max_features,
            min_df=min_df,
            max_df=max_df,
            binary=binary,
            ngram_range=ngram_range,
            stop_words=stop_words,
            lowercase=lowercase
        )
        self.is_fitted = False
    
    def fit(self, raw_documents):
        t0 = time.time()
        self.vectorizer.fit(raw_documents)
        self.is_fitted = True
        logger.info(f"CountVectorizer fitted in {time.time()-t0:.4f}s. Vocab size: {len(self.vectorizer.vocabulary_)}")
        return self

    def transform(self, raw_documents):
        if not self.is_fitted:
            raise NotFittedError("Vectorizer must be fitted before transform.")
        t0 = time.time()
        X = self.vectorizer.transform(raw_documents)
        logger.info(f"Transformed {len(raw_documents)} documents. Shape: {X.shape} | Time: {time.time()-t0:.4f}s")
        return X

    def fit_transform(self, raw_documents):
        t0 = time.time()
        X = self.vectorizer.fit_transform(raw_documents)
        self.is_fitted = True
        logger.info(f"Fit-transformed {len(raw_documents)} documents. Shape: {X.shape} | Time: {time.time()-t0:.4f}s")
        return X
