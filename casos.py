from src.casos_recuperacion import CASOS_RECUPERACION


PREGUNTAS = {caso["id"]: caso["pregunta"] for caso in CASOS_RECUPERACION}

CASOS = [
    {
        "id": "V-01",
        "descripcion": "API disponible",
        "metodo": "GET",
        "ruta": "/salud",
        "estado": 200,
        "contiene": "ok",
    },
    {
        "id": "V-02",
        "descripcion": "R01 devuelve el dato y su fuente de ensayo",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": PREGUNTAS["R01"]},
        "estado": 200,
        "contiene": "src/cliente.py",
    },
    {
        "id": "V-03",
        "descripcion": "R12 devuelve una abstención",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": PREGUNTAS["R12"]},
        "estado": 200,
        "contiene": "sin_evidencia",
    },
    {
        "id": "I-01",
        "descripcion": "Falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {},
        "estado": 422,
        "contiene": "ENTRADA_INVALIDA",
    },
    {
        "id": "I-02",
        "descripcion": "Pregunta de solo espacios",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "   "},
        "estado": 422,
        "contiene": "ENTRADA_INVALIDA",
    },
    {
        "id": "I-03",
        "descripcion": "Pregunta numérica",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": 123},
        "estado": 422,
        "contiene": "ENTRADA_INVALIDA",
    },
    {
        "id": "I-04",
        "descripcion": "Pregunta de 501 caracteres",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "a" * 501},
        "estado": 422,
        "contiene": "ENTRADA_INVALIDA",
    },
    {
        "id": "I-05",
        "descripcion": "JSON incompleto",
        "metodo": "POST",
        "ruta": "/consultas",
        "contenido": '{"pregunta":',
        "estado": 422,
        "contiene": "ENTRADA_INVALIDA",
    },
    {
        "id": "I-06",
        "descripcion": "Método GET en la ruta de consulta",
        "metodo": "GET",
        "ruta": "/consultas",
        "estado": 405,
        "contiene": "METODO_NO_PERMITIDO",
    },
    {
        "id": "I-07",
        "descripcion": "Ruta inexistente",
        "metodo": "GET",
        "ruta": "/ruta-inexistente",
        "estado": 404,
        "contiene": "RUTA_NO_ENCONTRADA",
    },
]


def ejecutar_caso(cliente, caso):
    if "contenido" in caso:
        respuesta = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    elif "json" in caso:
        respuesta = cliente.request(caso["metodo"], caso["ruta"], json=caso["json"])
    else:
        respuesta = cliente.request(caso["metodo"], caso["ruta"])
    correcto = (
        respuesta.status_code == caso["estado"]
        and caso["contiene"] in respuesta.text
    )
    return correcto, respuesta.status_code, respuesta.text
