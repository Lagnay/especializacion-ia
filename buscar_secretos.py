"""Comprueba archivos de configuración e imágenes sin mostrar posibles secretos."""

import argparse
import json
import re
import shlex
import subprocess
from pathlib import Path

from verificar_stack import RAIZ, ejecutar, informar


PATRON = re.compile(
    r"AIza[\w-]{35}|(?:ghp_|gho_|ghs_|github_pat_)[A-Za-z0-9_]{25,}"
    r"|-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"
)
VARIABLE_SECRETA = re.compile(r"(?:^|_)(?:KEY|TOKEN|PASSWORD|SECRET)(?:_|$)", re.I)


def listar_archivos(*args):
    return set(ejecutar(["git"], "ls-files", "-z", *args).stdout.rstrip("\0").split("\0")) - {""}


def buscar_en_archivos(archivos):
    coincidencias = []
    for nombre in sorted(archivos):
        ruta = RAIZ / nombre
        if ruta.is_file():
            contenido = ruta.read_text(encoding="utf-8", errors="replace")
            if PATRON.search(contenido):
                coincidencias.append(nombre)
    return coincidencias


def imagen_limpia(docker, imagen):
    inspeccion = json.loads(ejecutar(docker, "image", "inspect", imagen).stdout)[0]
    for variable in inspeccion["Config"].get("Env") or []:
        nombre, _, valor = variable.partition("=")
        if valor and (VARIABLE_SECRETA.search(nombre) or PATRON.search(valor)):
            return False
    historial = ejecutar(docker, "history", "--no-trunc", "--format", "{{.CreatedBy}}", imagen).stdout
    if PATRON.search(historial):
        return False
    codigo = (
        "from pathlib import Path; "
        "assert not any(p.name in {'.git', '.env'} or p.name.startswith('.env.') "
        "for p in Path('/app').rglob('*'))"
    )
    return ejecutar(
        docker, "run", "--rm", "--network", "none", "--entrypoint", "python",
        imagen, "-c", codigo, check=False,
    ).returncode == 0


def comprobar(docker, imagenes):
    hallazgos = buscar_en_archivos(listar_archivos("-c", "-o", "--exclude-standard"))
    ignorado = ejecutar(["git"], "check-ignore", "--no-index", "--quiet", ".env", check=False)
    versionados = listar_archivos("-c")
    claves_locales = [ruta for ruta in versionados if Path(ruta).name == ".env"]
    ejemplo = RAIZ / ".env.example"
    variables = (ejemplo.read_text(encoding="utf-8").splitlines() if ejemplo.is_file() else [])
    ejemplo_limpio = (
        "GEMINI_API_KEY=" in variables
        and not buscar_en_archivos({".env.example"})
        and all(not valor.strip() for nombre, _, valor in
                (linea.partition("=") for linea in variables if "=" in linea and not linea.startswith("#"))
                if VARIABLE_SECRETA.search(nombre))
    )
    return [
        ("Archivos revisados" if not hallazgos else f"Patrones en {', '.join(hallazgos)}", not hallazgos),
        (".env excluido por Git", ignorado.returncode == 0),
        ("Archivos .env fuera del índice de Git", not claves_locales),
        (".env.example disponible y sin valores de credenciales", ejemplo_limpio),
        ("Imágenes sin credenciales detectadas", all(imagen_limpia(docker, imagen) for imagen in imagenes)),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("imagenes", nargs="*", default=["laboratorio-api:0.2", "laboratorio-interfaz:0.1"])
    parser.add_argument("--docker", default="docker")
    args = parser.parse_args()
    try:
        return informar("SEC", comprobar(shlex.split(args.docker), args.imagenes))
    except (OSError, subprocess.CalledProcessError, ValueError, KeyError) as error:
        parser.exit(1, f"No se completó la comprobación ({type(error).__name__}).\n")


if __name__ == "__main__":
    raise SystemExit(main())
