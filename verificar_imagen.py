"""Prueba la imagen del laboratorio y retira el contenedor de ensayo."""

import argparse
import shlex
import subprocess
import time

import httpx2

from cliente_externo import ejecutar_tabla


COMPROBAR_ARCHIVOS = """
from pathlib import Path
import os

excluidos = {".git", "venv", ".venv", "requirements-dev.txt", "tests"}
assert not any(
    ruta.name in excluidos or ruta.name == ".env" or ruta.name.startswith(".env.")
    for ruta in Path("/app").rglob("*")
)
assert not any(
    nombre in os.environ for nombre in ("GEMINI_API_KEY", "GOOGLE_API_KEY")
)
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("imagen", nargs="?", default="laboratorio-api:0.1")
    parser.add_argument("--docker", default="docker", help="Comando de acceso a Docker.")
    args = parser.parse_args()
    comando = shlex.split(args.docker)

    def docker(*argumentos, check=True):
        return subprocess.run(
            [*comando, *argumentos], capture_output=True, text=True, check=check,
        )

    resultados = []

    def registrar(descripcion, pasa):
        resultados.append(pasa)
        estado = "PASA" if pasa else "FALLA"
        print(f"{estado} IMG-{len(resultados)} | {descripcion}")

    contenedor = None
    try:
        docker("image", "inspect", args.imagen)
        registrar(f"Imagen {args.imagen} disponible", True)
        contenedor = docker(
            "run", "--detach", "--publish", "127.0.0.1::8000", args.imagen,
        ).stdout.strip()
        direccion = docker("port", contenedor, "8000/tcp").stdout.strip()
        url = f"http://{direccion}"

        limite = time.monotonic() + 35
        with httpx2.Client(base_url=url, timeout=2.0, trust_env=False) as cliente:
            while time.monotonic() < limite:
                try:
                    salud = cliente.get("/salud")
                    if salud.status_code == 200 and salud.json() == {"estado": "ok"}:
                        break
                except httpx2.RequestError:
                    pass
                time.sleep(0.5)
            else:
                registrar("GET /salud responde HTTP 200", False)
                return 1
        registrar("GET /salud responde HTTP 200", True)

        uid = docker("exec", contenedor, "id", "-u").stdout.strip()
        registrar(f"Proceso con UID {uid}", uid.isdecimal() and uid != "0")
        archivos = docker("exec", contenedor, "python", "-c", COMPROBAR_ARCHIVOS, check=False)
        registrar("Sin archivos sensibles ni credenciales en la configuración", archivos.returncode == 0)

        casos = ejecutar_tabla(url)
        aprobados = sum(pasa for _, _, pasa in casos)
        registrar(f"{aprobados} de {len(casos)} casos HTTP cumplidos", aprobados == len(casos))
        for caso, estado, pasa in casos:
            if not pasa:
                print(f"FALLA {caso['id']} | HTTP {estado} | esperado {caso['estado']}")

        formato = "{{if .State.Health}}{{.State.Health.Status}}{{else}}sin healthcheck{{end}}"
        limite = time.monotonic() + 35
        while True:
            estado = docker("inspect", "--format", formato, contenedor).stdout.strip()
            if estado != "starting" or time.monotonic() >= limite:
                break
            time.sleep(0.5)
        registrar(f"Docker informa {estado}", estado == "healthy")
    except (OSError, subprocess.CalledProcessError, httpx2.HTTPError) as error:
        detalle = getattr(error, "stderr", None) or str(error)
        print(f"FALLA | {detalle.strip()}")
        return 1
    finally:
        if contenedor:
            retiro = docker("rm", "--force", contenedor, check=False)
            if retiro.returncode != 0:
                print(f"No se pudo retirar el contenedor {contenedor}.")
                resultados.append(False)
    print(f"{sum(resultados)} de 6 comprobaciones cumplidas")
    return 0 if len(resultados) == 6 and all(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
