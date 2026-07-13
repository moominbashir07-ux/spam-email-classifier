import pytest
import pandas as pd
from src.data_ingestion.schema import SchemaValidator
from src.utils.custom_exception import SchemaValidationError

def test_schema_validator_missing_column():
    """Tests if validator correctly flags missing columns."""
    df = pd.DataFrame({"message": ["hello world"]})
    validator = SchemaValidator(expected_columns=["label", "message"], expected_labels=["ham", "spam"])
    with pytest.raises(SchemaValidationError):
        validator.validate(df)
        
def test_schema_validator_success():
    """Tests if validator successfully passes a valid dataframe."""
    df = pd.DataFrame({"label": ["ham"], "message": ["hello"]})
    validator = SchemaValidator(expected_columns=["label", "message"], expected_labels=["ham", "spam"])
    assert validator.validate(df) is True
