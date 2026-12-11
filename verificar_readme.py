"""Comprueba la documentación técnica del laboratorio."""

import re
import subprocess
import sys
from pathlib import Path

from buscar_secretos import PATRON
from verificar_stack import informar


OBLIGATORIAS = (
    "requisitos", "instalación", "configuración", "cómo arrancar", "cómo comprobar",
    "pruebas", "decisiones técnicas", "limitaciones conocidas", "estructura", "problemas frecuentes",
)


def secciones_faltantes(texto):
    titulos = [s.casefold() for s in re.findall(r"(?m)^## (.+)$", texto)]
    return [nombre for nombre in OBLIGATORIAS if not any(t.startswith(nombre) for t in titulos)]


def rutas_documentadas(texto):
    return set(re.findall(r"(?m)`((?:servicio|interfaz|docs)/[\w/.-]+\.(?:py|md|html))`", texto))


def variables_documentadas(texto, variables):
    return all(re.search(rf"`{variable}` \((?:secreto|configuración)\)", texto) for variable in variables)


def verificar():
    texto = Path("README.md").read_text(encoding="utf-8")
    ejemplo = Path(".env.example").read_text(encoding="utf-8")
    variables = set(re.findall(r"(?m)^([A-Z][A-Z_0-9]*)=", ejemplo)) | {"API_URL"}
    comandos = set(re.findall(r"(?m)^python -B ([a-z_]+\.py)\b", texto))
    rutas = rutas_documentadas(texto)
    version = re.search(r"(?m)^FROM python:(\d+\.\d+\.\d+)", Path("Dockerfile").read_text())
    pruebas = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q"], check=False)
    return [
        ("Secciones técnicas completas", not secciones_faltantes(texto)),
        ("Variables documentadas con su tipo", variables_documentadas(texto, variables)),
        ("Comandos apuntan a archivos existentes", bool(comandos) and all(Path(c).is_file() for c in comandos)),
        ("Rutas a archivos existentes", bool(rutas) and all(Path(r).is_file() for r in rutas)),
        ("Puertos de ambos servicios documentados", all(f"127.0.0.1:{p}" in texto for p in (8000, 8080))),
        ("README sin patrones de credenciales", not PATRON.search(texto)),
        ("La versión de Python de Docker figura en el README", bool(version) and version.group(1) in texto),
        ("Comando de pruebas aprobado", "python -B -m pytest -q" in texto and pruebas.returncode == 0),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("README", verificar()))
