import re
from fastapi import Request
from backend.core.exceptions import InvalidInputError

class SecurityScanner:
    """Provides input sanitization and security checks."""
    
    SQLI_PATTERN = re.compile(r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|UNION|ALTER)\b)|(--)", re.IGNORECASE)
    XSS_PATTERN = re.compile(r"(<script.*?>.*?</script>)|(javascript:)", re.IGNORECASE)
    
    @staticmethod
    def sanitize_text(text: str) -> str:
        """Sanitizes text and checks for malicious payloads."""
        if not text:
            return ""
            
        if SecurityScanner.SQLI_PATTERN.search(text):
            raise InvalidInputError("Potential SQL Injection payload detected.")
            
        if SecurityScanner.XSS_PATTERN.search(text):
            raise InvalidInputError("Potential XSS payload detected.")
            
        return text.strip()

    @staticmethod
    def check_origin(request: Request, allowed_origins: list):
        """Checks if the origin is allowed."""
        origin = request.headers.get("origin")
        if origin and allowed_origins and "*" not in allowed_origins:
            if origin not in allowed_origins:
                raise InvalidInputError(f"Origin {origin} not permitted.")
