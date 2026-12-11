from uuid import uuid4

from servicio.cadena import ejecutar
from servicio.esquemas import RespuestaConsulta


def responder(pregunta: str) -> RespuestaConsulta:
    """Aplica la cadena de consulta simulada del laboratorio."""
    estado, respuesta, fuentes = ejecutar(pregunta)
    return RespuestaConsulta(
        estado=estado,
        respuesta=respuesta,
        fuentes=fuentes,
        trace_id=f"trace-{uuid4().hex}",
    )
