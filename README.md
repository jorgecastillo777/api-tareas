# api-tareas

API REST de tareas de un tablero Scrum (Flask + PostgreSQL), usada en el taller de Kubernetes en Killercoda.

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Servicio, versión y Pod que responde |
| GET | `/health` | Liveness (el proceso responde) |
| GET | `/ready` | Readiness (la base de datos responde) |
| GET | `/tareas[?estado=...]` | Listar tareas |
| GET | `/tareas/<id>` | Obtener una tarea |
| POST | `/tareas` | Crear `{"titulo": "...", "estado": "pendiente", "puntos": 3}` |
| PUT | `/tareas/<id>` | Actualizar campos |
| DELETE | `/tareas/<id>` | Eliminar |
| GET | `/resumen` | Tareas y puntos por estado |

Estados válidos: `pendiente`, `en_progreso`, `hecho`.

## Desarrollo local con Docker Compose

```bash
cp .env.example .env
docker compose up -d --build
docker compose exec api python -m app.db   # datos iniciales
curl localhost:8000/tareas
```

## Estructura

```
app/            código de la API
tests/          pruebas automatizadas (pytest)
k8s/            manifiestos de Kubernetes
.github/        pipeline CI/CD (lint → test → imagen en GHCR)
Dockerfile, docker-compose.yml
```
