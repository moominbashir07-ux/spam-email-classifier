from backend.core.exceptions import InvalidInputError

def validate_text_length(text: str, max_length: int = 50000):
    if not text or len(text) == 0:
        raise InvalidInputError("Text cannot be empty.")
    if len(text) > max_length:
        raise InvalidInputError(f"Text exceeds maximum length of {max_length}.")
    return text
