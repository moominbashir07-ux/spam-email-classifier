from fastapi import HTTPException, status

class BackendError(Exception):
    """Base exception for the backend."""
    pass

class ModelInitializationError(BackendError):
    """Raised when models fail to load."""
    pass

class PayloadTooLargeError(HTTPException):
    def __init__(self, detail="Payload exceeds maximum allowed size."):
        super().__init__(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail=detail)

class InvalidInputError(HTTPException):
    def __init__(self, detail="Invalid input provided."):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)
