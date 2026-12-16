"""API REST de tareas de un tablero Scrum."""
import os
import socket

from flask import Flask, jsonify, request

from app.db import conectar, init_db

ESTADOS = {"pendiente", "en_progreso", "hecho"}
VERSION = os.environ.get("APP_VERSION", "dev")
POD = socket.gethostname()

app = Flask(__name__)


@app.after_request
def cabeceras(resp):
    resp.headers["X-Pod"] = POD
    resp.headers["X-App-Version"] = VERSION
    return resp


def validar(datos, parcial=False):
    if not isinstance(datos, dict):
        return "El cuerpo debe ser JSON"
    if not parcial or "titulo" in datos:
        titulo = datos.get("titulo")
        if not isinstance(titulo, str) or not titulo.strip():
            return "El campo 'titulo' es obligatorio"
    if "estado" in datos and datos["estado"] not in ESTADOS:
        return f"Estado invalido; use uno de {sorted(ESTADOS)}"
    if "puntos" in datos and (not isinstance(datos["puntos"], int) or datos["puntos"] < 0):
        return "El campo 'puntos' debe ser un entero >= 0"
    return None


@app.get("/")
def inicio():
        return jsonify(servicio="api-tareas", version=VERSION, pod=POD, sprint="Sprint 1 completado")


@app.get("/health")
def health():
    """Liveness: el proceso responde."""
    return jsonify(estado="ok")


@app.get("/ready")
def ready():
    """Readiness: la base de datos responde."""
    try:
        with conectar() as conn:
            conn.execute("SELECT 1")
        return jsonify(estado="lista", db="ok")
    except Exception as e:  # noqa: BLE001
        return jsonify(estado="no_lista", db=str(e)), 503


@app.get("/tareas")
def listar():
    estado = request.args.get("estado")
    with conectar() as conn:
        if estado:
            filas = conn.execute(
                "SELECT * FROM tareas WHERE estado = %s ORDER BY id", (estado,)
            ).fetchall()
        else:
            filas = conn.execute("SELECT * FROM tareas ORDER BY id").fetchall()
    return jsonify(filas)


@app.get("/tareas/<int:tarea_id>")
def obtener(tarea_id):
    with conectar() as conn:
        fila = conn.execute("SELECT * FROM tareas WHERE id = %s", (tarea_id,)).fetchone()
    if not fila:
        return jsonify(error="No encontrada"), 404
    return jsonify(fila)


@app.post("/tareas")
def crear():
    datos = request.get_json(silent=True)
    error = validar(datos)
    if error:
        return jsonify(error=error), 400
    with conectar() as conn:
        fila = conn.execute(
            "INSERT INTO tareas (titulo, estado, puntos) VALUES (%s, %s, %s) RETURNING *",
            (datos["titulo"].strip(), datos.get("estado", "pendiente"), datos.get("puntos", 1)),
        ).fetchone()
    return jsonify(fila), 201


@app.put("/tareas/<int:tarea_id>")
def actualizar(tarea_id):
    datos = request.get_json(silent=True)
    error = validar(datos, parcial=True)
    if error:
        return jsonify(error=error), 400
    campos = {k: datos[k] for k in ("titulo", "estado", "puntos") if k in datos}
    if not campos:
        return jsonify(error="Nada que actualizar"), 400
    asignaciones = ", ".join(f"{k} = %s" for k in campos)
    with conectar() as conn:
        fila = conn.execute(
            f"UPDATE tareas SET {asignaciones} WHERE id = %s RETURNING *",  # noqa: S608
            (*campos.values(), tarea_id),
        ).fetchone()
    if not fila:
        return jsonify(error="No encontrada"), 404
    return jsonify(fila)


@app.delete("/tareas/<int:tarea_id>")
def eliminar(tarea_id):
    with conectar() as conn:
        fila = conn.execute(
            "DELETE FROM tareas WHERE id = %s RETURNING id", (tarea_id,)
        ).fetchone()
    if not fila:
        return jsonify(error="No encontrada"), 404
    return "", 204


@app.get("/resumen")
def resumen():
    """Puntos de historia por estado (util para el burndown del sprint)."""
    with conectar() as conn:
        filas = conn.execute(
            "SELECT estado, COUNT(*) AS tareas, COALESCE(SUM(puntos), 0) AS puntos "
            "FROM tareas GROUP BY estado ORDER BY estado"
        ).fetchall()
    return jsonify(filas)


if os.environ.get("INIT_DB", "true").lower() == "true":
    try:
        init_db()
    except Exception as e:  # noqa: BLE001
        print(f"Aviso: no se pudo inicializar la base de datos todavia: {e}", flush=True)
