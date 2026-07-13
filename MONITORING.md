# Monitoring and Observability Guide

SpamShield AI is designed with cloud-native observability in mind.

## 1. Prometheus
- **Endpoint:** `/api/v1/metrics` exposes application-level metrics (e.g., latency, prediction count).
- **Integration:** Configure Prometheus to scrape the `/api/v1/metrics` endpoint every 15s.

## 2. Grafana
- **Dashboards:** Connect Grafana to your Prometheus data source.
- **Key Metrics to Graph:** 
  - `average_latency_ms`
  - `prediction_count` rate
  - `error_count`

## 3. Sentry
- **Frontend Error Tracking:** Integrate `@sentry/react` in `src/main.tsx` to capture UI crashes and boundary fallbacks.
- **Backend Error Tracking:** Add `sentry-sdk` to `backend/app.py` for automated exception capture.

## 4. OpenTelemetry (OTel)
- **Tracing:** The backend already injects `X-Correlation-ID` and `X-Request-ID`. 
- **Setup:** Add `opentelemetry-instrumentation-fastapi` to automatically trace requests across microservices if the architecture expands.
