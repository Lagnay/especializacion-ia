import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import ProxyHandler, Request, build_opener

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field


app = FastAPI(title="Interfaz del laboratorio")
API_URL = os.getenv("API_URL", "http://api:8000").rstrip("/")
PAGINA = Path(__file__).with_name("index.html")
cliente = build_opener(ProxyHandler({}))


class Consulta(BaseModel):
    pregunta: str = Field(min_length=1, max_length=500)


@app.get("/", include_in_schema=False)
def inicio():
    return FileResponse(PAGINA, media_type="text/html")


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.post("/preguntar")
def preguntar(consulta: Consulta):
    solicitud = Request(
        f"{API_URL}/consultas",
        data=consulta.model_dump_json().encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with cliente.open(solicitud, timeout=5) as respuesta:
            return JSONResponse(json.load(respuesta))
    except HTTPError as error:
        error.close()
        if error.code == 422:
            return JSONResponse(
                {"codigo": "ENTRADA_INVALIDA", "mensaje": "Ingresa una pregunta válida."},
                status_code=422,
            )
    except (URLError, TimeoutError, ValueError):
        pass
    return JSONResponse(
        {"codigo": "API_NO_DISPONIBLE", "mensaje": "La API no está disponible."},
        status_code=502,
    )
