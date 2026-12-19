# Taller práctico: de Docker a Kubernetes con CI/CD en Linux (Killercoda)

**Autor:** Jorge Castillo
**Entorno de ejecución:** Linux en [Killercoda.com](https://killercoda.com)
**Repositorio del proyecto:** <https://github.com/jorgecastillo777/api-tareas>
**Imagen del proyecto:** `ghcr.io/jorgecastillo777/api-tareas`

---

## Cómo leer este documento

El taller está escrito para que cualquier persona pueda seguirlo **sin conocimientos previos**, entendiendo **qué** se hace, **por qué** se hace y **qué significa** cada resultado.

- La **Parte I** explica los conceptos básicos que se necesitan, desde cero.
- La **Parte II** es el taller práctico, paso a paso.
- Los **anexos** incluyen los archivos del proyecto explicados línea por línea, los problemas reales que aparecieron al preparar el taller y un resumen de comandos.

Cada paso práctico sigue siempre la misma estructura:

| Sección | Qué contiene |
|---|---|
| 🎯 **Objetivo** | Qué se quiere lograr con el paso |
| 📘 **Concepto** | La idea teórica que se aplica |
| ⌨️ **Comando** | Lo que se escribe en la terminal (o lo que se hace en la página) |
| 🔍 **Explicación del comando** | Qué significa cada parte del comando |
| ✅ **Resultado esperado** | Lo que debe aparecer en pantalla |
| 💡 **Interpretación** | Qué nos dice ese resultado |

> **Convenciones:** el texto `así` es código, un comando o el nombre de un archivo. Los bloques que empiezan con `$` o sin símbolo son comandos para copiar y pegar en la terminal. En Killercoda se pega con **Ctrl + Shift + V** o con clic derecho → *Pegar*.

---

## Tabla de contenido

**Parte I — Conceptos fundamentales**
1. [Linux, la terminal, los procesos y los servicios](#1-linux-la-terminal-los-procesos-y-los-servicios)
2. [Contenedores e imágenes (Docker)](#2-contenedores-e-imágenes-docker)
3. [Dockerfile, Docker Compose, redes, variables de entorno y volúmenes](#3-dockerfile-docker-compose-redes-variables-de-entorno-y-volúmenes)
4. [Healthchecks y gestión de secretos](#4-healthchecks-y-gestión-de-secretos)
5. [API REST, HTTP y PostgreSQL](#5-api-rest-http-y-postgresql)
6. [Git, GitHub, CI/CD, GitHub Actions y GHCR](#6-git-github-cicd-github-actions-y-ghcr)
7. [Pruebas automatizadas y linters](#7-pruebas-automatizadas-y-linters)
8. [Kubernetes: qué es y cómo está construido](#8-kubernetes-qué-es-y-cómo-está-construido)
9. [Los objetos de Kubernetes](#9-los-objetos-de-kubernetes)
10. [YAML y los manifiestos](#10-yaml-y-los-manifiestos)
11. [Scrum aplicado al taller](#11-scrum-aplicado-al-taller)

**Parte II — Taller práctico paso a paso**
- [Etapa 0. Requisitos y entornos](#etapa-0-requisitos-y-entornos)
- [Etapa 1. La aplicación api-tareas](#etapa-1-la-aplicación-api-tareas)
- [Etapa 2. Repositorio en GitHub](#etapa-2-repositorio-en-github)
- [Etapa 3. Integración y despliegue continuo con GitHub Actions y GHCR](#etapa-3-integración-y-despliegue-continuo-con-github-actions-y-ghcr)
- [Etapa 4. Linux y Docker en Killercoda](#etapa-4-linux-y-docker-en-killercoda)
- [Etapa 5. Docker Compose](#etapa-5-docker-compose)
- [Etapa 6. Reconocimiento del clúster de Kubernetes](#etapa-6-reconocimiento-del-clúster-de-kubernetes)
- [Etapa 7. Primeros objetos: Pod, YAML y Deployment](#etapa-7-primeros-objetos-pod-yaml-y-deployment)
- [Etapa 8. Despliegue de la base de datos](#etapa-8-despliegue-de-la-base-de-datos)
- [Etapa 9. Despliegue de la API](#etapa-9-despliegue-de-la-api)
- [Etapa 10. Monitoreo y verificación de servicios](#etapa-10-monitoreo-y-verificación-de-servicios)
- [Etapa 11. Escalabilidad](#etapa-11-escalabilidad)
- [Etapa 12. Despliegue continuo: nueva versión y rollback](#etapa-12-despliegue-continuo-nueva-versión-y-rollback)
- [Etapa 13. Persistencia y respaldos](#etapa-13-persistencia-y-respaldos)
- [Etapa 14. Seguridad](#etapa-14-seguridad)
- [Etapa 15. Diagnóstico de errores (troubleshooting)](#etapa-15-diagnóstico-de-errores-troubleshooting)
- [Etapa 16. Cierre: Sprint Review, limpieza y conclusiones](#etapa-16-cierre-sprint-review-limpieza-y-conclusiones)

**Anexos**
- [Anexo A. Archivos del proyecto explicados línea por línea](#anexo-a-archivos-del-proyecto-explicados-línea-por-línea)
- [Anexo B. Problemas reales encontrados y cómo se resolvieron](#anexo-b-problemas-reales-encontrados-y-cómo-se-resolvieron)
- [Anexo C. Resumen de comandos](#anexo-c-resumen-de-comandos)
- [Anexo D. Glosario](#anexo-d-glosario)

---

## Objetivo general

Llevar una aplicación real desde el código fuente hasta un clúster de Kubernetes, aplicando los temas del curso:

```
 Código ──► Git/GitHub ──► GitHub Actions ──► Imagen Docker ──► GHCR ──► Kubernetes
            (versiones)    (linter + pruebas)  (empaquetado)    (registro)  (despliegue, monitoreo,
                                                                             escalado, actualización)
```

## Objetivos específicos

Al terminar el taller se habrá aprendido a:

1. Usar la terminal de Linux para inspeccionar el sistema, sus procesos y sus servicios.
2. Construir una imagen con un **Dockerfile** y ejecutar contenedores conectados en red.
3. Levantar una aplicación con su base de datos usando **Docker Compose**.
4. Automatizar revisión de código, pruebas y publicación de imágenes con **GitHub Actions** y **GHCR**.
5. Desplegar la aplicación y su base de datos en **Kubernetes** usando ConfigMaps, Secrets, volúmenes persistentes, Jobs, Deployments y Services.
6. Verificar la salud de los servicios con **healthchecks** y **probes**, y monitorearlos con logs y eventos.
7. **Escalar** la aplicación y **actualizarla sin tiempo de caída**, y **revertir** una versión fallida.
8. Aplicar prácticas de **seguridad** y **diagnosticar** errores comunes.

## Temas del curso y dónde se aplican

| Tema del curso | Dónde se aplica |
|---|---|
| Linux y comandos de terminal | Conceptos §1; Etapas 4 y 6 |
| Gestión de archivos y directorios | Etapas 4 y 13 |
| Gestión de procesos y servicios | Conceptos §1; Etapas 4 y 6 |
| Docker, imágenes y contenedores | Conceptos §2; Etapa 4 |
| Dockerfile | Conceptos §3; Etapa 4; Anexo A.2 |
| Docker Compose | Conceptos §3; Etapa 5; Anexo A.3 |
| Redes de contenedores | Conceptos §3; Etapas 4, 9 y 14 |
| Variables de entorno | Conceptos §3; Etapas 4, 5 y 8 |
| Gestión de secretos | Conceptos §4; Etapas 2, 3 y 8 |
| Healthchecks | Conceptos §4; Etapas 4, 5 y 10 |
| Despliegue de aplicaciones | Etapas 8 y 9 |
| CI/CD, integración y despliegue continuo | Conceptos §6; Etapas 3 y 12 |
| Git, GitHub y GitHub Actions | Conceptos §6; Etapas 2 y 3; Anexo A.4 |
| GitHub Container Registry (GHCR) | Conceptos §6; Etapas 3 y 9 |
| Pruebas automatizadas y linters | Conceptos §7; Etapa 3 |
| API REST | Conceptos §5; Etapas 1, 5 y 9 |
| Bases de datos PostgreSQL | Conceptos §5; Etapas 5 y 8 |
| Persistencia de datos | Conceptos §3 y §9; Etapas 5 y 13 |
| Monitoreo y verificación de servicios | Etapa 10 |
| Escalabilidad | Etapa 11 |
| Gestión de configuraciones | Conceptos §9; Etapa 8 |
| Seguridad de aplicaciones | Etapa 14 |
| Scrum y gestión de proyectos | Conceptos §11; Etapas 1 y 16 |

---

# PARTE I — CONCEPTOS FUNDAMENTALES

## 1. Linux, la terminal, los procesos y los servicios

### 1.1 ¿Qué es Linux?
Linux es un **sistema operativo**: el software que administra el hardware de una computadora (procesador, memoria, disco, red) y permite que los programas lo usen. La parte central se llama **kernel** (núcleo). Sobre el kernel, cada **distribución** (Ubuntu, Debian, Alpine…) agrega herramientas y programas.

Linux es el sistema operativo de la gran mayoría de servidores del mundo, y es la base técnica de Docker y Kubernetes: los contenedores son, en realidad, una función del kernel de Linux.

### 1.2 La terminal y el shell
La **terminal** es una ventana donde se escriben órdenes en texto. El programa que interpreta esas órdenes se llama **shell**; el más común es **bash**.

Un comando tiene esta forma general:

```
comando  -opciones  argumentos
   │         │          │
   │         │          └── sobre qué actúa (un archivo, una carpeta, un nombre…)
   │         └── modifican el comportamiento (empiezan con - o --)
   └── el programa que se ejecuta
```

Ejemplo: `ls -la /etc` → `ls` lista archivos, `-la` significa "en formato largo (`l`) e incluyendo ocultos (`a`)", y `/etc` es la carpeta a listar.

Símbolos que aparecen en el taller:

| Símbolo | Significado | Ejemplo |
|---|---|---|
| `;` | Ejecuta un comando y después el siguiente | `whoami; hostname` |
| `&&` | Ejecuta el siguiente **solo si** el anterior funcionó | `cd carpeta && ls` |
| `\|` (tubería) | Envía la salida de un comando como entrada del siguiente | `docker images \| grep api` |
| `>` | Envía la salida a un archivo (lo sobrescribe) | `echo hola > archivo.txt` |
| `$(...)` | Ejecuta lo de adentro y pone su resultado en ese lugar | `echo $(date)` |
| `$VARIABLE` | Usa el valor de una variable de entorno | `echo $HOME` |
| `\` al final | El comando continúa en la línea siguiente | ver Etapa 4 |
| `~` | La carpeta personal del usuario | `cd ~` |

### 1.3 Archivos y directorios
En Linux todo está organizado en un árbol que empieza en `/` (la raíz). Carpetas importantes:

| Ruta | Contenido |
|---|---|
| `/etc` | Archivos de configuración del sistema |
| `/home` o `/root` | Carpetas personales de los usuarios (`/root` es la del administrador) |
| `/var/log` | Registros (logs) del sistema |
| `/mnt` | Puntos de montaje; en el taller se usa para guardar datos persistentes |
| `/tmp` | Archivos temporales |

Comandos básicos: `pwd` (dónde estoy), `ls` (listar), `cd` (cambiar de carpeta), `cat` (mostrar el contenido de un archivo), `head` (mostrar las primeras líneas), `mkdir` (crear carpeta), `cp` (copiar), `rm` (borrar).

Los archivos cuyo nombre empieza con punto (por ejemplo `.gitignore`) son **ocultos**: `ls` no los muestra a menos que se use `-a`.

### 1.4 Procesos
Un **proceso** es un programa en ejecución. Cada proceso tiene un número de identificación (**PID**) y corre con los permisos de un **usuario**. El usuario `root` (identificador 0) es el administrador y puede hacer cualquier cosa; por eso, por seguridad, las aplicaciones deben correr con usuarios sin privilegios.

- `ps aux` lista los procesos.
- `id` muestra con qué usuario se está ejecutando algo.

### 1.5 Servicios y systemd
Un **servicio** (o *daemon*) es un proceso que corre en segundo plano de forma permanente, por ejemplo un servidor web o el motor de Docker. En la mayoría de distribuciones los servicios los administra **systemd**:

| Comando | Para qué sirve |
|---|---|
| `systemctl status <servicio>` | Ver si está activo |
| `systemctl start / stop / restart <servicio>` | Iniciarlo, detenerlo o reiniciarlo |
| `journalctl -u <servicio>` | Ver sus registros (logs) |

En el taller se verá que **Docker** (`docker`) y el agente de Kubernetes (`kubelet`) son servicios de systemd.

---

## 2. Contenedores e imágenes (Docker)

### 2.1 El problema que resuelven
Una aplicación necesita, además de su código, un lenguaje (Python), librerías en versiones exactas y configuración. Si cualquiera de esas piezas es distinta en otra computadora, la aplicación puede fallar: el famoso "en mi máquina sí funciona".

### 2.2 ¿Qué es un contenedor?
Un **contenedor** es un proceso de Linux que corre **aislado**: ve su propio sistema de archivos, su propia red y sus propios procesos, como si estuviera solo en la máquina. Lleva consigo todo lo que la aplicación necesita, así que se comporta igual en cualquier computadora con Docker.

El aislamiento lo da el kernel de Linux con dos mecanismos:
- **Namespaces:** hacen que el proceso solo "vea" lo suyo (sus procesos, su red, sus archivos).
- **cgroups (control groups):** limitan cuánta CPU y memoria puede usar.

### 2.3 Contenedor vs. máquina virtual

| | Máquina virtual | Contenedor |
|---|---|---|
| Qué incluye | Un sistema operativo completo, con su propio kernel | Solo la aplicación y sus dependencias |
| Kernel | Propio | **Comparte** el del host |
| Tamaño | Gigabytes | Megabytes |
| Arranque | Minutos | Segundos |

Como el contenedor comparte el kernel, en la Etapa 4 se comprueba que `uname -r` (versión del kernel) da el mismo resultado dentro y fuera del contenedor.

### 2.4 Imagen
Una **imagen** es la **plantilla de solo lectura** a partir de la cual se crean contenedores. Contiene el sistema de archivos con la aplicación y sus dependencias. Una analogía: la imagen es la *clase*, el contenedor es el *objeto*; de una imagen se pueden crear muchos contenedores.

Las imágenes se construyen en **capas**: cada instrucción del Dockerfile agrega una capa. Si una capa no cambia, Docker la reutiliza de su **caché**, lo que acelera mucho las construcciones.

### 2.5 Nombre y etiqueta de una imagen

```
ghcr.io / jorgecastillo777 / api-tareas : 1.0.0
   │             │               │          │
registro      usuario          nombre    etiqueta (tag): la versión
```

Si no se indica registro, Docker asume **Docker Hub** (`docker.io`). Si no se indica etiqueta, asume `latest`.

### 2.6 Registro
Un **registro** es un servidor donde se guardan y comparten imágenes, como un "GitHub de imágenes". Ejemplos: Docker Hub, **GitHub Container Registry (GHCR)** y Amazon ECR Public. Se **publica** (*push*) una imagen en el registro y se **descarga** (*pull*) desde cualquier máquina.

### 2.7 Comandos esenciales de Docker

| Comando | Para qué sirve |
|---|---|
| `docker build -t nombre:tag .` | Construye una imagen a partir del Dockerfile de la carpeta actual |
| `docker images` | Lista las imágenes descargadas o construidas |
| `docker run` | Crea y arranca un contenedor |
| `docker ps` | Lista los contenedores en ejecución |
| `docker logs <contenedor>` | Muestra lo que imprime la aplicación |
| `docker exec <contenedor> <comando>` | Ejecuta un comando dentro de un contenedor que ya está corriendo |
| `docker rm -f <contenedor>` | Detiene y elimina un contenedor |

---

## 3. Dockerfile, Docker Compose, redes, variables de entorno y volúmenes

### 3.1 Dockerfile
Es un archivo de texto con las **instrucciones para construir una imagen**, en orden. Las instrucciones principales:

| Instrucción | Qué hace |
|---|---|
| `FROM` | Imagen base de la que se parte (por ejemplo Python ya instalado) |
| `WORKDIR` | Carpeta de trabajo dentro de la imagen |
| `COPY` | Copia archivos del proyecto a la imagen |
| `RUN` | Ejecuta un comando durante la construcción (por ejemplo instalar librerías) |
| `ENV` | Define una variable de entorno |
| `ARG` | Define un valor que se pasa al construir |
| `USER` | Usuario con el que correrá la aplicación |
| `EXPOSE` | Documenta el puerto que usa la aplicación |
| `HEALTHCHECK` | Comando que Docker ejecuta periódicamente para saber si la aplicación está sana |
| `CMD` | Comando que se ejecuta al arrancar el contenedor |

El Dockerfile del proyecto está explicado línea por línea en el [Anexo A.2](#a2-dockerfile).

### 3.2 Redes de contenedores
Cada contenedor tiene su propia red aislada. Para que dos contenedores se comuniquen se los conecta a una misma **red de Docker**. En una red creada por el usuario, Docker incluye un **DNS interno**: cada contenedor puede encontrar a los demás **por su nombre** (por ejemplo, la API se conecta a la base de datos usando simplemente `db`).

**Publicar un puerto** (`-p 8000:8000`) conecta un puerto de la máquina con un puerto del contenedor, para poder acceder desde fuera:

```
-p 8000:8000
     │    │
     │    └── puerto dentro del contenedor
     └── puerto en la máquina (host)
```

### 3.3 Variables de entorno
Son pares `NOMBRE=valor` que un proceso puede leer al ejecutarse. Sirven para **separar la configuración del código**: la misma imagen funciona en desarrollo, en pruebas y en producción cambiando solo las variables (dirección de la base de datos, usuario, contraseña, versión). Con Docker se pasan con `-e NOMBRE=valor`; en Compose con `environment:` o `env_file:`; en Kubernetes con ConfigMaps y Secrets.

### 3.4 Volúmenes y persistencia
El sistema de archivos de un contenedor es **efímero**: si el contenedor se elimina, todo lo que escribió se pierde. Un **volumen** es un espacio de almacenamiento que vive **fuera** del contenedor y se "monta" dentro de él. Así, la base de datos puede borrarse y recrearse sin perder datos. A esto se le llama **persistencia de datos**.

### 3.5 Docker Compose
Levantar varios contenedores a mano exige comandos largos. **Docker Compose** permite describir en un solo archivo (`docker-compose.yml`) todos los servicios de una aplicación con sus imágenes, variables, puertos, redes, volúmenes y dependencias, y levantarlos con un solo comando: `docker compose up`. Es una forma **declarativa** de trabajar: se describe cómo debe quedar el sistema, no los pasos para lograrlo.

Su limitación: todo corre en **una sola máquina**. No reparte la aplicación entre varios servidores, no la recupera si la máquina falla y no hace actualizaciones progresivas. Eso lo resuelve Kubernetes.

El archivo del proyecto está explicado en el [Anexo A.3](#a3-docker-composeyml).

---

## 4. Healthchecks y gestión de secretos

### 4.1 Healthchecks (verificaciones de salud)
Que un proceso esté "encendido" no significa que funcione: puede estar bloqueado o sin conexión a la base de datos. Un **healthcheck** es una prueba periódica que pregunta a la aplicación si está sana. En este proyecto la API tiene dos rutas para eso:

| Ruta | Pregunta que responde |
|---|---|
| `/health` | ¿El proceso está vivo y responde? |
| `/ready` | ¿Está **listo para atender**? (verifica además que la base de datos responda) |

- En **Docker**, el healthcheck se define con `HEALTHCHECK` en el Dockerfile; el contenedor aparece como `healthy` o `unhealthy`.
- En **Compose**, con `healthcheck:`, y otro servicio puede esperar a que uno esté sano (`depends_on: condition: service_healthy`).
- En **Kubernetes** se llaman **probes** (ver §9.10).

### 4.2 Gestión de secretos
Un **secreto** es un dato sensible: contraseñas, tokens, claves de API. Reglas básicas:

1. **Nunca** se escriben en el código ni se suben al repositorio.
2. Se entregan a la aplicación en tiempo de ejecución, normalmente como variables de entorno.
3. Solo debe poder leerlos quien los necesita.

En el taller se aplica en cuatro lugares: el archivo `.env` excluido de Git con `.gitignore`, el `GITHUB_TOKEN` temporal del pipeline, el `.dockerignore` que evita copiar `.env` a la imagen, y el objeto **Secret** de Kubernetes.

---

## 5. API REST, HTTP y PostgreSQL

### 5.1 ¿Qué es una API?
Una **API** (*Application Programming Interface*) es una forma en que un programa ofrece funciones a otros programas. Una **API web** recibe peticiones por la red y devuelve respuestas, normalmente en formato **JSON**.

### 5.2 HTTP
Las APIs web usan el protocolo **HTTP**. Cada petición tiene un **método** (qué se quiere hacer), una **ruta** (sobre qué recurso) y, a veces, un **cuerpo** con datos. Cada respuesta tiene un **código de estado**.

### 5.3 REST
**REST** es un estilo para diseñar APIs: los datos se organizan como **recursos** con rutas (`/tareas`, `/tareas/5`) y se usan los métodos HTTP para las operaciones **CRUD** (*Create, Read, Update, Delete*):

| Método HTTP | Operación CRUD | Ejemplo | Código de éxito |
|---|---|---|---|
| `GET` | Leer | `GET /tareas` lista las tareas | `200 OK` |
| `POST` | Crear | `POST /tareas` crea una tarea | `201 Created` |
| `PUT` | Actualizar | `PUT /tareas/5` modifica la tarea 5 | `200 OK` |
| `DELETE` | Eliminar | `DELETE /tareas/5` borra la tarea 5 | `204 No Content` |

Otros códigos importantes: `400 Bad Request` (los datos enviados son inválidos), `404 Not Found` (el recurso no existe), `503 Service Unavailable` (el servicio no está listo).

### 5.4 JSON
Formato de texto para representar datos con pares clave–valor:

```json
{"id": 5, "titulo": "Documentar el taller", "estado": "pendiente", "puntos": 2}
```

### 5.5 curl
`curl` es la herramienta de terminal para hacer peticiones HTTP. Opciones usadas en el taller:

| Opción | Significado |
|---|---|
| `-s` | Modo silencioso (no muestra la barra de progreso) |
| `-X POST` | Usa el método indicado (por defecto es GET) |
| `-H "Content-Type: application/json"` | Agrega una cabecera: avisa que el cuerpo es JSON |
| `-d '{...}'` | El cuerpo (los datos) que se envían |
| `-i` | Muestra también las cabeceras y el código de la respuesta |
| `-I` | Hace una petición HEAD: solo trae las cabeceras |

### 5.6 PostgreSQL
**PostgreSQL** es un sistema de base de datos **relacional**: guarda la información en **tablas** con filas y columnas, y se consulta con el lenguaje **SQL**. La API guarda sus tareas en la tabla `tareas`:

| Columna | Tipo | Descripción |
|---|---|---|
| `id` | entero automático | Identificador único |
| `titulo` | texto | Nombre de la tarea |
| `estado` | texto | `pendiente`, `en_progreso` o `hecho` |
| `puntos` | entero | Puntos de historia (estimación de esfuerzo en Scrum) |
| `creada` | fecha y hora | Cuándo se creó |

`pg_isready` es una utilidad de PostgreSQL que responde si la base de datos acepta conexiones; se usa en los healthchecks. `pg_dump` exporta toda la base de datos a un archivo; se usa para respaldos.

---

## 6. Git, GitHub, CI/CD, GitHub Actions y GHCR

### 6.1 Git
**Git** es un sistema de **control de versiones**: guarda la historia de todos los cambios de un proyecto. Conceptos:

| Concepto | Significado |
|---|---|
| **Repositorio** | La carpeta del proyecto con toda su historia |
| **Commit** | Una "foto" de los cambios, con un mensaje que explica qué se hizo |
| **Rama (branch)** | Una línea de trabajo; la principal se llama `main` |
| **Tag (etiqueta)** | Un nombre fijo para un commit, normalmente una versión (`v1.0.0`) |
| **`.gitignore`** | Lista de archivos que Git debe ignorar (por ejemplo `.env`) |

### 6.2 GitHub
**GitHub** es una plataforma web que aloja repositorios Git y agrega colaboración (pull requests, issues), automatización (**GitHub Actions**), publicación de versiones (**Releases**) y un registro de imágenes (**GHCR**).

### 6.3 Versionado semántico
Las versiones se escriben `MAYOR.MENOR.PARCHE`, por ejemplo `1.1.0`:
- **MAYOR** cambia cuando hay cambios incompatibles.
- **MENOR** cambia cuando se agregan funciones compatibles.
- **PARCHE** cambia cuando se corrigen errores.

### 6.4 CI/CD
- **Integración continua (CI):** cada vez que alguien sube un cambio, un sistema automático revisa el código y ejecuta las pruebas. Si algo falla, se detecta de inmediato y el cambio no avanza.
- **Entrega / despliegue continuo (CD):** si todo pasa, el sistema empaqueta la aplicación (aquí, una imagen Docker), la publica y la deja lista para desplegar (o la despliega automáticamente).

El conjunto de etapas automáticas se llama **pipeline**.

### 6.5 GitHub Actions
Es el servicio de CI/CD de GitHub. Un pipeline se describe en un archivo YAML dentro de `.github/workflows/`. Vocabulario:

| Término | Significado |
|---|---|
| **Workflow** | El pipeline completo (un archivo `.yml`) |
| **Evento (`on`)** | Lo que dispara el workflow: un push, un tag, un pull request |
| **Job** | Un grupo de pasos que corre en una máquina virtual nueva |
| **Step** | Un paso dentro de un job: un comando (`run`) o una acción reutilizable (`uses`) |
| **`needs`** | Hace que un job espere a que otro termine bien |
| **Runner** | La máquina virtual de GitHub donde corre el job |
| **Service container** | Un contenedor auxiliar (por ejemplo PostgreSQL) disponible durante un job |
| **`secrets.GITHUB_TOKEN`** | Credencial temporal que GitHub crea en cada ejecución |

El workflow del proyecto está explicado línea por línea en el [Anexo A.4](#a4-githubworkflowsci-cdyml).

### 6.6 GitHub Container Registry (GHCR)
Es el registro de imágenes de GitHub, en la dirección `ghcr.io`. Las imágenes quedan asociadas a la cuenta y al repositorio, y pueden ser públicas (cualquiera las descarga) o privadas (se necesita una credencial).

---

## 7. Pruebas automatizadas y linters

### 7.1 Pruebas automatizadas
Son programas que verifican que otro programa funciona como se espera. En vez de probar a mano cada vez, se escriben una vez y se ejecutan automáticamente. El proyecto usa **pytest** (la herramienta de pruebas más usada en Python), con 7 pruebas que verifican:
- que `/health` y `/ready` respondan,
- el ciclo completo crear → actualizar → filtrar → resumir → eliminar una tarea,
- que la API rechace con `400` los datos inválidos (título vacío, estado inexistente, puntos negativos).

Las pruebas se ejecutan contra una base de datos PostgreSQL **real**, no simulada.

### 7.2 Linter
Un **linter** analiza el código **sin ejecutarlo** y señala errores comunes, problemas de estilo y malas prácticas: imports sin usar, variables no definidas, líneas demasiado largas, patrones inseguros. El proyecto usa **ruff**, configurado en `pyproject.toml` con estos grupos de reglas:

| Grupo | Qué revisa |
|---|---|
| `E`, `W` | Estilo (PEP 8): espacios, sangría, longitud de líneas |
| `F` | Errores lógicos: nombres no definidos, imports sin usar |
| `I` | Orden de los imports |
| `B` | Errores probables y malas prácticas (*bugbear*) |
| `S` | Seguridad (reglas de *Bandit*): por ejemplo SQL construido de forma insegura |

---

## 8. Kubernetes: qué es y cómo está construido

### 8.1 ¿Qué es Kubernetes?
**Kubernetes** (abreviado **K8s**) es un **orquestador de contenedores**: administra muchos contenedores repartidos en varias máquinas. Se encarga de:
- decidir en qué máquina corre cada contenedor,
- reiniciar o recrear los que fallan (**autorreparación**),
- repartir el tráfico entre copias de una aplicación (**balanceo de carga**),
- aumentar o disminuir el número de copias (**escalado**),
- actualizar versiones sin cortar el servicio y volver atrás si algo sale mal (**rolling update** y **rollback**),
- entregar configuración, secretos y almacenamiento a las aplicaciones.

### 8.2 Estado deseado y reconciliación
La idea central de Kubernetes: **uno declara el estado deseado** ("quiero 3 copias de la API, versión 1.0.0") y Kubernetes **trabaja continuamente** para que el estado real coincida. Si una copia desaparece, crea otra. A este ciclo permanente de *observar → comparar → corregir* se le llama **bucle de reconciliación**.

### 8.3 El clúster y sus componentes
Un **clúster** es un conjunto de máquinas (**nodos**) administradas por Kubernetes. Tiene dos tipos de nodos:

```
                ┌──────────────── CONTROL PLANE (nodo controlplane) ──────────┐
 kubectl  ───►  │ kube-apiserver  ◄──►  etcd                                   │
                │ kube-scheduler                                               │
                │ kube-controller-manager                                      │
                │ coredns                                                      │
                └──────────────────────────────┬──────────────────────────────┘
                                               │
                ┌───────────── NODO TRABAJADOR (node01) ──────────────────────┐
                │ kubelet  ── containerd ──► [Pod] [Pod] [Pod] ...             │
                │ kube-proxy                                                   │
                └──────────────────────────────────────────────────────────────┘
```

| Componente | Dónde | Función |
|---|---|---|
| **kube-apiserver** | Control plane | La "puerta de entrada": recibe todas las órdenes (de `kubectl` y de los demás componentes) |
| **etcd** | Control plane | Base de datos donde se guarda el estado completo del clúster |
| **kube-scheduler** | Control plane | Decide en qué nodo se ejecuta cada Pod nuevo |
| **kube-controller-manager** | Control plane | Ejecuta los controladores que hacen la reconciliación (por ejemplo, mantener N réplicas) |
| **CoreDNS** | Clúster | DNS interno: traduce nombres de servicios a direcciones IP |
| **kubelet** | Cada nodo | Agente (servicio systemd) que arranca y vigila los contenedores de su nodo |
| **containerd** | Cada nodo | El motor que realmente ejecuta los contenedores (*container runtime*) |
| **kube-proxy** | Cada nodo | Configura las reglas de red para que los Services funcionen |

> Kubernetes no usa Docker directamente: usa **containerd** a través de una interfaz estándar llamada **CRI**. Las imágenes construidas con Docker funcionan igual porque siguen el estándar **OCI**. La herramienta `crictl` es el equivalente a `docker ps` para containerd.

### 8.4 kubectl
`kubectl` es la herramienta de terminal para hablar con el clúster. Su forma general:

```
kubectl  <verbo>   <tipo de recurso>  <nombre>   <opciones>
kubectl   get        pods                         -o wide
kubectl   describe   pod              web-abc12
kubectl   delete     deployment       web
```

Verbos principales: `get` (listar), `describe` (detalle y eventos), `apply` (crear o actualizar desde un archivo), `create` (crear), `delete` (borrar), `logs` (ver registros), `exec` (ejecutar dentro de un contenedor), `scale` (cambiar réplicas), `rollout` (gestionar actualizaciones).

### 8.5 Imperativo vs. declarativo
- **Imperativo:** se dan órdenes paso a paso: `kubectl create deployment …`, `kubectl scale …`.
- **Declarativo:** se escribe en un archivo YAML cómo debe quedar el sistema y se aplica con `kubectl apply -f archivo.yaml`. Es la forma recomendada, porque los archivos se guardan en Git: a esto se le llama **infraestructura como código**.

---

## 9. Los objetos de Kubernetes

### 9.1 Pod
La **unidad mínima** de Kubernetes. Un Pod envuelve uno o más contenedores que comparten red (la misma IP) y almacenamiento. Los Pods son **efímeros**: si mueren, no se recrean solos (salvo que los administre un controlador) y al recrearse cambian de IP.

### 9.2 Labels (etiquetas) y selectores
Pares `clave=valor` que se pegan a los objetos, por ejemplo `app=api-tareas`. Los demás objetos encuentran a los Pods **por sus etiquetas**, no por su nombre, usando **selectores**. Es el "pegamento" de Kubernetes.

### 9.3 ReplicaSet y Deployment
- Un **ReplicaSet** mantiene un número fijo de copias (**réplicas**) idénticas de un Pod.
- Un **Deployment** administra ReplicaSets y agrega **actualizaciones progresivas** y **rollback**. Es el objeto que se usa normalmente para aplicaciones.

```
Deployment ──administra──► ReplicaSet ──mantiene──► Pod, Pod, Pod
```

Estrategias de actualización:
- **RollingUpdate** (progresiva): reemplaza los Pods de a poco; la aplicación nunca deja de responder. Se usa para la API.
- **Recreate:** elimina todos los Pods viejos y después crea los nuevos. Se usa para la base de datos, para que nunca haya dos instancias escribiendo en el mismo disco.

### 9.4 Service
Como los Pods cambian de IP, se necesita una dirección fija. Un **Service** ofrece un **nombre DNS y una IP estables** para un grupo de Pods (elegidos por etiquetas) y **reparte el tráfico** entre ellos. Las IP reales de los Pods detrás de un Service se llaman **endpoints**.

| Tipo | Alcance | Uso en el taller |
|---|---|---|
| **ClusterIP** (por defecto) | Solo dentro del clúster | La base de datos (no queda expuesta afuera) |
| **NodePort** | Abre un puerto (30000–32767) en cada nodo | La API, en el puerto 30100 |
| **LoadBalancer** | IP pública del proveedor de nube | No se usa en Killercoda |

El DNS interno resuelve nombres de la forma `<servicio>.<namespace>.svc.cluster.local`; dentro del mismo namespace basta con `<servicio>` (por ejemplo `postgres`).

### 9.5 Namespace
Una partición lógica del clúster para separar recursos (por equipo, por proyecto, por ambiente). El taller trabaja en el namespace `taller`; al final, borrarlo elimina todo lo creado.

### 9.6 ConfigMap
Guarda **configuración no sensible** como pares clave–valor (nombre de la base de datos, host, puerto). Se entrega a los Pods como variables de entorno o archivos. Puede guardarse en Git.

### 9.7 Secret
Guarda **datos sensibles** (contraseñas). Se entrega a los Pods igual que un ConfigMap.
> ⚠️ Los Secrets se guardan **codificados en base64, que no es cifrado**: cualquiera con permiso de lectura puede decodificarlos. Su ventaja es separar el dato del código y poder restringir quién lo lee (RBAC). En producción se cifra la base de datos etcd o se usan gestores externos como HashiCorp Vault.

### 9.8 PersistentVolume (PV) y PersistentVolumeClaim (PVC)
- **PV:** un espacio de almacenamiento disponible en el clúster (un disco, una carpeta del nodo, un disco de la nube).
- **PVC:** la **solicitud** de almacenamiento que hace una aplicación ("necesito 1 GiB de lectura/escritura").

Kubernetes **une** (*bind*) cada PVC con un PV compatible; ambos quedan en estado `Bound`. El Pod monta el PVC y sus datos sobreviven aunque el Pod se elimine.

### 9.9 Job y CronJob
- **Job:** ejecuta una tarea **que termina** (por ejemplo, crear las tablas de la base de datos). Si falla, la reintenta.
- **CronJob:** crea Jobs **según un horario**, con la misma sintaxis de `cron` de Linux (por ejemplo, un respaldo cada noche).

Sintaxis de horario cron: `minuto hora día-del-mes mes día-de-la-semana`. Ejemplo: `*/2 * * * *` = cada 2 minutos.

### 9.10 Probes (sondas de salud)
Son los healthchecks de Kubernetes. El kubelet las ejecuta periódicamente sobre cada contenedor:

| Probe | Pregunta | Si falla… | En la API |
|---|---|---|---|
| **startupProbe** | ¿Ya terminó de arrancar? | Espera; las demás probes no empiezan hasta que pase | `/health` |
| **livenessProbe** | ¿Sigue vivo? | **Reinicia** el contenedor | `/health` |
| **readinessProbe** | ¿Puede recibir tráfico? | Lo **saca del Service** (no le envía peticiones), pero **no** lo reinicia | `/ready` |

### 9.11 Requests y limits (recursos)
- **requests:** la CPU y memoria que se **reservan** para el contenedor; el scheduler los usa para decidir en qué nodo cabe.
- **limits:** el **máximo** que puede usar. Si supera la memoria, el contenedor se mata (`OOMKilled`); si supera la CPU, se le frena.

Unidades: CPU en **milicores** (`100m` = 0,1 núcleo); memoria en **Mi** (mebibytes) o **Gi**. Se implementan con los **cgroups** de Linux.

### 9.12 Escalado y HorizontalPodAutoscaler (HPA)
- **Escalado horizontal:** agregar o quitar réplicas.
- **Escalado vertical:** darle más CPU o memoria a una réplica.
- **HPA:** objeto que ajusta automáticamente el número de réplicas según una métrica, por ejemplo el uso de CPU. Necesita el componente **metrics-server**.

Una aplicación escala horizontalmente con facilidad si es **sin estado** (*stateless*): no guarda datos en sí misma. Es el caso de la API: el estado está en PostgreSQL.

### 9.13 NetworkPolicy
Un **cortafuegos entre Pods**: define qué Pods pueden conectarse a cuáles. Por defecto, en Kubernetes todos los Pods pueden hablar con todos. El taller incluye una política para que **solo** los Pods autorizados lleguen a PostgreSQL.

### 9.14 Equivalencias Docker Compose → Kubernetes

| Docker Compose | Kubernetes |
|---|---|
| Un servicio (`services:`) | Deployment + Service |
| `image:` / `build:` | `image:` (la imagen se construye antes, en el pipeline) |
| `environment:` / `env_file:` (`.env`) | ConfigMap + Secret |
| `healthcheck:` | Probes (startup, liveness, readiness) |
| `depends_on: service_healthy` | readinessProbe de la API (no recibe tráfico hasta que la base de datos responda) |
| `volumes:` | PersistentVolume + PersistentVolumeClaim |
| `networks:` | Red del clúster + Services + NetworkPolicy |
| `ports:` | Service de tipo NodePort |
| `docker compose exec … python -m app.db` | Job |
| — (no existe) | Réplicas en varios nodos, autorreparación, rolling update, rollback, HPA |

---

## 10. YAML y los manifiestos

**YAML** es un formato de texto para describir datos de forma legible. Reglas clave:
- La **sangría (espacios)** define la estructura. Nunca se usan tabulaciones.
- `clave: valor` define un dato.
- `-` al inicio de una línea indica un elemento de una lista.
- `---` separa varios documentos dentro de un mismo archivo.
- `#` inicia un comentario.

Un **manifiesto** de Kubernetes es un archivo YAML que describe un objeto. Todos tienen cuatro partes:

```yaml
apiVersion: apps/v1          # versión de la API de Kubernetes para este tipo de objeto
kind: Deployment             # tipo de objeto
metadata:                    # datos de identificación
  name: api-tareas           #   nombre
  labels:                    #   etiquetas
    app: api-tareas
spec:                        # ESTADO DESEADO: cómo quiero que sea el objeto
  replicas: 3
  # … resto de la especificación
```

Cuando el objeto existe, Kubernetes agrega una quinta parte, `status`, con el **estado real**. Los controladores comparan `spec` con `status` y corrigen las diferencias.

---

## 11. Scrum aplicado al taller

**Scrum** es un marco de trabajo ágil para desarrollar productos en ciclos cortos llamados **Sprints**. Elementos:

| Elemento | Significado | En el taller |
|---|---|---|
| **Sprint** | Ciclo de trabajo de duración fija | El taller completo |
| **Sprint Goal** | Objetivo del Sprint | Desplegar api-tareas en Kubernetes con CI/CD |
| **Product Owner** | Define qué se necesita | El docente |
| **Equipo** | Construye el producto | El estudiante |
| **Sprint Backlog** | Lista de trabajo del Sprint | Las historias de usuario de abajo |
| **Historia de usuario** | Necesidad descrita desde el punto de vista de quien la usa | "Como operador quiero escalar el servicio…" |
| **Puntos de historia** | Estimación relativa del esfuerzo | Columna "Puntos" |
| **Definition of Done** | Condiciones para considerar algo terminado | Linter y pruebas en verde, imagen publicada, API respondiendo en el clúster |
| **Incremento** | Resultado utilizable del Sprint | La API funcionando en Kubernetes |
| **Sprint Review** | Revisión del incremento | Etapa 16 |
| **Retrospectiva** | Reflexión sobre cómo mejorar | Etapa 16 |

**Sprint Backlog del taller:**

| ID | Historia de usuario | Puntos | Etapa |
|---|---|---|---|
| HU-1 | Como desarrollador quiero versionar el código en GitHub para tener historial y colaborar | 2 | 2 |
| HU-2 | Como equipo queremos que cada cambio pase linter y pruebas automáticamente | 3 | 3 |
| HU-3 | Como equipo queremos una imagen Docker publicada en GHCR por cada versión | 3 | 3 y 4 |
| HU-4 | Como desarrollador quiero levantar la app y su base de datos con un comando | 3 | 5 |
| HU-5 | Como operador quiero desplegar la API y PostgreSQL en Kubernetes | 8 | 8 y 9 |
| HU-6 | Como operador quiero monitorear y escalar el servicio | 5 | 10 y 11 |
| HU-7 | Como equipo queremos publicar versiones nuevas sin caída y poder revertir | 5 | 12 |
| HU-8 | Como responsable de los datos quiero persistencia, respaldos y acceso restringido | 5 | 13 y 14 |

> La propia API del taller gestiona tareas de un tablero Scrum (estados `pendiente`, `en_progreso`, `hecho` y puntos de historia). En la Etapa 16 se usa para hacer la Sprint Review.

---

# PARTE II — TALLER PRÁCTICO PASO A PASO

## Etapa 0. Requisitos y entornos

### Paso 0.1 — Revisar lo que se necesita

**🎯 Objetivo:** tener listas las herramientas antes de empezar.

| Requisito | Para qué |
|---|---|
| Navegador web (Chrome, Edge o Firefox) | Todo el taller se hace desde el navegador |
| Cuenta en [GitHub](https://github.com) | Repositorio, pipeline (Actions) y registro de imágenes (GHCR) |
| Cuenta en [Killercoda](https://killercoda.com) | Máquinas Linux gratuitas con Docker y Kubernetes |
| Archivo `api-tareas.zip` | Código fuente del proyecto (entregado con el taller) |

No hace falta instalar nada en el computador.

### Paso 0.2 — Conocer los dos entornos de Killercoda

**📘 Concepto:** Killercoda ofrece *playgrounds*: máquinas Linux temporales, accesibles desde el navegador, que se borran al terminar la sesión (aproximadamente 1 hora en la cuenta gratuita).

| Playground | Qué es | Se usa en |
|---|---|---|
| **Ubuntu** | Una máquina Linux con Docker | Etapas 4 y 5 |
| **Kubernetes** ("Two node environment with a current Kubeadm version") | Un clúster de 2 nodos: `controlplane` y `node01` | Etapas 6 a 16 |

Para abrir uno: <https://killercoda.com/playgrounds> → clic en la tarjeta → esperar a que aparezca la terminal.

> ⚠️ La cuenta gratuita permite **un solo entorno a la vez**. Si aparece el mensaje *"Please reload the page to try again"*, se debe cerrar la sesión anterior (botón **EXIT** arriba a la derecha) y recargar la página.

---

## Etapa 1. La aplicación api-tareas

### Paso 1.1 — Conocer la aplicación

**🎯 Objetivo:** entender qué se va a desplegar.

**📘 Concepto:** `api-tareas` es una **API REST** escrita en **Python** con el framework **Flask**. Guarda sus datos en **PostgreSQL** y gestiona las tareas de un tablero Scrum. Se ejecuta con **gunicorn**, un servidor web de producción para Python.

**Rutas (endpoints) de la API:**

| Método | Ruta | Qué hace | Respuesta |
|---|---|---|---|
| GET | `/` | Muestra el servicio, la versión y el Pod que respondió | 200 |
| GET | `/health` | Indica si el proceso está vivo | 200 |
| GET | `/ready` | Indica si está listo: además verifica la base de datos | 200 o 503 |
| GET | `/tareas` | Lista las tareas (admite `?estado=hecho`) | 200 |
| GET | `/tareas/<id>` | Muestra una tarea | 200 o 404 |
| POST | `/tareas` | Crea una tarea | 201 o 400 |
| PUT | `/tareas/<id>` | Modifica una tarea | 200, 400 o 404 |
| DELETE | `/tareas/<id>` | Elimina una tarea | 204 o 404 |
| GET | `/resumen` | Cantidad de tareas y puntos por estado | 200 |

Cada respuesta incluye dos **cabeceras** HTTP adicionales: `X-Pod` (qué réplica respondió) y `X-App-Version` (qué versión está desplegada). Se usan para ver el balanceo de carga y las actualizaciones.

**Validaciones:** el título es obligatorio, el estado solo puede ser `pendiente`, `en_progreso` o `hecho`, y los puntos deben ser un entero mayor o igual a 0. Si no se cumplen, la API responde `400`.

### Paso 1.2 — Conocer la estructura del proyecto

**🎯 Objetivo:** saber qué contiene cada archivo y carpeta.

```
api-tareas/
├── app/                         ← código fuente de la API
│   ├── __init__.py              ←   marca la carpeta como paquete de Python
│   ├── db.py                    ←   conexión a PostgreSQL, creación de la tabla y datos iniciales
│   └── main.py                  ←   las rutas de la API REST
├── tests/
│   └── test_api.py              ← pruebas automatizadas (pytest)
├── k8s/                         ← manifiestos de Kubernetes, numerados en orden de aplicación
│   ├── 01-config.yaml           ←   ConfigMap: configuración
│   ├── 02-postgres.yaml         ←   PV, PVC, Deployment y Service de PostgreSQL
│   ├── 03-job-init-db.yaml      ←   Job que crea la tabla
│   ├── 04-api.yaml              ←   Deployment y Service de la API
│   ├── 05-cronjob-backup.yaml   ←   CronJob de respaldos
│   ├── 06-hpa.yaml              ←   autoescalado
│   └── 07-networkpolicy.yaml    ←   cortafuegos hacia PostgreSQL
├── .github/workflows/ci-cd.yml  ← pipeline de CI/CD (GitHub Actions)
├── Dockerfile                   ← receta para construir la imagen
├── docker-compose.yml           ← la app y su base de datos en un solo archivo
├── .dockerignore                ← archivos que NO se copian a la imagen
├── .gitignore                   ← archivos que NO se suben a Git
├── .env.example                 ← plantilla de variables de entorno (sin datos reales)
├── pyproject.toml               ← configuración del linter (ruff) y de pytest
├── requirements.txt             ← librerías que necesita la aplicación
├── requirements-dev.txt         ← librerías adicionales para pruebas y linter
└── README.md                    ← descripción del proyecto
```

Todos los archivos importantes están explicados línea por línea en el [Anexo A](#anexo-a-archivos-del-proyecto-explicados-línea-por-línea).

---

## Etapa 2. Repositorio en GitHub

> **Historia de usuario HU-1:** como desarrollador quiero versionar el código en GitHub para tener historial y colaborar.

### Paso 2.1 — Descomprimir el proyecto

**🎯 Objetivo:** tener los archivos listos para subirlos.

**⌨️ Acción:** en Windows, clic derecho sobre `api-tareas.zip` → **Extraer todo…** → **Extraer**. Entrar a la carpeta hasta ver directamente `.github`, `app`, `k8s`, `tests` y los demás archivos.

**💡 Importante:** se sube el **contenido** de la carpeta, no el archivo `.zip` ni la carpeta `api-tareas` como tal. Si se sube el `.zip`, GitHub lo guarda como un único archivo comprimido y el pipeline no encuentra el código.

### Paso 2.2 — Crear el repositorio

**🎯 Objetivo:** crear el lugar donde vivirá el código y su historia.

**📘 Concepto:** un repositorio público permite que cualquiera vea el código y es necesario para usar GHCR de forma gratuita y sin credenciales en este taller.

**⌨️ Acción:**
1. Ir a <https://github.com/new>.
2. **Repository name:** `api-tareas`.
3. Marcar **Public**.
4. **No** marcar "Add a README", ".gitignore" ni licencia (el proyecto ya los trae).
5. Clic en **Create repository**.

**✅ Resultado esperado:** una página vacía en `https://github.com/jorgecastillo777/api-tareas`.

### Paso 2.3 — Subir los archivos (primer commit)

**🎯 Objetivo:** guardar el código en el repositorio.

**📘 Concepto:** cada vez que se guardan cambios en el repositorio se crea un **commit**, con un mensaje que describe el cambio. Se usó la convención *Conventional Commits*: `feat:` para funciones nuevas, `fix:` para correcciones, `docs:` para documentación.

**⌨️ Acción:**
1. En la página del repositorio vacío, clic en **uploading an existing file**.
2. Abrir la carpeta del proyecto en el Explorador de Windows, seleccionar todo su contenido (**Ctrl + A**) y **arrastrarlo** a la zona de carga de GitHub.
3. En **Commit changes** escribir: `feat: api-tareas con Docker, CI/CD y manifiestos K8s`.
4. Clic en **Commit changes**.

**✅ Resultado esperado:** la página principal del repositorio muestra las carpetas `app`, `k8s`, `tests` y los archivos.

> ⚠️ **Problema común:** el botón *"choose your files"* no permite elegir carpetas, y el navegador suele omitir las carpetas cuyo nombre empieza con punto, como `.github`. Si la carpeta `.github` no aparece, se crea a mano: **Add file → Create new file**, nombre `.github/workflows/ci-cd.yml` (cada `/` crea una carpeta), y se pega el contenido del archivo. Ver el [Anexo B](#anexo-b-problemas-reales-encontrados-y-cómo-se-resolvieron).

### Paso 2.4 — Revisar los archivos de seguridad del repositorio

**🎯 Objetivo:** entender cómo se evita subir secretos.

**⌨️ Acción:** abrir en GitHub los archivos `.gitignore` y `.env.example`.

**💡 Interpretación:**
- `.gitignore` contiene la línea `.env`: Git **ignora** el archivo con las contraseñas reales, así que nunca llega al repositorio.
- `.env.example` es solo una **plantilla** con valores de ejemplo (`DB_PASSWORD=cambiar_esta_clave`). Cada persona copia la plantilla y pone sus propios valores en su `.env` local.

### Paso 2.5 — Ver el historial

**⌨️ Acción:** abrir <https://github.com/jorgecastillo777/api-tareas/commits/main>.

**💡 Interpretación:** cada commit muestra qué cambió, quién lo hizo y cuándo. Permite revisar la evolución del proyecto y volver a cualquier versión anterior.

---

## Etapa 3. Integración y despliegue continuo con GitHub Actions y GHCR

> **Historias HU-2 y HU-3:** que cada cambio pase linter y pruebas automáticamente, y que cada versión tenga su imagen publicada.

### Paso 3.1 — Entender el pipeline

**🎯 Objetivo:** comprender qué hace el pipeline antes de ejecutarlo.

**📘 Concepto:** el archivo `.github/workflows/ci-cd.yml` define un pipeline con **tres jobs encadenados**:

```
 push / tag / pull request
          │
          ▼
 ┌─────────────────┐   bien   ┌──────────────────────────┐   bien   ┌────────────────────────────┐
 │ 1. lint (ruff)  │ ───────► │ 2. test (pytest +        │ ───────► │ 3. build-push              │
 │ revisa el código│          │    PostgreSQL de servicio)│          │ construye la imagen y la   │
 └─────────────────┘          └──────────────────────────┘          │ publica en ghcr.io         │
          │ falla                         │ falla                    └────────────────────────────┘
          ▼                               ▼
   el pipeline se detiene: NO se publica ninguna imagen
```

| Job | Qué hace | Por qué importa |
|---|---|---|
| **lint** | Instala ruff y revisa el código | Detecta errores y malas prácticas antes de ejecutar nada |
| **test** | Levanta un PostgreSQL temporal (con healthcheck `pg_isready`), instala dependencias y ejecuta las 7 pruebas | Garantiza que la API funciona contra una base de datos real |
| **build-push** | Inicia sesión en GHCR con `GITHUB_TOKEN`, calcula las etiquetas, construye la imagen y la publica | Cada versión aprobada queda disponible para desplegar |

**Cuándo se ejecuta** (sección `on:` del archivo):
- en cada **push** a la rama `main`,
- en cada **tag** que empiece por `v` (por ejemplo `v1.0.0`),
- en cada **pull request** hacia `main` (en ese caso solo linter y pruebas, sin publicar).

**Etiquetas que recibe la imagen:**

| Etiqueta | Cuándo | Ejemplo |
|---|---|---|
| Versión semántica | Al publicar un tag `vX.Y.Z` | `1.0.0` |
| `sha-<commit>` | Siempre | `sha-32123ce` |
| `latest` | En pushes a `main` | `latest` |

El archivo completo está explicado línea por línea en el [Anexo A.4](#a4-githubworkflowsci-cdyml).

### Paso 3.2 — Ver la primera ejecución

**🎯 Objetivo:** comprobar que el pipeline se ejecuta solo al subir código.

**⌨️ Acción:** abrir la pestaña **Actions** del repositorio: <https://github.com/jorgecastillo777/api-tareas/actions>.

**✅ Resultado esperado:** una ejecución del workflow **CI-CD** por cada commit. Al entrar a una se ve un diagrama con los tres jobs unidos por líneas.

**💡 Interpretación:** un círculo amarillo significa "en ejecución", ✅ "terminó bien" y ❌ "falló". Al preparar este taller las primeras ejecuciones fallaron por causas reales que se diagnosticaron leyendo los logs; están documentadas en el [Anexo B](#anexo-b-problemas-reales-encontrados-y-cómo-se-resolvieron).

### Paso 3.3 — Publicar la versión v1.0.0

**🎯 Objetivo:** generar la imagen con la versión `1.0.0`.

**📘 Concepto:** un **Release** de GitHub crea un **tag** de Git. Como el pipeline se dispara con tags `v*`, publicar el Release construye la imagen con esa versión.

**⌨️ Acción:**
1. Ir a <https://github.com/jorgecastillo777/api-tareas/releases/new>.
2. **Choose a tag** → escribir exactamente `v1.0.0` → **Create new tag: v1.0.0 on publish**.
3. **Release title:** `v1.0.0`.
4. Clic en **Publish release**.

> ⚠️ El tag debe escribirse **sin punto** después de la `v`: `v1.0.0`. Un tag como `v.1.0.0` no es versión semántica válida y la imagen no recibe la etiqueta `1.0.0`.

### Paso 3.4 — Revisar los logs de cada job

**🎯 Objetivo:** saber leer los resultados del pipeline.

**⌨️ Acción:** en **Actions**, entrar a la ejecución que tiene la etiqueta **v1.0.0**. En la columna izquierda aparecen los tres jobs; al hacer clic en uno, a la derecha aparecen sus pasos, y al hacer clic en un paso se despliega su log.

| Job | Paso a abrir | ✅ Qué se debe ver |
|---|---|---|
| Linter (ruff) | `Run ruff check .` | `All checks passed!` |
| Pruebas | `Initialize containers` | La descarga y el arranque del contenedor de PostgreSQL |
| Pruebas | `Run pytest -v` | Las pruebas con `PASSED` y al final `7 passed` |
| Construir y publicar | `Run docker/build-push-action@v6` | Los pasos del Dockerfile y el envío (`pushing`) a ghcr.io |

Luego, en la columna izquierda, clic en **Summary** y bajar hasta el recuadro **Imagen publicada**.

**✅ Resultado esperado:** las etiquetas `ghcr.io/jorgecastillo777/api-tareas:1.0.0`, `:sha-…` y otras.

**💡 Interpretación:** la imagen pasó el linter y las pruebas antes de publicarse. Lo que llega al registro ya está verificado.

### Paso 3.5 — Hacer pública la imagen en GHCR

**🎯 Objetivo:** que Kubernetes pueda descargar la imagen sin credenciales.

**⌨️ Acción:**
1. Ir a <https://github.com/jorgecastillo777?tab=packages> y abrir **api-tareas**.
2. **Package settings** (a la derecha).
3. En la **Danger Zone**: **Change visibility** → **Public** → escribir `api-tareas` → confirmar.

**✅ Resultado esperado:** el paquete aparece como **Public**.

**💡 Interpretación:** si la imagen fuera privada, Kubernetes necesitaría un Secret de tipo `docker-registry` con un token de acceso (ver Etapa 14).

---

## Etapa 4. Linux y Docker en Killercoda

Abrir **Killercoda → Playgrounds → Ubuntu** y esperar a que aparezca la terminal.

### Paso 4.1 — Reconocer el sistema Linux

**🎯 Objetivo:** conocer la máquina donde se trabajará.

**⌨️ Comando:**
```bash
whoami; uname -r; nproc; free -h; df -h /
```

**🔍 Explicación del comando:**

| Comando | Qué muestra |
|---|---|
| `whoami` | El usuario actual (`root`, el administrador) |
| `uname -r` | La versión del **kernel** de Linux |
| `nproc` | Cuántos núcleos de procesador hay |
| `free -h` | La memoria RAM total, usada y libre (`-h` = en unidades legibles: Gi, Mi) |
| `df -h /` | El espacio en disco de la raíz `/` |
| `;` | Separa los comandos para ejecutarlos uno tras otro |

**✅ Resultado esperado (los números varían):**
```
root
6.8.0-xx-generic
2
               total        used        free ...
Mem:           3.8Gi       ...
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda1        19G  ...
```

**💡 Interpretación:** se trabaja como administrador en una máquina Linux con unos pocos núcleos y GB de RAM. El número del kernel se volverá a ver dentro de un contenedor.

### Paso 4.2 — Verificar el servicio de Docker

**🎯 Objetivo:** comprobar que Docker está instalado y funcionando como servicio.

**📘 Concepto:** Docker funciona con un proceso en segundo plano (`dockerd`) administrado por **systemd**.

**⌨️ Comando:**
```bash
systemctl status docker --no-pager | head -5
docker version --format '{{.Server.Version}}'
docker compose version
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `systemctl status docker` | Estado del servicio `docker` |
| `--no-pager` | Muestra todo de una vez, sin quedarse esperando a que se presione una tecla |
| `\| head -5` | Muestra solo las primeras 5 líneas |
| `docker version --format '{{.Server.Version}}'` | Solo la versión del motor de Docker |
| `docker compose version` | La versión de Docker Compose |

**✅ Resultado esperado:**
```
● docker.service - Docker Application Container Engine
     Loaded: loaded (/usr/lib/systemd/system/docker.service; enabled; ...)
     Active: active (running) since ...
27.x.x
Docker Compose version v2.x.x
```

**💡 Interpretación:** `active (running)` confirma que el servicio está encendido; `enabled` indica que arranca solo al iniciar la máquina.

> Si `docker compose version` da error, se instala el complemento:
> ```bash
> mkdir -p /usr/local/lib/docker/cli-plugins
> curl -SL https://github.com/docker/compose/releases/download/v2.29.7/docker-compose-linux-x86_64 -o /usr/local/lib/docker/cli-plugins/docker-compose
> chmod +x /usr/local/lib/docker/cli-plugins/docker-compose
> ```
> `mkdir -p` crea la carpeta de complementos, `curl -SL … -o` descarga el programa a esa carpeta y `chmod +x` le da permiso de ejecución.

### Paso 4.3 — Descargar el proyecto

**🎯 Objetivo:** traer el código desde GitHub a la máquina Linux.

**⌨️ Comando:**
```bash
git clone https://github.com/jorgecastillo777/api-tareas.git
cd api-tareas
sed -i 's#image: postgres:16-alpine#image: public.ecr.aws/docker/library/postgres:16-alpine#' docker-compose.yml k8s/*.yaml
ls -la
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `git clone <url>` | Descarga una copia completa del repositorio |
| `cd api-tareas` | Entra a la carpeta descargada |
| `sed -i 's#A#B#' archivos` | Reemplaza el texto A por el texto B dentro de los archivos (`-i` = modifica el archivo directamente) |
| `k8s/*.yaml` | Todos los archivos `.yaml` de la carpeta `k8s` (el `*` es un comodín) |
| `ls -la` | Lista todos los archivos, incluidos los ocultos, con detalles |

**💡 ¿Por qué el `sed`?** Cambia la imagen de PostgreSQL por la **misma imagen oficial** alojada en Amazon ECR Public. Docker Hub limita la cantidad de descargas desde servidores compartidos (error `429 Too Many Requests`, ver [Anexo B](#anexo-b-problemas-reales-encontrados-y-cómo-se-resolvieron)); usar ECR evita ese problema.

**✅ Resultado esperado:** la lista de archivos, incluidos `.github`, `.dockerignore`, `.env.example` y `.gitignore`.

### Paso 4.4 — Analizar el Dockerfile

**🎯 Objetivo:** entender cómo se construye la imagen.

**⌨️ Comando:**
```bash
cat Dockerfile
```

`cat` muestra el contenido de un archivo.

**💡 Interpretación (resumen; detalle línea por línea en el [Anexo A.2](#a2-dockerfile)):**
1. Parte de una imagen oficial y liviana de Python 3.12.
2. Copia **primero** `requirements.txt` e instala las librerías, y **después** copia el código. Así, si solo cambia el código, Docker reutiliza de la caché la capa de librerías y la construcción es mucho más rápida.
3. Crea un usuario sin privilegios (UID 10001) y ejecuta la aplicación con él, **no como root**.
4. Define un `HEALTHCHECK` que consulta `/health` cada 15 segundos.
5. Arranca la API con gunicorn en el puerto 8000.

Además, el archivo `.dockerignore` impide que se copien a la imagen `.env`, `.git` y otros archivos innecesarios o sensibles.

### Paso 4.5 — Construir la imagen

**🎯 Objetivo:** crear la imagen de la API a partir del Dockerfile.

**⌨️ Comando:**
```bash
docker build -t api-tareas:local --build-arg APP_VERSION=local .
docker images | grep api-tareas
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `docker build` | Construye una imagen |
| `-t api-tareas:local` | Le pone nombre (`api-tareas`) y etiqueta (`local`) |
| `--build-arg APP_VERSION=local` | Pasa el valor `local` al `ARG APP_VERSION` del Dockerfile |
| `.` | El **contexto**: la carpeta actual, donde está el Dockerfile |
| `docker images \| grep api-tareas` | Lista las imágenes y filtra las que contienen "api-tareas" |

**✅ Resultado esperado:**
```
[+] Building ...
 => [1/6] FROM public.ecr.aws/docker/library/python:3.12-slim
 => [2/6] WORKDIR /app
 => [3/6] COPY requirements.txt .
 => [4/6] RUN pip install --no-cache-dir -r requirements.txt
 => [5/6] COPY app ./app
 => [6/6] RUN useradd --uid 10001 ...
 => naming to docker.io/library/api-tareas:local
api-tareas   local   a1b2c3d4e5f6   10 seconds ago   ~180MB
```

**💡 Interpretación:** cada línea `[n/6]` es una capa de la imagen, correspondiente a una instrucción del Dockerfile. La imagen pesa unos 180 MB e incluye Python, las librerías y el código.

### Paso 4.6 — Crear una red y ejecutar la base de datos

**🎯 Objetivo:** levantar PostgreSQL en un contenedor dentro de una red propia.

**📘 Concepto:** en una red creada por el usuario, Docker resuelve los **nombres** de los contenedores. La configuración de PostgreSQL se entrega con **variables de entorno**.

**⌨️ Comando:**
```bash
docker network create red-tareas
docker run -d --name db --network red-tareas \
  -e POSTGRES_DB=tareas -e POSTGRES_USER=tareas -e POSTGRES_PASSWORD=clave123 \
  public.ecr.aws/docker/library/postgres:16-alpine
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `docker network create red-tareas` | Crea una red llamada `red-tareas` |
| `docker run` | Crea y arranca un contenedor |
| `-d` | *Detached*: en segundo plano, devolviendo la terminal |
| `--name db` | Nombre del contenedor; será también su nombre en la red |
| `--network red-tareas` | Lo conecta a la red creada |
| `-e POSTGRES_DB=tareas` | Variable de entorno: nombre de la base de datos que se creará |
| `-e POSTGRES_USER=tareas` | Usuario de la base de datos |
| `-e POSTGRES_PASSWORD=clave123` | Contraseña (aquí solo como ejemplo de laboratorio) |
| `\` | El comando continúa en la línea siguiente |
| `public.ecr.aws/…/postgres:16-alpine` | La imagen: PostgreSQL 16 sobre Alpine Linux (muy liviana) |

**✅ Resultado esperado:** el identificador largo del contenedor, por ejemplo `3f2a1b…`.

### Paso 4.7 — Ejecutar la API

**🎯 Objetivo:** levantar la API y conectarla a la base de datos.

**⌨️ Comando:**
```bash
docker run -d --name api --network red-tareas -p 8000:8000 \
  -e DB_HOST=db -e DB_PASSWORD=clave123 api-tareas:local
sleep 15
docker ps
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `--name api` | Nombre del contenedor |
| `-p 8000:8000` | Publica el puerto 8000 del contenedor en el puerto 8000 de la máquina |
| `-e DB_HOST=db` | La API buscará la base de datos en el host llamado `db` (el otro contenedor) |
| `-e DB_PASSWORD=clave123` | La contraseña de la base de datos |
| `api-tareas:local` | La imagen construida en el paso 4.5 |
| `sleep 15` | Espera 15 segundos para dar tiempo al healthcheck |
| `docker ps` | Lista los contenedores en ejecución |

**✅ Resultado esperado:**
```
CONTAINER ID  IMAGE                      ...  STATUS                    PORTS                    NAMES
9c8d7e6f5a4b  api-tareas:local           ...  Up 16 seconds (healthy)   0.0.0.0:8000->8000/tcp   api
3f2a1b0c9d8e  public.ecr.aws/.../postgres ...  Up 40 seconds             5432/tcp                 db
```

**💡 Interpretación:**
- La API está `(healthy)`: el `HEALTHCHECK` del Dockerfile consultó `/health` y respondió bien.
- La API encontró a la base de datos solo con el nombre `db`, sin conocer su IP: es el DNS interno de la red de Docker.
- La configuración entró por variables de entorno; no hay nada escrito en el código.

### Paso 4.8 — Probar la API y comprobar el usuario del proceso

**🎯 Objetivo:** verificar que la API responde y que no corre como administrador.

**⌨️ Comando:**
```bash
curl -s localhost:8000/ready; echo
docker exec api id
docker exec api uname -r
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `curl -s localhost:8000/ready` | Petición GET a la ruta `/ready` de la API |
| `; echo` | Agrega un salto de línea para que la salida se lea mejor |
| `docker exec api id` | Ejecuta el comando `id` **dentro** del contenedor `api` |
| `docker exec api uname -r` | Muestra la versión del kernel **desde dentro** del contenedor |

**✅ Resultado esperado:**
```
{"db":"ok","estado":"lista"}
uid=10001 gid=10001 groups=10001
6.8.0-xx-generic
```

**💡 Interpretación:**
- `/ready` confirma que la API está lista **y** que la base de datos responde.
- `uid=10001`: el proceso corre con un usuario sin privilegios, no como `root` (`uid=0`). Si alguien vulnerara la aplicación, tendría permisos mínimos.
- El kernel es **el mismo** que en el paso 4.1: el contenedor comparte el kernel del host, como se explicó en §2.3.

### Paso 4.9 — Limpiar

**⌨️ Comando:**
```bash
docker rm -f api db && docker network rm red-tareas
```

`docker rm -f` detiene y elimina los contenedores; `docker network rm` elimina la red. `&&` hace que lo segundo se ejecute solo si lo primero funcionó. A continuación se hará lo mismo de forma declarativa con Docker Compose.

---

## Etapa 5. Docker Compose

> **Historia HU-4:** como desarrollador quiero levantar la app y su base de datos con un solo comando.

### Paso 5.1 — Preparar las variables de entorno

**🎯 Objetivo:** crear el archivo de configuración local.

**⌨️ Comando:**
```bash
cp .env.example .env
cat .env
```

**🔍 Explicación:** `cp` copia la plantilla `.env.example` a un archivo nuevo `.env`, que Compose leerá. `cat` muestra su contenido.

**✅ Resultado esperado:**
```
DB_NAME=tareas
DB_USER=tareas
DB_PASSWORD=cambiar_esta_clave
APP_VERSION=local
```

**💡 Interpretación:** el `.env` existe solo en esta máquina; `.gitignore` impide que se suba a GitHub. En un caso real se cambiaría la contraseña por una segura.

### Paso 5.2 — Analizar el docker-compose.yml

**🎯 Objetivo:** entender cómo se declaran los servicios.

**⌨️ Comando:**
```bash
cat docker-compose.yml
```

**💡 Interpretación (detalle completo en el [Anexo A.3](#a3-docker-composeyml)):**
- Declara dos **servicios**: `db` (PostgreSQL) y `api` (la aplicación, construida desde el Dockerfile).
- `db` tiene un **healthcheck** con `pg_isready`.
- `api` usa `depends_on` con `condition: service_healthy`: **no arranca hasta que la base de datos esté lista**, no solo encendida.
- El **volumen** `pgdata` guarda los datos de PostgreSQL fuera del contenedor.
- La **red** `backend` conecta ambos servicios.
- `env_file: .env` carga la configuración y `DB_HOST: db` indica dónde está la base de datos.

### Paso 5.3 — Levantar la aplicación

**🎯 Objetivo:** iniciar todo con un solo comando.

**⌨️ Comando:**
```bash
docker compose up -d --build
sleep 10
docker compose ps
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `docker compose up` | Crea la red, el volumen y los contenedores declarados, en el orden correcto |
| `-d` | En segundo plano |
| `--build` | Construye la imagen de la API antes de arrancar |
| `docker compose ps` | Estado de los servicios del proyecto |

**✅ Resultado esperado:**
```
NAME               SERVICE   STATUS                    PORTS
api-tareas-api-1   api       Up 8 seconds (healthy)    0.0.0.0:8000->8000/tcp
api-tareas-db-1    db        Up 20 seconds (healthy)   5432/tcp
```

**💡 Interpretación:** ambos servicios están `healthy`. La API arrancó **después** de que PostgreSQL estuviera listo, gracias a `depends_on`.

### Paso 5.4 — Cargar los datos iniciales

**⌨️ Comando:**
```bash
docker compose exec api python -m app.db
```

**🔍 Explicación:** `docker compose exec api` ejecuta un comando dentro del servicio `api`; `python -m app.db` ejecuta el módulo `app/db.py`, que crea la tabla `tareas` (si no existe) y carga 4 tareas de ejemplo del backlog.

**✅ Resultado esperado:** `Esquema listo`

### Paso 5.5 — Probar la API REST (CRUD completo)

**🎯 Objetivo:** usar los cuatro métodos HTTP sobre el recurso `/tareas`.

**⌨️ Comando 1 — Listar (GET):**
```bash
curl -s localhost:8000/tareas | python3 -m json.tool
```
`| python3 -m json.tool` formatea el JSON para que se lea con sangría.

**✅ Resultado esperado:**
```json
[
    {"creada": "...", "estado": "hecho", "id": 1, "puntos": 2, "titulo": "Configurar repositorio en GitHub"},
    {"creada": "...", "estado": "hecho", "id": 2, "puntos": 3, "titulo": "Escribir Dockerfile de la API"},
    {"creada": "...", "estado": "en_progreso", "id": 3, "puntos": 5, "titulo": "Pipeline CI/CD con GitHub Actions"},
    {"creada": "...", "estado": "pendiente", "id": 4, "puntos": 8, "titulo": "Desplegar en Kubernetes"}
]
```

**⌨️ Comando 2 — Crear (POST):**
```bash
curl -s -X POST localhost:8000/tareas -H "Content-Type: application/json" \
  -d '{"titulo": "Documentar el taller", "puntos": 2}'; echo
```
**✅ Resultado:** `{"creada": "...", "estado": "pendiente", "id": 5, "puntos": 2, "titulo": "Documentar el taller"}` — la tarea se creó con el id 5 y el estado por defecto `pendiente` (código `201`).

**⌨️ Comando 3 — Actualizar (PUT):**
```bash
curl -s -X PUT localhost:8000/tareas/5 -H "Content-Type: application/json" \
  -d '{"estado": "en_progreso"}'; echo
```
**✅ Resultado:** la misma tarea con `"estado": "en_progreso"` (código `200`).

**⌨️ Comando 4 — Validación (datos inválidos):**
```bash
curl -s -X POST localhost:8000/tareas -H "Content-Type: application/json" -d '{"titulo": ""}'; echo
```
**✅ Resultado:** `{"error": "El campo 'titulo' es obligatorio"}` — la API rechaza el dato con código `400`.

**⌨️ Comando 5 — Eliminar (DELETE):**
```bash
curl -si -X DELETE localhost:8000/tareas/5 | head -1
```
`-i` muestra la línea de estado de la respuesta y `head -1` muestra solo esa primera línea.
**✅ Resultado:** `HTTP/1.1 204 NO CONTENT` — se eliminó y no hay contenido que devolver.

**⌨️ Comando 6 — Resumen:**
```bash
curl -s localhost:8000/resumen; echo
```
**✅ Resultado:**
```json
[{"estado":"en_progreso","puntos":5,"tareas":1},{"estado":"hecho","puntos":5,"tareas":2},{"estado":"pendiente","puntos":8,"tareas":1}]
```

**💡 Interpretación:** la API cumple el CRUD completo con los códigos HTTP correctos y valida los datos de entrada. `/resumen` agrupa las tareas por estado y suma sus puntos, como se hace para medir el avance de un Sprint.

### Paso 5.6 — Comprobar la persistencia

**🎯 Objetivo:** demostrar que los datos sobreviven aunque se eliminen los contenedores.

**⌨️ Comando:**
```bash
docker compose down
docker volume ls
docker compose up -d
sleep 10; curl -s localhost:8000/resumen; echo
```

**🔍 Explicación:** `docker compose down` elimina contenedores y red, **pero no los volúmenes**. `docker volume ls` muestra que el volumen sigue existiendo. `up -d` recrea todo.

**✅ Resultado esperado:** el mismo resumen del paso anterior. En `docker volume ls` aparece `api-tareas_pgdata`.

**💡 Interpretación:** los datos están en el **volumen**, no dentro del contenedor, por eso sobreviven. (Con `docker compose down -v` también se borraría el volumen y se perderían los datos.)

### Paso 5.7 — Reconocer la limitación de Compose

**💡 Reflexión:** Compose es excelente para desarrollo, pero todo corre en **una sola máquina**. Si esa máquina falla, la aplicación se cae, y Compose no ofrece:
- réplicas repartidas en varios servidores,
- recreación automática de contenedores en otra máquina,
- escalado automático,
- actualizaciones progresivas sin caída ni rollback.

Eso es lo que aporta **Kubernetes**, a partir de la siguiente etapa.

---

## Etapa 6. Reconocimiento del clúster de Kubernetes

Abrir **Killercoda → Playgrounds → Kubernetes** (tarjeta *"Two node environment with a current Kubeadm version"*) y esperar a que aparezca `controlplane:~$`. Si la sesión de Ubuntu sigue abierta, cerrarla primero con **EXIT**.

### Paso 6.1 — Ver los componentes como servicios y procesos de Linux

**🎯 Objetivo:** comprobar que Kubernetes está hecho de servicios y procesos de Linux.

**⌨️ Comando:**
```bash
systemctl status kubelet --no-pager | head -4
ls /etc/kubernetes/manifests/
crictl ps | head -6
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `systemctl status kubelet` | Estado del servicio `kubelet`, el agente de Kubernetes en el nodo |
| `ls /etc/kubernetes/manifests/` | Carpeta con los manifiestos de los componentes del control plane |
| `crictl ps` | Lista los contenedores que ejecuta **containerd** (el equivalente a `docker ps`) |
| `\| head -6` | Muestra solo las primeras 6 líneas |

**✅ Resultado esperado:**
```
● kubelet.service - kubelet: The Kubernetes Node Agent
     Loaded: loaded (/usr/lib/systemd/system/kubelet.service; enabled; ...)
     Active: active (running) since ...
etcd.yaml  kube-apiserver.yaml  kube-controller-manager.yaml  kube-scheduler.yaml
CONTAINER      IMAGE          CREATED      STATE     NAME                      ...
a1b2c3d4e5f6   ...            ...          Running   kube-apiserver            ...
...
```

**💡 Interpretación:**
- **kubelet** es un servicio de systemd, igual que Docker en la etapa anterior.
- Los componentes del control plane (etcd, apiserver, scheduler, controller-manager) se definen como archivos en `/etc/kubernetes/manifests/`: el kubelet los lee y los arranca como contenedores. Se llaman **Pods estáticos**.
- `crictl` muestra esos contenedores ejecutándose en **containerd**, el motor que usa Kubernetes.

### Paso 6.2 — Ver los nodos del clúster

**🎯 Objetivo:** conocer las máquinas que forman el clúster.

**⌨️ Comando:**
```bash
kubectl get nodes -o wide
```

**🔍 Explicación:** `kubectl get nodes` lista los nodos; `-o wide` agrega columnas con la IP, el sistema operativo, el kernel y el runtime de contenedores.

**✅ Resultado esperado:**
```
NAME           STATUS   ROLES           AGE   VERSION   INTERNAL-IP   OS-IMAGE             KERNEL-VERSION   CONTAINER-RUNTIME
controlplane   Ready    control-plane   ...   v1.3x.x   172.30.1.2    Ubuntu 24.04 LTS     ...              containerd://1.7.x
node01         Ready    <none>          ...   v1.3x.x   172.30.2.2    Ubuntu 24.04 LTS     ...              containerd://1.7.x
```

**💡 Interpretación:** hay dos nodos en estado `Ready`. `controlplane` es el cerebro del clúster y `node01` es el nodo trabajador. Ambos usan **containerd**.

### Paso 6.3 — Ver los componentes del sistema

**⌨️ Comando:**
```bash
kubectl get pods -n kube-system
```

**🔍 Explicación:** `-n kube-system` indica el **namespace** donde Kubernetes guarda sus propios componentes.

**✅ Resultado esperado:**
```
NAME                                   READY   STATUS    RESTARTS   AGE
coredns-xxxxxxxxxx-xxxxx               1/1     Running   0          ...
etcd-controlplane                      1/1     Running   0          ...
kube-apiserver-controlplane            1/1     Running   0          ...
kube-controller-manager-controlplane   1/1     Running   0          ...
kube-proxy-xxxxx                       1/1     Running   0          ...
kube-scheduler-controlplane            1/1     Running   0          ...
canal-xxxxx  (o calico / flannel)      2/2     Running   0          ...
```

**💡 Interpretación:** aquí aparecen todos los componentes explicados en §8.3: **etcd** (base de datos del clúster), **kube-apiserver** (puerta de entrada), **kube-scheduler** (decide dónde corre cada Pod), **kube-controller-manager** (reconciliación), **kube-proxy** (uno por nodo, maneja la red de los Services), **CoreDNS** (DNS interno) y el **plugin de red** (CNI), que conecta los Pods entre nodos.

### Paso 6.4 — Crear el namespace de trabajo

**🎯 Objetivo:** separar los recursos del taller del resto del clúster.

**⌨️ Comando:**
```bash
kubectl create namespace taller
kubectl config set-context --current --namespace=taller
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl create namespace taller` | Crea el namespace `taller` |
| `kubectl config set-context --current --namespace=taller` | Hace que, a partir de ahora, todos los comandos trabajen en `taller` sin tener que escribir `-n taller` |

**✅ Resultado esperado:**
```
namespace/taller created
Context "kubernetes-admin@kubernetes" modified.
```

---

## Etapa 7. Primeros objetos: Pod, YAML y Deployment

### Paso 7.1 — Ver cómo se escribe un manifiesto YAML

**🎯 Objetivo:** entender la estructura de un manifiesto sin crear nada todavía.

**📘 Concepto:** ver §8.5 (imperativo vs. declarativo) y §10 (YAML).

**⌨️ Comando:**
```bash
kubectl create deployment demo --image=public.ecr.aws/docker/library/nginx:1.27 --dry-run=client -o yaml
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl create deployment demo` | Orden imperativa para crear un Deployment llamado `demo` |
| `--image=…nginx:1.27` | La imagen: el servidor web nginx |
| `--dry-run=client` | **Simulación**: no crea nada en el clúster |
| `-o yaml` | Muestra en formato YAML el objeto que se habría creado |

**✅ Resultado esperado (resumido):**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  labels:
    app: demo
  name: demo
spec:
  replicas: 1
  selector:
    matchLabels:
      app: demo
  template:
    metadata:
      labels:
        app: demo
    spec:
      containers:
      - image: public.ecr.aws/docker/library/nginx:1.27
        name: nginx
```

**💡 Interpretación:** se ven las cuatro partes de todo manifiesto (`apiVersion`, `kind`, `metadata`, `spec`). Dentro de `spec` hay un `template`: la "plantilla" de los Pods que el Deployment creará. El `selector` (`app: demo`) es cómo el Deployment reconoce **sus** Pods por la etiqueta. Guardar este YAML en un archivo y aplicarlo con `kubectl apply -f` es la forma **declarativa** de trabajar.

### Paso 7.2 — Crear un Deployment con 3 réplicas

**🎯 Objetivo:** ver en acción un Deployment, su ReplicaSet y sus Pods.

**⌨️ Comando:**
```bash
kubectl create deployment web --image=public.ecr.aws/docker/library/nginx:1.27 --replicas=3
kubectl rollout status deployment/web
kubectl get deploy,rs,pods -o wide
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `--replicas=3` | Estado deseado: 3 copias |
| `kubectl rollout status deployment/web` | Espera hasta que todas las réplicas estén listas |
| `kubectl get deploy,rs,pods -o wide` | Lista a la vez Deployments, ReplicaSets y Pods, con detalles |

**✅ Resultado esperado:**
```
deployment "web" successfully rolled out
NAME                  READY   UP-TO-DATE   AVAILABLE
deployment.apps/web   3/3     3            3

NAME                             DESIRED   CURRENT   READY
replicaset.apps/web-5d8f7c9b6d   3         3         3

NAME                       READY   STATUS    RESTARTS   AGE   IP            NODE
pod/web-5d8f7c9b6d-2xk4p   1/1     Running   0          20s   192.168.1.4   node01
pod/web-5d8f7c9b6d-8qzrt   1/1     Running   0          20s   192.168.1.5   node01
pod/web-5d8f7c9b6d-lm9vw   1/1     Running   0          20s   192.168.1.6   node01
```

**💡 Interpretación:**
- La jerarquía **Deployment → ReplicaSet → Pods**: los nombres de los Pods incluyen el identificador del ReplicaSet (`5d8f7c9b6d`).
- `DESIRED 3 / CURRENT 3 / READY 3`: el estado real coincide con el deseado.
- Todos los Pods están en `node01`, porque el nodo `controlplane` tiene una restricción (*taint*) que reserva ese nodo para los componentes del sistema.

### Paso 7.3 — Autorreparación

**🎯 Objetivo:** comprobar el bucle de reconciliación.

**⌨️ Comando:**
```bash
kubectl delete pod $(kubectl get pods -l app=web -o jsonpath='{.items[0].metadata.name}')
kubectl get pods
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl get pods -l app=web` | Lista los Pods con la etiqueta `app=web` (`-l` = selector de etiquetas) |
| `-o jsonpath='{.items[0].metadata.name}'` | Extrae solo el **nombre del primer Pod** de la lista |
| `$( … )` | Pone ese nombre como argumento del comando de afuera |
| `kubectl delete pod <nombre>` | Elimina ese Pod |

**✅ Resultado esperado:**
```
pod "web-5d8f7c9b6d-2xk4p" deleted
NAME                   READY   STATUS    RESTARTS   AGE
web-5d8f7c9b6d-8qzrt   1/1     Running   0          2m
web-5d8f7c9b6d-lm9vw   1/1     Running   0          2m
web-5d8f7c9b6d-x7p2c   1/1     Running   0          3s     ← nuevo
```

**💡 Interpretación:** siguen habiendo **3** Pods, y uno tiene solo segundos de vida. El controlador del ReplicaSet detectó que había 2 en lugar de 3 y creó uno nuevo de inmediato. Esto es la **autorreparación** y el **bucle de reconciliación** (§8.2). Un Pod creado suelto, sin Deployment, no se habría recreado.

### Paso 7.4 — Limpiar

**⌨️ Comando:**
```bash
kubectl delete deployment web
```

Al borrar el Deployment se borran también su ReplicaSet y sus Pods.

---

## Etapa 8. Despliegue de la base de datos

> **Historia HU-5:** como operador quiero desplegar la API y PostgreSQL en Kubernetes.

Orden de despliegue (cada objeto depende del anterior):

```
ConfigMap + Secret ──► PV + PVC ──► PostgreSQL (Deployment + Service) ──► Job init-db ──► API (Deployment + Service)
 configuración          almacenamiento       base de datos                   crea la tabla      la aplicación
```

### Paso 8.1 — Descargar el proyecto y definir la imagen

**🎯 Objetivo:** tener los manifiestos en el clúster y saber qué imagen usar.

**⌨️ Comando:**
```bash
cd ~ && git clone https://github.com/jorgecastillo777/api-tareas.git && cd api-tareas
sed -i 's#image: postgres:16-alpine#image: public.ecr.aws/docker/library/postgres:16-alpine#' k8s/*.yaml
export IMAGEN=ghcr.io/jorgecastillo777/api-tareas:1.0.0
ls k8s/
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `cd ~ && git clone … && cd api-tareas` | Va a la carpeta personal, descarga el repositorio y entra en él |
| `sed -i …` | Cambia PostgreSQL a la imagen de Amazon ECR (igual que en la Etapa 4) |
| `export IMAGEN=…` | Crea la **variable de entorno** `IMAGEN` con la imagen publicada por el pipeline en GHCR |
| `ls k8s/` | Lista los manifiestos |

**✅ Resultado esperado:**
```
01-config.yaml  02-postgres.yaml  03-job-init-db.yaml  04-api.yaml  05-cronjob-backup.yaml  06-hpa.yaml  07-networkpolicy.yaml
```

**💡 Interpretación:** los manifiestos usan el texto `IMAGEN_API` como marcador de posición. Al aplicarlos se reemplaza por el valor de `$IMAGEN`, así la versión de la imagen se cambia en un solo lugar.

### Paso 8.2 — Configuración: ConfigMap

**🎯 Objetivo:** entregar a las aplicaciones la configuración **no sensible**.

**📘 Concepto:** ver §9.6.

**⌨️ Comando:**
```bash
cat k8s/01-config.yaml
kubectl apply -f k8s/01-config.yaml
```

**✅ Resultado esperado:**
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
```
configmap/api-config created
```

**💡 Interpretación:**
- `DB_HOST: "postgres"` es el **nombre del Service** de la base de datos que se creará en el paso 8.5; el DNS interno lo traducirá a una IP.
- `kubectl apply -f` es la forma **declarativa**: aplica lo que dice el archivo.
- Este archivo puede estar en Git porque no contiene datos sensibles.

### Paso 8.3 — Contraseña: Secret

**🎯 Objetivo:** entregar la contraseña de la base de datos sin escribirla en ningún archivo.

**📘 Concepto:** ver §4.2 y §9.7.

**⌨️ Comando:**
```bash
kubectl create secret generic db-secret --from-literal=DB_PASSWORD="$(openssl rand -base64 18)"
kubectl get secret db-secret -o yaml | grep DB_PASSWORD
kubectl get secret db-secret -o jsonpath='{.data.DB_PASSWORD}' | base64 -d; echo
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl create secret generic db-secret` | Crea un Secret de tipo genérico llamado `db-secret` |
| `--from-literal=DB_PASSWORD=…` | Con una clave `DB_PASSWORD` y el valor indicado |
| `$(openssl rand -base64 18)` | Genera una contraseña **aleatoria** de 18 bytes (nadie la escribe ni la conoce de antemano) |
| `-o jsonpath='{.data.DB_PASSWORD}'` | Extrae solo el valor guardado |
| `\| base64 -d` | Lo decodifica de base64 |

**✅ Resultado esperado:**
```
secret/db-secret created
  DB_PASSWORD: VHhKM2pxYzRm...        ← valor en base64
Txj3jqc4f...                          ← valor decodificado (la contraseña real)
```

**💡 Interpretación:** la contraseña no está en ningún archivo del repositorio. Pero el segundo y el tercer comando demuestran que **base64 no es cifrado**: cualquiera con permiso puede leerla. Por eso en producción se restringe el acceso con RBAC y se cifra etcd o se usa un gestor de secretos.

### Paso 8.4 — Almacenamiento persistente y PostgreSQL

**🎯 Objetivo:** desplegar la base de datos con datos que sobrevivan a los Pods.

**📘 Concepto:** ver §9.8 (PV y PVC) y §9.3 (estrategia Recreate).

**⌨️ Comando:**
```bash
cat k8s/02-postgres.yaml
kubectl apply -f k8s/02-postgres.yaml
kubectl get pv,pvc
kubectl rollout status deployment/postgres
```

**💡 Contenido del archivo (detalle línea por línea en el [Anexo A.5](#a5-k8s02-postgresyaml)):** cuatro objetos separados por `---`:

| Objeto | Qué define |
|---|---|
| **PersistentVolume** `pv-postgres` | 1 GiB en la carpeta `/mnt/datos-postgres` del nodo |
| **PersistentVolumeClaim** `pvc-postgres` | La solicitud de 1 GiB que usará PostgreSQL |
| **Deployment** `postgres` | 1 réplica, estrategia `Recreate`, variables desde el ConfigMap y el Secret, volumen montado, probes con `pg_isready`, límites de recursos |
| **Service** `postgres` | Tipo ClusterIP (solo interno) en el puerto 5432 |

**✅ Resultado esperado:**
```
persistentvolume/pv-postgres created
persistentvolumeclaim/pvc-postgres created
deployment.apps/postgres created
service/postgres created

NAME                           CAPACITY   ACCESS MODES   RECLAIM POLICY   STATUS   CLAIM                 STORAGECLASS
persistentvolume/pv-postgres   1Gi        RWO            Retain           Bound    taller/pvc-postgres   manual

NAME                                 STATUS   VOLUME        CAPACITY   ACCESS MODES   STORAGECLASS
persistentvolumeclaim/pvc-postgres   Bound    pv-postgres   1Gi        RWO            manual

deployment "postgres" successfully rolled out
```

**💡 Interpretación:**
- PV y PVC están **`Bound`** (unidos): PostgreSQL tiene su disco.
- `RWO` (*ReadWriteOnce*): el volumen se monta en modo lectura-escritura en un solo nodo a la vez.
- `Retain`: si se borra el PVC, los datos del PV **no** se borran.
- El Service es **ClusterIP**: la base de datos solo es accesible desde dentro del clúster, no desde Internet.

### Paso 8.5 — Inicializar la base de datos con un Job

**🎯 Objetivo:** crear la tabla `tareas` y cargar el backlog inicial.

**📘 Concepto:** ver §9.9. Un Job ejecuta una tarea **que termina**; un Deployment, en cambio, mantiene la aplicación siempre corriendo.

**⌨️ Comando:**
```bash
sed "s|IMAGEN_API|$IMAGEN|g" k8s/03-job-init-db.yaml | kubectl apply -f -
kubectl wait --for=condition=complete job/init-db --timeout=180s
kubectl logs job/init-db
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `sed "s\|IMAGEN_API\|$IMAGEN\|g" archivo` | Reemplaza el marcador `IMAGEN_API` por la imagen real, **sin modificar el archivo** (el resultado sale por pantalla) |
| `\| kubectl apply -f -` | Envía ese resultado a `kubectl apply`; el `-` significa "leer desde la entrada" |
| `kubectl wait --for=condition=complete job/init-db` | Espera hasta que el Job termine con éxito |
| `--timeout=180s` | Como máximo 3 minutos |
| `kubectl logs job/init-db` | Muestra lo que imprimió el Job |

**✅ Resultado esperado:**
```
job.batch/init-db created
job.batch/init-db condition met
Esquema listo
```

**💡 Interpretación:**
- El Job usa la **misma imagen de la API**, descargada por primera vez desde **GHCR**, pero con otro comando (`python -m app.db`).
- Tiene `restartPolicy: OnFailure` y `backoffLimit: 5`: si PostgreSQL todavía no estaba listo, el Job falla y se reintenta automáticamente hasta 5 veces.
- Es el equivalente en Kubernetes a `docker compose exec api python -m app.db` (Etapa 5).

---

## Etapa 9. Despliegue de la API

### Paso 9.1 — Desplegar la API

**🎯 Objetivo:** ejecutar la API con 3 réplicas, conectada a la base de datos.

**⌨️ Comando:**
```bash
sed "s|IMAGEN_API|$IMAGEN|g" k8s/04-api.yaml | kubectl apply -f -
kubectl rollout status deployment/api-tareas
kubectl get all
```

**✅ Resultado esperado:**
```
deployment.apps/api-tareas created
service/api-tareas created
deployment "api-tareas" successfully rolled out

NAME                              READY   STATUS      RESTARTS   AGE
pod/api-tareas-6c9d8b7f5-4hj2k    1/1     Running     0          30s
pod/api-tareas-6c9d8b7f5-9plmn    1/1     Running     0          30s
pod/api-tareas-6c9d8b7f5-tq7xs    1/1     Running     0          30s
pod/init-db-x8k2p                 0/1     Completed   0          2m
pod/postgres-7f6d5c4b3-zz9ab      1/1     Running     0          4m

NAME                 TYPE        CLUSTER-IP       PORT(S)        AGE
service/api-tareas   NodePort    10.96.120.45     80:30100/TCP   30s
service/postgres     ClusterIP   10.96.88.12      5432/TCP       4m

NAME                         READY   UP-TO-DATE   AVAILABLE
deployment.apps/api-tareas   3/3     3            3
deployment.apps/postgres     1/1     1            1
...
```

**💡 Interpretación:**
- 3 Pods de la API en `Running` y `1/1` (listos).
- El Pod del Job está en `Completed`: terminó su tarea.
- `80:30100/TCP`: el Service escucha en el puerto 80 dentro del clúster y en el **30100** de cada nodo (NodePort).

### Paso 9.2 — Analizar el manifiesto de la API

**🎯 Objetivo:** entender cada decisión del despliegue.

**⌨️ Comando:**
```bash
cat k8s/04-api.yaml
```

**💡 Interpretación (detalle línea por línea en el [Anexo A.6](#a6-k8s04-apiyaml)):**

| Sección del manifiesto | Qué hace | Tema del curso |
|---|---|---|
| `replicas: 3` | Tres copias de la API | Escalabilidad |
| `strategy: RollingUpdate` con `maxSurge: 1` y `maxUnavailable: 0` | Al actualizar, crea 1 Pod nuevo a la vez y nunca deja menos de 3 disponibles | Despliegue sin caída |
| `envFrom: configMapRef: api-config` | Carga todas las variables del ConfigMap | Gestión de configuración |
| `env: DB_PASSWORD … secretKeyRef` | Toma la contraseña del Secret | Gestión de secretos |
| `securityContext` (`runAsNonRoot`, `readOnlyRootFilesystem`, `allowPrivilegeEscalation: false`, `capabilities: drop ALL`) | Sin root, sin escritura en el sistema de archivos, sin privilegios extra | Seguridad |
| `volumes: tmp (emptyDir)` | Única carpeta escribible (`/tmp`), que gunicorn necesita | Seguridad |
| `startupProbe`, `livenessProbe` (`/health`), `readinessProbe` (`/ready`) | Verificación de salud | Healthchecks, monitoreo |
| `resources: requests / limits` | Reserva y límite de CPU y memoria | Linux (cgroups) |
| `Service` tipo `NodePort`, `nodePort: 30100` | Acceso desde fuera del clúster | Redes |
| Etiqueta `acceso-db: "si"` | Permite el acceso a PostgreSQL cuando se aplica la NetworkPolicy | Seguridad de red |

### Paso 9.3 — Probar la API en el clúster

**🎯 Objetivo:** verificar que la API responde desde Kubernetes.

**⌨️ Comando:**
```bash
curl -s localhost:30100/; echo
curl -s localhost:30100/tareas | python3 -m json.tool
curl -s -X POST localhost:30100/tareas -H "Content-Type: application/json" \
  -d '{"titulo": "Escribir el instructivo del taller", "estado": "en_progreso", "puntos": 3}'; echo
```

**✅ Resultado esperado:**
```
{"pod":"api-tareas-6c9d8b7f5-4hj2k","servicio":"api-tareas","version":"1.0.0"}
[ ...las 4 tareas iniciales... ]
{"creada":"...","estado":"en_progreso","id":5,"puntos":3,"titulo":"Escribir el instructivo del taller"}
```

**💡 Interpretación:** la API responde en el puerto 30100 del nodo, en la versión **1.0.0** (la imagen de GHCR), lee las tareas que cargó el Job y guarda nuevas en PostgreSQL.

### Paso 9.4 — Abrir la API en el navegador

**⌨️ Acción:** en Killercoda, abrir el menú **☰** (arriba a la derecha) → **Traffic / Ports** → escribir `30100` → **Access**. Se abre una pestaña nueva; agregar `/tareas` al final de la dirección.

**✅ Resultado esperado:** la lista de tareas en formato JSON, en el navegador.

**💡 Interpretación:** el Service **NodePort** expone la API fuera del clúster. Killercoda crea una dirección web pública que apunta a ese puerto del nodo.

### Paso 9.5 — Comprobar el balanceo de carga

**🎯 Objetivo:** ver que el Service reparte las peticiones entre las réplicas.

**⌨️ Comando:**
```bash
for i in 1 2 3 4 5 6; do curl -sI localhost:30100/health | grep -i x-pod; done
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `for i in 1 2 3 4 5 6; do …; done` | Bucle de Bash: repite el comando 6 veces |
| `curl -sI` | Petición que trae **solo las cabeceras** |
| `grep -i x-pod` | Filtra la cabecera `X-Pod` (`-i` = sin distinguir mayúsculas) |

**✅ Resultado esperado:**
```
X-Pod: api-tareas-6c9d8b7f5-4hj2k
X-Pod: api-tareas-6c9d8b7f5-tq7xs
X-Pod: api-tareas-6c9d8b7f5-9plmn
X-Pod: api-tareas-6c9d8b7f5-4hj2k
...
```

**💡 Interpretación:** responden **réplicas distintas**: el Service balancea la carga entre los 3 Pods.

### Paso 9.6 — Tipos de Service y endpoints

**⌨️ Comando:**
```bash
kubectl get svc
kubectl get endpoints
```

**✅ Resultado esperado:**
```
NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE
api-tareas   NodePort    10.96.120.45   <none>        80:30100/TCP   5m
postgres     ClusterIP   10.96.88.12    <none>        5432/TCP       9m

NAME         ENDPOINTS                                            AGE
api-tareas   192.168.1.7:8000,192.168.1.8:8000,192.168.1.9:8000   5m
postgres     192.168.1.3:5432                                     9m
```

**💡 Interpretación:**
- `postgres` es **ClusterIP**: solo accesible dentro del clúster (más seguro para una base de datos).
- `api-tareas` es **NodePort**: accesible desde fuera por el puerto 30100.
- Los **endpoints** son las IP reales de los Pods detrás de cada Service. Si un Pod se recrea y cambia de IP, el Service actualiza la lista automáticamente.

---

## Etapa 10. Monitoreo y verificación de servicios

> **Historia HU-6:** como operador quiero monitorear y escalar el servicio.

### Paso 10.1 — Logs de la aplicación

**🎯 Objetivo:** ver lo que registran todas las réplicas.

**⌨️ Comando:**
```bash
kubectl logs -l app=api-tareas --prefix --tail=3
```

**🔍 Explicación:** `-l app=api-tareas` toma los logs de **todos** los Pods con esa etiqueta; `--prefix` antepone el nombre del Pod a cada línea; `--tail=3` muestra solo las últimas 3 líneas de cada uno.

**✅ Resultado esperado:**
```
[pod/api-tareas-...-4hj2k/api] 10.0.0.1 - - [19/Dec/2026:15:20:01 +0000] "GET /ready HTTP/1.1" 200 ...
[pod/api-tareas-...-tq7xs/api] 10.0.0.1 - - [19/Dec/2026:15:20:03 +0000] "GET /health HTTP/1.1" 200 ...
```

**💡 Interpretación:** cada línea es una petición registrada por gunicorn, con la hora, la ruta y el código de respuesta. Se ven las consultas periódicas de las **probes** a `/health` y `/ready`.

### Paso 10.2 — Eventos del clúster

**⌨️ Comando:**
```bash
kubectl get events --sort-by=.lastTimestamp | tail -8
```

**🔍 Explicación:** lista los eventos del namespace ordenados por hora (`--sort-by=.lastTimestamp`) y muestra los últimos 8.

**✅ Resultado esperado:**
```
LAST SEEN   TYPE     REASON              OBJECT                            MESSAGE
2m          Normal   Scheduled           pod/api-tareas-...-4hj2k          Successfully assigned taller/... to node01
2m          Normal   Pulling             pod/api-tareas-...-4hj2k          Pulling image "ghcr.io/jorgecastillo777/api-tareas:1.0.0"
2m          Normal   Pulled              pod/api-tareas-...-4hj2k          Successfully pulled image ...
2m          Normal   Created             pod/api-tareas-...-4hj2k          Created container: api
2m          Normal   Started             pod/api-tareas-...-4hj2k          Started container api
```

**💡 Interpretación:** los eventos cuentan la historia de cada objeto: el scheduler asignó el Pod a `node01`, el kubelet descargó la imagen desde **GHCR**, creó el contenedor y lo inició. Es la primera fuente para diagnosticar problemas.

### Paso 10.3 — Detalle de un Pod

**⌨️ Comando:**
```bash
kubectl describe pod -l app=api-tareas | grep -A6 -E "Liveness|Readiness|Limits"
```

**🔍 Explicación:** `kubectl describe pod` muestra toda la información de los Pods; `grep -A6 -E "…"` filtra las líneas que contienen esas palabras y las 6 siguientes.

**✅ Resultado esperado (fragmento):**
```
    Limits:
      cpu:     500m
      memory:  256Mi
    Requests:
      cpu:      100m
      memory:   96Mi
    Liveness:   http-get http://:8000/health delay=0s timeout=1s period=10s #success=1 #failure=3
    Readiness:  http-get http://:8000/ready delay=0s timeout=1s period=5s #success=1 #failure=2
```

**💡 Interpretación:** confirma los límites de recursos y la configuración de las probes: la liveness consulta `/health` cada 10 s; la readiness consulta `/ready` cada 5 s y saca al Pod del tráfico tras 2 fallos.

### Paso 10.4 — Demostración: falla de la base de datos (readiness)

**🎯 Objetivo:** ver la diferencia entre liveness y readiness ante una falla real.

**⌨️ Comando:**
```bash
kubectl scale deployment postgres --replicas=0
sleep 15
kubectl get pods -l app=api-tareas
kubectl get endpoints api-tareas
```

**🔍 Explicación:** `kubectl scale … --replicas=0` apaga la base de datos (cero copias). `sleep 15` espera a que las probes detecten el problema.

**✅ Resultado esperado:**
```
NAME                         READY   STATUS    RESTARTS   AGE
api-tareas-6c9d8b7f5-4hj2k   0/1     Running   0          10m
api-tareas-6c9d8b7f5-9plmn   0/1     Running   0          10m
api-tareas-6c9d8b7f5-tq7xs   0/1     Running   0          10m

NAME         ENDPOINTS   AGE
api-tareas               10m
```

**💡 Interpretación:**
- `READY 0/1`: la **readinessProbe** (`/ready`) falla porque no hay base de datos. Kubernetes **saca los Pods del Service**: la lista de endpoints queda **vacía** y no se les envía tráfico.
- `RESTARTS 0`: los Pods **no se reinician**, porque la **livenessProbe** (`/health`) sigue bien: el proceso está vivo, solo que no puede atender. Reiniciarlo no serviría de nada.

### Paso 10.5 — Recuperación automática

**⌨️ Comando:**
```bash
kubectl scale deployment postgres --replicas=1
kubectl rollout status deployment/postgres
sleep 10
kubectl get pods -l app=api-tareas
curl -s localhost:30100/ready; echo
```

**✅ Resultado esperado:**
```
deployment "postgres" successfully rolled out
NAME                         READY   STATUS    RESTARTS   AGE
api-tareas-6c9d8b7f5-4hj2k   1/1     Running   0          11m
...
{"db":"ok","estado":"lista"}
```

**💡 Interpretación:** al volver la base de datos, la readiness vuelve a pasar y los Pods regresan al Service **solos**, sin intervención manual.

### Paso 10.6 (opcional) — Métricas de consumo

**📘 Concepto:** `kubectl top` muestra el consumo de CPU y memoria, pero necesita el componente **metrics-server**.

**⌨️ Comando:**
```bash
kubectl top pods 2>/dev/null || echo "metrics-server no instalado"
```

Si no está instalado:
```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl -n kube-system patch deployment metrics-server --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl -n kube-system rollout status deployment/metrics-server
sleep 30; kubectl top nodes; kubectl top pods
```

**🔍 Explicación:** el primer comando instala metrics-server; el `patch` le agrega la opción `--kubelet-insecure-tls`, necesaria en clústeres de laboratorio cuyos certificados no están firmados por una autoridad reconocida; luego se espera y se consultan las métricas.

**✅ Resultado esperado:**
```
NAME                         CPU(cores)   MEMORY(bytes)
api-tareas-6c9d8b7f5-4hj2k   2m           45Mi
postgres-7f6d5c4b3-zz9ab     3m           30Mi
```

---

## Etapa 11. Escalabilidad

### Paso 11.1 — Escalado horizontal manual

**🎯 Objetivo:** aumentar las réplicas y ver cómo se reparte la carga.

**⌨️ Comando:**
```bash
kubectl scale deployment api-tareas --replicas=5
kubectl rollout status deployment/api-tareas
kubectl get pods -l app=api-tareas -o wide
for i in $(seq 1 10); do curl -sI localhost:30100/health | grep -i x-pod; done | sort | uniq -c
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl scale … --replicas=5` | Cambia el estado deseado a 5 réplicas |
| `$(seq 1 10)` | Genera los números del 1 al 10 para el bucle |
| `\| sort \| uniq -c` | Ordena las respuestas y cuenta cuántas veces respondió cada Pod |

**✅ Resultado esperado:**
```
deployment "api-tareas" successfully rolled out
... 5 Pods en Running ...
      2 X-Pod: api-tareas-6c9d8b7f5-4hj2k
      3 X-Pod: api-tareas-6c9d8b7f5-9plmn
      2 X-Pod: api-tareas-6c9d8b7f5-kk3mx
      1 X-Pod: api-tareas-6c9d8b7f5-tq7xs
      2 X-Pod: api-tareas-6c9d8b7f5-w8v2c
```

**💡 Interpretación:** en segundos hay 5 réplicas y las 10 peticiones se reparten entre ellas. La API escala así de fácil porque es **sin estado**: los datos están en PostgreSQL, no en la API.

**⌨️ Volver a 3 réplicas:**
```bash
kubectl scale deployment api-tareas --replicas=3
```

### Paso 11.2 (opcional) — Escalado automático con HPA

**📘 Concepto:** ver §9.12. Requiere metrics-server (paso 10.6).

**⌨️ Comando:**
```bash
cat k8s/06-hpa.yaml
kubectl apply -f k8s/06-hpa.yaml
kubectl create deployment carga --image=public.ecr.aws/docker/library/busybox:1.36 --replicas=3 -- \
  sh -c 'while true; do wget -qO- http://api-tareas/tareas >/dev/null; done'
kubectl get hpa -w
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl apply -f k8s/06-hpa.yaml` | Crea el HPA: entre 2 y 6 réplicas, objetivo 50 % de CPU |
| `kubectl create deployment carga … busybox` | Crea 3 Pods con busybox (una imagen mínima de utilidades de Linux) |
| `sh -c 'while true; do wget -qO- http://api-tareas/tareas …; done'` | Cada Pod pide la lista de tareas sin parar, usando el nombre DNS del Service |
| `kubectl get hpa -w` | Observa el HPA en vivo (`-w` = watch). Se sale con **Ctrl + C** |

**✅ Resultado esperado:** en 1 a 3 minutos, la columna `TARGETS` supera el 50 % y `REPLICAS` sube de 3 hacia 6.

**⌨️ Quitar la carga:**
```bash
kubectl delete deployment carga
```
Tras unos minutos sin carga, el HPA reduce las réplicas (tiene una ventana de estabilización para no subir y bajar constantemente).

---

## Etapa 12. Despliegue continuo: nueva versión y rollback

> **Historia HU-7:** como equipo queremos publicar versiones nuevas sin caída y poder revertir.

### Paso 12.1 — Hacer un cambio en el código y publicar la versión 1.1.0

**🎯 Objetivo:** recorrer el ciclo completo: cambio de código → pipeline → imagen nueva.

**⌨️ Acción (en GitHub):**
1. Abrir <https://github.com/jorgecastillo777/api-tareas/edit/main/app/main.py>.
2. En la función `inicio()`, reemplazar la línea del `return` por esta, con **4 espacios** al inicio:
   ```python
       return jsonify(servicio="api-tareas", version=VERSION, pod=POD, sprint="Sprint 1 completado")
   ```
3. **Commit changes**.
4. Crear el Release en <https://github.com/jorgecastillo777/api-tareas/releases/new> con el tag **`v1.1.0`** y **Publish release**.
5. En **Actions**, esperar a que la ejecución de `v1.1.0` termine en ✅.

**💡 Interpretación:** el cambio agrega un campo `sprint` a la respuesta de `/`. Pasa otra vez por linter y pruebas antes de publicarse como `ghcr.io/jorgecastillo777/api-tareas:1.1.0`.

> ⚠️ Si la línea queda con 8 espacios en lugar de 4, mide 101 caracteres y el **linter falla** (`E501 Line too long`): la imagen no se publica. Es un ejemplo real de cómo la integración continua frena un error (ver [Anexo B](#anexo-b-problemas-reales-encontrados-y-cómo-se-resolvieron)).

### Paso 12.2 — Dejar un monitor observando la API

**🎯 Objetivo:** ver en vivo qué versión responde durante la actualización.

**⌨️ Acción:** en Killercoda, abrir una **segunda terminal** con el botón **+** que está junto a "Tab 1", y ejecutar en ella:

```bash
while true; do curl -s localhost:30100/; echo; sleep 1; done
```

**🔍 Explicación:** `while true; do …; done` repite indefinidamente; cada segundo (`sleep 1`) consulta la ruta `/`. Se detiene con **Ctrl + C**.

**✅ Resultado esperado:** una línea por segundo:
```
{"pod":"api-tareas-...","servicio":"api-tareas","version":"1.0.0"}
```

### Paso 12.3 — Actualización progresiva (rolling update)

**🎯 Objetivo:** desplegar la versión 1.1.0 sin interrumpir el servicio.

**⌨️ Comando (en la primera terminal, Tab 1):**
```bash
kubectl set image deployment/api-tareas api=ghcr.io/jorgecastillo777/api-tareas:1.1.0
kubectl annotate deployment api-tareas kubernetes.io/change-cause="v1.1.0 estado del sprint" --overwrite
kubectl rollout status deployment/api-tareas
kubectl rollout history deployment/api-tareas
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `kubectl set image deployment/api-tareas api=<imagen>` | Cambia la imagen del contenedor `api` del Deployment: es un **cambio del estado deseado** |
| `kubectl annotate … kubernetes.io/change-cause="…"` | Guarda una descripción del cambio, que aparecerá en el historial |
| `--overwrite` | Reemplaza la descripción anterior |
| `kubectl rollout status` | Sigue el avance de la actualización |
| `kubectl rollout history` | Muestra las versiones (revisiones) del Deployment |

**✅ Resultado esperado (Tab 1):**
```
deployment.apps/api-tareas image updated
Waiting for deployment "api-tareas" rollout to finish: 1 out of 3 new replicas have been updated...
Waiting for deployment "api-tareas" rollout to finish: 2 out of 3 new replicas have been updated...
deployment "api-tareas" successfully rolled out
REVISION  CHANGE-CAUSE
1         despliegue inicial
2         v1.1.0 estado del sprint
```

**✅ Resultado esperado (Tab 2, el monitor):**
```
{"pod":"api-tareas-6c9d8b7f5-4hj2k","servicio":"api-tareas","version":"1.0.0"}
{"pod":"api-tareas-6c9d8b7f5-tq7xs","servicio":"api-tareas","version":"1.0.0"}
{"pod":"api-tareas-84b7c6d5e-ab12c","servicio":"api-tareas","sprint":"Sprint 1 completado","version":"1.1.0"}
{"pod":"api-tareas-6c9d8b7f5-9plmn","servicio":"api-tareas","version":"1.0.0"}
{"pod":"api-tareas-84b7c6d5e-cd34e","servicio":"api-tareas","sprint":"Sprint 1 completado","version":"1.1.0"}
{"pod":"api-tareas-84b7c6d5e-ef56g","servicio":"api-tareas","sprint":"Sprint 1 completado","version":"1.1.0"}
```

**💡 Interpretación:**
- Durante unos segundos responden **ambas versiones**, y luego solo la 1.1.0. **En ningún momento hay un error**.
- Kubernetes creó un ReplicaSet nuevo. Con `maxSurge: 1` y `maxUnavailable: 0` crea un Pod nuevo, espera a que su **readinessProbe** pase, y solo entonces elimina uno viejo. Así, una por una.
- Esto es **despliegue continuo sin tiempo de caída**.

### Paso 12.4 — Desplegar una versión rota

**🎯 Objetivo:** ver qué pasa cuando una versión falla.

**⌨️ Comando:**
```bash
kubectl set image deployment/api-tareas api=ghcr.io/jorgecastillo777/api-tareas:9.9.9
sleep 15
kubectl get pods -l app=api-tareas
```

**✅ Resultado esperado:**
```
NAME                          READY   STATUS             RESTARTS   AGE
api-tareas-84b7c6d5e-ab12c    1/1     Running            0          3m
api-tareas-84b7c6d5e-cd34e    1/1     Running            0          3m
api-tareas-84b7c6d5e-ef56g    1/1     Running            0          3m
api-tareas-5f4e3d2c1-zz99y    0/1     ImagePullBackOff   0          15s
```

**💡 Interpretación:**
- La versión `9.9.9` **no existe** en GHCR: el Pod nuevo no puede descargar la imagen (`ImagePullBackOff`).
- Como ese Pod **nunca estuvo listo**, Kubernetes **no eliminó** los 3 Pods que funcionaban. En el monitor (Tab 2) la API sigue respondiendo con la 1.1.0, sin errores.

### Paso 12.5 — Revertir (rollback)

**🎯 Objetivo:** volver a la última versión estable.

**⌨️ Comando:**
```bash
kubectl rollout undo deployment/api-tareas
kubectl rollout status deployment/api-tareas
kubectl get pods -l app=api-tareas
```

**🔍 Explicación:** `kubectl rollout undo` vuelve a la revisión anterior del Deployment. Con `--to-revision=N` se puede elegir una revisión concreta del historial.

**✅ Resultado esperado:**
```
deployment.apps/api-tareas rolled back
deployment "api-tareas" successfully rolled out
... 3 Pods en Running, sin el Pod con ImagePullBackOff ...
```

**💡 Interpretación:** el rollback tarda segundos y el servicio **nunca se cayó**. En un entorno real, el último paso del despliegue (`kubectl set image`) también lo haría el pipeline automáticamente, o una herramienta **GitOps** como Argo CD, que sincroniza el clúster con los manifiestos del repositorio. Aquí se hace a mano porque el clúster de Killercoda no es accesible desde GitHub.

**⌨️ Detener el monitor:** en Tab 2, presionar **Ctrl + C**, y volver a Tab 1.

---

## Etapa 13. Persistencia y respaldos

> **Historia HU-8:** como responsable de los datos quiero persistencia, respaldos y acceso restringido.

### Paso 13.1 — Los datos sobreviven a la eliminación del Pod

**🎯 Objetivo:** demostrar que la base de datos no pierde información si su Pod desaparece.

**⌨️ Comando:**
```bash
curl -s localhost:30100/resumen; echo
kubectl delete pod -l app=postgres
kubectl rollout status deployment/postgres
sleep 5; curl -s localhost:30100/resumen; echo
```

**🔍 Explicación:** se consulta el resumen, se **elimina** el Pod de PostgreSQL, se espera a que el Deployment cree uno nuevo y se vuelve a consultar.

**✅ Resultado esperado:** el **mismo** resumen antes y después:
```
[{"estado":"en_progreso","puntos":8,"tareas":2},{"estado":"hecho","puntos":5,"tareas":2},{"estado":"pendiente","puntos":8,"tareas":1}]
pod "postgres-7f6d5c4b3-zz9ab" deleted
deployment "postgres" successfully rolled out
[{"estado":"en_progreso","puntos":8,"tareas":2},{"estado":"hecho","puntos":5,"tareas":2},{"estado":"pendiente","puntos":8,"tareas":1}]
```

**💡 Interpretación:** el Pod nuevo montó el **mismo PVC**, y los datos estaban en el **PersistentVolume**, no en el contenedor.

### Paso 13.2 — Ver los archivos de la base de datos en el nodo

**⌨️ Comando:**
```bash
ssh node01 ls /mnt/datos-postgres/pgdata | head
```

**🔍 Explicación:** `ssh node01` ejecuta un comando en el nodo trabajador; `ls /mnt/datos-postgres/pgdata` lista la carpeta definida en el PersistentVolume.

**✅ Resultado esperado:**
```
PG_VERSION
base
global
pg_hba.conf
pg_wal
postgresql.conf
...
```

**💡 Interpretación:** son los archivos de PostgreSQL guardados en el **disco del nodo** (gestión de archivos y directorios de Linux). Mientras esa carpeta exista, los datos se conservan.

### Paso 13.3 (opcional) — Respaldos programados con CronJob

**🎯 Objetivo:** automatizar copias de seguridad de la base de datos.

**📘 Concepto:** ver §9.9. El CronJob ejecuta `pg_dump` cada 2 minutos (en un caso real sería, por ejemplo, cada noche: `0 2 * * *`) y guarda el archivo en `/mnt/backups` del nodo.

**⌨️ Comando:**
```bash
kubectl apply -f k8s/05-cronjob-backup.yaml
kubectl get cronjob
sleep 130; kubectl get jobs
kubectl logs -l app=backup-db --tail=2
ssh node01 ls -lh /mnt/backups
```

**✅ Resultado esperado:**
```
cronjob.batch/backup-db created
NAME        SCHEDULE      SUSPEND   ACTIVE   LAST SCHEDULE
backup-db   */2 * * * *   False     0        <none>
NAME                 STATUS     COMPLETIONS   DURATION
backup-db-29xxxxxx   Complete   1/1           5s
Respaldo creado: /backups/tareas-20261219-152400.sql (60 lineas)
-rw-r--r-- 1 root root 3.1K Dec 19 15:24 tareas-20261219-152400.sql
```

**💡 Interpretación:** cada 2 minutos el CronJob crea un Job que exporta la base de datos a un archivo `.sql` con fecha y hora. Con ese archivo se podría restaurar la información en otra base de datos.

---

## Etapa 14. Seguridad

### Paso 14.1 — El contenedor no corre como root y no puede modificarse

**🎯 Objetivo:** comprobar las restricciones de seguridad del Pod.

**⌨️ Comando:**
```bash
POD=$(kubectl get pods -l app=api-tareas -o jsonpath='{.items[0].metadata.name}')
kubectl exec $POD -- id
kubectl exec $POD -- touch /app/hack.txt
kubectl exec $POD -- touch /tmp/prueba.txt && echo "/tmp sí es escribible"
```

**🔍 Explicación del comando:**

| Fragmento | Significado |
|---|---|
| `POD=$(…)` | Guarda en la variable `POD` el nombre del primer Pod de la API |
| `kubectl exec $POD -- id` | Ejecuta `id` dentro del Pod (`--` separa las opciones de kubectl del comando) |
| `touch /app/hack.txt` | Intenta crear un archivo en la carpeta del código |
| `touch /tmp/prueba.txt` | Intenta crear un archivo en `/tmp` |

**✅ Resultado esperado:**
```
uid=10001 gid=10001 groups=10001
touch: cannot touch '/app/hack.txt': Read-only file system
command terminated with exit code 1
/tmp sí es escribible
```

**💡 Interpretación:**
- `uid=10001`: no es root (`runAsNonRoot` y `USER 10001` del Dockerfile).
- `Read-only file system`: el sistema de archivos del contenedor es de **solo lectura** (`readOnlyRootFilesystem: true`). Aunque alguien vulnerara la aplicación, no podría modificar su código ni instalar programas.
- `/tmp` es la única carpeta escribible: es un volumen `emptyDir` que gunicorn necesita para funcionar.

### Paso 14.2 (opcional) — NetworkPolicy: solo los Pods autorizados llegan a PostgreSQL

**🎯 Objetivo:** restringir quién puede conectarse a la base de datos.

**📘 Concepto:** ver §9.13. Por defecto **cualquier** Pod del clúster puede conectarse a PostgreSQL.

**⌨️ Comando 1 — Sin política:**
```bash
kubectl run intruso --rm -i --restart=Never --image=public.ecr.aws/docker/library/postgres:16-alpine -- pg_isready -h postgres -t 3
```

**🔍 Explicación:** `kubectl run intruso` crea un Pod temporal; `--rm` lo borra al terminar; `-i` muestra su salida; `--restart=Never` indica que no se reinicie; `pg_isready -h postgres -t 3` pregunta si la base de datos acepta conexiones, con 3 segundos de espera.

**✅ Resultado:** `postgres:5432 - accepting connections` → **cualquiera** puede llegar a la base de datos.

**⌨️ Comando 2 — Aplicar la política y repetir:**
```bash
cat k8s/07-networkpolicy.yaml
kubectl apply -f k8s/07-networkpolicy.yaml
kubectl run intruso --rm -i --restart=Never --image=public.ecr.aws/docker/library/postgres:16-alpine -- pg_isready -h postgres -t 3
kubectl run autorizado --rm -i --restart=Never --labels=acceso-db=si --image=public.ecr.aws/docker/library/postgres:16-alpine -- pg_isready -h postgres -t 3
curl -s localhost:30100/ready; echo
```

**✅ Resultado esperado:**
```
networkpolicy.networking.k8s.io/postgres-solo-autorizados created
postgres:5432 - no response              ← el intruso queda bloqueado
postgres:5432 - accepting connections    ← el Pod con la etiqueta acceso-db=si sí entra
{"db":"ok","estado":"lista"}             ← la API sigue funcionando
```

**💡 Interpretación:** la política solo permite conexiones al puerto 5432 desde Pods con la etiqueta `acceso-db: "si"` (la API, el Job y el CronJob la tienen). Es el principio de **mínimo privilegio** aplicado a la red.

> Las NetworkPolicies las aplica el plugin de red (CNI). Si el intruso sigue conectándose, el CNI del entorno no las soporta.

### Paso 14.3 — Resumen de las medidas de seguridad aplicadas en todo el taller

| Dónde | Medida | Riesgo que evita |
|---|---|---|
| Git | `.env` en `.gitignore`; solo se sube `.env.example` | Publicar contraseñas en el repositorio |
| GitHub Actions | `GITHUB_TOKEN` temporal y permisos mínimos (`packages: write`) | Credenciales permanentes expuestas en el pipeline |
| Pipeline | Reglas de seguridad del linter (grupo `S`) | Código inseguro, por ejemplo SQL mal construido |
| Dockerfile | `USER 10001`; `.dockerignore` excluye `.env` | Procesos con privilegios; secretos dentro de la imagen |
| Código | Consultas SQL **parametrizadas** y validación de entradas (respuesta 400) | Inyección SQL y datos maliciosos |
| Kubernetes | Secret con clave aleatoria (`openssl rand`) | Contraseñas débiles o escritas en archivos |
| Kubernetes | `runAsNonRoot`, `readOnlyRootFilesystem`, `allowPrivilegeEscalation: false`, `capabilities: drop ALL` | Escalada de privilegios y modificación del contenedor |
| Kubernetes | `resources.limits` | Que un Pod consuma todos los recursos del nodo |
| Kubernetes | Service ClusterIP para PostgreSQL | Exponer la base de datos fuera del clúster |
| Kubernetes | NetworkPolicy | Conexiones no autorizadas a la base de datos |

### Paso 14.4 (referencia) — Imagen privada en GHCR

Si el paquete de GHCR fuera privado, Kubernetes necesitaría credenciales para descargarlo:

```bash
kubectl create secret docker-registry ghcr-cred \
  --docker-server=ghcr.io --docker-username=jorgecastillo777 --docker-password=<TOKEN_con_permiso_read:packages>
kubectl patch serviceaccount default -p '{"imagePullSecrets":[{"name":"ghcr-cred"}]}'
```

El primer comando crea un Secret con el token; el segundo indica que los Pods del namespace lo usen al descargar imágenes. El token **nunca** se escribe en un archivo del repositorio.

---

## Etapa 15. Diagnóstico de errores (troubleshooting)

### Paso 15.1 — Metodología

Ante cualquier problema, seguir siempre este orden:

```
1. kubectl get pods                         → ¿en qué estado está?
2. kubectl describe pod <pod>               → leer los "Events" al final
3. kubectl logs <pod>   (o --previous)      → errores de la aplicación (--previous: del contenedor anterior)
4. kubectl get events --sort-by=.lastTimestamp
5. kubectl exec -it <pod> -- sh             → revisar por dentro
```

### Paso 15.2 — Ejercicio: Secret inexistente

**🎯 Objetivo:** provocar un error controlado y diagnosticarlo.

**⌨️ Comando:**
```bash
kubectl create deployment roto --image=$IMAGEN
kubectl set env deployment/roto --from=secret/no-existe
sleep 10
kubectl get pods -l app=roto
kubectl describe pod -l app=roto | tail -4
```

**🔍 Explicación:** se crea un Deployment y se le indica que tome variables de un Secret llamado `no-existe`, que no fue creado.

**✅ Resultado esperado:**
```
NAME                    READY   STATUS                       RESTARTS   AGE
roto-6b5f9d8c7-xyz12    0/1     CreateContainerConfigError   0          10s
  Warning  Failed     5s (x3 over 10s)  kubelet  Error: secret "no-existe" not found
```

**💡 Interpretación:** `describe` dice exactamente la causa: falta el Secret. La solución sería crearlo o corregir el nombre.

**⌨️ Limpiar:**
```bash
kubectl delete deployment roto
```

### Paso 15.3 — Tabla de errores comunes

| Estado | Causa típica | Cómo se diagnostica | Visto en el taller |
|---|---|---|---|
| `Pending` | No hay recursos suficientes, el PVC no está unido o hay restricciones del nodo | `describe pod` → Events | — |
| `ErrImagePull` / `ImagePullBackOff` | La imagen o la etiqueta no existe, el nombre tiene mayúsculas o el paquete es privado | `describe pod` | Paso 12.4 (versión 9.9.9) |
| `CrashLoopBackOff` | La aplicación falla al iniciar y se reinicia una y otra vez | `logs --previous` | — |
| `CreateContainerConfigError` | Falta un ConfigMap o un Secret | `describe pod` | Paso 15.2 |
| `OOMKilled` | Superó el límite de memoria | `describe pod` → Last State | — |
| `Running` pero `0/1` | Falla la readinessProbe (por ejemplo, la base de datos está caída) | `describe pod`, `get endpoints` | Paso 10.4 |
| `Completed` | Normal en Jobs: terminó su tarea | — | Paso 9.1 (init-db) |
| El Service no responde | El selector no coincide con las etiquetas de los Pods | `get endpoints`, `get pods --show-labels` | — |

---

## Etapa 16. Cierre: Sprint Review, limpieza y conclusiones

### Paso 16.1 — Sprint Review con la propia API

**🎯 Objetivo:** revisar el incremento del Sprint usando la aplicación desplegada.

**⌨️ Comando:**
```bash
curl -s -X PUT localhost:30100/tareas/3 -H "Content-Type: application/json" -d '{"estado": "hecho"}' > /dev/null
curl -s -X PUT localhost:30100/tareas/4 -H "Content-Type: application/json" -d '{"estado": "hecho"}' > /dev/null
curl -s localhost:30100/resumen | python3 -m json.tool
```

**🔍 Explicación:** se marcan como hechas las tareas 3 (*Pipeline CI/CD*) y 4 (*Desplegar en Kubernetes*); `> /dev/null` descarta la respuesta para no llenar la pantalla. Luego se consulta el resumen.

**✅ Resultado esperado (los números dependen de las tareas creadas):**
```json
[
    {"estado": "en_progreso", "puntos": 3, "tareas": 1},
    {"estado": "hecho", "puntos": 18, "tareas": 4}
]
```

**💡 Interpretación:** el **incremento** del Sprint es la API funcionando en el clúster con CI/CD. El resumen de puntos por estado es la información que se revisa en una Sprint Review.

### Paso 16.2 — Retrospectiva

Preguntas para reflexionar:

1. ¿Qué ventaja dio separar la integración continua (linter y pruebas) de la publicación de la imagen? (Pista: Anexo B, problemas 2 a 4.)
2. ¿Qué limitaciones de Docker Compose resolvió Kubernetes?
3. ¿Por qué la readinessProbe consulta la base de datos y la livenessProbe no? ¿Qué pasaría si la liveness también lo hiciera? (Pista: todas las réplicas se reiniciarían sin parar mientras la base de datos esté caída.)
4. ¿Por qué la API puede tener 6 réplicas y PostgreSQL solo 1? ¿Qué objeto se usaría para una base de datos replicada? (Pista: StatefulSet.)
5. ¿Por qué un Secret no es realmente "secreto" por defecto y qué se haría en producción?
6. ¿Cómo se automatizaría el último paso del despliegue continuo?

**Lecciones aprendidas:**
- La integración continua detuvo **tres errores reales** antes de que llegaran al clúster (Anexo B).
- La readinessProbe evita enviar tráfico a réplicas que no pueden atender.
- Separar la aplicación **sin estado** (API) de la que **tiene estado** (base de datos) es lo que permite escalar libremente.

### Paso 16.3 — Limpieza

**⌨️ Comando:**
```bash
kubectl delete namespace taller
kubectl delete pv pv-postgres
kubectl config set-context --current --namespace=default
```

**🔍 Explicación:** borrar el namespace elimina todos los objetos del taller. Los PersistentVolumes no pertenecen a ningún namespace, por eso se borran aparte. El último comando devuelve el contexto al namespace `default`.

### Paso 16.4 — Conclusiones

1. **Se integró el semestre en un solo flujo:** Linux, Docker, Dockerfile, Compose, redes, variables de entorno, secretos, healthchecks, Git, GitHub, GitHub Actions, GHCR, pruebas, linter, API REST, PostgreSQL, persistencia, monitoreo, escalabilidad, seguridad y Scrum.
2. **Kubernetes trabaja por estado deseado:** se recuperó solo de Pods eliminados y de la caída de la base de datos, escaló en segundos y se actualizó sin interrumpir el servicio.
3. **Configuración, secretos y datos van separados de la imagen:** por eso la misma imagen funcionó en el pipeline, en Docker, en Compose y en Kubernetes.
4. **La automatización protege la calidad:** ninguna imagen llega al registro sin pasar linter y pruebas.
5. **Debajo de todo está Linux:** servicios de systemd (docker, kubelet), procesos y usuarios, cgroups para los límites de recursos, namespaces para el aislamiento, redes y DNS para los Services, y el sistema de archivos para los volúmenes y respaldos.

---

# ANEXOS

## Anexo A. Archivos del proyecto explicados línea por línea

### A.1 Código de la aplicación (`app/`)

**`app/db.py`** — conexión y esquema de la base de datos:

| Parte | Qué hace |
|---|---|
| `ESQUEMA = "CREATE TABLE IF NOT EXISTS tareas (…)"` | SQL que crea la tabla `tareas` solo si todavía no existe |
| `SEMILLA = [ … ]` | Las 4 tareas iniciales del backlog |
| `conectar()` | Abre una conexión a PostgreSQL leyendo **variables de entorno**: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`. Ningún dato de conexión está escrito en el código |
| `init_db(semilla)` | Crea la tabla y, si está vacía y se pide, carga la semilla |
| `if __name__ == "__main__":` | Permite ejecutar el archivo con `python -m app.db` (lo usan Compose y el Job de Kubernetes) |

**`app/main.py`** — la API REST:

| Parte | Qué hace |
|---|---|
| `VERSION = os.environ.get("APP_VERSION", "dev")` | Lee la versión desde una variable de entorno que inyecta el pipeline |
| `POD = socket.gethostname()` | El nombre de la máquina; en Kubernetes es el nombre del Pod |
| `@app.after_request def cabeceras` | Agrega a **todas** las respuestas las cabeceras `X-Pod` y `X-App-Version` |
| `validar(datos)` | Comprueba título obligatorio, estado válido y puntos enteros ≥ 0 |
| `@app.get("/health")` | Liveness: responde `{"estado": "ok"}` |
| `@app.get("/ready")` | Readiness: ejecuta `SELECT 1` en PostgreSQL; si falla responde **503** |
| `@app.get("/tareas")`, `@app.post(…)`, `@app.put(…)`, `@app.delete(…)` | Las operaciones CRUD |
| `conn.execute("… WHERE id = %s", (tarea_id,))` | **Consultas parametrizadas**: el valor va separado del SQL, lo que evita la inyección SQL |
| `@app.get("/resumen")` | `GROUP BY estado` con conteo de tareas y suma de puntos |

### A.2 `Dockerfile`

```dockerfile
# Imagen base oficial y liviana de Python
FROM public.ecr.aws/docker/library/python:3.12-slim
```
Imagen base: Python 3.12 en su variante `slim` (sin herramientas innecesarias, más liviana y con menos vulnerabilidades). Se toma de Amazon ECR Public para evitar el límite de Docker Hub; es la misma imagen oficial.

```dockerfile
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION} \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
```
- `ARG APP_VERSION=dev`: valor que se puede pasar al construir (`--build-arg`); si no se pasa, vale `dev`. El pipeline le pasa la versión (`1.0.0`, `1.1.0`).
- `ENV APP_VERSION=…`: lo convierte en variable de entorno disponible al ejecutar; la API la lee.
- `PYTHONDONTWRITEBYTECODE=1`: Python no escribe archivos `.pyc` (necesario porque en Kubernetes el sistema de archivos es de solo lectura).
- `PYTHONUNBUFFERED=1`: los mensajes se muestran de inmediato en los logs.

```dockerfile
WORKDIR /app
```
Crea y usa la carpeta `/app` dentro de la imagen.

```dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
```
Copia **solo** la lista de librerías e instálalas. Como `requirements.txt` cambia poco, esta capa casi siempre se toma de la **caché**. `--no-cache-dir` evita guardar archivos temporales de pip, así la imagen es más pequeña.

```dockerfile
COPY app ./app
```
Copia el código. Va **después** de instalar librerías: si solo cambia el código, solo se reconstruye esta capa.

```dockerfile
RUN useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin appuser
USER 10001
```
Crea un usuario sin privilegios (identificador 10001, sin carpeta personal y sin acceso a shell) y hace que el contenedor se ejecute con él, **no como root**.

```dockerfile
EXPOSE 8000
```
Documenta que la aplicación escucha en el puerto 8000 (no publica el puerto; eso se hace con `-p` o con un Service).

```dockerfile
HEALTHCHECK --interval=15s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://localhost:8000/health').status == 200 else 1)"
```
Cada 15 s (`--interval`) Docker ejecuta un pequeño programa de Python que consulta `/health`. Si responde 200, sale con 0 (sano); si no, con 1. Tiene 3 s para responder (`--timeout`), se dan 10 s de gracia al arrancar (`--start-period`) y tras 3 fallos seguidos (`--retries`) el contenedor se marca `unhealthy`. Se usa Python en lugar de `curl` porque la imagen `slim` no trae `curl`.

```dockerfile
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--access-logfile", "-", "app.main:app"]
```
Arranca la API con **gunicorn**: escucha en todas las interfaces (`0.0.0.0`) en el puerto 8000, con 2 procesos trabajadores, escribe el registro de accesos en la salida estándar (`-`), donde lo leen `docker logs` y `kubectl logs`, y sirve el objeto `app` del módulo `app/main.py`.

**`.dockerignore`:**
```
.git  .github  .env  __pycache__/  *.pyc  .pytest_cache/  .ruff_cache/  tests/  k8s/
```
Archivos que **no** se envían a Docker al construir: la historia de Git, el **`.env` con contraseñas**, cachés, pruebas y manifiestos. La imagen queda más pequeña y sin secretos.

### A.3 `docker-compose.yml`

```yaml
services:                                   # lista de servicios (contenedores) de la aplicación
  db:                                       # servicio de base de datos; "db" es también su nombre en la red
    image: postgres:16-alpine               # imagen de PostgreSQL 16 (en el taller se cambia a ECR con sed)
    environment:                            # variables de entorno del contenedor
      POSTGRES_DB: ${DB_NAME}               #   ${DB_NAME} se toma del archivo .env
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data     # monta el volumen "pgdata" donde PostgreSQL guarda los datos
    healthcheck:                            # verificación de salud
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s                          #   cada 5 segundos
      timeout: 3s                           #   3 segundos para responder
      retries: 10                           #   10 intentos antes de marcarlo como enfermo
    networks:
      - backend                             # conectado a la red "backend"

  api:                                      # servicio de la API
    build:                                  # se construye a partir del Dockerfile
      context: .                            #   de la carpeta actual
      args:
        APP_VERSION: ${APP_VERSION:-local}  #   versión (si no existe la variable, usa "local")
    image: api-tareas:local                 # nombre de la imagen resultante
    env_file: .env                          # carga TODAS las variables del archivo .env
    environment:
      DB_HOST: db                           # la base de datos está en el host "db" (DNS de la red)
    ports:
      - "8000:8000"                         # puerto de la máquina : puerto del contenedor
    depends_on:
      db:
        condition: service_healthy          # no arranca hasta que el healthcheck de db pase
    networks:
      - backend

volumes:
  pgdata:                                   # declara el volumen con nombre (persistencia)

networks:
  backend:                                  # declara la red privada de la aplicación
```

> `$${POSTGRES_USER}` lleva doble `$` para que Compose no lo reemplace y la variable la lea el shell **dentro** del contenedor.

### A.4 `.github/workflows/ci-cd.yml`

**Encabezado y eventos:**
```yaml
name: CI-CD                      # nombre del workflow en la pestaña Actions

on:                              # CUÁNDO se ejecuta
  push:
    branches: [main]             #   en cada push a la rama main
    tags: ["v*"]                 #   en cada tag que empiece por "v" (v1.0.0, v1.1.0…)
  pull_request:
    branches: [main]             #   en cada pull request hacia main

env:                             # variables disponibles en todo el workflow
  REGISTRY: ghcr.io              #   el registro de imágenes
  IMAGE_NAME: ${{ github.repository }}   #   "jorgecastillo777/api-tareas" (se toma del repositorio)
```

**Job 1 — Linter:**
```yaml
jobs:
  lint:
    name: Linter (ruff)
    runs-on: ubuntu-latest       # máquina virtual Ubuntu nueva, provista por GitHub
    steps:
      - uses: actions/checkout@v4            # descarga el código del repositorio
      - uses: actions/setup-python@v5        # instala Python
        with:
          python-version: "3.12"
      - run: pip install "ruff==0.8.*"       # instala el linter (versión fija para resultados reproducibles)
      - run: ruff check .                    # revisa todo el código; si encuentra errores, el job falla
```

**Job 2 — Pruebas:**
```yaml
  test:
    name: Pruebas (pytest + PostgreSQL)
    needs: lint                              # solo se ejecuta si "lint" terminó bien
    runs-on: ubuntu-latest
    services:                                # contenedores auxiliares durante el job
      postgres:
        image: public.ecr.aws/docker/library/postgres:16-alpine
        env:                                 # configuración de la base de datos de prueba
          POSTGRES_DB: tareas
          POSTGRES_USER: tareas
          POSTGRES_PASSWORD: tareas_ci       # contraseña desechable, solo para pruebas
        ports:
          - 5432:5432                        # accesible en localhost:5432 desde el job
        options: >-                          # opciones de Docker: healthcheck del servicio
          --health-cmd "pg_isready -U tareas -d tareas"
          --health-interval 5s
          --health-timeout 3s
          --health-retries 10
    env:                                     # variables que leerá la aplicación durante las pruebas
      DB_HOST: localhost
      DB_NAME: tareas
      DB_USER: tareas
      DB_PASSWORD: tareas_ci
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip                         # guarda las librerías descargadas para acelerar futuras ejecuciones
      - run: pip install -r requirements-dev.txt   # librerías de la app + pytest + ruff
      - run: pytest -v                       # ejecuta las pruebas (-v = detalle de cada una)
```
GitHub no empieza los pasos hasta que el healthcheck de PostgreSQL pase.

**Job 3 — Construir y publicar:**
```yaml
  build-push:
    name: Construir y publicar imagen en GHCR
    needs: test                              # solo si las pruebas pasaron
    if: github.event_name == 'push'          # no publica en pull requests, solo en push o tags
    runs-on: ubuntu-latest
    permissions:                             # permisos MÍNIMOS del token para este job
      contents: read                         #   leer el código
      packages: write                        #   publicar imágenes en GHCR
    steps:
      - uses: actions/checkout@v4

      - uses: docker/login-action@v3         # inicia sesión en el registro
        with:
          registry: ${{ env.REGISTRY }}
          username: ${{ github.actor }}      #   el usuario que disparó el workflow
          password: ${{ secrets.GITHUB_TOKEN }}   # token temporal generado por GitHub (no hay contraseñas escritas)

      - id: meta
        uses: docker/metadata-action@v5      # calcula nombres y etiquetas de la imagen
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=semver,pattern={{version}}                     # tag v1.1.0 → etiqueta 1.1.0
            type=sha,prefix=sha-                                # siempre: sha-<commit>
            type=raw,value=latest,enable={{is_default_branch}}  # "latest" solo en la rama main

      - uses: docker/build-push-action@v6    # construye con el Dockerfile y publica
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          build-args: |
            APP_VERSION=${{ steps.meta.outputs.version }}   # inyecta la versión en la imagen

      - name: Resumen                        # escribe las etiquetas publicadas en el Summary
        run: |
          echo "### Imagen publicada" >> "$GITHUB_STEP_SUMMARY"
          echo '${{ steps.meta.outputs.tags }}' | sed 's/^/- `/; s/$/`/' >> "$GITHUB_STEP_SUMMARY"
```

**`pyproject.toml`** (configuración del linter y de pytest):
```toml
[tool.ruff]
line-length = 100                 # longitud máxima de línea
target-version = "py312"          # versión de Python del proyecto

[tool.ruff.lint]
select = ["E", "F", "W", "I", "B", "S"]   # grupos de reglas (ver §7.2)
ignore = ["S101"]                 # permite "assert", que es normal en las pruebas

[tool.pytest.ini_options]
testpaths = ["tests"]             # dónde están las pruebas
pythonpath = ["."]                # permite que las pruebas importen el paquete "app"
```

### A.5 `k8s/02-postgres.yaml`

```yaml
apiVersion: v1
kind: PersistentVolume                # ── 1) el almacenamiento disponible
metadata:
  name: pv-postgres
spec:
  capacity:
    storage: 1Gi                      # tamaño
  accessModes:
    - ReadWriteOnce                   # lectura/escritura desde un solo nodo
  persistentVolumeReclaimPolicy: Retain   # si se borra el PVC, los datos se conservan
  storageClassName: manual            # clase "manual": se une solo con PVC de la misma clase
  hostPath:
    path: /mnt/datos-postgres         # carpeta del nodo donde se guardan los datos
    type: DirectoryOrCreate           # la crea si no existe
---
apiVersion: v1
kind: PersistentVolumeClaim           # ── 2) la solicitud de almacenamiento
metadata:
  name: pvc-postgres
spec:
  accessModes:
    - ReadWriteOnce
  storageClassName: manual
  volumeName: pv-postgres             # pide específicamente ese PV
  resources:
    requests:
      storage: 1Gi
---
apiVersion: apps/v1
kind: Deployment                      # ── 3) la base de datos
metadata:
  name: postgres
  labels:
    app: postgres
spec:
  replicas: 1                         # una sola instancia (las bases de datos no se replican así)
  strategy:
    type: Recreate                    # elimina la vieja antes de crear la nueva: nunca dos sobre el mismo disco
  selector:
    matchLabels:
      app: postgres                   # gestiona los Pods con esta etiqueta
  template:                           # plantilla de los Pods
    metadata:
      labels:
        app: postgres
    spec:
      volumes:
        - name: datos
          persistentVolumeClaim:
            claimName: pvc-postgres   # usa el PVC
      containers:
        - name: postgres
          image: postgres:16-alpine   # (en el taller se cambia a ECR con sed)
          ports:
            - containerPort: 5432
          env:
            - name: POSTGRES_DB       # nombre de la BD desde el ConfigMap
              valueFrom:
                configMapKeyRef: {name: api-config, key: DB_NAME}
            - name: POSTGRES_USER     # usuario desde el ConfigMap
              valueFrom:
                configMapKeyRef: {name: api-config, key: DB_USER}
            - name: POSTGRES_PASSWORD # contraseña desde el Secret
              valueFrom:
                secretKeyRef: {name: db-secret, key: DB_PASSWORD}
            - name: PGDATA            # subcarpeta para los datos (evita conflictos con la raíz del volumen)
              value: /var/lib/postgresql/data/pgdata
          volumeMounts:
            - name: datos
              mountPath: /var/lib/postgresql/data   # donde PostgreSQL ve el volumen
          readinessProbe:             # ¿acepta conexiones?
            exec:
              command: ["sh", "-c", "pg_isready -U \"$POSTGRES_USER\" -d \"$POSTGRES_DB\""]
            initialDelaySeconds: 5
            periodSeconds: 5
          livenessProbe:              # ¿sigue vivo? (empieza a los 30 s para dar tiempo al arranque)
            exec:
              command: ["sh", "-c", "pg_isready -U \"$POSTGRES_USER\" -d \"$POSTGRES_DB\""]
            initialDelaySeconds: 30
            periodSeconds: 10
          resources:
            requests: {cpu: "100m", memory: "128Mi"}   # reserva
            limits:   {cpu: "500m", memory: "512Mi"}   # máximo
---
apiVersion: v1
kind: Service                         # ── 4) nombre DNS estable: "postgres"
metadata:
  name: postgres
spec:
  selector:
    app: postgres                     # envía el tráfico a los Pods con esta etiqueta
  ports:
    - port: 5432                      # puerto del Service
      targetPort: 5432                # puerto del contenedor
                                      # sin "type": por defecto ClusterIP (solo interno)
```

### A.6 `k8s/04-api.yaml`

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: api-tareas
  labels:
    app: api-tareas
  annotations:
    kubernetes.io/change-cause: "despliegue inicial"   # descripción en el historial de versiones
spec:
  replicas: 3                                  # tres copias
  selector:
    matchLabels:
      app: api-tareas
  strategy:
    type: RollingUpdate                        # actualización progresiva
    rollingUpdate:
      maxSurge: 1                              # como máximo 1 Pod extra durante la actualización
      maxUnavailable: 0                        # nunca menos de 3 Pods disponibles
  template:
    metadata:
      labels:
        app: api-tareas                        # etiqueta que usan el Deployment y el Service
        acceso-db: "si"                        # etiqueta que autoriza el acceso a PostgreSQL (NetworkPolicy)
    spec:
      securityContext:                         # seguridad a nivel de Pod
        runAsNonRoot: true                     #   Kubernetes se niega a arrancarlo si fuera root
        runAsUser: 10001                       #   usuario sin privilegios
      volumes:
        - name: tmp
          emptyDir: {}                         # carpeta temporal escribible (vive mientras vive el Pod)
      containers:
        - name: api
          image: IMAGEN_API                    # marcador: se reemplaza con sed por la imagen de GHCR
          ports:
            - containerPort: 8000
          envFrom:
            - configMapRef:
                name: api-config               # TODAS las claves del ConfigMap como variables
          env:
            - name: DB_PASSWORD                # la contraseña, desde el Secret
              valueFrom:
                secretKeyRef:
                  name: db-secret
                  key: DB_PASSWORD
            - name: INIT_DB                    # la tabla la crea el Job, no la API
              value: "false"
          securityContext:                     # seguridad a nivel de contenedor
            allowPrivilegeEscalation: false    #   no puede obtener más privilegios
            readOnlyRootFilesystem: true       #   sistema de archivos de solo lectura
            capabilities:
              drop: ["ALL"]                    #   sin capacidades especiales del kernel
          volumeMounts:
            - name: tmp
              mountPath: /tmp                  # /tmp es la única carpeta escribible
          startupProbe:                        # espera el arranque: hasta 15 intentos cada 2 s
            httpGet: {path: /health, port: 8000}
            periodSeconds: 2
            failureThreshold: 15
          livenessProbe:                       # cada 10 s: si falla 3 veces, reinicia el contenedor
            httpGet: {path: /health, port: 8000}
            periodSeconds: 10
          readinessProbe:                      # cada 5 s: si falla 2 veces, lo saca del Service
            httpGet: {path: /ready, port: 8000}
            periodSeconds: 5
            failureThreshold: 2
          resources:
            requests: {cpu: "100m", memory: "96Mi"}    # reserva: 0,1 núcleo y 96 MiB
            limits:   {cpu: "500m", memory: "256Mi"}   # máximo: 0,5 núcleo y 256 MiB
---
apiVersion: v1
kind: Service
metadata:
  name: api-tareas
spec:
  type: NodePort                               # accesible desde fuera del clúster
  selector:
    app: api-tareas                            # reparte el tráfico entre los Pods con esta etiqueta
  ports:
    - port: 80                                 # puerto del Service dentro del clúster
      targetPort: 8000                         # puerto del contenedor
      nodePort: 30100                          # puerto abierto en cada nodo
```

### A.7 Otros manifiestos

**`k8s/03-job-init-db.yaml`** — Job que crea la tabla:

| Campo | Significado |
|---|---|
| `kind: Job` | Tarea que termina |
| `backoffLimit: 5` | Hasta 5 reintentos si falla |
| `restartPolicy: OnFailure` | Si el contenedor falla, se reintenta |
| `image: IMAGEN_API` | La misma imagen de la API |
| `command: ["python", "-m", "app.db"]` | Ejecuta el script de inicialización en lugar del servidor |
| `envFrom` + `secretKeyRef` | Recibe la misma configuración y contraseña que la API |
| `SEMILLA: "true"` | Indica que cargue las tareas iniciales |
| etiqueta `acceso-db: "si"` | Autorizado a conectarse a PostgreSQL |

**`k8s/05-cronjob-backup.yaml`** — respaldos:

| Campo | Significado |
|---|---|
| `kind: CronJob` | Crea Jobs según un horario |
| `schedule: "*/2 * * * *"` | Cada 2 minutos (formato cron) |
| `successfulJobsHistoryLimit: 2` | Conserva los 2 últimos Jobs exitosos |
| `hostPath: /mnt/backups` | Carpeta del nodo donde se guardan los archivos |
| `pg_dump … > "$ARCHIVO"` | Exporta la base de datos a un archivo `.sql` con fecha y hora |
| `PGPASSWORD` desde el Secret | Contraseña para `pg_dump` |

**`k8s/06-hpa.yaml`** — autoescalado:

| Campo | Significado |
|---|---|
| `kind: HorizontalPodAutoscaler` | Escala automáticamente |
| `scaleTargetRef: Deployment api-tareas` | Qué escala |
| `minReplicas: 2`, `maxReplicas: 6` | Entre 2 y 6 réplicas |
| `averageUtilization: 50` | Objetivo: 50 % de la CPU solicitada (`requests`) |

**`k8s/07-networkpolicy.yaml`** — cortafuegos:

| Campo | Significado |
|---|---|
| `podSelector: app: postgres` | La política protege a los Pods de PostgreSQL |
| `policyTypes: [Ingress]` | Controla el tráfico **entrante** |
| `from: podSelector: acceso-db: "si"` | Solo pueden entrar Pods con esa etiqueta |
| `ports: 5432/TCP` | Solo al puerto de PostgreSQL |

---

## Anexo B. Problemas reales encontrados y cómo se resolvieron

Durante la preparación del taller aparecieron estos problemas. Se documentan porque **diagnosticarlos es parte del aprendizaje**.

### Problema 1 — La carpeta `.github` no se subió a GitHub
- **Síntoma:** después de subir los archivos desde la web, el repositorio no tenía la carpeta `.github` y la pestaña Actions no mostraba ningún pipeline.
- **Causa:** el navegador omite las carpetas cuyo nombre empieza con punto al arrastrarlas, y el botón "choose your files" no permite elegir carpetas.
- **Solución:** crear el archivo desde la web con **Add file → Create new file**, nombre `.github/workflows/ci-cd.yml`, y pegar su contenido.
- **Lección:** revisar siempre que se hayan subido los archivos ocultos.

### Problema 2 — Las pruebas no encontraban el módulo `app`
- **Síntoma:** el job de pruebas falló con `ModuleNotFoundError: No module named 'app'`.
- **Causa:** al ejecutar `pytest` directamente, Python no incluye la carpeta raíz del proyecto en su ruta de búsqueda de módulos.
- **Solución:** agregar `pythonpath = ["."]` en la sección `[tool.pytest.ini_options]` de `pyproject.toml`.
- **Lección:** la integración continua detectó un problema de configuración que en una máquina local podía pasar desapercibido.

### Problema 3 — Error 429 de Docker Hub
- **Síntoma:** el job de pruebas falló en `Initialize containers` con:
  ```
  failed to fetch oauth token: unexpected status from POST request to https://auth.docker.io/token: 429 Too Many Requests
  Error: Docker pull failed with exit code 1
  ```
- **Causa:** Docker Hub limita la cantidad de descargas anónimas. Los servidores de GitHub Actions (y de Killercoda) son compartidos por muchos usuarios, así que el límite se agota.
- **Solución:** usar las **mismas imágenes oficiales** desde **Amazon ECR Public** (`public.ecr.aws/docker/library/…`), que no tiene ese límite, en el pipeline, en el Dockerfile y, con `sed`, en Compose y en los manifiestos.
- **Lección:** el log del paso fallido indicó la causa exacta; un registro alternativo resuelve la dependencia de un único proveedor.

### Problema 4 — La versión 1.1.0 no se publicó
- **Síntoma:** después de crear el Release, la imagen `1.1.0` no apareció en GHCR.
- **Causas (dos):**
  1. El tag se escribió `v.1.1.0` (con un punto de más). No es versión semántica válida, así que `metadata-action` no generó la etiqueta `1.1.0`.
  2. La línea editada en `main.py` quedó con 8 espacios de sangría en lugar de 4 y midió 101 caracteres. El linter la rechazó con `E501 Line too long (101 > 100)`, el pipeline se detuvo y **no se publicó ninguna imagen**.
- **Solución:** corregir la sangría a 4 espacios y crear un nuevo Release con el tag `v1.1.0`.
- **Lección:** es exactamente para lo que sirve la integración continua: un error de formato no llegó a producción.

### Problema 5 — Killercoda: "Please reload the page to try again"
- **Causa:** la cuenta gratuita permite un solo entorno a la vez y la sesión de Ubuntu seguía abierta.
- **Solución:** cerrar la sesión anterior con **EXIT** y volver a abrir el playground de Kubernetes.

### Problema 6 — Se cerró el escenario de Kubernetes por accidente
- **Causa:** los playgrounds son temporales: al cerrarlos se borra todo.
- **Solución:** como todo está descrito en archivos YAML (infraestructura como código), el clúster se reconstruyó en unos minutos con este bloque:
  ```bash
  kubectl create namespace taller
  kubectl config set-context --current --namespace=taller
  cd ~ && git clone https://github.com/jorgecastillo777/api-tareas.git && cd api-tareas
  sed -i 's#image: postgres:16-alpine#image: public.ecr.aws/docker/library/postgres:16-alpine#' k8s/*.yaml
  export IMAGEN=ghcr.io/jorgecastillo777/api-tareas:1.0.0
  kubectl apply -f k8s/01-config.yaml
  kubectl create secret generic db-secret --from-literal=DB_PASSWORD="$(openssl rand -base64 18)"
  kubectl apply -f k8s/02-postgres.yaml
  kubectl rollout status deployment/postgres --timeout=180s
  sed "s|IMAGEN_API|$IMAGEN|g" k8s/03-job-init-db.yaml | kubectl apply -f -
  kubectl wait --for=condition=complete job/init-db --timeout=180s
  sed "s|IMAGEN_API|$IMAGEN|g" k8s/04-api.yaml | kubectl apply -f -
  kubectl rollout status deployment/api-tareas --timeout=180s
  ```
- **Lección:** la ventaja del enfoque **declarativo**: el entorno completo se puede recrear de forma idéntica en cualquier momento.

---

## Anexo C. Resumen de comandos

### Linux
| Comando | Uso |
|---|---|
| `whoami`, `id` | Usuario actual / identificador de usuario |
| `uname -r`, `nproc`, `free -h`, `df -h` | Kernel, CPU, memoria, disco |
| `ls -la`, `cd`, `cat`, `head`, `cp` | Archivos y directorios |
| `systemctl status <servicio>` | Estado de un servicio |
| `journalctl -u <servicio>` | Logs de un servicio |
| `ps aux` | Procesos |
| `curl -s <url>` | Petición HTTP |
| `sed -i 's#A#B#' archivo` | Reemplazar texto en un archivo |

### Docker y Compose
| Comando | Uso |
|---|---|
| `docker build -t nombre:tag .` | Construir imagen |
| `docker images` | Listar imágenes |
| `docker network create <red>` | Crear red |
| `docker run -d --name x --network red -p 8000:8000 -e VAR=valor imagen` | Ejecutar contenedor |
| `docker ps` | Contenedores en ejecución |
| `docker logs <c>` / `docker exec <c> <cmd>` | Logs / ejecutar dentro |
| `docker rm -f <c>` | Eliminar contenedor |
| `docker compose up -d --build` | Levantar la aplicación |
| `docker compose ps` / `logs` / `exec` | Estado / logs / ejecutar dentro |
| `docker compose down [-v]` | Bajar (con `-v` borra también los volúmenes) |

### Kubernetes
| Comando | Uso |
|---|---|
| `kubectl get nodes -o wide` | Nodos |
| `kubectl get pods,deploy,rs,svc,pv,pvc` | Listar objetos |
| `kubectl get all` | Todos los objetos principales del namespace |
| `kubectl describe <tipo> <nombre>` | Detalle y eventos |
| `kubectl apply -f archivo.yaml` | Crear o actualizar (declarativo) |
| `kubectl create namespace\|deployment\|secret …` | Crear (imperativo) |
| `kubectl logs -l app=<x> --prefix` | Logs de varios Pods |
| `kubectl exec <pod> -- <cmd>` | Ejecutar dentro de un Pod |
| `kubectl get events --sort-by=.lastTimestamp` | Eventos |
| `kubectl scale deployment <d> --replicas=N` | Escalar |
| `kubectl set image deployment/<d> <c>=<imagen>` | Cambiar versión |
| `kubectl rollout status\|history\|undo deployment/<d>` | Actualizaciones y rollback |
| `kubectl wait --for=condition=complete job/<j>` | Esperar un Job |
| `kubectl delete <tipo> <nombre>` | Eliminar |
| `--dry-run=client -o yaml` | Generar YAML sin crear nada |

---

## Anexo D. Glosario

| Término | Definición breve |
|---|---|
| **API REST** | Interfaz web que expone recursos mediante rutas y métodos HTTP |
| **base64** | Codificación de texto; **no** es cifrado |
| **cgroups** | Función del kernel de Linux que limita CPU y memoria de los procesos |
| **CI/CD** | Integración y entrega/despliegue continuos |
| **ClusterIP / NodePort** | Tipos de Service: interno / expuesto en un puerto de cada nodo |
| **ConfigMap** | Objeto con configuración no sensible |
| **containerd** | Motor que ejecuta los contenedores en Kubernetes |
| **Contenedor** | Proceso aislado que lleva consigo todo lo que necesita la aplicación |
| **CronJob** | Crea Jobs según un horario |
| **Deployment** | Objeto que mantiene réplicas de una aplicación y gestiona sus actualizaciones |
| **Dockerfile** | Receta para construir una imagen |
| **Endpoint** | IP real de un Pod detrás de un Service |
| **etcd** | Base de datos donde Kubernetes guarda el estado del clúster |
| **GHCR** | GitHub Container Registry |
| **Healthcheck / probe** | Verificación periódica de la salud de una aplicación |
| **HPA** | Escala automáticamente las réplicas según una métrica |
| **Imagen** | Plantilla de solo lectura para crear contenedores |
| **Job** | Tarea que se ejecuta hasta terminar |
| **kubelet** | Agente de Kubernetes en cada nodo (servicio systemd) |
| **Label / selector** | Etiqueta clave–valor / filtro que encuentra objetos por etiqueta |
| **Linter** | Herramienta que analiza el código sin ejecutarlo |
| **Manifiesto** | Archivo YAML que describe un objeto de Kubernetes |
| **Namespace** | Partición lógica del clúster |
| **NetworkPolicy** | Reglas de cortafuegos entre Pods |
| **Pipeline** | Secuencia automatizada de etapas (lint, test, build) |
| **Pod** | Unidad mínima de Kubernetes: uno o más contenedores |
| **PV / PVC** | Almacenamiento disponible / solicitud de almacenamiento |
| **Reconciliación** | Ciclo en que Kubernetes ajusta el estado real al deseado |
| **Registro** | Servidor que guarda imágenes |
| **ReplicaSet** | Mantiene un número fijo de Pods idénticos |
| **Rolling update / rollback** | Actualización progresiva / volver a la versión anterior |
| **Secret** | Objeto con datos sensibles |
| **Service** | Dirección estable y balanceo de carga para un grupo de Pods |
| **systemd** | Administrador de servicios de Linux |
| **Tag** | Etiqueta de versión (en Git o en una imagen) |
| **Volumen** | Almacenamiento externo al contenedor, para persistir datos |
| **YAML** | Formato de texto basado en sangría para describir datos |
