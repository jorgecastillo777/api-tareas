"""Conexion a PostgreSQL e inicializacion del esquema."""
import os

import psycopg
from psycopg.rows import dict_row

ESQUEMA = """
CREATE TABLE IF NOT EXISTS tareas (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(200) NOT NULL,
    estado VARCHAR(20) NOT NULL DEFAULT 'pendiente',
    puntos INTEGER NOT NULL DEFAULT 1,
    creada TIMESTAMP NOT NULL DEFAULT NOW()
);
"""

SEMILLA = [
    ("Configurar repositorio en GitHub", "hecho", 2),
    ("Escribir Dockerfile de la API", "hecho", 3),
    ("Pipeline CI/CD con GitHub Actions", "en_progreso", 5),
    ("Desplegar en Kubernetes", "pendiente", 8),
]


def conectar():
    return psycopg.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=os.environ.get("DB_NAME", "tareas"),
        user=os.environ.get("DB_USER", "tareas"),
        password=os.environ.get("DB_PASSWORD", ""),
        connect_timeout=3,
        row_factory=dict_row,
    )


def init_db(semilla=False):
    with conectar() as conn:
        conn.execute(ESQUEMA)
        if semilla:
            total = conn.execute("SELECT COUNT(*) AS n FROM tareas").fetchone()["n"]
            if total == 0:
                conn.cursor().executemany(
                    "INSERT INTO tareas (titulo, estado, puntos) VALUES (%s, %s, %s)", SEMILLA
                )


if __name__ == "__main__":
    init_db(semilla=os.environ.get("SEMILLA", "true").lower() == "true")
    print("Esquema listo")
