"""Ejecuta y registra la matriz de pruebas por HTTP."""

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

from ejecutar_escenarios import correr
from matriz_pruebas import MATRIZ


RUTA = Path("docs/matriz_pruebas.md")


def huella():
    contenido = json.dumps(MATRIZ, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(contenido.encode("utf-8")).hexdigest()


def generar(resultados):
    if [r["id"] for r in resultados] != [e["id"] for _, _, _, e in MATRIZ]:
        raise ValueError("Los resultados no corresponden con la matriz.")
    salida = [
        "# Matriz de pruebas", "", f"Fecha: {datetime.now().astimezone().date().isoformat()}",
        f"Huella SHA-256: `{huella()}`", "",
        "| Caso | Requisito | Tipo | Escenario | HTTP esperado | HTTP obtenido | Resultado | Hallazgo |",
        "| --- | --- | --- | --- | ---: | ---: | --- | --- |",
    ]
    for (requisitos, tipo, descripcion, escenario), fila in zip(MATRIZ, resultados, strict=True):
        hallazgos = ", ".join(fila["motivos"])
        estado = "FALLA" if hallazgos else "PASA"
        salida.append(f"| {fila['id']} | {', '.join(requisitos)} | {tipo} | {descripcion} | "
                      f"{escenario['http']} | {fila['http']} | {estado} | {hallazgos or '—'} |")
    salida.extend(("", "El caso de RF-03 verifica la comunicación de los contenedores. "
                   "La persistencia del índice y la aprobación pertenecen al flujo RAG del módulo anterior."))
    return "\n".join(salida) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8080")
    args = parser.parse_args()
    resultados = correr(args.url, escenarios=[e for _, _, _, e in MATRIZ])
    RUTA.write_text(generar(resultados), encoding="utf-8")
    aprobados = sum(not fila["motivos"] for fila in resultados)
    print(f"{aprobados} de {len(resultados)} casos. Registro escrito en {RUTA}.")
    raise SystemExit(0 if aprobados == len(resultados) else 1)
