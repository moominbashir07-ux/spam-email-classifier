class DatasetNotFoundError(Exception):
    """Raised when the dataset file is not found."""
    pass

class SchemaValidationError(Exception):
    """Raised when the dataset schema does not match the expected structure."""
    pass

class CorruptedCSVError(Exception):
    """Raised when the CSV file cannot be parsed."""
    pass

class EncodingError(Exception):
    """Raised when there is an encoding issue reading the file."""
    pass

class InvalidRecordError(Exception):
    """Raised when unexpected or invalid values are encountered in records."""
    pass
