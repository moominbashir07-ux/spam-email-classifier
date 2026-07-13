import re
import unicodedata
from src.utils.logger import get_logger
from src.preprocessing.exceptions import InvalidInputText

logger = get_logger(__name__)

CONTRACTION_MAP = {
    "ain't": "is not", "aren't": "are not", "can't": "cannot", "can't've": "cannot have",
    "'cause": "because", "could've": "could have", "couldn't": "could not", "didn't": "did not",
    "doesn't": "does not", "don't": "do not", "hadn't": "had not", "hasn't": "has not",
    "haven't": "have not", "he'd": "he would", "he'll": "he will", "he's": "he is",
    "how'd": "how did", "how's": "how is", "i'd": "I would", "i'll": "I will",
    "i'm": "I am", "i've": "I have", "isn't": "is not", "it'd": "it would",
    "it'll": "it will", "it's": "it is", "let's": "let us", "ma'am": "madam",
    "might've": "might have", "mightn't": "might not", "must've": "must have",
    "mustn't": "must not", "needn't": "need not", "shan't": "shall not",
    "she'd": "she would", "she'll": "she will", "she's": "she is", "should've": "should have",
    "shouldn't": "should not", "that's": "that is", "there's": "there is", "they'd": "they would",
    "they'll": "they will", "they're": "they are", "they've": "they have", "wasn't": "was not",
    "we'd": "we would", "we'll": "we will", "we're": "we are", "we've": "we have",
    "weren't": "were not", "what'll": "what will", "what're": "what are", "what's": "what is",
    "what've": "what have", "where's": "where is", "who'd": "who would", "who'll": "who will",
    "who's": "who is", "who've": "who have", "why's": "why is", "won't": "will not",
    "would've": "would have", "wouldn't": "would not", "y'all": "you all",
    "you'd": "you would", "you'll": "you will", "you're": "you are", "you've": "you have"
}

class TextCleaner:
    """Handles low-level string cleaning independently of tokenization."""
    
    @staticmethod
    def normalize_unicode(text: str) -> str:
        if not isinstance(text, str):
            raise InvalidInputText("Input must be a string.")
        return unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode('utf-8', 'ignore')

    @staticmethod
    def lowercase(text: str) -> str:
        return text.lower()

    @staticmethod
    def remove_html(text: str) -> str:
        return re.sub(r'<[^>]+>', ' ', text)

    @staticmethod
    def remove_urls(text: str) -> str:
        return re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', ' ', text)

    @staticmethod
    def remove_emails(text: str) -> str:
        return re.sub(r'\S+@\S+\.\S+', ' ', text)

    @staticmethod
    def remove_phone_numbers(text: str) -> str:
        return re.sub(r'\+?\d[\d -]{8,12}\d', ' ', text)

    @staticmethod
    def remove_currency(text: str) -> str:
        return re.sub(r'[\$\£\€\¥]', ' ', text)

    @staticmethod
    def remove_emoji(text: str) -> str:
        # Strict ASCII conversion drops emojis safely
        return text.encode('ascii', 'ignore').decode('ascii')

    @staticmethod
    def expand_contractions(text: str) -> str:
        contractions_pattern = re.compile('({})'.format('|'.join(CONTRACTION_MAP.keys())), flags=re.IGNORECASE|re.DOTALL)
        def expand_match(contraction):
            match = contraction.group(0)
            expanded = CONTRACTION_MAP.get(match.lower())
            if not expanded:
                return match
            if match[0].isupper():
                expanded = expanded.capitalize()
            return expanded
        return contractions_pattern.sub(expand_match, text)

    @staticmethod
    def remove_punctuation(text: str) -> str:
        return re.sub(r'[^\w\s]', ' ', text)

    @staticmethod
    def normalize_spaces(text: str) -> str:
        return re.sub(r'\s+', ' ', text).strip()
