import pandas as pd
from pathlib import Path
from src.utils.logger import get_logger
from src.utils.custom_exception import (
    DatasetNotFoundError, CorruptedCSVError, EncodingError
)

logger = get_logger(__name__)

class DataLoader:
    """
    Handles secure and logged ingestion of the raw dataset.
    """
    def __init__(self, file_path: str, encoding: str = 'utf-8'):
        self.file_path = Path(file_path)
        self.encoding = encoding

    def load_data(self) -> pd.DataFrame:
        """
        Loads dataset from CSV file safely.
        
        Returns:
            pd.DataFrame: The loaded dataset.
            
        Raises:
            DatasetNotFoundError: If file does not exist.
            EncodingError: If file has encoding issues.
            CorruptedCSVError: If file is corrupted or unreadable.
        """
        if not self.file_path.exists():
            logger.error(f"Dataset not found at {self.file_path}")
            raise DatasetNotFoundError(f"File not found: {self.file_path}")
            
        logger.info(f"Loading data from {self.file_path} with encoding {self.encoding}")
        
        try:
            df = pd.read_csv(self.file_path, encoding=self.encoding)
            logger.info(f"Successfully loaded dataset with shape {df.shape}")
            return df
        except UnicodeDecodeError as e:
            logger.error(f"Encoding error reading {self.file_path}: {e}")
            raise EncodingError(f"Encoding issue: {e}")
        except pd.errors.ParserError as e:
            logger.error(f"Corrupted CSV file {self.file_path}: {e}")
            raise CorruptedCSVError(f"Parser error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error loading dataset: {e}")
            raise
