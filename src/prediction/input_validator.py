import re
from src.utils.logger import get_logger
from src.prediction.exceptions import ValidationError

logger = get_logger(__name__)

class InputValidator:
    """Validates raw text input before processing."""

    SQLI_PATTERN = re.compile(r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|UNION|ALTER)\b)|(--)", re.IGNORECASE)
    XSS_PATTERN = re.compile(r"(<script.*?>.*?</script>)|(javascript:)", re.IGNORECASE)
    MAX_LENGTH = 50000

    @staticmethod
    def validate(text: str) -> str:
        """
        Validates the input string for length, type, and basic injection attacks.
        
        Args:
            text (str): The raw input string.
            
        Returns:
            str: The validated string.
            
        Raises:
            ValidationError: If the input fails any validation checks.
        """
        if text is None:
            raise ValidationError("Input cannot be null.")
            
        if not isinstance(text, str):
            raise ValidationError(f"Input must be a string, got {type(text).__name__}.")
            
        if len(text.strip()) == 0:
            raise ValidationError("Input cannot be empty or entirely whitespace.")
            
        if len(text) > InputValidator.MAX_LENGTH:
            raise ValidationError(f"Input exceeds maximum allowed length of {InputValidator.MAX_LENGTH} characters.")
            
        # Security checks
        if InputValidator.SQLI_PATTERN.search(text):
            logger.warning("Potential SQL Injection payload detected in input.")
            raise ValidationError("Potential SQL Injection payload detected.")
            
        if InputValidator.XSS_PATTERN.search(text):
            logger.warning("Potential XSS payload detected in input.")
            raise ValidationError("Invalid HTML or scripting tags detected.")
            
        return text
