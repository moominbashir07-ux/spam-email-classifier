import pytest
import pandas as pd
from src.features.eda import ExploratoryDataAnalysis

def test_eda_initialization():
    """Tests EDA folder creation."""
    eda = ExploratoryDataAnalysis("tests/tmp_reports")
    assert eda.output_dir.exists()

def test_eda_analyze():
    """Tests EDA statistical calculations."""
    df = pd.DataFrame({
        "label": ["ham", "spam"],
        "message": ["hello world", "buy this now!"]
    })
    eda = ExploratoryDataAnalysis("tests/tmp_reports")
    stats = eda.analyze(df)
    assert stats["dimensions"] == (2, 4) # label, message, message_length, word_count
    assert stats["avg_length"] > 0
