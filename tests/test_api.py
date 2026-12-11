import json

import pytest
from fastapi.testclient import TestClient

from casos import CASOS, ejecutar_caso
from servicio.main import app


@pytest.fixture
def cliente():
    with TestClient(app) as conexion:
        yield conexion


@pytest.mark.parametrize("caso", CASOS, ids=[caso["id"] for caso in CASOS])
def test_caso_api(cliente, caso):
    correcto, estado, cuerpo = ejecutar_caso(cliente, caso)
    assert correcto, f"{caso['id']}: se esperaba {caso['estado']}, llegó {estado}: {cuerpo}"
    if caso["id"].startswith("I-"):
        datos = json.loads(cuerpo)
        assert set(datos) == {"codigo", "mensaje"}
        assert datos["codigo"] == caso["contiene"]
        assert datos["mensaje"]


def test_openapi_documenta_el_error_validacion(cliente):
    especificacion = cliente.get("/openapi.json").json()
    respuestas = especificacion["paths"]["/consultas"]["post"]["responses"]
    for estado in ("404", "405", "422", "500"):
        error = respuestas[estado]["content"]["application/json"]["schema"]
        assert error["$ref"] == "#/components/schemas/ErrorServicio"


def test_error_interno_no_envia_detalles(monkeypatch):
    def fallar(_):
        raise RuntimeError("detalle de prueba")

    monkeypatch.setattr("servicio.logica.responder", fallar)
    with TestClient(app, raise_server_exceptions=False) as cliente:
        respuesta = cliente.post("/consultas", json={"pregunta": "Consulta de prueba"})
    assert respuesta.status_code == 500
    assert respuesta.json() == {
        "codigo": "ERROR_INTERNO",
        "mensaje": "No se pudo completar la solicitud.",
    }
