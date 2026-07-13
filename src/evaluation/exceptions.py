class EvaluationError(Exception):
    """Base class for evaluation exceptions."""
    pass

class MetricCalculationError(EvaluationError):
    """Raised when a metric fails to calculate."""
    pass

class VisualizationError(EvaluationError):
    """Raised when a plot fails to generate."""
    pass

class HyperparameterOptimizationError(EvaluationError):
    """Raised during grid/randomized search failures."""
    pass
