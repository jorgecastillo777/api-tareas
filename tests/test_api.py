import pytest

from app.db import conectar, init_db
from app.main import app


@pytest.fixture()
def cliente():
    init_db()
    with conectar() as conn:
        conn.execute("TRUNCATE tareas RESTART IDENTITY")
    app.config["TESTING"] = True
    return app.test_client()


def test_health(cliente):
    r = cliente.get("/health")
    assert r.status_code == 200
    assert r.get_json()["estado"] == "ok"
    assert "X-Pod" in r.headers


def test_ready(cliente):
    assert cliente.get("/ready").status_code == 200


def test_crud_completo(cliente):
    r = cliente.post("/tareas", json={"titulo": "Historia 1", "puntos": 3})
    assert r.status_code == 201
    tarea = r.get_json()
    assert tarea["estado"] == "pendiente"

    r = cliente.put(f"/tareas/{tarea['id']}", json={"estado": "hecho"})
    assert r.status_code == 200
    assert r.get_json()["estado"] == "hecho"

    assert len(cliente.get("/tareas?estado=hecho").get_json()) == 1
    assert cliente.get("/resumen").get_json()[0]["puntos"] == 3

    assert cliente.delete(f"/tareas/{tarea['id']}").status_code == 204
    assert cliente.get(f"/tareas/{tarea['id']}").status_code == 404


@pytest.mark.parametrize(
    "cuerpo",
    [{}, {"titulo": ""}, {"titulo": "x", "estado": "otro"}, {"titulo": "x", "puntos": -1}],
)
def test_validaciones(cliente, cuerpo):
    assert cliente.post("/tareas", json=cuerpo).status_code == 400
