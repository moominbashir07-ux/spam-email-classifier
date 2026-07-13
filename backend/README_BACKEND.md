# Spam Email Classifier API

Enterprise-grade FastAPI backend for the Spam Email Classifier.

## Architecture

- **FastAPI**: Asynchronous REST framework.
- **Dependency Injection**: Services are decoupled and injected.
- **Pydantic v2**: Strict input/output validation.
- **Caching**: LRU thread-safe cache for latency reduction.
- **Security**: SQLi/XSS pattern sanitization, CORS, Payload limits.
- **Metrics**: Exposes `/health` and `/metrics` for MLOps observability.

## Folder Structure

```
backend/
├── app.py              # FastAPI application factory
├── main.py             # Uvicorn entry point
├── config.py           # Pydantic Settings
├── dependencies.py     # DI Containers
├── core/               # Exceptions, Security, Constants, Logging
├── routers/            # API Endpoints (Predict, Health, Metrics)
├── schemas/            # Pydantic Models
├── services/           # Business Logic (Model, Cache, Prediction)
├── utils/              # Helpers and Validators
└── tests/              # Pytest suite
```

## Endpoints

- `POST /api/v1/predict`: Single text classification
- `POST /api/v1/predict/batch`: Batch classification
- `GET /api/v1/health`: Liveness probe
- `GET /api/v1/metrics`: Operational metrics

## Run Instructions

1. Install dependencies: `pip install -r requirements-backend.txt`
2. Start server: `python -m backend.main`
3. View docs: `http://localhost:8000/api/v1/docs`
