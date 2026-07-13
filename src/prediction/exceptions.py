class PredictionError(Exception):
    """Base class for prediction exceptions."""
    pass

class ValidationError(PredictionError):
    """Raised when input validation fails."""
    pass

class ModelLoadError(PredictionError):
    """Raised when failing to load a model or vectorizer."""
    pass
