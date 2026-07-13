import pytest
import pandas as pd
from src.data_ingestion.data_loader import DataLoader
from src.utils.custom_exception import DatasetNotFoundError

def test_load_data_file_not_found():
    """Tests if loader raises exception for missing files."""
    loader = DataLoader("non_existent_file.csv")
    with pytest.raises(DatasetNotFoundError):
        loader.load_data()
