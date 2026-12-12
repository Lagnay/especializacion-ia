from fastapi import FastAPI

from servicio import logica
from servicio.errores import documentar_errores, registrar
from servicio.esquemas import Consulta, RespuestaConsulta, Salud


app = FastAPI(
    title="Laboratorio de consultas RAG",
    description="Consultas del laboratorio con un catálogo de evidencias y generación simulada.",
    version="0.1.0",
)
registrar(app)


@app.get(
    "/salud",
    response_model=Salud,
    tags=["estado"],
    summary="Consultar salud",
    responses=documentar_errores(404, 405, 500),
)
def consultar_salud() -> Salud:
    return Salud(estado="ok")


@app.post(
    "/consultas",
    response_model=RespuestaConsulta,
    tags=["consultas"],
    summary="Consultar el funcionamiento del laboratorio",
    responses=documentar_errores(404, 405, 422, 500),
)
def consultar(consulta: Consulta) -> RespuestaConsulta:
    return logica.responder(consulta.pregunta)
