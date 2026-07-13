import os
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Spam Email Classifier API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["*"]
    
    # Cache
    CACHE_CAPACITY: int = 5000
    ENABLE_CACHING: bool = True
    
    # Model
    THRESHOLD: float = 0.5
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
