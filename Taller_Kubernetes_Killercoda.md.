# Taller práctico: de Docker a Kubernetes con CI/CD en Linux (Killercoda)

**Entorno:** Linux en [Killercoda.com](https://killercoda.com), con dos playgrounds:
- **Ubuntu**, para Docker, Dockerfile y Docker Compose.
- **Kubernetes**, un clúster kubeadm con los nodos `controlplane` y `node01`.

**Complementos:** Git, GitHub, GitHub Actions y GitHub Container Registry (GHCR)
**Aplicación del taller:** `api-tareas`, una API REST en Python (Flask) con PostgreSQL que gestiona las tareas de un tablero Scrum.
**Duración estimada:** 60 minutos (video)

---

## Tabla de contenido

0. [Objetivos, temas del curso y conceptos](#0-objetivos-temas-del-curso-y-conceptos)
1. [El taller como un Sprint (Scrum)](#1-el-taller-como-un-sprint-scrum)
2. [Git y GitHub: el repositorio](#2-git-y-github-el-repositorio)
3. [CI/CD con GitHub Actions y GHCR](#3-cicd-con-github-actions-y-ghcr)
4. [Linux y Docker en Killercoda (Ubuntu)](#4-linux-y-docker-en-killercoda-ubuntu)
5. [Docker Compose: la app completa en local](#5-docker-compose-la-app-completa-en-local)
6. [Kubernetes: reconocimiento del clúster](#6-kubernetes-reconocimiento-del-clúster)
7. [Fundamentos: Pods, labels, Deployments y Services](#7-fundamentos-pods-labels-deployments-y-services)
8. [Despliegue de api-tareas en Kubernetes](#8-despliegue-de-api-tareas-en-kubernetes)
9. [Monitoreo y verificación de servicios](#9-monitoreo-y-verificación-de-servicios)
10. [Escalabilidad](#10-escalabilidad)
11. [Despliegue continuo: nueva versión y rollback](#11-despliegue-continuo-nueva-versión-y-rollback)
12. [Persistencia y respaldos](#12-persistencia-y-respaldos)
13. [Seguridad](#13-seguridad)
14. [Troubleshooting](#14-troubleshooting)
15. [Cierre: limpieza, Sprint Review y retrospectiva](#15-cierre-limpieza-sprint-review-y-retrospectiva)
- [Anexo A: guion de grabación](#anexo-a-guion-de-grabación-del-video-60-minutos)
- [Anexo B: cheat sheet](#anexo-b-cheat-sheet)

---

## 0. Objetivos, temas del curso y conceptos

### Objetivo general
Llevar una aplicación real desde el código hasta un clúster de Kubernetes. El recorrido es: código → pruebas y linter → imagen Docker → registro (GHCR) → despliegue, escalado, monitoreo y actualización en Kubernetes, todo en un entorno Linux.

### Temas del semestre aplicados en el taller

| Tema del curso | Dónde se aplica |
|---|---|
| Linux y comandos de terminal | Secciones 4 y 6 (`uname`, `free`, `df`, `ssh`, `curl`, `openssl`, `sed`) |
| Gestión de archivos y directorios | Secciones 2, 4 y 12 (estructura del repo, `ls`, `cat`, `/mnt/backups`) |
| Gestión de procesos y servicios | Secciones 4 y 6 (`ps`, `systemctl`, `journalctl`; kubelet y docker son servicios systemd) |
| Docker | Secciones 4 y 5 |
| Imágenes y contenedores | Secciones 4, 7 y 8 (`docker build/run`, `crictl`, Pods) |
| Dockerfile | Sección 4.3 |
| Docker Compose | Sección 5 y tabla de equivalencias Compose → Kubernetes (8.8) |
| Redes de contenedores | Secciones 4.5, 7.4 y 13.3 (red bridge, DNS, Services, NetworkPolicy) |
| Variables de entorno | Secciones 4.5, 5 y 8.2 (`-e`, `.env`, ConfigMap) |
| Gestión de secretos | Secciones 3, 8.2 y 13 (`GITHUB_TOKEN`, `.env` fuera de Git, Secret de K8s) |
| Healthchecks | `HEALTHCHECK` de Docker, `healthcheck` de Compose, probes de K8s (9.2) |
| Despliegue de aplicaciones | Secciones 7 y 8 |
| CI/CD, integración continua y despliegue continuo | Secciones 3 y 11 |
| Git y GitHub | Sección 2 |
| GitHub Actions | Sección 3 (workflow `ci-cd.yml`) |
| GitHub Container Registry (GHCR) | Secciones 3 y 8 (la imagen se descarga desde `ghcr.io`) |
| Pruebas automatizadas | `pytest` en el pipeline y en local (3 y 5.4) |
| Linters | `ruff` en el pipeline (3) |
| API REST | `api-tareas`: GET, POST, PUT y DELETE sobre `/tareas` (5.3 y 8.7) |
| Bases de datos PostgreSQL | Contenedor en Compose y Deployment en K8s (5 y 8.4) |
| Persistencia de datos | Volumen Docker, PV/PVC y respaldos con CronJob (5.5 y 12) |
| Monitoreo y verificación de servicios | Sección 9 (logs, eventos, `kubectl top`, readiness) |
| Escalabilidad | Sección 10 (réplicas, balanceo, HPA) |
| Gestión de configuraciones | ConfigMap, `.env` y `envFrom` (8.2) |
| Seguridad de aplicaciones | Sección 13 (usuario no root, sistema de archivos de solo lectura, NetworkPolicy, secretos) |
| Scrum y gestión de proyectos | Sección 1 (el taller es un Sprint; la API gestiona su backlog) y 15 (Review y Retro) |

### Conceptos clave de Kubernetes

**Kubernetes (K8s)** es un orquestador de contenedores. Docker o Compose ejecutan contenedores en *una* máquina; Kubernetes los gestiona en un *clúster*. Se le declara el **estado deseado** ("3 réplicas de la API, versión 1.0.0") y sus controladores trabajan sin parar para que el estado real coincida. A eso se le llama **bucle de reconciliación**.

```
                ┌──────────────── CONTROL PLANE (controlplane) ───────────────┐
 kubectl  ───►  │ kube-apiserver ◄─► etcd (base de datos del estado)          │
                │ kube-scheduler (decide en qué nodo corre cada Pod)          │
                │ kube-controller-manager (bucles de reconciliación)          │
                └──────────────────────────────┬──────────────────────────────┘
                ┌───────────── NODO TRABAJADOR (node01) ──────────────────────┐
                │ kubelet (servicio systemd que arranca los contenedores)     │
                │ kube-proxy (reglas de red para los Services)                │
                │ containerd (runtime de contenedores, imágenes OCI)          │
                │   [Pod api] [Pod api] [Pod api] [Pod postgres] ...          │
                └──────────────────────────────────────────────────────────────┘
```

| Objeto | Para qué sirve | Equivalente aproximado en Docker/Compose |
|---|---|---|
| Pod | Uno o más contenedores que comparten red y volúmenes | Un contenedor |
| Deployment / ReplicaSet | Mantiene N réplicas y hace actualizaciones progresivas | `deploy.replicas` en Compose |
| Service | IP y nombre DNS estables más balanceo de carga | Nombre del servicio en la red de Compose |
| ConfigMap / Secret | Configuración y datos sensibles | `environment`, `.env`, `env_file` |
| PersistentVolume / PVC | Almacenamiento que sobrevive a los Pods | `volumes:` |
| Job / CronJob | Tareas que terminan o que se programan | `docker run --rm` / cron |
| Probes | Verificación de salud | `HEALTHCHECK` / `healthcheck:` |
| NetworkPolicy | Firewall entre Pods | Redes separadas en Compose |
| HorizontalPodAutoscaler | Escalado automático | No existe en Compose |

---

## 1. El taller como un Sprint (Scrum)

El taller se organiza como un **Sprint**. El objetivo del Sprint (*Sprint Goal*) es: **"Desplegar api-tareas en Kubernetes con integración y despliegue continuos."**

| Rol Scrum | En el taller |
|---|---|
| Product Owner | El docente, que define los requisitos del taller |
| Scrum Team | El estudiante |
| Sprint Backlog | Las historias de usuario de abajo |
| Incremento | La API funcionando en el clúster |
| Definition of Done | Linter y pruebas en verde, imagen en GHCR y API respondiendo en K8s |

**Sprint Backlog (historias de usuario):**

| ID | Historia | Puntos | Sección |
|---|---|---|---|
| HU-1 | Como desarrollador quiero versionar el código en GitHub para colaborar y tener historial | 2 | 2 |
| HU-2 | Como equipo queremos que cada cambio pase linter y pruebas automáticamente | 3 | 3 |
| HU-3 | Como equipo queremos una imagen Docker publicada en GHCR por cada versión | 3 | 3 y 4 |
| HU-4 | Como desarrollador quiero levantar la app y su base de datos con un comando | 3 | 5 |
| HU-5 | Como operador quiero desplegar la API y PostgreSQL en Kubernetes | 8 | 8 |
| HU-6 | Como operador quiero monitorear y escalar el servicio | 5 | 9 y 10 |
| HU-7 | Como equipo queremos publicar versiones nuevas sin caída y poder revertir | 5 | 11 |
| HU-8 | Como responsable de los datos quiero persistencia, respaldos y acceso restringido a la BD | 5 | 12 y 13 |

> Detalle curioso: la propia API gestiona tareas Scrum (`pendiente`, `en_progreso`, `hecho`, con puntos de historia). Al final cargaremos este backlog en ella y consultaremos `/resumen`.

---

## 2. Git y GitHub: el repositorio

### Paso 2.1 – Estructura del proyecto

Se entrega el repositorio `api-tareas` (archivo `api-tareas.zip`):

```
api-tareas/
├── app/
│   ├── __init__.py
│   ├── db.py              # conexión a PostgreSQL y creación del esquema
│   └── main.py            # API REST (Flask)
├── tests/
│   └── test_api.py        # pruebas automatizadas (pytest)
├── k8s/                   # manifiestos de Kubernetes
│   ├── 01-config.yaml
│   ├── 02-postgres.yaml
│   ├── 03-job-init-db.yaml
│   ├── 04-api.yaml
│   ├── 05-cronjob-backup.yaml
│   ├── 06-hpa.yaml
│   └── 07-networkpolicy.yaml
├── .github/workflows/ci-cd.yml   # pipeline CI/CD
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env.example           # plantilla de variables (el .env real NO se sube)
├── .gitignore
├── pyproject.toml         # configuración del linter y de pytest
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

**Endpoints de la API REST:**

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Servicio, versión y Pod que responde |
| GET | `/health` | Liveness: el proceso responde |
| GET | `/ready` | Readiness: la base de datos responde |
| GET | `/tareas?estado=...` | Listar tareas (filtro opcional) |
| GET | `/tareas/<id>` | Obtener una tarea |
| POST | `/tareas` | Crear una tarea |
| PUT | `/tareas/<id>` | Actualizar una tarea |
| DELETE | `/tareas/<id>` | Eliminar una tarea |
| GET | `/resumen` | Tareas y puntos por estado |

Cada respuesta incluye las cabeceras `X-Pod` (qué réplica respondió) y `X-App-Version` (qué versión está desplegada). Las usaremos para ver el balanceo de carga y las actualizaciones.

### Paso 2.2 – Crear el repositorio y subir el código

1. En GitHub: **New repository** → nombre `api-tareas` → **Public** → sin README (ya lo trae).
2. Desde la terminal (en el PC propio o en el playground Ubuntu de Killercoda):

```bash
unzip api-tareas.zip && cd api-tareas
git init -b main
git config user.name "Tu Nombre"
git config user.email "tu-correo@ejemplo.com"
git add .
git status                     # comprobar que .env NO aparece (.gitignore)
git commit -m "feat: api-tareas con Docker, CI/CD y manifiestos K8s"
git remote add origin https://github.com/jorgecastillo777/api-tareas.git
git push -u origin main
```

> Para hacer `git push` por HTTPS, GitHub pide como contraseña un **Personal Access Token** (Settings → Developer settings → Tokens). Para subir archivos de `.github/workflows`, el token clásico necesita los scopes `repo` y `workflow`. El token **nunca** se escribe en archivos del repositorio.

**Conceptos de Git que aparecen:** repositorio, commit, rama `main`, remoto `origin`, `.gitignore` y mensajes de commit con convención (`feat:`, `fix:`, `docs:`). En equipo se trabaja con ramas y **Pull Requests**, y el pipeline también corre en cada PR (ver `on: pull_request` en el workflow).

---

## 3. CI/CD con GitHub Actions y GHCR

### Paso 3.1 – El pipeline

Archivo `.github/workflows/ci-cd.yml`:

```yaml
name: CI-CD

on:
  push:
    branches: [main]
    tags: ["v*"]
  pull_request:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  lint:
    name: Linter (ruff)
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install "ruff==0.8.*"
      - run: ruff check .

  test:
    name: Pruebas (pytest + PostgreSQL)
    needs: lint
    runs-on: ubuntu-latest
    services:
      postgres:
        image: public.ecr.aws/docker/library/postgres:16-alpine
        env:
          POSTGRES_DB: tareas
          POSTGRES_USER: tareas
          POSTGRES_PASSWORD: tareas_ci
        ports:
          - 5432:5432
        options: >-
          --health-cmd "pg_isready -U tareas -d tareas"
          --health-interval 5s
          --health-timeout 3s
          --health-retries 10
    env:
      DB_HOST: localhost
      DB_NAME: tareas
      DB_USER: tareas
      DB_PASSWORD: tareas_ci
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements-dev.txt
      - run: pytest -v

  build-push:
    name: Construir y publicar imagen en GHCR
    needs: test
    if: github.event_name == 'push'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write
    steps:
      - uses: actions/checkout@v4
      - uses: docker/login-action@v3
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}
      - id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=semver,pattern={{version}}
            type=sha,prefix=sha-
            type=raw,value=latest,enable={{is_default_branch}}
      - uses: docker/build-push-action@v6
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          build-args: |
            APP_VERSION=${{ steps.meta.outputs.version }}
      - name: Resumen
        run: |
          echo "### Imagen publicada" >> "$GITHUB_STEP_SUMMARY"
          echo '${{ steps.meta.outputs.tags }}' | sed 's/^/- `/; s/$/`/' >> "$GITHUB_STEP_SUMMARY"
```

**Explicación:**

```
 git push ──► [lint: ruff] ──► [test: pytest + PostgreSQL] ──► [build-push: imagen → ghcr.io] ──► Kubernetes
               Integración continua (CI)                          Entrega continua (CD)
```

- **Imágenes base desde `public.ecr.aws/docker/library/`:** son las mismas imágenes oficiales de Docker Hub publicadas en Amazon ECR Public. Se usan para evitar el límite de descargas de Docker Hub (error `429 Too Many Requests`) en los servidores compartidos de GitHub Actions.
- **Linter (`ruff`):** revisa estilo, imports y errores comunes, e incluye reglas de seguridad (`S`, de Bandit). Si falla, el pipeline se detiene.
- **Pruebas (`pytest`):** GitHub levanta un contenedor PostgreSQL como *service container*, con su propio **healthcheck** (`pg_isready`). Las pruebas cubren el CRUD completo y las validaciones de la API REST.
- **`needs:`** define el orden: sin linter limpio no hay pruebas, y sin pruebas en verde no se publica imagen.
- **GHCR:** el job se autentica con `GITHUB_TOKEN`, un **secreto** que GitHub genera automáticamente en cada ejecución, sin contraseñas escritas en el código.
- **Etiquetas de la imagen:** `latest`, `sha-<commit>` y, si se empuja un tag `v1.0.0`, la etiqueta `1.0.0` (versionado semántico).

### Paso 3.2 – Publicar la versión 1.0.0

```bash
git tag v1.0.0
git push origin v1.0.0
```

En GitHub → pestaña **Actions**: ver los tres jobs en verde y abrir los logs de cada paso. Al final aparece el **Summary** con las etiquetas publicadas.

### Paso 3.3 – Verificar el paquete en GHCR

En el perfil de GitHub → **Packages** → `api-tareas`. La imagen queda como:

```
ghcr.io/jorgecastillo777/api-tareas:1.0.0
```

> **Importante:** el nombre de la imagen va siempre en **minúsculas**. Si el paquete aparece como privado: *Package settings → Change visibility → Public*, para que Killercoda pueda descargarlo sin credenciales. Si debe quedar privado, ver el paso 13.4 (`imagePullSecret`).

### Paso 3.4 (demostración) – El pipeline protege la rama

Para ver la integración continua funcionando, se puede introducir un error a propósito (por ejemplo, dejar un import sin usar en `app/main.py`), hacer commit y push. El job **lint** falla, y ni las pruebas ni la imagen se ejecutan. Luego se corrige con otro commit y el pipeline vuelve a quedar en verde.

---

## 4. Linux y Docker en Killercoda (Ubuntu)

Abrir <https://killercoda.com> → **Playgrounds** → **Ubuntu**.

### Paso 4.1 – Reconocimiento de Linux, procesos y servicios

```bash
whoami; hostname
cat /etc/os-release | head -3
uname -r                       # versión del kernel
nproc; free -h; df -h /
systemctl status docker --no-pager | head -5    # Docker es un servicio systemd
ps aux | grep -E "dockerd|containerd" | grep -v grep
docker version
docker compose version
```

> Si `docker compose` no existe, instalar el plugin:
> ```bash
> mkdir -p /usr/local/lib/docker/cli-plugins
> curl -SL https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64 \
>   -o /usr/local/lib/docker/cli-plugins/docker-compose
> chmod +x /usr/local/lib/docker/cli-plugins/docker-compose
> ```

### Paso 4.2 – Obtener el código (archivos y directorios)

```bash
git clone https://github.com/jorgecastillo777/api-tareas.git
cd api-tareas
ls -la
find . -type f -not -path "./.git/*" | sort
cat requirements.txt
```

### Paso 4.3 – El Dockerfile

```dockerfile
# Imagen base oficial y liviana de Python
FROM public.ecr.aws/docker/library/python:3.12-slim

# Versión de la app, la inyecta el pipeline de CI/CD
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencias primero: aprovecha la caché de capas de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código de la aplicación
COPY app ./app

# Seguridad: no ejecutar como root
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin appuser
USER 10001

EXPOSE 8000

# Healthcheck de Docker (en Kubernetes se reemplaza por probes)
HEALTHCHECK --interval=15s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:8000/health').status == 200 else 1)"

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-", "app.main:app"]
```

| Instrucción | Concepto |
|---|---|
| `FROM` | Imagen base; cada instrucción crea una **capa** |
| `ARG` / `ENV` | Variable de construcción / variable de entorno en ejecución |
| `COPY requirements.txt` antes que el código | Si el código cambia y las dependencias no, Docker reutiliza la capa del `pip install` (caché) |
| `USER 10001` | El proceso no corre como root (seguridad) |
| `HEALTHCHECK` | Docker marca el contenedor como `healthy` o `unhealthy` |
| `.dockerignore` | Evita copiar `.git`, `.env`, pruebas, etc. a la imagen |

### Paso 4.4 – Construir la imagen

```bash
docker build -t api-tareas:local --build-arg APP_VERSION=local .
docker images | grep api-tareas
docker history api-tareas:local | head -8     # capas de la imagen
```

### Paso 4.5 – Contenedores a mano: red, variables de entorno y healthcheck

```bash
docker network create red-tareas

docker run -d --name db --network red-tareas \
  -e POSTGRES_DB=tareas -e POSTGRES_USER=tareas -e POSTGRES_PASSWORD=clave123 \
  postgres:16-alpine

docker run -d --name api --network red-tareas -p 8000:8000 \
  -e DB_HOST=db -e DB_PASSWORD=clave123 \
  api-tareas:local

docker ps                                  # ver STATUS (health: starting) → (healthy)
sleep 15
docker inspect --format '{{.State.Health.Status}}' api
docker logs api
curl -s localhost:8000/ready; echo
curl -s localhost:8000/; echo
```

**Conceptos:**
- En una red definida por el usuario, Docker ofrece **DNS por nombre de contenedor**: la API encuentra a la base de datos como `db`.
- La configuración entra por **variables de entorno** (`-e`), no se escribe en el código.
- Inspeccionar el proceso dentro del contenedor:

```bash
docker exec api id                     # uid=10001: no es root
docker exec api ps aux 2>/dev/null || docker top api
```

Limpiar antes de pasar a Compose:

```bash
docker rm -f api db
docker network rm red-tareas
```

---

## 5. Docker Compose: la app completa en local

### Paso 5.1 – El archivo `docker-compose.yml`

```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${DB_NAME}
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s
      timeout: 3s
      retries: 10
    networks:
      - backend

  api:
    build:
      context: .
      args:
        APP_VERSION: ${APP_VERSION:-local}
    image: api-tareas:local
    env_file: .env
    environment:
      DB_HOST: db
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    networks:
      - backend

volumes:
  pgdata:

networks:
  backend:
```

- `depends_on` con `condition: service_healthy`: la API no arranca hasta que el **healthcheck** de PostgreSQL pase.
- `volumes: pgdata`: **persistencia** de los datos de PostgreSQL.
- `env_file: .env`: las variables y la contraseña salen de un archivo que **no se sube a Git**.

### Paso 5.2 – Levantar

```bash
cp .env.example .env
nano .env                   # cambiar DB_PASSWORD (Ctrl+O, Enter, Ctrl+X)
docker compose up -d --build
docker compose ps           # ambos servicios "healthy"
docker compose logs api | tail -5
docker compose exec api python -m app.db   # crea el esquema y carga datos iniciales
```

### Paso 5.3 – Probar la API REST

```bash
curl -s localhost:8000/tareas | python3 -m json.tool

curl -s -X POST localhost:8000/tareas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Documentar el taller", "puntos": 2}'; echo

curl -s -X PUT localhost:8000/tareas/5 \
  -H "Content-Type: application/json" \
  -d '{"estado": "en_progreso"}'; echo

curl -s "localhost:8000/tareas?estado=hecho"; echo
curl -s localhost:8000/resumen; echo

curl -s -X POST localhost:8000/tareas -H "Content-Type: application/json" -d '{"titulo": ""}'; echo   # 400: validación
curl -si -X DELETE localhost:8000/tareas/5 | head -1                                                # 204
```

| Verbo HTTP | Operación CRUD | Código de éxito |
|---|---|---|
| GET | Leer | 200 |
| POST | Crear | 201 |
| PUT | Actualizar | 200 |
| DELETE | Eliminar | 204 |

### Paso 5.4 – Pruebas automatizadas en local (las mismas del pipeline)

```bash
docker compose run --rm --user root -v "$PWD":/src -w /src -e DB_HOST=db api \
  sh -c "pip install -q pytest && pytest -v"
```

> Las pruebas vacían la tabla `tareas` antes de ejecutarse. Para recuperar los datos iniciales: `docker compose exec api python -m app.db`.

### Paso 5.5 – Persistencia con volúmenes

```bash
docker compose down            # elimina contenedores y red, NO el volumen
docker volume ls | grep pgdata
docker compose up -d
sleep 10; curl -s localhost:8000/resumen; echo    # los datos siguen ahí
docker compose down -v         # -v también borra el volumen
```

**Limitación de Compose:** todo corre en **una sola máquina**. No hay autorreparación entre nodos, escalado automático, actualizaciones progresivas ni rollback. Eso es lo que aporta Kubernetes.

---

## 6. Kubernetes: reconocimiento del clúster

Abrir en Killercoda: **Playgrounds** → **Kubernetes**.

### Paso 6.1 – Linux: los componentes son servicios y procesos

```bash
uname -r; nproc; free -h
systemctl status kubelet --no-pager | head -5       # kubelet es un servicio systemd
journalctl -u kubelet --no-pager | tail -3
ps aux | grep -E "kube-apiserver|etcd" | grep -v grep | cut -c1-150
ls /etc/kubernetes/manifests/                       # Pods estáticos del control plane
crictl ps | head                                    # contenedores (como "docker ps")
```

**Concepto:** Kubernetes usa **containerd** mediante la interfaz CRI. Las imágenes construidas con Docker funcionan igual porque siguen el estándar **OCI**.

### Paso 6.2 – El clúster

```bash
alias k=kubectl
source <(kubectl completion bash); complete -o default -F __start_kubectl k

kubectl cluster-info
kubectl get nodes -o wide
kubectl describe node controlplane | grep -i taint   # NoSchedule: nuestros Pods irán a node01
kubectl get pods -n kube-system -o wide              # etcd, apiserver, scheduler, coredns, kube-proxy...
kubectl explain deployment.spec | head -20           # documentación integrada
```

### Paso 6.3 – Namespace de trabajo

```bash
kubectl create namespace taller
kubectl config set-context --current --namespace=taller
```

---

## 7. Fundamentos: Pods, labels, Deployments y Services

### Paso 7.1 – Pods: imperativo vs. declarativo

```bash
kubectl run web --image=nginx:1.25
kubectl get pods -o wide -w            # ContainerCreating → Running (Ctrl+C)
kubectl describe pod web | tail -8     # Events: Scheduled, Pulling, Pulled, Created, Started
kubectl logs web
kubectl exec web -- uname -r           # mismo kernel que el nodo
kubectl exec web -- cat /etc/os-release | head -2   # distinta distribución: la de la imagen

kubectl run web2 --image=nginx:1.25 --dry-run=client -o yaml > pod-web2.yaml
cat pod-web2.yaml                      # apiVersion, kind, metadata, spec
kubectl apply -f pod-web2.yaml

kubectl delete pod web web2
kubectl get pods                       # un Pod suelto no se recrea
```

### Paso 7.2 – Labels y selectores

```bash
kubectl run a --image=nginx:1.25 --labels="app=demo,ambiente=dev"
kubectl run b --image=nginx:1.25 --labels="app=demo,ambiente=prod"
kubectl get pods --show-labels
kubectl get pods -l ambiente=prod
kubectl delete pod -l app=demo
```

Los Deployments, Services y NetworkPolicies **encuentran los Pods por labels**, no por nombre.

### Paso 7.3 – Deployments: autorreparación, escalado, actualización y rollback

```bash
kubectl create deployment hello --image=nginxdemos/hello:plain-text --replicas=3
kubectl get deploy,rs,pods

kubectl delete pod $(kubectl get pods -l app=hello -o jsonpath='{.items[0].metadata.name}')
kubectl get pods                       # ya hay uno nuevo: reconciliación

kubectl scale deployment hello --replicas=5
kubectl get pods
```

Los rolling updates y el rollback se harán con nuestra propia API en la sección 11.

### Paso 7.4 – Services y DNS interno

```bash
kubectl expose deployment hello --port=80
kubectl get svc,endpoints hello
kubectl run cliente --rm -i --image=busybox:1.36 --restart=Never -- sh -c '
  nslookup hello.taller.svc.cluster.local
  for i in 1 2 3 4 5 6; do wget -qO- http://hello | grep "Server name"; done'
```

Responden réplicas distintas: el Service **balancea la carga**. CoreDNS resuelve `<servicio>.<namespace>.svc.cluster.local`, igual que Docker resolvía `db` en la red de Compose.

| Tipo de Service | Alcance |
|---|---|
| ClusterIP (por defecto) | Solo dentro del clúster |
| NodePort | Puerto 30000–32767 en cada nodo |
| LoadBalancer | IP pública del proveedor de nube |

```bash
kubectl delete deployment hello; kubectl delete svc hello
```

---

## 8. Despliegue de api-tareas en Kubernetes

### Paso 8.1 – Clonar el repositorio y definir la imagen

```bash
cd ~ && git clone https://github.com/jorgecastillo777/api-tareas.git && cd api-tareas
ls k8s/
export IMAGEN=ghcr.io/jorgecastillo777/api-tareas:1.0.0     # en minúsculas, la publicada por GitHub Actions
```

Los manifiestos usan el marcador `IMAGEN_API`. Se reemplaza al aplicar con `sed`, para no escribir la imagen a mano en cada archivo:

```bash
grep -n IMAGEN_API k8s/*.yaml
```

### Paso 8.2 – Gestión de configuración y de secretos

`k8s/01-config.yaml`, con configuración **no sensible** (sí se sube a Git):

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: api-config
data:
  DB_HOST: "postgres"
  DB_PORT: "5432"
  DB_NAME: "tareas"
  DB_USER: "tareas"
```

La contraseña es **sensible**, así que se crea por comando con una clave aleatoria y nunca se escribe en el repositorio:

```bash
kubectl apply -f k8s/01-config.yaml
kubectl create secret generic db-secret \
  --from-literal=DB_PASSWORD="$(openssl rand -base64 18)"
kubectl get secret db-secret -o yaml
kubectl get secret db-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d; echo
```

> Los Secrets van en **base64, que no es cifrado**. Su ventaja es que se separan del código y se pueden restringir con RBAC. En producción se cifran en etcd o se usan gestores como Vault o Sealed Secrets. Es el mismo principio del `.env` fuera de Git en Compose y del `GITHUB_TOKEN` en Actions.

### Paso 8.3 – Persistencia: PersistentVolume y PersistentVolumeClaim

- **PV:** almacenamiento que aporta el clúster (aquí un directorio `hostPath` del nodo).
- **PVC:** la solicitud de la aplicación ("necesito 1Gi"). Kubernetes une PVC y PV (*Bound*).
- `strategy: Recreate`: evita que dos PostgreSQL usen el mismo disco durante una actualización.

### Paso 8.4 – PostgreSQL

Fragmento clave de `k8s/02-postgres.yaml` (el archivo completo incluye PV, PVC, Deployment y Service):

```yaml
      containers:
        - name: postgres
          image: postgres:16-alpine
          env:
            - name: POSTGRES_DB
              valueFrom:
                configMapKeyRef: { name: api-config, key: DB_NAME }
            - name: POSTGRES_USER
              valueFrom:
                configMapKeyRef: { name: api-config, key: DB_USER }
            - name: POSTGRES_PASSWORD
              valueFrom:
                secretKeyRef: { name: db-secret, key: DB_PASSWORD }
            - name: PGDATA
              value: /var/lib/postgresql/data/pgdata
          volumeMounts:
            - name: datos
              mountPath: /var/lib/postgresql/data
          readinessProbe:
            exec:
              command: ["sh", "-c", "pg_isready -U \"$POSTGRES_USER\" -d \"$POSTGRES_DB\""]
```

```bash
kubectl apply -f k8s/02-postgres.yaml
kubectl get pv,pvc                         # STATUS: Bound
kubectl rollout status deployment/postgres
kubectl get pods -l app=postgres -o wide
```

### Paso 8.5 – Job: inicializar la base de datos

Un **Job** ejecuta una tarea hasta que termina (aquí, crear la tabla y cargar el backlog del Sprint). Usa la **misma imagen** de la API con otro comando:

```bash
sed "s|IMAGEN_API|$IMAGEN|g" k8s/03-job-init-db.yaml | kubectl apply -f -
kubectl get jobs -w                        # COMPLETIONS 1/1 (Ctrl+C)
kubectl logs job/init-db                   # "Esquema listo"
```

> En este primer `apply` Kubernetes descarga la imagen desde **GHCR**: `kubectl describe pod -l app=init-db | grep -A3 Events` muestra `Pulling image "ghcr.io/..."`.

### Paso 8.6 – La API

Puntos clave de `k8s/04-api.yaml`:

```yaml
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate: { maxSurge: 1, maxUnavailable: 0 }
  template:
    metadata:
      labels:
        app: api-tareas
        acceso-db: "si"                 # permiso de red hacia PostgreSQL (sección 13)
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
      containers:
        - name: api
          image: IMAGEN_API
          envFrom:
            - configMapRef: { name: api-config }        # gestión de configuración
          env:
            - name: DB_PASSWORD
              valueFrom:
                secretKeyRef: { name: db-secret, key: DB_PASSWORD }   # secreto
          securityContext:
            allowPrivilegeEscalation: false
            readOnlyRootFilesystem: true
            capabilities: { drop: ["ALL"] }
          startupProbe:   { httpGet: { path: /health, port: 8000 } }
          livenessProbe:  { httpGet: { path: /health, port: 8000 } }
          readinessProbe: { httpGet: { path: /ready,  port: 8000 } }
          resources:
            requests: { cpu: "100m", memory: "96Mi" }
            limits:   { cpu: "500m", memory: "256Mi" }
---
kind: Service        # NodePort 30100 → puerto 8000 de los Pods
```

```bash
sed "s|IMAGEN_API|$IMAGEN|g" k8s/04-api.yaml | kubectl apply -f -
kubectl rollout status deployment/api-tareas
kubectl get all
```

### Paso 8.7 – Probar la API REST en el clúster

```bash
curl -s localhost:30100/; echo
curl -s localhost:30100/tareas | python3 -m json.tool
curl -s -X POST localhost:30100/tareas -H "Content-Type: application/json" \
  -d '{"titulo": "Grabar video del taller", "estado": "en_progreso", "puntos": 3}'; echo
curl -s localhost:30100/resumen; echo
```

**En el navegador:** menú de Killercoda (☰) → **Traffic / Ports** → puerto `30100` → abrir y añadir `/tareas` a la URL.

**Balanceo entre réplicas:**

```bash
for i in $(seq 1 6); do curl -sI localhost:30100/health | grep -i x-pod; done
```

### Paso 8.8 – Comparación Docker Compose → Kubernetes

| Docker Compose (`docker-compose.yml`) | Kubernetes (`k8s/`) |
|---|---|
| `services.db` | Deployment `postgres` + Service `postgres` |
| `services.api` | Deployment `api-tareas` + Service NodePort |
| `build: .` | La imagen la construye **GitHub Actions** y se descarga de **GHCR** |
| `environment:` / `env_file: .env` | ConfigMap `api-config` + Secret `db-secret` |
| `healthcheck:` | `readinessProbe`, `livenessProbe` y `startupProbe` |
| `depends_on: service_healthy` | readinessProbe de la API (`/ready`): no recibe tráfico hasta que la BD responda |
| `volumes: pgdata` | PersistentVolume + PersistentVolumeClaim |
| `networks: backend` | Red plana del clúster + NetworkPolicy |
| `ports: "8000:8000"` | Service NodePort `30100` |
| `docker compose exec api python -m app.db` | Job `init-db` |
| — | Réplicas en varios nodos, autorreparación, HPA, rolling update y rollback |

---

## 9. Monitoreo y verificación de servicios

### Paso 9.1 – Logs, eventos y estado

```bash
kubectl get pods -o wide
kubectl logs -l app=api-tareas --prefix --tail=5     # logs de todas las réplicas
kubectl logs -f deployment/api-tareas                # en vivo (Ctrl+C)
kubectl get events --sort-by=.lastTimestamp | tail -10
kubectl describe deployment api-tareas | grep -A6 Conditions
```

### Paso 9.2 – Healthchecks en Kubernetes (probes)

| Probe | Pregunta | Si falla | En la API |
|---|---|---|---|
| `startupProbe` | ¿Ya arrancó? | Retrasa las demás | `/health` |
| `livenessProbe` | ¿Sigue vivo? | **Reinicia** el contenedor | `/health` |
| `readinessProbe` | ¿Puede recibir tráfico? | Lo **saca del Service** | `/ready` (consulta PostgreSQL) |

**Demostración: la base de datos se cae**

```bash
kubectl scale deployment postgres --replicas=0
sleep 15
kubectl get pods -l app=api-tareas          # READY 0/1: no están listas, pero NO se reinician
kubectl get endpoints api-tareas            # sin endpoints: el Service deja de enviarles tráfico
curl -s localhost:30100/ready; echo         # puede no responder: no hay réplicas listas

kubectl scale deployment postgres --replicas=1
kubectl rollout status deployment/postgres
sleep 10
kubectl get pods -l app=api-tareas          # 1/1 otra vez, sin intervención manual
curl -s localhost:30100/ready; echo
```

### Paso 9.3 – Métricas de consumo (`kubectl top`)

```bash
kubectl top nodes 2>/dev/null || echo "metrics-server no instalado"
```

Si no está instalado:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl -n kube-system patch deployment metrics-server --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl -n kube-system rollout status deployment/metrics-server
sleep 30
kubectl top nodes
kubectl top pods
```

---

## 10. Escalabilidad

### Paso 10.1 – Escalado manual (horizontal)

```bash
kubectl scale deployment api-tareas --replicas=5
kubectl get pods -l app=api-tareas -o wide
for i in $(seq 1 10); do curl -sI localhost:30100/health | grep -i x-pod; done | sort | uniq -c
kubectl scale deployment api-tareas --replicas=3
```

### Paso 10.2 – Escalado automático (HorizontalPodAutoscaler)

Requiere metrics-server (paso 9.3). `k8s/06-hpa.yaml` mantiene entre 2 y 6 réplicas con un objetivo del 50 % de CPU sobre lo solicitado (`requests`).

```bash
kubectl apply -f k8s/06-hpa.yaml
kubectl get hpa

# Generar carga desde dentro del clúster
kubectl create deployment carga --image=busybox:1.36 --replicas=3 -- \
  sh -c 'while true; do wget -qO- http://api-tareas/tareas >/dev/null; done'

kubectl get hpa -w            # observar TARGETS y REPLICAS subir (1–3 min, Ctrl+C)
kubectl get pods -l app=api-tareas

kubectl delete deployment carga
# Al quitar la carga, el HPA reduce réplicas pasados unos minutos (ventana de estabilización)
```

**Concepto:** escalado **horizontal** (más réplicas) frente a **vertical** (más CPU/RAM por réplica). La API escala horizontalmente porque no guarda estado: el estado vive en PostgreSQL.

---

## 11. Despliegue continuo: nueva versión y rollback

### Paso 11.1 – Publicar la versión 1.1.0 (en el PC o en el playground Ubuntu)

Hacer un cambio visible en `app/main.py`, función `inicio()`:

```python
@app.get("/")
def inicio():
    return jsonify(servicio="api-tareas", version=VERSION, pod=POD, sprint="Sprint 1 completado")
```

```bash
git add app/main.py
git commit -m "feat: mostrar estado del sprint en /"
git push
git tag v1.1.0 && git push origin v1.1.0
```

En **Actions** se repite el pipeline: lint → test → imagen `ghcr.io/jorgecastillo777/api-tareas:1.1.0`.

### Paso 11.2 – Rolling update en Kubernetes

En una segunda pestaña de la terminal de Killercoda, dejar corriendo un monitor:

```bash
while true; do curl -s localhost:30100/ ; echo; sleep 1; done
```

En la primera pestaña:

```bash
kubectl set image deployment/api-tareas api=ghcr.io/jorgecastillo777/api-tareas:1.1.0
kubectl annotate deployment api-tareas kubernetes.io/change-cause="v1.1.0 estado del sprint" --overwrite
kubectl rollout status deployment/api-tareas
kubectl get rs                              # ReplicaSet viejo con 0, nuevo con 3
kubectl rollout history deployment/api-tareas
```

En el monitor se ve la transición de `"version":"1.0.0"` a `"version":"1.1.0"` **sin errores**: `maxUnavailable: 0` y la readinessProbe garantizan que siempre haya réplicas listas.

### Paso 11.3 – Despliegue fallido y rollback

```bash
kubectl set image deployment/api-tareas api=ghcr.io/jorgecastillo777/api-tareas:9.9.9   # versión inexistente
kubectl annotate deployment api-tareas kubernetes.io/change-cause="version rota" --overwrite
kubectl get pods -l app=api-tareas          # ErrImagePull / ImagePullBackOff
```

El monitor **sigue respondiendo** con la 1.1.0: los Pods sanos no se eliminan mientras los nuevos no estén listos.

```bash
kubectl rollout undo deployment/api-tareas
kubectl rollout status deployment/api-tareas
kubectl rollout history deployment/api-tareas
kubectl rollout undo deployment/api-tareas --to-revision=1    # volver a la 1.0.0 si se desea
```

> **Discusión de CD:** aquí el último paso (`kubectl set image`) es manual porque el clúster de Killercoda no es accesible desde GitHub. En un entorno real ese paso lo automatiza el pipeline, con un job que usa un *kubeconfig* guardado como secreto de GitHub, o una herramienta **GitOps** (Argo CD, Flux) que sincroniza el clúster con los manifiestos del repositorio.

---

## 12. Persistencia y respaldos

### Paso 12.1 – Los datos sobreviven al Pod

```bash
curl -s localhost:30100/resumen; echo
kubectl delete pod -l app=postgres
kubectl rollout status deployment/postgres
sleep 5; curl -s localhost:30100/resumen; echo     # mismos datos
ssh node01 ls /mnt/datos-postgres/pgdata | head    # archivos de PostgreSQL en el disco del nodo
```

### Paso 12.2 – Respaldos programados (CronJob)

`k8s/05-cronjob-backup.yaml` ejecuta `pg_dump` cada 2 minutos (en la demo) y guarda el archivo en `/mnt/backups` del nodo. La sintaxis del horario es la de **cron** en Linux.

```bash
kubectl apply -f k8s/05-cronjob-backup.yaml
kubectl get cronjob
sleep 120; kubectl get jobs
kubectl logs -l app=backup-db --tail=2
ssh node01 "ls -lh /mnt/backups && head -30 /mnt/backups/*.sql | grep -i 'create table' -A6"
```

---

## 13. Seguridad

### Paso 13.1 – El contenedor no corre como root y no puede escribir en su sistema de archivos

```bash
POD=$(kubectl get pods -l app=api-tareas -o jsonpath='{.items[0].metadata.name}')
kubectl exec $POD -- id                          # uid=10001
kubectl exec $POD -- touch /app/hack.txt         # Read-only file system
kubectl exec $POD -- touch /tmp/ok.txt && echo "/tmp sí es escribible (emptyDir)"
```

Medidas aplicadas: usuario no root (Dockerfile y `runAsNonRoot`), `readOnlyRootFilesystem`, `allowPrivilegeEscalation: false`, `capabilities: drop ALL`, límites de recursos, validación de entradas en la API (respuesta 400) y consultas SQL **parametrizadas** (protección contra inyección SQL).

### Paso 13.2 – NetworkPolicy: solo la API habla con PostgreSQL

Sin política, **cualquier** Pod del clúster puede conectarse a la base de datos:

```bash
kubectl run intruso --rm -i --image=postgres:16-alpine --restart=Never -- pg_isready -h postgres -t 3
# postgres:5432 - accepting connections
```

Aplicar `k8s/07-networkpolicy.yaml` (solo los Pods con la etiqueta `acceso-db=si` entran al puerto 5432):

```bash
kubectl apply -f k8s/07-networkpolicy.yaml
kubectl run intruso --rm -i --image=postgres:16-alpine --restart=Never -- pg_isready -h postgres -t 3
# postgres:5432 - no response
kubectl run autorizado --rm -i --labels=acceso-db=si --image=postgres:16-alpine --restart=Never -- pg_isready -h postgres -t 3
# postgres:5432 - accepting connections
curl -s localhost:30100/ready; echo                # la API sigue funcionando
```

> Las NetworkPolicies las aplica el plugin de red (CNI). Si en el playground el intruso sigue conectándose, el CNI no las soporta: es un buen punto para comentar en el video.

### Paso 13.3 – Secretos: resumen de buenas prácticas del taller

| Dónde | Cómo se protegió el secreto |
|---|---|
| Git | `.env` en `.gitignore`; solo se sube `.env.example` |
| GitHub Actions | `secrets.GITHUB_TOKEN`, generado por ejecución y con permisos mínimos (`packages: write`) |
| Imagen Docker | `.dockerignore` excluye `.env`; ninguna clave en el Dockerfile |
| Kubernetes | Secret creado por comando con `openssl rand`; inyectado como variable de entorno |

### Paso 13.4 – Imagen privada en GHCR (si aplica)

```bash
kubectl create secret docker-registry ghcr-cred \
  --docker-server=ghcr.io --docker-username=jorgecastillo777 --docker-password=<TOKEN_read:packages>
kubectl patch serviceaccount default -p '{"imagePullSecrets":[{"name":"ghcr-cred"}]}'
```

---

## 14. Troubleshooting

Metodología (siempre en este orden):

```bash
kubectl get pods                         # 1. estado
kubectl describe pod <pod>               # 2. Events al final
kubectl logs <pod> [--previous]          # 3. logs (del contenedor anterior si se reinició)
kubectl get events --sort-by=.lastTimestamp | tail
kubectl exec -it <pod> -- sh             # 4. revisar por dentro
```

**Ejercicio: Secret inexistente**

```bash
kubectl create deployment roto --image=$IMAGEN
kubectl set env deployment/roto --from=secret/no-existe
kubectl get pods -l app=roto             # CreateContainerConfigError
kubectl describe pod -l app=roto | tail -3
kubectl delete deployment roto
```

| Estado | Causa típica | Dónde mirar |
|---|---|---|
| `Pending` | Sin recursos, PVC sin enlazar o taints | `describe pod` |
| `ImagePullBackOff` | Tag inexistente, nombre en mayúsculas o paquete privado en GHCR | `describe pod` |
| `CrashLoopBackOff` | La app falla al iniciar | `logs --previous` |
| `CreateContainerConfigError` | Falta un ConfigMap o un Secret | `describe pod` |
| `OOMKilled` | Superó el límite de memoria | `describe pod` → Last State |
| Running pero `0/1` | Falla la readinessProbe (p. ej. BD caída) | `describe pod`, `get endpoints` |
| Service no responde | El selector no coincide con los labels | `get endpoints`, `--show-labels` |

---

## 15. Cierre: limpieza, Sprint Review y retrospectiva

### Paso 15.1 – Sprint Review: el backlog en la propia API

Registrar el avance del Sprint en `api-tareas` y consultar el resumen de puntos:

```bash
for t in "HU-5 Desplegar en Kubernetes:8" "HU-6 Monitoreo y escalado:5" "HU-7 Versiones sin caida:5" "HU-8 Persistencia y seguridad:5"; do
  curl -s -X POST localhost:30100/tareas -H "Content-Type: application/json" \
    -d "{\"titulo\": \"${t%%:*}\", \"estado\": \"hecho\", \"puntos\": ${t##*:}}" > /dev/null
done
curl -s -X PUT localhost:30100/tareas/3 -H "Content-Type: application/json" -d '{"estado": "hecho"}' > /dev/null
curl -s -X PUT localhost:30100/tareas/4 -H "Content-Type: application/json" -d '{"estado": "hecho"}' > /dev/null
curl -s localhost:30100/resumen | python3 -m json.tool
```

### Paso 15.2 – Retrospectiva (preguntas de reflexión)
1. ¿Qué ventajas dio separar CI (lint + pruebas) de CD (imagen + despliegue)? ¿Qué habría pasado si una prueba fallaba?
2. ¿Qué limitaciones de Docker Compose resolvió Kubernetes en este taller?
3. ¿Por qué la readiness de la API consulta PostgreSQL y la liveness no? ¿Qué pasaría si la liveness también lo hiciera?
4. ¿Por qué la API puede escalar a 6 réplicas pero PostgreSQL se dejó en 1? ¿Qué objeto de Kubernetes se usaría para una base de datos replicada? (Pista: StatefulSet).
5. ¿Por qué un Secret no es "secreto" por defecto y qué se haría en producción?
6. ¿Cómo se automatizaría el último paso del despliegue continuo?

### Paso 15.3 – Limpieza

```bash
kubectl delete namespace taller
kubectl delete pv pv-postgres
kubectl config set-context --current --namespace=default
```

### Conclusiones
- El flujo completo fue: **Git → GitHub Actions (linter, pruebas) → imagen Docker → GHCR → Kubernetes**.
- Kubernetes trabaja por **estado deseado y reconciliación**: se recuperó de Pods eliminados, escaló y actualizó sin caída.
- **Configuración, secretos y datos** se separan de la imagen: la misma imagen corre en Compose, en CI y en Kubernetes.
- Debajo de todo hay **Linux**: servicios systemd (docker, kubelet), procesos, cgroups (límites de recursos), namespaces (aislamiento), DNS e iptables (redes) y el sistema de archivos (volúmenes y respaldos).

---

## Anexo A. Guion de grabación del video (60 minutos)

**Antes de grabar:** repositorio en GitHub con el pipeline en verde, Release `v1.0.0` publicado y paquete de GHCR en **Public**. Usar OBS Studio a pantalla completa con audio y fuente grande en la terminal, y explicar **qué** y **por qué** antes de cada comando. Se usan dos sesiones de Killercoda: **Ubuntu** (minutos 15 a 27) y **Kubernetes** (minutos 27 a 60). Como el requisito es un video **no menor a 60 minutos**, conviene cerrar la grabación en 61–62 minutos para tener margen.

| Min | Bloque | Qué hacer y mostrar | Secciones |
|---|---|---|---|
| 0–4 | Introducción | Objetivos, tabla de temas del curso, arquitectura de Kubernetes, Sprint Goal y Sprint Backlog | 0, 1 |
| 4–8 | Git y GitHub | Estructura del repo, endpoints de la API, historial de commits, `.gitignore` y `.env.example`, Release `v1.0.0` | 2 |
| 8–14 | CI/CD | Recorrer `ci-cd.yml` (lint → test → build-push). Abrir la ejecución en verde: logs de `ruff`, `pytest` y el resumen de la imagen. Mostrar una ejecución fallida (error `429` de Docker Hub) como ejemplo real de diagnóstico. Abrir el paquete en GHCR | 3 |
| 14–15 | Iniciar v1.1.0 | Editar `app/main.py` en GitHub (paso 11.1) y publicar el Release `v1.1.0`. El pipeline corre mientras se graba la parte de Docker | 11.1 |
| 15–22 | Linux y Docker | Comandos de Linux y `systemctl status docker`; clonar el repo; explicar el Dockerfile; `docker build`; red, variables de entorno y healthcheck con `docker run` | 4 |
| 22–27 | Docker Compose | `docker compose up`, CRUD con `curl` (GET, POST, PUT, DELETE), persistencia con `down` y `up` | 5.1–5.3, 5.5 |
| 27–31 | Clúster Kubernetes | kubelet como servicio, `crictl`, nodos, taints, `kube-system`, namespace; un Pod con `exec`; autorreparación de un Deployment | 6, 7.1, 7.3 |
| 31–41 | Despliegue de la API | ConfigMap, Secret con `openssl`, PV/PVC, PostgreSQL, Job `init-db`, API desde GHCR, pruebas REST con `curl` y en el navegador, balanceo con `X-Pod`, tabla Compose → Kubernetes | 8 |
| 41–45 | Monitoreo | Logs y eventos; demostración de readiness con la base de datos caída y recuperación automática | 9.1, 9.2 |
| 45–48 | Escalabilidad | `kubectl scale` a 5 réplicas y reparto de peticiones; explicar el HPA sin instalarlo | 10.1 |
| 48–53 | Despliegue continuo | Monitor en una segunda pestaña, `set image` a `1.1.0`, `rollout history`; versión rota `9.9.9` y `rollout undo` | 11.2, 11.3 |
| 53–56 | Persistencia y seguridad | Borrar el Pod de PostgreSQL y comprobar que los datos siguen; `id` y sistema de archivos de solo lectura en la API | 12.1, 13.1 |
| 56–60 | Cierre | Tabla de troubleshooting, Sprint Review con `/resumen`, preguntas de la retrospectiva y conclusiones | 14, 15 |
| | | **Total** | **60 min** |

**Se omiten en el video para ajustar el tiempo** (siguen en la guía como práctica adicional): pruebas locales con Compose (5.4), labels (7.2), Services de ejemplo (7.4), metrics-server y `kubectl top` (9.3), HPA con carga (10.2), CronJob de respaldos (12.2), NetworkPolicy (13.2) y el ejercicio de troubleshooting (14).

**Si sobra tiempo:** agregar la NetworkPolicy (13.2, unos 3 minutos) y el CronJob (12.2, unos 3 minutos).

---

## Anexo B. Cheat sheet

```bash
# Git
git add . && git commit -m "mensaje" && git push
git tag v1.0.0 && git push origin v1.0.0

# Docker / Compose
docker build -t nombre:tag .
docker run -d --name x --network red -p 8000:8000 -e VAR=valor imagen
docker ps | docker logs x | docker exec -it x sh | docker inspect x
docker compose up -d --build | docker compose ps | docker compose logs | docker compose down [-v]

# Kubernetes – consulta
kubectl get <recurso> [-o wide|yaml] [-l clave=valor] [-w]
kubectl describe <recurso> <nombre>
kubectl logs <pod> [--previous] [-f] | kubectl exec -it <pod> -- sh
kubectl get events --sort-by=.lastTimestamp | kubectl top pods
kubectl explain <recurso.campo>

# Kubernetes – cambios
kubectl apply -f archivo.yaml
kubectl create configmap|secret generic <n> --from-literal=k=v
kubectl scale deployment <n> --replicas=N
kubectl set image deployment/<n> <contenedor>=<imagen:tag>
kubectl rollout status|history|undo deployment/<n>
kubectl delete -f archivo.yaml
```
