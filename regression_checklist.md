# Regression Testing Checklist

## 1. Model Performance
- [ ] Precision remains >= 0.95.
- [ ] Recall remains >= 0.95.
- [ ] F1-Score remains >= 0.95.
- [ ] Latency remains < 50ms per prediction.

## 2. API Contracts
- [ ] `/api/v1/predict` accepts standard text payload.
- [ ] `/api/v1/health` returns `status: "healthy"` and `model_loaded: true`.
- [ ] `/api/v1/metrics` correctly tracks request counts and latency.
- [ ] Liveness and Readiness probes respond with appropriate HTTP status codes.

## 3. UI Components
- [ ] Navigation bar routing works.
- [ ] Global contexts load correctly on refresh.
- [ ] Dashboard telemetry numbers update correctly based on metrics API.
