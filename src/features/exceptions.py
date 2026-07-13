class FeatureEngineeringError(Exception):
    """Base class for feature engineering exceptions."""
    pass

class NotFittedError(FeatureEngineeringError):
    """Raised when transform is called before fit."""
    pass

class SerializationError(FeatureEngineeringError):
    """Raised when saving or loading a model fails."""
    pass

class FeatureSelectionError(FeatureEngineeringError):
    """Raised when feature selection fails."""
    pass
