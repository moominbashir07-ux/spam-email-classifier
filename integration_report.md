# SpamShield AI - Integration Report

## Architecture Overview

SpamShield AI integrates a FastAPI-driven machine learning backend with a high-performance React frontend. The communication between the two systems is REST-based, utilizing axios for data fetching and React Query for caching, polling, and synchronization.

## Frontend Flow

1. **User Input:** Users enter email payloads via the Dashboard interface.
2. **Global State Management:** React Contexts (PredictionContext, HealthContext, MetricsContext) handle app-wide state.
3. **Data Fetching:** React Query handles API requests, including background polling for health and metrics.
4. **Resilience:** The application gracefully handles offline scenarios via `OfflineBanner` and traps UI rendering failures with `ErrorBoundary`.
5. **UI Updates:** Notifications provide real-time feedback (success, error, latency warnings).

## Backend Flow

1. **Middlewares:** Every incoming request receives a Correlation ID, Request ID, and security headers.
2. **Telemetry:** `TelemetryService` logs request counts, cache hits/misses, and calculates latency averages.
3. **Inference Pipeline:** Data flows into the `predict` endpoint, undergoes vectorization (TF-IDF), is evaluated by the LinearSVC model, and returns predictions with confidence scores and entropy data.

## Sequence Diagram

```text
[Frontend (React)]                    [Backend (FastAPI)]
       |                                       |
       | ------ POST /api/v1/predict --------> |
       |                                       | --> Middleware (RequestID)
       |                                       | --> Telemetry (Start Timer)
       |                                       | --> Model Inference
       |                                       | --> Telemetry (End Timer, Log)
       | <----- 200 OK (PredictionResponse) -- |
       |                                       |
       | ------ GET /api/v1/health  ---------> |
       | <----- 200 OK (HealthResponse) ------ |
```

## API Contracts

The frontend explicitly depends on the exact schema structure defined in `src/types/prediction.ts` matching the Pydantic models in the backend. 
- `PredictionResponse`
- `HealthResponse`
- `MetricsResponse`
- `BatchPredictionResponse`

## Known Limitations

- The telemetry service currently stores metrics in memory. Upon server restart, metrics are reset to 0. A persistent metric store (e.g., Prometheus/Redis) is recommended for Phase 11.
- React Query polls every 10-30s. Sub-second real-time telemetry would require WebSockets.
