import pytest
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from src.evaluation.metrics import MetricsCalculator
from src.evaluation.best_model_selector import BestModelSelector
from src.evaluation.hyperparameter_search import HyperparameterOptimizer
from src.evaluation.exceptions import MetricCalculationError

@pytest.fixture
def dummy_predictions():
    y_true = np.array([0, 1, 0, 1, 0, 0])
    y_pred = np.array([0, 1, 0, 0, 0, 1])
    y_proba = np.array([0.1, 0.9, 0.2, 0.4, 0.3, 0.8])
    return y_true, y_pred, y_proba

def test_metrics_calculator(dummy_predictions):
    y_true, y_pred, y_proba = dummy_predictions
    metrics = MetricsCalculator.calculate_all(y_true, y_pred, y_proba)
    assert "accuracy" in metrics
    assert "f1_score" in metrics
    assert "roc_auc" in metrics
    assert metrics["accuracy"] >= 0.0 and metrics["accuracy"] <= 1.0

def test_best_model_selector():
    data = {
        "ModelA": {"f1_score": 0.90, "recall": 0.85},
        "ModelB": {"f1_score": 0.95, "recall": 0.90},
        "ModelC": {"f1_score": 0.95, "recall": 0.95} # Tie breaker winner
    }
    df = pd.DataFrame.from_dict(data, orient='index')
    best_name, best_metrics = BestModelSelector.select(df, primary_metric="f1_score", tie_breaker_metric="recall")
    assert best_name == "ModelC"
    assert best_metrics["recall"] == 0.95

def test_hyperparameter_optimizer():
    X = np.random.rand(100, 5)
    y = np.random.randint(2, size=100)
    
    model = LogisticRegression(solver='liblinear')
    param_grid = {'C': [0.1, 1.0]}
    
    optimizer = HyperparameterOptimizer(method="grid", cv=2)
    best_model, best_params, best_score = optimizer.optimize(model, param_grid, X, y)
    
    assert best_model is not None
    assert "C" in best_params
    assert best_score >= 0.0
