class InvalidInputText(Exception):
    """Raised when the input text is invalid or not a string."""
    pass

class UnsupportedEncoding(Exception):
    """Raised when the text contains unsupported encodings."""
    pass

class EmptyText(Exception):
    """Raised when the text is empty after cleaning."""
    pass

class TokenizerError(Exception):
    """Raised when tokenization fails."""
    pass

class NormalizationError(Exception):
    """Raised when normalization fails."""
    pass
