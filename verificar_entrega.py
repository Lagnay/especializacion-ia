"""Comprueba los entregables del Bloque 38."""

import argparse
import json
import re
import shlex
import subprocess

from buscar_secretos import comprobar
from verificar_dockerfile import comprobar as comprobar_dockerfile
from verificar_stack import RAIZ, ejecutar, informar


SECCIONES = (
    "Requisitos", "Configuración", "Cómo arrancar", "Cómo comprobar que funciona",
    "Cómo detener", "Problemas frecuentes",
)
ARCHIVOS = {
    "Dockerfile", ".dockerignore", ".env.example", ".gitignore", "compose.yaml",
    "interfaz/Dockerfile", "interfaz/.dockerignore", "interfaz/requirements.txt",
    "interfaz/app.py", "interfaz/index.html", "verificar_dockerfile.py",
    "buscar_secretos.py", "verificar_stack.py", "verificar_entrega.py",
    "docs/verificacion_cruzada.md",
}


def revision_valida(texto):
    resultados = dict(re.findall(r"(?m)^- VC-([1-6]) \([^)]+\): (PASA|FALLA) - .+$", texto))
    hallazgos = re.findall(
        r"(?m)^- Hallazgo \d+ \(VC-([1-6])\): .+\n"
        r"  Decisión: (?:aceptado|rechazado|aplazado) - .+$",
        texto,
    )
    return (
        "Modalidad:" in texto and "Fecha:" in texto
        and len(resultados) == 6
        and (bool(hallazgos) or "Sin hallazgos" in texto)
        and all(resultado != "FALLA" or criterio in hallazgos for criterio, resultado in resultados.items())
    )


def verificar(docker):
    compose = [*docker, "compose", "--env-file", ".env.example", "-f", "compose.yaml"]
    config = json.loads(ejecutar(compose, "config", "--format", "json").stdout)
    servicios = config["services"]
    readme = (RAIZ / "README.md").read_text(encoding="utf-8")
    secciones = dict(re.findall(r"(?ms)^## ([^\n]+)\n(.*?)(?=^## |\Z)", readme))
    ejemplo = (RAIZ / ".env.example").read_text(encoding="utf-8")
    variables = re.findall(r"(?m)^([A-Z][A-Z0-9_]*)=", ejemplo)
    puertos = {str(puerto["published"]) for servicio in servicios.values() for puerto in servicio.get("ports", [])}
    despliegue = "\n".join(secciones.get(nombre, "") for nombre in SECCIONES)
    citados = set(re.findall(r"`([\w./-]+\.(?:py|ya?ml|md|txt)|\.env\.example|Dockerfile)`", despliegue))
    faltantes = sorted(nombre for nombre in ARCHIVOS | citados if not (RAIZ / nombre).is_file())
    revision = RAIZ / "docs/verificacion_cruzada.md"
    imagenes = [s["image"] for s in servicios.values()]
    return [
        ("Composición con imágenes versionadas y dependencia de salud",
         len(servicios) >= 2 and all(re.search(r":\d", imagen) for imagen in imagenes)
         and servicios.get("interfaz", {}).get("depends_on", {}).get("api", {}).get("condition") == "service_healthy"),
        ("README con las seis secciones",
         all(nombre in secciones and secciones[nombre].strip() for nombre in SECCIONES)),
        ("Variables explicadas en el README",
         bool(variables) and all(f"`{variable}`" in secciones.get("Configuración", "") for variable in variables)),
        (f"Archivos faltantes {faltantes}" if faltantes else "Archivos de entrega y rutas citadas disponibles",
         not faltantes and all(
             pasa for ruta in (RAIZ / "Dockerfile", RAIZ / "interfaz/Dockerfile")
             for _, pasa in comprobar_dockerfile(ruta)
         )),
        ("Puertos publicados documentados",
         bool(puertos) and all(f"127.0.0.1:{puerto}" in secciones.get("Cómo arrancar", "") for puerto in puertos)),
        ("Verificación de los seis criterios registrada",
         revision.is_file() and revision_valida(revision.read_text(encoding="utf-8"))),
        ("Comprobación de secretos en archivos e imágenes",
         all(pasa for _, pasa in comprobar(docker, imagenes))),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docker", default="docker")
    args = parser.parse_args()
    try:
        return informar("ENT", verificar(shlex.split(args.docker)))
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as error:
        parser.exit(1, f"No se completó la verificación ({type(error).__name__}).\n")


if __name__ == "__main__":
    raise SystemExit(main())
