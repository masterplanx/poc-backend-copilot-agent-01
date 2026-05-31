# JWT FastAPI Backend

Este proyecto incluye una aplicación Web API en **Python + FastAPI** para autenticación JWT.

## Estructura

- `/backend`: aplicación FastAPI gestionada con Poetry.
- `/backend/Dockerfile`: imagen de la API.
- `/docker-compose.yml`: despliegue local con Docker Compose.

## Requisitos

- Docker y Docker Compose

## Levantar con Docker

Desde la raíz del proyecto:

```bash
docker compose up --build
```

La API quedará disponible en `http://localhost:8000`.

## Endpoints

### 1) Obtener token

`POST /token`

Body JSON:

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Respuesta:

```json
{
  "access_token": "<jwt>",
  "refresh_token": "<jwt>",
  "token_type": "bearer",
  "expires_in": 300
}
```

### 2) Refrescar token

`POST /refresh`

Body JSON:

```json
{
  "refresh_token": "<jwt>"
}
```

Respuesta:

```json
{
  "access_token": "<jwt>",
  "token_type": "bearer",
  "expires_in": 300
}
```

### 3) Healthcheck

`GET /health` → `{"status":"ok"}`

## Uso con Poetry (opcional, sin Docker)

```bash
cd backend
poetry install
poetry run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
