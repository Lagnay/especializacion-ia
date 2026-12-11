"""Prueba el código versionado en un clon temporal."""

import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def probar(origen, docker, archivos=(), compilar=True):
    with TemporaryDirectory(prefix="laboratorio-clon-") as carpeta:
        copia = Path(carpeta) / "repositorio"
        subprocess.run(["git", "clone", "--quiet", "--no-hardlinks", origen, str(copia)], check=True)
        if any((copia / nombre).exists() for nombre in (".env", ".venv", "venv", "vectorstore", "checkpoints")):
            raise ValueError("El clon contiene archivos de configuración o estado local.")
        print("Clon temporal sin credenciales ni estado local.", flush=True)
        subprocess.run([sys.executable, "-B", "verificar_readme.py"], cwd=copia, check=True)
        comando = [sys.executable, "-B", "verificar_stack.py", "--docker", docker]
        for archivo in archivos:
            comando.extend(("-f", archivo))
        if not compilar:
            comando.append("--sin-compilar")
        subprocess.run(comando, cwd=copia, check=True)
        print("El clon respondió por Compose y el proyecto de prueba se retiró.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origen", nargs="?", default=".")
    parser.add_argument("--docker", default="docker")
    parser.add_argument("-f", action="append", default=[], help="Archivo adicional de Compose.")
    parser.add_argument("--sin-compilar", action="store_true")
    args = parser.parse_args()
    probar(args.origen, args.docker, args.f, not args.sin_compilar)
