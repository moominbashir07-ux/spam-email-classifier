import pytest
import numpy as np
import scipy.sparse as sp
from src.training.model_factory import ModelFactory
from src.training.naive_bayes_model import NaiveBayesModel
from src.training.logistic_regression_model import LogisticRegressionModel
from src.training.linear_svm_model import LinearSVMModel
from src.training.cross_validation import CrossValidator
from src.training.training_pipeline import TrainingPipeline

@pytest.fixture
def dummy_data():
    X = sp.csr_matrix(np.array([[1, 0], [0, 1], [1, 1], [0, 0], [1, 0], [0, 1]]))
    y = np.array([1, 0, 1, 0, 1, 0])
    return X, y

def test_model_factory_nb():
    model = ModelFactory.create_model("naive_bayes")
    assert isinstance(model, NaiveBayesModel)

def test_model_factory_lr():
    model = ModelFactory.create_model("logistic_regression", C=0.5)
    assert isinstance(model, LogisticRegressionModel)
    assert model.model.C == 0.5

def test_model_factory_svm():
    model = ModelFactory.create_model("linear_svm")
    assert isinstance(model, LinearSVMModel)

def test_naive_bayes_training(dummy_data):
    X, y = dummy_data
    model = NaiveBayesModel()
    model.fit(X, y)
    preds = model.predict(X)
    assert len(preds) == X.shape[0]

def test_svm_predict_proba_raises(dummy_data):
    X, y = dummy_data
    model = LinearSVMModel()
    model.fit(X, y)
    with pytest.raises(NotImplementedError):
        model.predict_proba(X)

def test_cross_validation(dummy_data):
    X, y = dummy_data
    model = LogisticRegressionModel()
    cv = CrossValidator(n_splits=2)
    metrics = cv.evaluate(model, X, y)
    assert "accuracy" in metrics
    assert "accuracy_std" in metrics

def test_training_pipeline_execution(dummy_data, tmp_path):
    X, y = dummy_data
    # create dummy config
    config_path = tmp_path / "dummy_config.yaml"
    with open(config_path, "w") as f:
        f.write('''
model:
  type: "naive_bayes"
cross_validation:
  enabled: false
paths:
  save_dir: "models"
  model_name: "test_model.joblib"
''')
    pipeline = TrainingPipeline(str(config_path))
    trained_model = pipeline.run(X, y, X, y)
    assert trained_model.is_fitted
