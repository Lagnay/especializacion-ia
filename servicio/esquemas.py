from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints


class Consulta(BaseModel):
    pregunta: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=500),
    ] = Field(
        description="Pregunta sobre el funcionamiento del laboratorio.",
        examples=["¿Cuántos intentos permite el cliente REST por consulta?"],
    )


class RespuestaConsulta(BaseModel):
    estado: Literal["completada", "sin_evidencia"] = Field(
        description="Resultado de la consulta.",
    )
    respuesta: str = Field(description="Texto que se muestra a la persona.")
    fuentes: list[str] = Field(
        description="Rutas de los archivos que respaldan la respuesta.",
    )
    trace_id: str = Field(description="Identificador único de la consulta.")


class Salud(BaseModel):
    estado: Literal["ok"] = Field(description="La API responde.")


class ErrorServicio(BaseModel):
    codigo: str = Field(description="Código del error que puede usar el cliente.")
    mensaje: str = Field(description="Descripción del error para la persona.")
