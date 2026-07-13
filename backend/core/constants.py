import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent
MODELS_DIR = BASE_DIR / "models"
MODEL_PATH = MODELS_DIR / "best_model.joblib"
VECTORIZER_PATH = MODELS_DIR / "vectorizer.joblib"

# API Information
API_V1_STR = "/api/v1"
PROJECT_NAME = "Spam Email Classifier API"
VERSION = "1.0.0"

# Payload limits
MAX_PAYLOAD_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB
MAX_TEXT_LENGTH = 50000
