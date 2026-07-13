# API Documentation

## Base URL
`http://localhost:8000/api/v1`

## Endpoints

### `POST /predict`
Submit text for spam prediction.
**Request Body:**
```json
{
  "text": "Your email content here."
}
```
**Response:**
```json
{
  "prediction_label": "Spam",
  "confidence_score": 0.95,
  "spam_probability": 0.95,
  "entropy_score": 2.1,
  "latency_ms": 12.5,
  "timestamp": "2024-05-15T12:00:00.000Z"
}
```

### `POST /predict/batch`
Submit multiple texts for spam prediction.
**Request Body:**
```json
{
  "texts": ["Email 1", "Email 2"]
}
```

### `GET /health`
Liveness and Readiness probe.
**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "model_loaded": true
}
```

### `GET /metrics`
Retrieve telemetry metrics.
**Response:**
```json
{
  "prediction_count": 100,
  "average_latency_ms": 15.2,
  "error_count": 0,
  "cache_hit_ratio": 0.0
}
```
