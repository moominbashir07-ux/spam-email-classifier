from backend.services.model_service import model_service
from backend.core.logging import logger
import time

def startup_event():
    """Execute on application startup."""
    logger.info("Application starting up...")
    start_time = time.time()
    
    # Initialize models
    model_service.initialize()
    
    # Pre-warm cache? (Optional)
    
    duration = time.time() - start_time
    logger.info(f"Startup complete in {duration:.2f}s")
