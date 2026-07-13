import asyncio
from backend.core.logging import logger

async def shutdown_event():
    """Execute on application shutdown."""
    logger.info("Application shutting down. Waiting for in-flight requests to complete...")
    await asyncio.sleep(2) # Allow load balancers to update and connections to drain
    logger.info("Shutdown complete.")
