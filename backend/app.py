from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from contextlib import asynccontextmanager

from backend.config import settings
from backend.startup import startup_event
from backend.shutdown import shutdown_event
from backend.middleware import RequestLoggingMiddleware
from backend.middleware.request_id import RequestIdMiddleware
from backend.middleware.correlation_id import CorrelationIdMiddleware
from backend.middleware.response_headers import ResponseHeadersMiddleware
from backend.routers import predict, health, metrics, system, version

@asynccontextmanager
async def lifespan(app: FastAPI):
    startup_event()
    yield
    await shutdown_event()

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        lifespan=lifespan,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        docs_url=f"{settings.API_V1_STR}/docs",
        redoc_url=f"{settings.API_V1_STR}/redoc"
    )

    # Middleware
    app.add_middleware(ResponseHeadersMiddleware)
    app.add_middleware(CorrelationIdMiddleware)
    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.add_middleware(GZipMiddleware, minimum_size=1000)
    app.add_middleware(RequestLoggingMiddleware)

    # Routers
    app.include_router(predict.router, prefix=settings.API_V1_STR)
    app.include_router(health.router, prefix=settings.API_V1_STR)
    app.include_router(metrics.router, prefix=settings.API_V1_STR)
    app.include_router(system.router, prefix=settings.API_V1_STR)
    app.include_router(version.router, prefix=settings.API_V1_STR)

    return app

app = create_app()
