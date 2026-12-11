"""Registra una corrida por la interfaz con el código versionado."""

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from ejecutar_escenarios import correr


INICIO = "<!-- AUTO:INICIO -->"
FIN = "<!-- AUTO:FIN -->"
RUTA = Path("docs/registro_ejecucion.md")
ALCANCE = ("servicio", "interfaz", "src/casos_recuperacion.py", "Dockerfile",
           "compose.yaml", "requirements.txt", "escenarios.py", "ejecutar_escenarios.py")
NOTAS = """
## Qué se observó

La consulta compuesta conservó los dos datos del contexto. La pregunta fuera del catálogo devolvió información insuficiente y una lista de fuentes vacía.

## Qué no se probó

La recuperación parte de un catálogo local y la generación es simulada. Esta ejecución no mide la calidad de un proveedor remoto ni la búsqueda en el índice del módulo anterior.

## Siguiente paso

Trasladar los casos de entrada inválida, consulta sin evidencia y consulta compuesta a una matriz vinculada con los requisitos de la ficha.
"""


def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8").strip()


def registrar(url, ruta=RUTA):
    if git("status", "--porcelain", "--", *ALCANCE):
        raise ValueError("Confirma los cambios de ejecución antes de generar el registro.")
    commit = git("rev-parse", "HEAD")
    prueba = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", "-q"], capture_output=True, text=True, errors="replace",
    )
    if prueba.returncode:
        raise ValueError(prueba.stdout)
    cantidad = re.search(r"(\d+) passed", prueba.stdout)
    if cantidad is None:
        raise ValueError("No se pudo medir el resultado de pytest.")
    resultados = correr(url)
    total = sum(not fila["motivos"] for fila in resultados)
    lineas = [
        INICIO, "", f"Fecha: {datetime.now().astimezone().date().isoformat()}",
        f"Commit de ejecución: `{commit}`",
        f"Pruebas: {cantidad.group(1)} aprobadas",
        f"Escenarios: {total} de {len(resultados)}",
        "Modelo: simulado", "",
        "| Escenario | Categoría | HTTP | Resultado | Latencia HTTP (ms) |",
        "| --- | --- | ---: | --- | ---: |",
    ]
    for fila in resultados:
        estado = "FALLA" if fila["motivos"] else "PASA"
        lineas.append(f"| {fila['id']} | {fila['categoria']} | {fila['http']} | {estado} | {fila['ms']:.2f} |")
    lineas.extend(("", FIN))
    anterior = ruta.read_text(encoding="utf-8") if ruta.exists() else ""
    if anterior:
        patron = re.escape(INICIO) + r".*?" + re.escape(FIN)
        salida, cambios = re.subn(patron, lambda _: "\n".join(lineas), anterior, count=1, flags=re.S)
        if cambios != 1:
            raise ValueError("Las marcas de la zona automática no están completas.")
    else:
        salida = "# Registro de ejecución completa\n\n" + "\n".join(lineas) + "\n" + NOTAS
    ruta.write_text(salida.rstrip() + "\n", encoding="utf-8")
    print(f"{total} de {len(resultados)} escenarios. Registro escrito en {ruta}.")
    return 0 if total == len(resultados) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8080")
    args = parser.parse_args()
    raise SystemExit(registrar(args.url))
