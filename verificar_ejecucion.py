"""Comprueba la ejecución de extremo a extremo y su bitácora."""

import argparse
import re
from pathlib import Path

import httpx2

from escenarios import ESCENARIOS
from ejecutar_escenarios import correr, firma
from verificar_stack import informar


def verificar(api, interfaz):
    ids = {e["id"] for e in ESCENARIOS}
    categorias = {e["categoria"] for e in ESCENARIOS}
    tabla = Path("docs/bitacora_ajustes.md").read_text(encoding="utf-8")
    filas = [linea.split("|")[1:-1] for linea in tabla.splitlines() if re.match(r"^\| \d+ ", linea)]
    conservadas = [fila for fila in filas if len(fila) == 7 and fila[6].strip() == "conservar"]
    with httpx2.Client(timeout=5, trust_env=False) as cliente:
        salud = all(cliente.get(url + "/salud").status_code == 200 for url in (api, interfaz))
    primera, segunda = correr(interfaz), correr(interfaz)
    cumplidos = sum(not fila["motivos"] for fila in primera)
    corresponde = bool(conservadas) and f"{cumplidos} de {len(primera)}" in conservadas[-1][5]
    return [
        ("Escenarios completos", len(ids) == len(ESCENARIOS) >= 10 and len(categorias) >= 4
         and {"fuera de alcance", "error esperado", "control"} <= categorias),
        ("Dos iteraciones documentadas", len(filas) >= 2 and bool(conservadas)
         and all(len(fila) == 7 and all(celda.strip() for celda in fila) for fila in filas)),
        ("API e interfaz responden", salud),
        (f"{cumplidos} de {len(ESCENARIOS)} escenarios cumplen", cumplidos == len(ESCENARIOS)),
        ("Corridas repetibles y coherentes con la bitácora", firma(primera) == firma(segunda) and corresponde),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api", default="http://127.0.0.1:8000")
    parser.add_argument("--interfaz", default="http://127.0.0.1:8080")
    args = parser.parse_args()
    try:
        return informar("EJE", verificar(args.api, args.interfaz))
    except (OSError, ValueError, httpx2.HTTPError) as error:
        parser.exit(1, f"No se completó la comprobación: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
