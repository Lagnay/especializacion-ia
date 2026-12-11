import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from servicio.esquemas import ErrorServicio


ERRORES = {
    404: ("RUTA_NO_ENCONTRADA", "La ruta solicitada no existe."),
    405: ("METODO_NO_PERMITIDO", "El método HTTP no está permitido en esta ruta."),
    422: ("ENTRADA_INVALIDA", "La entrada no cumple el contrato del servicio."),
    500: ("ERROR_INTERNO", "No se pudo completar la solicitud."),
}


def documentar_errores(*estados: int) -> dict[int, dict]:
    return {
        estado: {"model": ErrorServicio, "description": ERRORES[estado][1]}
        for estado in estados
    }


def respuesta_error(estado: int, headers=None) -> JSONResponse:
    codigo, mensaje = ERRORES.get(estado, ("ERROR_HTTP", "La solicitud falló."))
    error = ErrorServicio(codigo=codigo, mensaje=mensaje)
    return JSONResponse(error.model_dump(), status_code=estado, headers=headers)


async def error_http(_: Request, error: HTTPException) -> JSONResponse:
    return respuesta_error(error.status_code, headers=error.headers)


async def error_validacion(_: Request, __: RequestValidationError) -> JSONResponse:
    return respuesta_error(422)


async def error_interno(_: Request, error: Exception) -> JSONResponse:
    logging.getLogger(__name__).error("Fallo interno: %s", type(error).__name__)
    return respuesta_error(500)


def registrar(app: FastAPI) -> None:
    app.add_exception_handler(HTTPException, error_http)
    app.add_exception_handler(RequestValidationError, error_validacion)
    app.add_exception_handler(Exception, error_interno)
