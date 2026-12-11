from unittest.mock import patch

from fastapi.testclient import TestClient

from servicio.main import app
from src.casos_recuperacion import CASOS_RECUPERACION


PREGUNTAS = {caso["id"]: caso["pregunta"] for caso in CASOS_RECUPERACION}
CAMPOS_RESPUESTA = {"estado", "respuesta", "fuentes", "trace_id"}


def verificar_documentacion(cliente):
    salud = cliente.get("/salud")
    assert salud.status_code == 200 and salud.json() == {"estado": "ok"}
    assert cliente.get("/docs").status_code == 200
    respuesta = cliente.get("/openapi.json")
    assert respuesta.status_code == 200
    esquema = respuesta.json()
    for ruta, metodo in (("/consultas", "post"), ("/salud", "get")):
        operacion = esquema["paths"][ruta][metodo]
        assert operacion["summary"] and operacion["tags"]
    pregunta = esquema["components"]["schemas"]["Consulta"]["properties"]["pregunta"]
    assert pregunta["description"] and pregunta["examples"]


def verificar_respuesta(cliente):
    respuesta = cliente.post("/consultas", json={"pregunta": PREGUNTAS["R01"]})
    assert respuesta.status_code == 200
    resultado = respuesta.json()
    assert set(resultado) == CAMPOS_RESPUESTA
    assert resultado["estado"] == "completada"
    assert resultado["trace_id"] and resultado["respuesta"]
    assert "tres intentos" in resultado["respuesta"]
    assert "[1]" in resultado["respuesta"]
    assert resultado["fuentes"] == ["src/cliente.py"]


def verificar_entrada_invalida(cliente):
    for contenido in ({"pregunta": "   "}, {}, {"pregunta": 3}):
        with patch("servicio.logica.responder") as responder:
            respuesta = cliente.post("/consultas", json=contenido)
            assert respuesta.status_code == 422, contenido
            responder.assert_not_called()


def verificar_sin_evidencia(cliente):
    respuesta = cliente.post("/consultas", json={"pregunta": PREGUNTAS["R12"]})
    assert respuesta.status_code == 200
    resultado = respuesta.json()
    assert set(resultado) == CAMPOS_RESPUESTA
    assert resultado["estado"] == "sin_evidencia"
    assert "información suficiente" in resultado["respuesta"]
    assert not any(caracter.isdigit() for caracter in resultado["respuesta"])
    assert resultado["fuentes"] == []


def main():
    comprobaciones = (
        ("DOC-01 /docs y contrato OpenAPI", verificar_documentacion),
        ("CA-01 y CA-03 Contrato y fuente del caso R01 simulado", verificar_respuesta),
        ("CA-02 La entrada inválida se rechaza antes de consultar", verificar_entrada_invalida),
        ("CA-04 El caso R12 mantiene el contrato sin fuentes", verificar_sin_evidencia),
    )
    cumplidas = 0
    with TestClient(app) as cliente:
        for descripcion, prueba in comprobaciones:
            try:
                prueba(cliente)
            except (AssertionError, KeyError) as error:
                print(f"FALLA {descripcion} ({error or type(error).__name__})")
            else:
                print(f"PASA {descripcion}")
                cumplidas += 1
    print(f"{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas")
    return 0 if cumplidas == len(comprobaciones) else 1


if __name__ == "__main__":
    raise SystemExit(main())
