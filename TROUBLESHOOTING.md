# Troubleshooting Guide

## Backend Fails to Start
- **Error:** `Model missing`
- **Solution:** Ensure `pipeline.pkl` exists in the `models/` directory.

## Frontend Cannot Connect to Backend
- **Error:** CORS errors in the browser console.
- **Solution:** Check the `ALLOWED_ORIGINS` environment variable in the backend to ensure it matches the frontend's URL.

## High Latency
- **Solution:** Check the `metrics` endpoint. If average latency is high, ensure the backend is running with sufficient CPU resources and that multiple workers are configured in Uvicorn (`--workers`).
