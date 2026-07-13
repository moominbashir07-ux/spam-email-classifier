import pandas as pd
from typing import List, Dict, Any
from src.utils.logger import get_logger
from src.utils.custom_exception import SchemaValidationError

logger = get_logger(__name__)

class SchemaValidator:
    """
    Validates dataset schema and data quality.
    """
    def __init__(self, expected_columns: List[str], expected_labels: List[str]):
        self.expected_columns = expected_columns
        self.expected_labels = expected_labels

    def validate(self, df: pd.DataFrame) -> bool:
        """
        Validates required columns, nulls, duplicates, and labels.
        
        Args:
            df (pd.DataFrame): Dataset to validate.
            
        Returns:
            bool: True if valid, raises SchemaValidationError otherwise.
        """
        logger.info("Starting schema validation.")
        
        # Check columns
        missing_cols = [col for col in self.expected_columns if col not in df.columns]
        if missing_cols:
            msg = f"Missing required columns: {missing_cols}"
            logger.error(msg)
            raise SchemaValidationError(msg)
            
        # Check null values
        null_counts = df[self.expected_columns].isnull().sum()
        if null_counts.sum() > 0:
            msg = f"Null values found:\\n{null_counts}"
            logger.error(msg)
            raise SchemaValidationError(msg)
            
        # Check unexpected labels
        if 'label' in df.columns:
            invalid_labels = df[~df['label'].isin(self.expected_labels)]['label'].unique()
            if len(invalid_labels) > 0:
                msg = f"Unexpected labels found: {invalid_labels}"
                logger.error(msg)
                raise SchemaValidationError(msg)
                
        # Check empty strings
        if 'message' in df.columns:
            empty_msgs = df[df['message'].astype(str).str.strip() == ''].shape[0]
            if empty_msgs > 0:
                msg = f"Found {empty_msgs} empty messages."
                logger.error(msg)
                raise SchemaValidationError(msg)
                
        logger.info("Schema validation passed successfully.")
        return True
        
    def generate_report(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Generates a schema validation report.
        """
        duplicates = df.duplicated().sum()
        report = {
            "columns_present": list(df.columns),
            "total_rows": len(df),
            "duplicates": int(duplicates),
            "null_values": df.isnull().sum().to_dict(),
            "label_distribution": df['label'].value_counts().to_dict() if 'label' in df.columns else {}
        }
        logger.info("Validation report generated.")
        return report
