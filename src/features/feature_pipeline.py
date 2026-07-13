import yaml
from pathlib import Path
from src.utils.logger import get_logger
from src.features.tfidf_vectorizer import SpamTfidfVectorizer
from src.features.count_vectorizer import SpamCountVectorizer
from src.features.ngram_builder import NGramBuilder

logger = get_logger(__name__)

class FeaturePipeline:
    """Orchestrates the feature engineering steps based on configuration."""
    
    def __init__(self, config_path: str = "config/features.yaml"):
        self.config = self._load_config(config_path)
        self.vectorizer = self._build_vectorizer()

    def _load_config(self, config_path: str) -> dict:
        path = Path(config_path)
        if not path.exists():
            logger.warning(f"Config file {config_path} not found. Using defaults.")
            return {
                "vectorizer_type": "tfidf",
                "ngram_range": "unigram",
                "max_features": 5000,
                "min_df": 1,
                "max_df": 1.0,
                "binary": False,
                "smooth_idf": True,
                "sublinear_tf": False
            }
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            return data.get("features", {}) if data else {}

    def _build_vectorizer(self):
        v_type = self.config.get("vectorizer_type", "tfidf")
        ngram_range = NGramBuilder.get_ngram_range(self.config.get("ngram_range", "unigram"))
        max_features = self.config.get("max_features", 5000)
        min_df = self.config.get("min_df", 1)
        max_df = self.config.get("max_df", 1.0)
        
        if v_type == "tfidf":
            return SpamTfidfVectorizer(
                max_features=max_features,
                min_df=min_df,
                max_df=max_df,
                ngram_range=ngram_range,
                smooth_idf=self.config.get("smooth_idf", True),
                sublinear_tf=self.config.get("sublinear_tf", False)
            )
        elif v_type == "count":
            return SpamCountVectorizer(
                max_features=max_features,
                min_df=min_df,
                max_df=max_df,
                ngram_range=ngram_range,
                binary=self.config.get("binary", False)
            )
        else:
            raise ValueError(f"Unknown vectorizer type: {v_type}")

    def fit_transform(self, raw_documents):
        """Fits the vectorizer and returns the document-term matrix."""
        logger.info("Executing feature pipeline fit_transform.")
        return self.vectorizer.fit_transform(raw_documents)
        
    def transform(self, raw_documents):
        """Transforms raw documents into document-term matrix."""
        logger.info("Executing feature pipeline transform.")
        return self.vectorizer.transform(raw_documents)
