# Sereact Product Matching (Local-first)
FastAPI API + FAISS/Qdrant + MongoDB + optional Cassandra + Triton client + Gradio UI.
Run with Docker Compose. Portable to Kubernetes.

## Quickstart
```bash
1) docker compose up -d
2) make seed
3) make index
4) make e2e
```
UI: http://localhost:7860 | API: http://localhost:8080/health

## Endpoints
- `POST /index` - Build vectors from sample data
- `POST /match` - Upload image, get best match
- `GET /health` - Service readiness check

## Features
- Local-first architecture with cloud scaling
- Multi-modal embeddings with Triton
- Hybrid vector search (Qdrant/FAISS)
- Structured logging with correlation IDs
- Kubernetes-ready deployment
