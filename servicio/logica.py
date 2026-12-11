from uuid import uuid4

from servicio.esquemas import RespuestaConsulta
from src.casos_recuperacion import CASOS_RECUPERACION


PREGUNTA_REINTENTOS = next(
    caso["pregunta"] for caso in CASOS_RECUPERACION if caso["id"] == "R01"
)


def responder(pregunta: str) -> RespuestaConsulta:
    """Devuelve los resultados preparados del ensayo HTTP."""
    trace_id = f"trace-{uuid4().hex}"
    if pregunta == PREGUNTA_REINTENTOS:
        return RespuestaConsulta(
            estado="completada",
            respuesta="El cliente REST permite hasta tres intentos por consulta [1].",
            fuentes=["src/cliente.py"],
            trace_id=trace_id,
        )

    return RespuestaConsulta(
        estado="sin_evidencia",
        respuesta="No tengo información suficiente en el contexto disponible.",
        fuentes=[],
        trace_id=trace_id,
    )
