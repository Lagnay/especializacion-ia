from fastapi import FastAPI

from servicio import logica
from servicio.esquemas import Consulta, RespuestaConsulta, Salud


app = FastAPI(
    title="Laboratorio de consultas RAG",
    description="Ensayo HTTP con respuestas simuladas para el Bloque 35.",
    version="0.1.0",
)


@app.get("/salud", response_model=Salud, tags=["estado"], summary="Consultar salud")
def consultar_salud() -> Salud:
    return Salud(estado="ok")


@app.post(
    "/consultas",
    response_model=RespuestaConsulta,
    tags=["consultas"],
    summary="Consultar el funcionamiento del laboratorio",
)
def consultar(consulta: Consulta) -> RespuestaConsulta:
    return logica.responder(consulta.pregunta)
