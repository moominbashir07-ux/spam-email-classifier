import time
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from src.features.vectorizer import BaseVectorizer
from src.features.exceptions import NotFittedError
from src.utils.logger import get_logger

logger = get_logger(__name__)

class SpamTfidfVectorizer(BaseVectorizer):
    """
    TF-IDF implementation.
    Penalizes highly frequent words and boosts rare informative words.
    """
    def __init__(self, max_features=None, min_df=1, max_df=1.0, ngram_range=(1, 1), 
                 sublinear_tf=False, smooth_idf=True, norm='l2'):
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            min_df=min_df,
            max_df=max_df,
            ngram_range=ngram_range,
            sublinear_tf=sublinear_tf,
            smooth_idf=smooth_idf,
            norm=norm,
            dtype=np.float32  # Memory optimization
        )
        self.is_fitted = False
    
    def fit(self, raw_documents):
        t0 = time.time()
        self.vectorizer.fit(raw_documents)
        self.is_fitted = True
        logger.info(f"TfidfVectorizer fitted in {time.time()-t0:.4f}s. Vocab size: {len(self.vectorizer.vocabulary_)}")
        return self

    def transform(self, raw_documents):
        if not self.is_fitted:
            raise NotFittedError("Vectorizer must be fitted before transform.")
        t0 = time.time()
        X = self.vectorizer.transform(raw_documents)
        logger.info(f"Transformed {len(raw_documents)} docs to TF-IDF. Shape: {X.shape} | Time: {time.time()-t0:.4f}s")
        return X

    def fit_transform(self, raw_documents):
        t0 = time.time()
        X = self.vectorizer.fit_transform(raw_documents)
        self.is_fitted = True
        logger.info(f"Fit-transformed {len(raw_documents)} docs to TF-IDF. Shape: {X.shape} | Time: {time.time()-t0:.4f}s")
        return X
