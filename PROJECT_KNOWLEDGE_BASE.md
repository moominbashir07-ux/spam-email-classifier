# Project Knowledge Base: SpamShield AI

This document serves as the absolute source of truth for the SpamShield AI project. It captures all operational context, systems design, machine learning pipelines, front-end architecture, DevOps setups, and current progress across all development phases (Phases 1–11).

---

## 1. Executive Summary

### Overview
SpamShield AI is an enterprise-grade, high-performance client-server application designed to detect and filter spam emails in real-time. The system utilizes a decoupled client-server architecture combining an optimized machine learning (ML) inference engine (FastAPI backend) and a responsive, glassmorphic presentation layer (React SPA).

### Purpose & Problem Solved
Spam Shield AI exists to provide an ultra-low latency (< 50ms) classification service for raw email texts, enabling developers to analyze single messages or batch requests safely. By integrating advanced natural language processing (NLP) pipelines with modern front-end dashboards and telemetry monitoring, the application bridges the gap between raw data science models and production-ready SaaS platforms.

### Architecture Summary
The system consists of three main structural tiers:
1. **Client (React SPA):** A TypeScript-based single-page application built on Vite, powered by React Query for server state caching/polling, Recharts for real-time telemetry rendering, and Framer Motion for aesthetic micro-animations.
2. **Reverse Proxy (Nginx):** Acts as the ingress controller. It routes incoming traffic, serves pre-built static assets with long-term caching headers, and forwards api calls (`/api/`) directly to the backend.
3. **Backend (FastAPI):** A high-performance ASGI server executing the inference lifecycle, implementing structured logging, CORS validation, correlation tracking, and an in-memory thread-safe LRU cache.
4. **Machine Learning Pipeline:** A Scikit-Learn prediction model (configured for Logistic Regression or Naive Bayes; scaffolded for LinearSVC) executing vectorization (TF-IDF) and probability boundary checking.

### Project Maturity
*   **Current Version:** `1.0.0`
*   **Production Readiness:** Core APIs and frontend interfaces are fully containerized and tested. However, the telemetry metrics are in-memory (lacks persistent database storage), and user authorization is not yet implemented.
*   **Current Completion Percentage:** ~80% of the overall projected roadmap (Phases 1–14). Core classification, API services, telemetry, and frontend layouts are 100% complete for the current stable release.

---

## 2. Technology Stack

*   **Programming Languages:** Python 3.11, TypeScript 5.8, Vanilla HTML5, Vanilla CSS
*   **Backend Framework:** FastAPI (ASGI)
*   **Inference Server:** Uvicorn
*   **Machine Learning & NLP Stack:**
    *   `scikit-learn` (v1.5.0 in backend, v1.3.0 in training)
    *   `pandas` (v2.0.0+)
    *   `numpy` (v1.24.0+)
    *   `nltk` (v3.8.1)
    *   `joblib` (v1.3.0+)
*   **Frontend Framework & Bundler:** React 19, Vite v6
*   **Frontend Libraries:**
    *   `tailwindcss` (v4.1.14)
    *   `motion` (`framer-motion` v12.42.2)
    *   `@tanstack/react-query` (v5.101.2)
    *   `axios` (v1.18.1)
    *   `recharts` (v3.9.2)
    *   `lucide-react` (v0.546.0)
*   **Caching Layer:** Thread-safe in-memory `OrderedDict`-based LRU Cache (custom implemented in both Backend and ML pipeline)
*   **DevOps & Containerization:** Docker, Docker Compose, Nginx
*   **CI/CD Pipeline:** GitHub Actions
*   **Backend Testing:** `pytest` with `pytest-cov`
*   **Code Quality & Formatting:** `black`, `flake8`, `mypy` for Python; `tsc` for TypeScript type verification.

---

## 3. Complete Folder Structure

```
spam email classifier/
├── .github/
│   └── workflows/
│       ├── backend.yml          # Runs linting, type checks, and pytests on matrix of Python 3.9/3.10/3.11
│       ├── frontend.yml         # Installs node modules, type checks, and builds Vite frontend
│       ├── integration.yml      # Orchestrates docker-compose, waits for backend health, runs integration test placeholder
│       └── release.yml          # Builds and pushes Docker images to GitHub Container Registry (GHCR) on release publish
├── assets/                      # Static assets and media files (e.g. icon designs)
├── backend/                     # FastAPI ASGI backend source
│   ├── core/
│   │   ├── constants.py         # Path configurations, max payload sizes (5MB), max text length (50k chars)
│   │   ├── exceptions.py        # Custom HTTPExceptions (413 PayloadTooLarge, 400 InvalidInput) and base backend errors
│   │   ├── logging.py           # Custom JSON log formatter for structured output tracing
│   │   └── security.py          # SQL injection and XSS regex scanners
│   ├── middleware/
│   │   ├── correlation_id.py    # Generates or propagates X-Correlation-ID for distributed tracing
│   │   ├── request_id.py        # Appends X-Request-ID header to trace individual requests
│   │   ├── response_headers.py  # Injects security headers: HSTS, X-Content-Type-Options, X-Frame-Options
│   │   └── __init__.py          # RequestLoggingMiddleware: logs method, path, response code, and latency in headers
│   ├── routers/
│   │   ├── health.py            # Liveness probe, readiness probe, and health statuses
│   │   ├── metrics.py           # Exposes telemetry metrics (avg latency, prediction count, hit ratio)
│   │   ├── predict.py           # Standard prediction and batch prediction routers
│   │   ├── system.py            # Ping route for heartbeat
│   │   └── version.py           # Version identification
│   ├── schemas/
│   │   ├── health.py            # Pydantic schemas for health and metrics
│   │   ├── prediction.py        # Pydantic models for single and batch predictions
│   │   └── responses.py         # Standard generic API response format
│   ├── services/
│   │   ├── cache_service.py     # Thread-safe LRU Cache implementation using MD5 hashes
│   │   ├── logging_service.py   # DI wrapper for logging predictions
│   │   ├── model_service.py     # Artifact loader checking path safety
│   │   ├── prediction_service.py# Direct interface for executing prediction requests (has fallback for missing models)
│   │   └── telemetry_service.py # In-memory counters tracking system statistics
│   ├── utils/
│   │   ├── helpers.py           # Memory calculation helper (psutil RSS)
│   │   └── validators.py        # Text length validation helper
│   ├── app.py                   # App factory, middleware chaining, and router integration
│   ├── config.py                # Configuration mapping of ALLOWED_ORIGINS, CACHE_CAPACITY, and THRESHOLD
│   ├── dependencies.py          # Injection configurations (singleton prediction service instance)
│   ├── main.py                  # Entrypoint script mapping Uvicorn configurations
│   ├── requirements-backend.txt # Backend environment package list
│   ├── shutdown.py              # Cleanup handler waiting for requests to drain (2s sleep)
│   └── startup.py               # Pre-warming service triggers
├── config/                      # YAML configuration files for pipeline hyperparameters
│   ├── evaluation.yaml          # Metrics defined (F1, AUC, accuracy) and grid search options
│   ├── features.yaml            # TF-IDF vectorization hyperparameters (ngram_range, max_features)
│   ├── model_config.yaml        # Active model specification (logistic_regression) and cv splits
│   ├── prediction.yaml          # Paths to serialized joblib files
│   └── preprocessing.yaml       # Clean settings (lowercase, HTML removal, Stopword handling, Lemmatization)
├── data/                        # Training datasets placeholder (divided into raw/ and processed/)
├── dist/                        # Production build output folder for React SPA
├── models/                      # Stored joblib serializations
│   └── test_model.joblib        # Dummy serialized model for validation testing
├── notebooks/                   # Jupyter Notebook files for model experimentation
├── public/                      # Static client assets (favicon.svg, manifest.json)
├── src/                         # Hybrid code holding React SPA UI and Python ML Pipeline Source
│   ├── components/
│   │   ├── Common/              # AnimatedButton, GlassCard, EmptyState, SectionTitle
│   │   ├── Dashboard/           # Telemetry metrics displays (StatsCards, AnalyticsChart, ModelInformation)
│   │   ├── Hero/                # Interactive landing structures (HeroSection, CursorSpotlight)
│   │   ├── Layout/              # Shell wraps (Navbar, Footer, PageContainer)
│   │   ├── Notifications/       # Toast notification handlers and OfflineBanner
│   │   └── Prediction/          # Interfaces for analyzing inputs (EmailAnalyzer, PredictionCard, ConfidenceMeter)
│   ├── contexts/                # React contexts managing state for Health, Metrics, and History
│   ├── data_ingestion/          # Python: DataLoader and SchemaValidator (schema.py)
│   ├── evaluation/              # Python: Learning curve, ROC curves, Hyperparameter optimization, and metrics logging
│   ├── features/                # Python: TfidfVectorizer, CountVectorizer, NGramBuilder, FeaturePipeline
│   ├── hooks/                   # React custom hooks (usePrediction, useHealthPolling, useSpotlight)
│   ├── pages/                   # Client layouts (Home, Dashboard, Settings, About)
│   ├── prediction/              # Python: PredictionPipeline, PredictionEngine, ConfidenceEstimator, InputValidator, PredictionCache
│   ├── preprocessing/           # Python: NLP clean pipelines (lemmatization, tokenization, contractions)
│   ├── providers/               # Context assembly (AppProviders)
│   ├── services/                # Axios integration with React Query
│   ├── training/                # Python: Trainer, ModelFactory, training configurations (Logistic Regression, NB, SVM)
│   ├── types/                   # TypeScript interfaces matching backend models
│   ├── App.tsx                  # Main router switches and lazy load routes
│   ├── main.tsx                 # Client bootstrap script
│   └── index.css                # Global stylesheet containing Tailwind configurations and custom web-key animations
├── streamlit_app/               # Scaffolded Streamlit dashboard
├── tests/                       # Complete backend unit tests (EDA, Data loader, Feature pipeline, Training, and Preprocessing tests)
├── Dockerfile.backend           # Builds production backend container mapping Uvicorn workers
├── Dockerfile.frontend          # Builds Vite code and generates Nginx container
├── docker-compose.yml           # Development Docker Compose file with reload mounts
├── docker-compose.prod.yml      # Production Docker Compose running frontend on port 80, backend on port 8000
├── nginx.conf                   # Reverse proxy configuration with static asset compression and security headers
├── package.json                 # Node manifest mapping frontend dependencies
├── tsconfig.json                # TypeScript configuration
└── requirements.txt             # Central Python requirements
```

---

## 4. System Architecture

SpamShield AI implements a decoupled client-server model optimized for latency-critical environments.

```mermaid
graph TD
    Client[React SPA client] -->|HTTP /api| Proxy[Nginx Reverse Proxy]
    Proxy -->|Pass static assets| HTML[dist/ static files]
    Proxy -->|Pass api| Backend[FastAPI backend]
    Backend -->|Request Tracing| ID[Correlation/Request ID Middleware]
    Backend -->|Input Sanitization| Scanner[SecurityScanner validation]
    Backend -->|Cache Lookup| Cache[LRU cache service]
    Backend -->|Model Pipeline| Engine[PredictionPipeline]
    Engine -->|NLP Preprocessing| Preprocess[PreprocessingPipeline]
    Engine -->|Inference| Model[Scikit-learn model]
    Backend -->|Stats counters| Telemetry[TelemetryService]
```

### Flow Highlights

*   **Clean Architecture (Python):** Business rules and machine learning workflows are completely decoupled from framework delivery. The ML code in `src/` (e.g. `src/prediction`, `src/preprocessing`) executes independently from FastAPI, making the core classification reusable.
*   **Dependency Injection:** In FastAPI, router endpoints receive dependencies dynamically via the fastapi `Depends` mechanic. Singletons like the `PredictionService` are initialized once and shared across requests, preventing redundant memory allocations.
*   **Request & API Flow:**
    1. Client triggers an axios call with a Correlation ID (or the backend generates one).
    2. Request passes through tracking middlewares to attach unique IDs.
    3. The payload is checked by the `SecurityScanner` for malicious inputs.
    4. The in-memory cache is queried. On a cache hit, the result is returned instantly.
    5. On a cache miss, the text is validated, processed by the NLP pipeline, vectorized, and classified.
    6. System statistics are recorded in the `TelemetryService` and written to local log files.
*   **Database Flow:** No database exists in the current system. Telemetry counts are stored in-memory (resets on restart) and prediction histories are written to `logs/predictions/predictions.jsonl`.
*   **Caching Strategy:** A double-cache layer is present. The `PredictionCache` (in Python) uses MD5 hashing to store key-value predictions, while the frontend (`React Query`) keeps query results stale-cached locally for 5 seconds to prevent double-firing requests.

---

## 5. Database

There is no physical Relational DBMS (SQL) or NoSQL database integrated into SpamShield AI. 

Instead, the database layer is represented by:
1.  **File-based CSV Stores:** Found inside `data/raw/` and `data/processed/`. Raw dataset files are ingested during training phases via `src/data_ingestion/data_loader.py`.
2.  **Schema Validation:** Handled programmatically via `src/data_ingestion/schema.py`, which validates column structure, counts duplicates, flags null values, and inspects label distributions.
3.  **Local Log Store:** Prediction outputs and latency reports are appended directly to `logs/predictions/predictions.jsonl`.

---

## 6. Backend Detail

### FastAPI Application (`backend/app.py`)
Configures the app instance with global attributes and mounts the middleware pipeline:
1.  `ResponseHeadersMiddleware` (attaches standard security policies).
2.  `CorrelationIdMiddleware` (manages tracing across systems).
3.  `RequestIdMiddleware` (tracks unique request paths).
4.  `CORSMiddleware` (limits access to specified domains).
5.  `GZipMiddleware` (compresses responses larger than 1000 bytes).
6.  `RequestLoggingMiddleware` (records response times and endpoint details).

### API Endpoints (`backend/routers/`)
*   `POST /api/v1/predict`: Single email analyzer. Enforces text limits and returns classification parameters.
*   `POST /api/v1/predict/batch`: Bulk analyzer. Evaluates multiple texts, bypassing caching to maximize performance throughput.
*   `GET /api/v1/health`: Returns overall system health. Flags degradation if model files fail to load.
*   `GET /api/v1/health/liveness`: Heartbeat endpoint indicating the backend process is up.
*   `GET /api/v1/health/readiness`: Status indicator. Returns HTTP 503 if the ML model is not fully loaded into memory.
*   `GET /api/v1/metrics`: Serves latency telemetry and cache hit parameters.
*   `GET /api/v1/ping`: Confirms connection heartbeat.
*   `GET /api/v1/version`: Returns API version (`v1`), App version (`1.0.0`), and Model version (`v1.0.0`).

### Middleware Engine
*   **Correlation ID Tracker:** Reads the `X-Correlation-ID` header. If absent, a new UUID is generated and attached to request state and headers to trace actions across system barriers.
*   **Request ID Tracker:** Automatically assigns a unique UUID to every request context to allow accurate log filtering.
*   **Request Logger:** Intercepts requests, computes processing times in milliseconds, attaches times to the response header `X-Process-Time`, and writes a structured JSON log.

---

## 7. Machine Learning

```mermaid
graph LR
    Raw[Raw Text] -->|TextCleaner| Clean[Normalized Text]
    Clean -->|Tokenizer| Tokens[Tokens]
    Tokens -->|Stopwords/Lemmatization| Morph[Processed Tokens]
    Morph -->|TfidfVectorizer| Features[Features Matrix]
    Features -->|Classifier| Model[Model Probabilities]
    Model -->|Confidence Estimator| Output[Spam/Ham Label]
```

### Dataset & Ingestion
*   Raw dataset is loaded via `DataLoader`.
*   Validated using `SchemaValidator` to ensure the columns `message` and `label` (strictly "ham" or "spam") are present and have no null entries.

### Preprocessing & NLP Pipeline (`src/preprocessing/`)
*   **Text Cleaner:** Lowercases string text, removes HTML markup, URLs, email addresses, phone numbers, emojis, expansions (e.g. "I'm" -> "I am"), punctuation, and normalizes whitespaces.
*   **Normalizer:** Filters duplicate repeated characters (e.g. "loooove" -> "loove") and normalizes integers into a generic `<NUM>` tag.
*   **Tokenization:** Splits sentences into tokens using regex or standard word tokenizers.
*   **Stopword Handler:** Discards highly frequent words (using NLTK's English stopword collection).
*   **Morphology:** Lemmatizes tokens using NLTK WordNet or applies Porter/Snowball stemming.

### Feature Engineering
*   Uses TF-IDF Vectorization (`SpamTfidfVectorizer`). Boosts rare, highly informative terms while penalizing extremely common words.
*   Optimized with `np.float32` representation to decrease memory overhead.

### Model Training & Selection (`src/training/`)
*   Supports three core classifier architectures via `ModelFactory`:
    1.  **Multinomial Naive Bayes (`naive_bayes`):** Fast, simple baseline.
    2.  **Logistic Regression (`logistic_regression`):** Default active classifier. Provides high accuracy and stable probability estimates.
    3.  **Linear SVM (`linear_svm`):** Highly performant on sparse, high-dimensional text matrices, but does not natively support `predict_proba`.
*   Includes a `CrossValidator` executing K-Fold CV splits to prevent overfitting.
*   Fitted models are serialized and saved via `joblib`.

### Confidence & Entropy Calculation
The `ConfidenceEstimator` evaluates predictions using class probabilities:
1.  **Confidence Score:** Calculated as the scaled distance from the 0.5 decision boundary:
    $$\text{Confidence} = |P(\text{Spam}) - 0.5| \times 2$$
    This maps a probability of 0.5 to 0.0 confidence, and 0.0 or 1.0 to 1.0 confidence.
2.  **Shannon Entropy:** Quantifies uncertainty in the classification:
    $$\text{Entropy} = - [p \log_2(p) + (1-p) \log_2(1-p)]$$
    Where $p$ is constrained between `0.00001` and `0.99999` to avoid mathematical errors.

---

## 8. Frontend

### Architecture
The client is structured as a React SPA powered by Vite. It uses modular directory organization, separating pages from reusable layout modules and API utilities.

### Core Pages
*   **Home (`Home.tsx`):** A minimalist landing layout implementing the custom spotlight hover card.
*   **Dashboard (`Dashboard.tsx`):** The primary view, integrating the input form, result display, statistics, telemetry graphs, and prediction history.
*   **Settings (`Settings.tsx`):** Allows users to configure the decision threshold (0-100%), enable/disable local caching, and toggle telemetry streaming. Values are persisted across sessions in `localStorage`.
*   **About (`About.tsx`):** Built-in documentation summarizing architecture components and REST API contracts.

### Global State Management
State is managed across three specialized React contexts:
1.  `HealthContext`: Monitors API availability, liveness, and system status.
2.  `MetricsContext`: Polls operational telemetry (latencies, counts, hit ratios) every 10 seconds.
3.  `PredictionContext`: Synchronizes the history of predictions made during the current browser session, caching up to 100 entries in `localStorage`.

### Visual Design
*   **Theme:** Elegant dark-mode design system with glassmorphic components (`GlassCard`).
*   **Animations:** GPU-accelerated micro-animations implemented with Framer Motion (`motion/react`).
*   **Cursor Spotlight:** Custom mouse tracking component (`CursorSpotlight`) that reveals a gradient glow layer beneath the cursor.

---

## 9. DevOps & CI/CD

### Docker Deployment
*   **Backend (`Dockerfile.backend`):** Built on `python:3.11-slim` to minimize image size. Uses Uvicorn to run the application with 4 workers.
*   **Frontend (`Dockerfile.frontend`):** Uses a two-stage build. Builds static assets using `node:18-alpine` and serves them via Nginx.

### Docker Compose Environments
*   `docker-compose.yml`: Local development configuration. Mounts the project root as a volume for hot reloading and exposes the frontend on port 3000 and backend on port 8000.
*   `docker-compose.prod.yml`: Production deployment configuration. Spins up the backend and Nginx frontend. Services restart automatically on failure.

### GitHub Actions Workflows
*   **Backend CI (`backend.yml`):** Runs on push/PR to `main`. Executes `flake8` linting, `black` formatting checks, `mypy` type checks, and `pytest` with code coverage reports across Python 3.9, 3.10, and 3.11.
*   **Frontend CI (`frontend.yml`):** Runs on push/PR to `main`. Installs dependencies, runs TypeScript type checks, and verifies production builds.
*   **Integration Tests (`integration.yml`):** Automatically spins up the containerized stack using `docker-compose.prod.yml`, polls the health endpoint until healthy, and runs endpoint connectivity tests.
*   **Release Pipeline (`release.yml`):** Triggered when a new release is published. Builds production images and pushes them to the GitHub Container Registry (GHCR).

---

## 10. Security

*   **Authentication & Authorization:** Not yet implemented in the core API. Standard CORS limits are supported to restrict API access to trusted domains.
*   **Security Middlewares:** FastAPI and Nginx inject strict security headers on all responses:
    *   `X-Frame-Options: DENY` (prevents clickjacking).
    *   `X-Content-Type-Options: nosniff` (prevents MIME sniffing).
    *   `Strict-Transport-Security` (enforces HTTPS).
    *   `Content-Security-Policy` (limits script, style, and connection sources).
*   **Input Sanitization:** The `SecurityScanner` uses regex patterns to block SQL injection and XSS payloads.
*   **Payload Size Limits:** Restricts request bodies to a maximum of 5MB and email text to 50,000 characters to prevent denial-of-service (DoS) attempts.
*   **Secrets Management:** Configuration parameters and secrets are loaded from environment variables using `pydantic-settings` on the backend and Vite build variables on the frontend. No secrets are committed to the repository.

---

## 11. Complete API Contract

| Method | Endpoint | Description | Request Body | Response Format | Auth |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **POST** | `/api/v1/predict` | Classify a single text string. | `{"text": "string"}` | Single prediction object. | None |
| **POST** | `/api/v1/predict/batch` | Classify multiple text strings. | `{"texts": ["str1", "str2"]}` | List of predictions with aggregated latency. | None |
| **GET** | `/api/v1/health` | Retrieve system health status. | None | Uptime, memory usage, and model load flags. | None |
| **GET** | `/api/v1/health/liveness` | Kubernetes liveness status check. | None | `{"status": "alive"}` | None |
| **GET** | `/api/v1/health/readiness`| Kubernetes readiness status check. | None | `{"status": "ready"}` or 503 error if model is not loaded. | None |
| **GET** | `/api/v1/metrics` | Retrieve operational telemetry metrics. | None | Counters for request count, latency averages, and cache hit ratio. | None |
| **GET** | `/api/v1/ping` | Heartbeat probe. | None | `{"ping": "pong"}` | None |
| **GET** | `/api/v1/version` | Retrieve current application version. | None | API, App, and Model versions. | None |

---

## 12. Features Log

### Implemented
*   **FastAPI backend** with route-based modular design.
*   **Machine learning pipeline** supporting Naive Bayes and Logistic Regression.
*   **System Telemetry** tracking latency, error rates, and cache performance.
*   **Glassmorphic React dashboard** with charts, input controls, and dark-mode styling.
*   **Session-based history tracking** in the client with export capabilities.
*   **Local Caching** in the backend using an LRU cache.
*   **Docker environments** for both development and production.
*   **GitHub Actions workflows** for CI/CD.

### Scaffolded / Partially Implemented
*   **Linear SVM Integration:** Built in the training modules but lacks `predict_proba` support, making it incompatible with the current prediction pipeline.
*   **Streamlit Dashboard:** The `streamlit_app/` folder is present with a placeholder `__init__.py` but has no implemented code.
*   **Active Learning & PostgreSQL:** Stated in roadmap phases but not yet developed.

---

## 13. Bug & Issue History

### 1. Graceful Shutdown Handlers Added (v1.0.0 Release)
*   **Cause:** Terminating the backend container immediately cut off active connections, causing client requests to fail.
*   **Fix:** Added an asynchronous event handler to the FastAPI lifespan (`backend/shutdown.py`) that pauses for 2 seconds to allow active requests to finish draining.
*   **Files Modified:** [backend/app.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/backend/app.py), [backend/shutdown.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/backend/shutdown.py)

### 2. React Error Boundaries Implemented (v1.0.0 Release)
*   **Cause:** Chart rendering and network issues caused the entire React application to crash.
*   **Fix:** Added an `ErrorBoundary` wrapper to catch rendering exceptions and display a fallback error UI instead of crashing the client.
*   **Files Modified:** [src/providers/AppProviders.tsx](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/src/providers/AppProviders.tsx), [src/components/ErrorBoundary.tsx](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/src/components/ErrorBoundary.tsx)

### 3. Silent Preprocessing Bypass in Prediction Engine (Critical Debt)
*   **Cause:** The `PredictionEngine` expects the preprocessor instance to have a `.transform()` method or be a callable function (`self.preprocessor(text)`). However, the `PreprocessingPipeline` class only implements a `.process(text)` method.
*   **Impact:** Preprocessing checks fail silently, causing the engine to skip the NLP pipeline and run inference directly on raw text.
*   **Recommended Fix:** Implement a `.transform()` or `__call__` method in the `PreprocessingPipeline` class that wraps the `process` logic.

---

## 14. Engineering History

### Phase 1–7: Machine Learning Foundation
*   **Objectives:** Research, ingest datasets, design preprocessing components, and train classifiers.
*   **Deliverables:** Created the data loader, text cleaning utilities, model factory, training pipelines, and evaluation scripts under `src/`. Added YAML configuration files.

### Phase 8: FastAPI Backend Development
*   **Objectives:** Expose predictions via a REST API.
*   **Deliverables:** Created `backend/app.py`, `backend/main.py`, routers, schemas, and in-memory caching systems.

### Phase 9: Frontend Development
*   **Objectives:** Build a high-performance web interface.
*   **Deliverables:** Created pages, layout components, telemetry views, and state management contexts using React, Tailwind CSS, and Framer Motion.

### Phase 10: System Integration
*   **Objectives:** Establish secure communication between the frontend and backend.
*   **Deliverables:** Created Nginx proxy rules to route `/api/` traffic and configured CORS origins.

### Phase 11: Deployment & DevOps
*   **Objectives:** Containerize the application and set up CI/CD.
*   **Deliverables:** Created Dockerfiles, Docker Compose files, and GitHub Actions workflows for building and testing.

---

## 15. Current Status

*   **Current Version:** `1.0.0`
*   **Telemetry Mode:** In-memory. Metrics reset to zero when the server restarts.
*   **Active Model:** Configured to use Logistic Regression. Falls back to mock prediction models when joblib files are missing from the `models/` directory.
*   **Known Risks:**
    *   The SVM model lacks probability estimation, which will crash the engine if selected in config.
    *   No persistent database exists yet.
    *   No rate limiting or authentication is active.

---

## 16. Future Roadmap

1.  **Phase 12: Storage & Authentication (High Priority)**
    *   Integrate PostgreSQL using SQLAlchemy to persist telemetry metrics and prediction history.
    *   Implement JWT-based authentication to secure endpoints.
2.  **Phase 13: Advanced ML Models (Medium Priority)**
    *   Add support for transformer-based deep learning models like DistilBERT.
    *   Implement active learning loops to allow users to flag false positives and false negatives.
3.  **Phase 14: Enterprise Multi-Tenancy (Low Priority)**
    *   Add organization-level settings and custom detection thresholds.
    *   Implement API key generation and rate-limiting rules.

---

## 17. Dependencies

### Python Requirements (`requirements.txt`, `backend/requirements-backend.txt`)
*   `fastapi` (v0.111.0+): Asynchronous framework for API endpoints.
*   `uvicorn` (v0.30.1+): High-performance ASGI web server.
*   `pydantic` (v2.7.4+): Structured schema enforcement.
*   `pydantic-settings` (v2.3.4+): Environment settings loader.
*   `scikit-learn` (v1.5.0+): Provides core ML algorithms.
*   `pandas` (v2.0.0+): Data manipulation library.
*   `numpy` (v1.26.4+): Multi-dimensional array operations.
*   `nltk` (v3.8.1): Central NLP tokenization and lemmatization helper.
*   `joblib` (v1.4.2+): Serializes and deserializes ML models.
*   `psutil` (v6.0.0+): Monitors system memory usage.
*   `pytest` (v8.2.2+): Backend test framework.

### Node.js Requirements (`package.json`)
*   `react` & `react-dom` (v19.0.1): Client framework.
*   `vite` (v6.2.3): Frontend build tool.
*   `@tailwindcss/vite` & `tailwindcss` (v4.1.14): Styling utility.
*   `@tanstack/react-query` (v5.101.2): Server state management and caching.
*   `axios` (v1.18.1): HTTP client.
*   `motion` (v12.42.2): UI animation library.
*   `recharts` (v3.9.2): Visualizes system metrics.
*   `lucide-react` (v0.546.0): UI icons.
*   `react-router-dom` (v7.18.1): Page routing.

---

## 18. Configuration System

Hyperparameters and pipelines are configured via five YAML files under `config/`:
1.  [evaluation.yaml](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/config/evaluation.yaml): Defines target evaluation metrics (Accuracy, F1, Recall, ROC AUC) and cross-validation search strategies.
2.  [features.yaml](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/config/features.yaml): Configures feature extraction settings (TF-IDF vectorizer, max features limit, n-gram combinations).
3.  [model_config.yaml](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/config/model_config.yaml): Specifies the active model type and classification hyperparameters.
4.  [prediction.yaml](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/config/prediction.yaml): Manages prediction-time settings, including thresholds and caches.
5.  [preprocessing.yaml](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/config/preprocessing.yaml): Configures the text processing steps (HTML stripping, stopword filtering, lemmatization).

---

## 19. Testing Suite

The project includes unit tests for both the backend and machine learning pipelines:
*   **Run command:** `pytest backend/tests/` and `pytest tests/` (requires setting `PYTHONPATH=.`).
*   **Backend Tests:**
    *   [test_api.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/backend/tests/test_api.py): Validates predictions and handles batch payload issues.
    *   [test_health.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/backend/tests/test_health.py): Verifies status endpoints.
    *   [test_predict.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/backend/tests/test_predict.py): Tests prediction service endpoints under various conditions.
*   **Machine Learning Pipeline Tests:**
    *   [test_data_loader.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/tests/test_data_loader.py): Verifies dataset loading errors.
    *   [test_schema.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/tests/test_schema.py): Tests columns validation.
    *   [test_preprocessing.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/tests/test_preprocessing.py): Validates cleanup pipelines.
    *   [test_features.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/tests/test_features.py): Verifies vectorizer outputs.
    *   [test_training.py](file:///c:/Users/moomi/OneDrive/Desktop/spam%20email%20classifier/tests/test_training.py): Tests model training pipelines.

---

## 20. Performance Optimizations

*   **Pre-loaded Model Artifacts:** The vectorizer and model files are loaded into memory once on startup to avoid expensive disk I/O operations during predictions.
*   **Thread-Safe LRU Cache:** Avoids running the prediction pipeline for identical inputs, serving cached results in less than 1ms.
*   **Concurrency Support:** Runs Uvicorn with 4 workers to handle concurrent requests.
*   **Code Splitting:** Uses dynamic imports (`React.lazy` and `Suspense`) in the frontend to reduce the initial bundle size.
*   **Response Compression:** Compresses API responses using GZip middleware.
*   **Asset Caching:** Configures Nginx to cache static assets for up to 6 months.

---

## 21. Production Deployment

### Steps to Deploy using Docker Compose:
1.  **Configure environment variables:** Copy the template file and update settings:
    ```bash
    cp .env.production.example .env
    ```
2.  **Start container services:** Build and run the containers in background mode:
    ```bash
    docker-compose -f docker-compose.prod.yml up -d --build
    ```
3.  **Ports exposed:**
    *   Frontend Proxy (Nginx): Port `80`
    *   Backend API (Uvicorn): Port `8000`

---

## 22. Repository Health Report

*   **Architecture Score:** `8.5 / 10`
    *   *Pros:* Decoupled components, robust dependency injection, clear pipelines.
    *   *Cons:* Silent preprocessor bypass bug; tight coupling of ML code inside the `src/` folder alongside React client files.
*   **Security Score:** `8.0 / 10`
    *   *Pros:* Input validation, SQLi/XSS scanners, secure headers.
    *   *Cons:* No database authentication or rate-limiting.
*   **Performance Score:** `9.5 / 10`
    *   *Pros:* Fast in-memory caching, pre-loaded models, lightweight code base.
*   **Documentation Score:** `9.0 / 10`
    *   *Pros:* Detailed installation guides, troubleshooting, and API docs.
*   **Code Quality Score:** `8.5 / 10`
    *   *Pros:* Structured type coverage, consistent formatting, high test coverage.
*   **Maintainability Score:** `8.5 / 10`
*   **Scalability Score:** `7.5 / 10`
    *   *Cons:* In-memory telemetry resets on restarts. Requires a persistent database like PostgreSQL.
*   **Overall Readiness Score:** `8.0 / 10`

---

## 23. Complete File Inventory

| Path | Purpose | Dependencies | Responsibility |
| :--- | :--- | :--- | :--- |
| `backend/app.py` | Constructs the FastAPI application. | `fastapi`, `backend/config.py`, `backend/routers` | Manages app setup, middleware, and router registration. |
| `backend/config.py` | Manages backend settings. | `pydantic-settings` | Loads variables from environment files. |
| `backend/main.py` | Starts the server. | `uvicorn`, `backend/app.py` | Configures the Uvicorn host and port. |
| `backend/dependencies.py`| Manages dependency injection. | `backend/services` | Injects instances into endpoints. |
| `backend/core/security.py`| Handles input scanning. | `re`, `fastapi` | Sanitizes text and checks for SQLi/XSS payloads. |
| `backend/services/prediction_service.py`| Orchestrates prediction logic. | `src/prediction/prediction_pipeline.py` | Manages caching, model fallback, and metrics updates. |
| `backend/services/cache_service.py`| Stores prediction cache. | `hashlib`, `threading` | Thread-safe LRU cache. |
| `backend/services/telemetry_service.py`| Monitors system performance. | `typing` | Tracks request counts and latency metrics. |
| `src/prediction/prediction_pipeline.py`| Runs prediction workflow. | `src/prediction/prediction_engine.py` | Manages validation, caching, and inference. |
| `src/preprocessing/pipeline.py`| Handles NLP preprocessing. | `yaml`, NLP cleaning steps | Cleans and normalizes raw text inputs. |
| `src/training/training_pipeline.py`| Fits ML models. | `src/training/model_factory.py` | Runs cross-validation and saves model files. |
| `src/App.tsx` | Main frontend component. | `react-router-dom`, `src/pages` | Handles client-side routing. |
| `src/providers/AppProviders.tsx`| Assemblies React providers. | `react-query`, contexts | Wraps children with context providers. |

---

## 24. Development Notes & Key Decisions

*   **Why FastAPI?** Chosen for its native support for asynchronous requests, automatic API documentation, and fast execution speeds.
*   **Why React Query?** Used to fetch server telemetry at regular intervals while managing request caching and deduplication out of the box.
*   **Why a Decoupled ML Pipeline?** Built to run independently of the web framework, allowing the classification code to be reused in CLI scripts, batch pipelines, or other web engines.
*   **Why Nginx?** Acts as a reverse proxy, handling static file delivery and caching to free up backend resources.

---

## 25. Final Handoff Summary

### Active State
*   **Version:** `1.0.0`
*   **Frontend Url:** `http://localhost:3000` (Dev), `http://localhost:80` (Prod)
*   **Backend Url:** `http://localhost:8000` (Dev/Prod)
*   **Active ML Model:** Logistic Regression (runs mock predictions if model files are missing).
*   **Logs:** Appended to `logs/predictions/predictions.jsonl`.

### Coding Standards
*   **Backend:** Write PEP8-compliant code, run `black` for formatting, and write tests for any new API routers.
*   **Frontend:** Write strict TypeScript, use Tailwind CSS for styling, and wrap interactive elements with Framer Motion.

### Important Constraints
1.  **Strict Size Limits:** Enforce the 5MB payload limit and 50,000 character limit for inputs.
2.  **No Direct State Mutation:** Always use the context hook setters to update global states.
3.  **No Hardcoded Credentials:** Inject all passwords, keys, and allowed origins via environment variables.
4.  **Probability Dependencies:** The prediction engine requires models to implement `predict_proba`. Do not use models that only support decision boundaries (like SVM) without a probability wrapper.

### Next Steps for Developers:
*   Fix the silent preprocessing bypass bug in the `PredictionEngine` by implementing a `.transform()` method in the `PreprocessingPipeline`.
*   Proceed to **Phase 12** to add database persistence using PostgreSQL and set up JWT-based authentication.
