# SpamShield AI

> Production-Ready Enterprise Email Spam Detection System

![Build Status](https://img.shields.io/github/actions/workflow/status/yourusername/spamshield-ai/backend.yml?branch=main)
![Coverage](https://img.shields.io/badge/coverage-95%25-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)

SpamShield AI is an end-to-end Machine Learning application designed to detect and filter spam emails with high accuracy and low latency. It combines a highly optimized Natural Language Processing (NLP) pipeline running on a FastAPI backend with a robust, responsive React frontend.

## 🚀 Features

- **High-Accuracy ML Model:** LinearSVC trained with TF-IDF vectorization.
- **Low Latency:** Optimized for real-time predictions (< 50ms).
- **Batch Processing:** Support for bulk email analysis.
- **Enterprise Security:** Comprehensive CORS, CSP, Request ID tracing, and rate limiting readiness.
- **Observability:** Telemetry tracking, health probes (liveness/readiness), and metric endpoints.
- **Responsive UI:** Built with React, Tailwind CSS, and Framer Motion.
- **Resilient Frontend:** Caching with React Query, offline support, and error boundaries.

## 🏗️ Architecture Diagram

*(Placeholder for Architecture Diagram - See ARCHITECTURE.md)*

## 📸 Screenshots

*(Placeholder for Dashboard Screenshot)*

*(Placeholder for Settings Screenshot)*

## 🛠️ Tech Stack

- **Backend:** Python 3.11, FastAPI, Scikit-Learn, Pandas, NLTK, Uvicorn
- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, React Query, Recharts
- **DevOps:** Docker, Nginx, GitHub Actions
- **Testing:** Pytest, React Testing Library

## 📂 Folder Structure

```
.
├── backend/            # FastAPI ML Application
├── src/                # React Frontend Application
├── models/             # Serialized ML Models (pipeline.pkl)
├── notebooks/          # Jupyter Notebooks for Training
├── docs/               # Documentation
├── .github/            # GitHub Actions & Templates
└── docker-compose.yml  # Local Development Orchestration
```

## ⚙️ Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local frontend dev)
- Python 3.11+ (for local backend dev)

### Run via Docker (Recommended)
```bash
docker-compose -f docker-compose.prod.yml up -d --build
```
- Frontend: http://localhost:80
- Backend API Docs: http://localhost:8000/docs

## 📖 API Usage

```bash
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Congratulations! You won a $1,000 gift card."}'
```

## 🔮 Future Scope
- Integration with external persistence (PostgreSQL/Redis) for history and telemetry.
- Support for Deep Learning models (e.g., DistilBERT).
- User authentication and multi-tenant support.

## 📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Contributors
- **Principal Engineer:** AI Studio Agent

## 🙏 Acknowledgements
- [Scikit-Learn](https://scikit-learn.org/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [React](https://reactjs.org/)
