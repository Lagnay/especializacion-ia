"""Valida el plan y las pruebas parciales del laboratorio."""

import ast
import subprocess
import sys
from pathlib import Path

from verificar_defectos import DEFECTOS


def verificar():
    plan = Path("docs/pruebas_parciales.md").read_text(encoding="utf-8")
    componentes = [componente for componente, _, _ in DEFECTOS]
    filas = [linea.split("|")[1:-1] for linea in plan.splitlines() if linea.startswith("|")]
    filas = [fila for fila in filas if fila and fila[0].strip() in componentes]
    pruebas = [Path(f"tests/parciales/test_{componente}.py") for componente in componentes]
    arboles = [ast.parse(p.read_text(encoding="utf-8")) for p in pruebas]
    funciones = [[n.name for n in a.body if isinstance(n, ast.FunctionDef) and
                  n.name.startswith("test_")] for a in arboles]
    modulos_ajenos = {"httpx", "httpx2", "requests", "urllib", "socket", "subprocess", "os"}
    aisladas = all(
        nombre.split(".")[0] not in modulos_ajenos
        for arbol in arboles for nodo in ast.walk(arbol)
        for nombre in (
            [nodo.module or ""] if isinstance(nodo, ast.ImportFrom)
            else [alias.name for alias in nodo.names] if isinstance(nodo, ast.Import) else []
        )
    )
    suite = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", "-q", *map(str, pruebas)], check=False,
    )
    return (
        ("Plan con siete columnas y cuatro componentes", len(filas) == len(componentes)
         and all(len(fila) == 7 and all(celda.strip() for celda in fila) for fila in filas)),
        ("Al menos tres pruebas y un contrato por componente",
         all(len(fs) >= 3 and any(f.startswith("test_contrato") for f in fs) for fs in funciones)),
        ("Pruebas parciales aisladas", aisladas),
        ("Suite por componentes aprobada", suite.returncode == 0),
        ("Detección registrada para cada defecto",
         len(filas) == len(componentes) and all(fila[-1].strip() == "Sí" for fila in filas)),
    )


if __name__ == "__main__":
    resultados = verificar()
    for descripcion, pasa in resultados:
        print(f"{'PASA' if pasa else 'FALLA'} | {descripcion}")
    raise SystemExit(0 if all(pasa for _, pasa in resultados) else 1)
