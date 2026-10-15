# Ops Ready Platform

A containerized application platform built with FastAPI, Nginx, Redis, and Docker Compose.

## Overview

Ops Ready Platform is a hands-on DevOps project demonstrating container orchestration, reverse proxy routing, health checks, and API documentation.

## Architecture

```mermaid
flowchart LR
    C[Client] --> N[Nginx :80]
    N --> A[FastAPI]
    A --> H[/Health Endpoint/]
    A --> V[/Visits Endpoint/]
    A -. "Integration to verify" .-> R[(Redis)]
```

## Technology Stack

- **FastAPI** — REST API
- **Uvicorn** — ASGI application server
- **Nginx** — Reverse proxy
- **Redis** — In-memory data store
- **Docker Compose** — Multi-container application management

## Prerequisites

- Docker Desktop
- Docker Compose
- Git

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Alamgir2121/ops-ready-platform.git
cd ops-ready-platform
```

Start the services:

```bash
docker compose up -d --build
```

Check service status:

```bash
docker compose ps
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health status |
| GET | `/docs` | Swagger API documentation |
| GET | `/openapi.json` | OpenAPI schema |
| GET | `/api/v1/visits` | Visit count response |

## API Testing

```bash
curl http://localhost/
curl http://localhost/health
curl http://localhost/api/v1/visits
```

Open Swagger UI in your browser:

http://localhost/docs

## Project Structure

```text
ops-ready-platform/
├── app/
│   ├── main.py
│   └── requirements.txt
├── nginx/
│   └── default.conf
├── docs/
│   └── architecture.md
├── .gitignore
├── Dockerfile
├── compose.yaml
└── README.md
```

## Documentation

See [Architecture Documentation](docs/architecture.md) for service responsibilities, request flow, and troubleshooting.

## Current Validation

The following endpoints returned HTTP 200 during local testing:

- `/`
- `/health`
- `/docs`
- `/openapi.json`
- `/api/v1/visits`

Redis integration and visit-count persistence require separate verification.

## Future Improvements

- Automated API tests with pytest
- CI pipeline with GitHub Actions
- Container image security scanning
- Prometheus metrics and Grafana dashboards
- Kubernetes deployment
- Centralized logging and alerting

## License

No license has been specified yet.
