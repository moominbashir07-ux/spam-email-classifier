# Deployment Guide

## Production Deployment using Docker Compose

1. **Clone the repository on the target server:**
   ```bash
   git clone <repo-url>
   cd spamshield-ai
   ```

2. **Configure Environment Variables:**
   Copy `.env.production.example` to `.env` and update the values.
   ```bash
   cp .env.production.example .env
   ```

3. **Start the services:**
   ```bash
   docker-compose -f docker-compose.prod.yml up -d --build
   ```

## Kubernetes Deployment (Conceptual)
1. Push images to a container registry (handled by GitHub Actions).
2. Apply Deployments and Services for both Frontend and Backend.
3. Use an Ingress controller to route traffic to the Frontend and Backend services.
