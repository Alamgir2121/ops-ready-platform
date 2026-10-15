# Architecture Documentation

## 1. Overview

Ops Ready Platform is a multi-container application managed by Docker Compose. It includes an Nginx reverse proxy, a FastAPI application served by Uvicorn, and a Redis service.

## 2. Architecture Diagram

```mermaid
flowchart TD
    Client[Client / Browser]
    Nginx[Nginx Reverse Proxy :80]
    API[FastAPI Application]
    Root[GET /]
    Health[GET /health]
    Visits[GET /api/v1/visits]
    Docs[Swagger UI /docs]
    Schema[OpenAPI /openapi.json]
    Redis[(Redis :6379)]

    Client --> Nginx
    Nginx --> API
    API --> Root
    API --> Health
    API --> Visits
    API --> Docs
    API --> Schema
    API -. "Application integration to verify" .-> Redis
```

**Note:** The diagram shows the current service layout and API routes. Direct application-to-Redis integration has not yet been verified.

## 3. Components

### Nginx

- Publishes HTTP port 80 to the host.
- Acts as the reverse proxy for incoming HTTP requests.
- Uses configuration from `nginx/default.conf`.

### FastAPI and Uvicorn

- The API runs in the `api` container.
- Uvicorn serves the FastAPI application.
- API implementation: `app/main.py`.
- Dependencies: `app/requirements.txt`.

### Redis

- Uses the `redis:7-alpine` image.
- Provides an in-memory data store.
- The container health check reported healthy during local validation.
- Application connectivity and persistence behavior still require verification.

### Docker Compose

- Defines and manages the API, Nginx, and Redis services.
- Configuration file: `compose.yaml`.

## 4. Request Flow

1. A client sends an HTTP request to `localhost` on port 80.
2. Nginx receives the request.
3. Nginx forwards the request according to its proxy configuration.
4. FastAPI handles the requested route.
5. The API returns an HTTP response through Nginx to the client.

## 5. API Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health response |
| GET | `/api/v1/visits` | Visit count response |
| GET | `/docs` | Swagger UI |
| GET | `/openapi.json` | OpenAPI schema |

## 6. Ports

| Component | Port | Exposure |
|---|---:|---|
| Nginx | 80 | Published on host |
| FastAPI/Uvicorn | 8000 | Container port |
| Redis | 6379 | Container port |

The actual network bindings should be confirmed against `compose.yaml`.

## 7. Operational Commands

Check services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs --tail 50
```

Rebuild and start:

```bash
docker compose up -d --build
```

Stop services:

```bash
docker compose down
```

Validate Compose configuration:

```bash
docker compose config --quiet
```

## 8. Validation Results

The following endpoints returned HTTP 200 during local testing:

- `GET /`
- `GET /health`
- `GET /docs`
- `GET /openapi.json`
- `GET /api/v1/visits`

The Redis container was reported healthy. Redis connectivity from the application and automated regression tests remain to be verified.

## 9. Troubleshooting

### API is not responding

```bash
docker compose ps
docker compose logs --tail 100 api
```

### Nginx returns an error

```bash
docker compose logs --tail 100 nginx
```

Check the upstream address and port in `nginx/default.conf`.

### Redis is unhealthy

```bash
docker compose logs --tail 100 redis
docker compose ps
```

### Configuration errors

```bash
docker compose config
```

## 10. Potential Improvements

- Add automated tests using pytest.
- Add CI using GitHub Actions.
- Add metrics, dashboards, and alerting.
- Add container image scanning.
- Verify Redis integration and define data persistence requirements.
- Evaluate Kubernetes deployment after the current platform is fully validated.
