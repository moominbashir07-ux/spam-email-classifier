import time
import yaml
from pathlib import Path
from typing import List, Dict, Any

from src.utils.logger import get_logger
from src.preprocessing.exceptions import EmptyText, InvalidInputText
from src.preprocessing.text_cleaner import TextCleaner
from src.preprocessing.tokenizer import Tokenizer
from src.preprocessing.stopword_handler import StopwordHandler
from src.preprocessing.stemmer import Stemmer
from src.preprocessing.lemmatizer import Lemmatizer
from src.preprocessing.normalizer import Normalizer

logger = get_logger(__name__)

class PreprocessingPipeline:
    """Orchestrates the entire configurable NLP preprocessing flow."""
    
    def __init__(self, config_path: str = "config/preprocessing.yaml"):
        self.config = self._load_config(config_path)
        self.tokenizer_engine = Tokenizer()
        
        if self.config.get("remove_stopwords"):
            self.stopword_handler = StopwordHandler()
            
        if self.config.get("stemmer") in ["porter", "snowball"]:
            self.stemmer = Stemmer(method=self.config.get("stemmer"))
            
        if self.config.get("lemmatizer") == "wordnet":
            self.lemmatizer = Lemmatizer()

    def _load_config(self, config_path: str) -> Dict[str, Any]:
        path = Path(config_path)
        if not path.exists():
            logger.warning(f"Config file {config_path} not found. Using default config.")
            return {
                "lowercase": True,
                "unicode_normalization": True,
                "remove_html": True,
                "remove_urls": True,
                "remove_emails": True,
                "remove_phone": True,
                "remove_currency": False,
                "remove_emoji": True,
                "expand_contractions": True,
                "remove_punctuation": True,
                "normalize_spaces": True,
                "tokenizer": "word",
                "remove_stopwords": True,
                "stemmer": "none",
                "lemmatizer": "wordnet",
                "normalize_repeated_chars": True,
                "normalize_numbers": True
            }
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f).get("pipeline", {})

    def transform(self, texts: List[str]) -> List[str]:
        """Scikit-learn compatible transform method for batch processing."""
        return [self.process(t) for t in texts]

    def process(self, text: str) -> str:
        """Executes the pipeline sequentially according to configuration."""
        if not text or not isinstance(text, str):
            raise InvalidInputText("Text must be a non-empty string.")

        start_time = time.time()
        input_size = len(text)

        # 1. String-Level Cleaning & Normalization
        if self.config.get("unicode_normalization"):
            text = TextCleaner.normalize_unicode(text)
        if self.config.get("lowercase"):
            text = TextCleaner.lowercase(text)
        if self.config.get("remove_html"):
            text = TextCleaner.remove_html(text)
        if self.config.get("remove_urls"):
            text = TextCleaner.remove_urls(text)
        if self.config.get("remove_emails"):
            text = TextCleaner.remove_emails(text)
        if self.config.get("remove_phone"):
            text = TextCleaner.remove_phone_numbers(text)
        if self.config.get("remove_currency"):
            text = TextCleaner.remove_currency(text)
        if self.config.get("remove_emoji"):
            text = TextCleaner.remove_emoji(text)
        if self.config.get("expand_contractions"):
            text = TextCleaner.expand_contractions(text)
        if self.config.get("normalize_repeated_chars"):
            text = Normalizer.normalize_repeated_chars(text)
        if self.config.get("remove_punctuation"):
            text = TextCleaner.remove_punctuation(text)
        if self.config.get("normalize_spaces"):
            text = TextCleaner.normalize_spaces(text)

        if not text.strip():
            raise EmptyText("Text became empty after cleaning phase.")

        # 2. Tokenization
        tok_method = self.config.get("tokenizer", "word")
        if tok_method == "word":
            tokens = self.tokenizer_engine.word_tokenize(text)
        elif tok_method == "regex":
            tokens = self.tokenizer_engine.custom_regex_tokenize(text)
        else:
            tokens = self.tokenizer_engine.word_tokenize(text)

        # 3. Stopword Handling
        if self.config.get("remove_stopwords"):
            tokens = self.stopword_handler.remove_stopwords(tokens)

        # 4. Morphological Analysis (Lemmatization/Stemming)
        if self.config.get("lemmatizer") == "wordnet":
            tokens = self.lemmatizer.lemmatize(tokens)
        elif self.config.get("stemmer") in ["porter", "snowball"]:
            tokens = self.stemmer.stem(tokens)

        processed_text = " ".join(tokens)
        if self.config.get("normalize_numbers"):
            processed_text = Normalizer.normalize_numbers(processed_text)
        
        exec_time = time.time() - start_time
        output_size = len(processed_text)
        
        logger.info(f"Pipeline executed in {exec_time:.4f}s | In: {input_size} chars | Out: {output_size} chars")
        return processed_text
