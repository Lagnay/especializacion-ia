"""Genera la referencia HTTP a partir de OpenAPI y ejemplos ejecutados."""

import argparse
import json
from pathlib import Path

from fastapi.testclient import TestClient

from ejemplos_api import EJEMPLOS
from servicio.main import app


RUTA = Path("docs/api.md")


def generar():
    esquema = app.openapi()
    salida = ["# Referencia de la API", "", "Base local: `http://127.0.0.1:8000`.", ""]
    for ruta, metodos in esquema["paths"].items():
        for metodo, operacion in metodos.items():
            salida.extend([f"## {metodo.upper()} {ruta}", "", operacion["summary"], "",
                           "Estados documentados: " + ", ".join(operacion["responses"]) + ".", ""])
    salida.extend(["## Ejemplos comprobados", ""])
    with TestClient(app) as cliente:
        for metodo, ruta, entrada, esperado in EJEMPLOS:
            respuesta = cliente.request(metodo, ruta, json=entrada) if entrada is not None else cliente.request(metodo, ruta)
            if respuesta.status_code != esperado:
                raise ValueError(f"{metodo} {ruta} devolvió HTTP {respuesta.status_code}, se esperaba {esperado}.")
            cuerpo = respuesta.json()
            if "trace_id" in cuerpo:
                cuerpo["trace_id"] = "trace-ejemplo"
            salida.extend([f"### {metodo} {ruta} · HTTP {esperado}", ""])
            if entrada is not None:
                salida.extend(["Solicitud", "", "```json", json.dumps(entrada, ensure_ascii=False, indent=2), "```", ""])
            salida.extend(["Respuesta", "", "```json", json.dumps(cuerpo, ensure_ascii=False, indent=2), "```", ""])
    return "\n".join(salida)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verificar", action="store_true")
    args = parser.parse_args()
    documento = generar()
    if args.verificar:
        if RUTA.read_text(encoding="utf-8") != documento:
            parser.exit(1, "La referencia de la API está desactualizada.\n")
        print("La referencia coincide con OpenAPI y los ejemplos.")
    else:
        RUTA.write_text(documento, encoding="utf-8")
        print(f"Referencia generada en {RUTA}.")
