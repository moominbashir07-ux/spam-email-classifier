import pytest
import numpy as np
import scipy.sparse as sp
from src.features.count_vectorizer import SpamCountVectorizer
from src.features.tfidf_vectorizer import SpamTfidfVectorizer
from src.features.feature_pipeline import FeaturePipeline
from src.features.exceptions import NotFittedError, FeatureSelectionError
from src.features.feature_selector import FeatureSelector
from src.features.vocabulary_manager import VocabularyManager
from src.features.ngram_builder import NGramBuilder

def test_count_vectorizer_not_fitted():
    """Ensure vectorizer raises error if transformed before fitting."""
    vec = SpamCountVectorizer()
    with pytest.raises(NotFittedError):
        vec.transform(["hello world"])

def test_tfidf_vectorizer():
    """Test TF-IDF vectorizer basic functionality."""
    vec = SpamTfidfVectorizer(ngram_range=(1,1))
    docs = ["hello world", "hello spam"]
    X = vec.fit_transform(docs)
    assert X.shape == (2, 3) # "hello", "world", "spam"

def test_feature_selector():
    """Test Feature Selection using Chi-Square."""
    # Dummy data: 3 docs, 2 features
    X = np.array([[1, 2], [1, 4], [1, 0]])
    y = np.array([1, 1, 0])
    selector = FeatureSelector(method='chi2', k=1)
    X_new = selector.fit_transform(X, y)
    assert X_new.shape == (3, 1)

def test_vocab_manager():
    """Test Vocabulary Manager statistics."""
    vocab = {"hello": 0, "world": 1}
    vm = VocabularyManager(vocab)
    assert vm.get_statistics()["size"] == 2

def test_ngram_builder():
    """Test NGramBuilder string to tuple mapping."""
    assert NGramBuilder.get_ngram_range("unigram") == (1, 1)
    assert NGramBuilder.get_ngram_range("unigram_bigram") == (1, 2)
    assert NGramBuilder.get_ngram_range("unknown") == (1, 1) # Fallback

def test_pipeline_with_dummy_config():
    """Test Feature Pipeline falls back gracefully if config missing."""
    pipeline = FeaturePipeline("non_existent_config.yaml")
    docs = ["spam email", "ham message"]
    X = pipeline.fit_transform(docs)
    assert sp.issparse(X)
