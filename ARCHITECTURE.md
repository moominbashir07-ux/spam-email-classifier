# Architecture Document

## Overview
SpamShield AI follows a decoupled client-server architecture with a clear separation between the ML prediction engine (Backend) and the presentation layer (Frontend).

## Components
1. **Client (React SPA)**
   - Responsible for user interactions.
   - Hosted via Nginx in production.
   - Communicates with Backend via REST over HTTP.
2. **Reverse Proxy (Nginx)**
   - Entry point for all traffic.
   - Serves static frontend files.
   - Proxies `/api/` requests to the Backend.
3. **Backend (FastAPI)**
   - Handles API requests, validation, and middleware logic.
   - Loads the serialized `pipeline.pkl` model into memory on startup.
   - Exposes Liveness and Readiness probes.
4. **Machine Learning Engine**
   - Core Python logic utilizing Scikit-Learn.
   - Pre-trained LinearSVC model with TF-IDF vectorization.

## Deployment Strategy
- **Containerization:** Both Frontend and Backend are containerized using Docker.
- **Orchestration:** Managed locally using Docker Compose. Ready for Kubernetes deployment via Helm or raw manifests.
- **CI/CD:** GitHub Actions manages linting, testing, building, and publishing images to GHCR.
