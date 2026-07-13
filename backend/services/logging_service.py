from backend.core.logging import logger

class LoggingService:
    """Wraps the global logger for DI purposes if needed."""
    
    @staticmethod
    def log_info(msg: str):
        logger.info(msg)
        
    @staticmethod
    def log_error(msg: str, exc_info=False):
        logger.error(msg, exc_info=exc_info)
        
    @staticmethod
    def log_prediction(text_length: int, latency: float, is_spam: bool):
        logger.info("Prediction processed", extra={
            "text_length": text_length,
            "latency_ms": latency,
            "is_spam": is_spam
        })

logging_service = LoggingService()
