"""Levanta, prueba y retira una composición aislada del laboratorio."""

import argparse
import json
import shlex
import subprocess
from pathlib import Path
from uuid import uuid4

import httpx2

from casos import PREGUNTAS
from cliente_externo import ejecutar_tabla


RAIZ = Path(__file__).resolve().parent


def ejecutar(comando, *argumentos, check=True):
    return subprocess.run(
        [*comando, *argumentos], cwd=RAIZ, capture_output=True,
        encoding="utf-8", errors="replace", check=check,
    )


def informar(prefijo, resultados):
    for i, (descripcion, pasa) in enumerate(resultados, 1):
        print(f"{'PASA' if pasa else 'FALLA'} {prefijo}-{i} | {descripcion}")
    total = sum(pasa for _, pasa in resultados)
    print(f"{total} de {len(resultados)} comprobaciones cumplidas")
    return 0 if all(pasa for _, pasa in resultados) else 1


def verificar(docker, archivos, compilar):
    proyecto = f"laboratorio-b38-prueba-{uuid4().hex[:8]}"
    compose = [*docker, "compose", "-p", proyecto, "--env-file", ".env.example"]
    for archivo in archivos:
        compose.extend(("-f", archivo))

    resultados = []
    arrancado = False
    try:
        config = json.loads(ejecutar(compose, "config", "--format", "json").stdout)
        servicios = config["services"]
        origenes = {}
        for nombre in ("api", "interfaz"):
            puerto = servicios[nombre]["ports"][0]["published"]
            origenes[nombre] = f"http://127.0.0.1:{puerto}"
        resultados.append(("Compose valida los dos servicios", True))

        arrancado = True
        modo = "--build" if compilar else "--no-build"
        ejecutar(compose, "up", "-d", modo, "--wait", "--wait-timeout", "120")
        resultados.append(("Arranque con Docker Compose", True))

        sanos = {}
        for nombre in servicios:
            identificador = ejecutar(compose, "ps", "-q", nombre).stdout.strip()
            estado = ejecutar(docker, "inspect", "--format", "{{.State.Health.Status}}", identificador)
            sanos[nombre] = estado.stdout.strip()
        resultados.append((f"Salud de los servicios {sanos}", all(e == "healthy" for e in sanos.values())))

        with httpx2.Client(timeout=8.0, trust_env=False) as cliente:
            salud = cliente.get(origenes["api"] + "/salud")
            resultados.append(("GET /salud responde en el puerto de la API",
                               salud.status_code == 200 and salud.json() == {"estado": "ok"}))
            pagina = cliente.get(origenes["interfaz"] + "/")
            cuerpo = {"pregunta": PREGUNTAS["R01"]}
            directa = cliente.post(origenes["api"] + "/consultas", json=cuerpo)
            mediante_interfaz = cliente.post(origenes["interfaz"] + "/preguntar", json=cuerpo)
            comunica = (
                pagina.status_code == 200
                and directa.status_code == mediante_interfaz.status_code == 200
                and directa.json()["respuesta"] == mediante_interfaz.json()["respuesta"]
                and mediante_interfaz.json()["fuentes"] == directa.json()["fuentes"] == ["src/cliente.py"]
            )
            resultados.append(("La interfaz devuelve la respuesta y fuente de la API", comunica))

        casos = ejecutar_tabla(origenes["api"])
        aprobadas = sum(pasa for _, _, pasa in casos)
        resultados.append((f"{aprobadas} de {len(casos)} casos HTTP", aprobadas == len(casos)))
    except (OSError, subprocess.CalledProcessError, httpx2.HTTPError, ValueError, KeyError, IndexError) as error:
        detalle = getattr(error, "stderr", None) or str(error)
        resultados.append((detalle.strip(), False))
    finally:
        if arrancado:
            baja = ejecutar(compose, "down", "--remove-orphans", check=False)
            filtro = f"label=com.docker.compose.project={proyecto}"
            contenedores = ejecutar(docker, "ps", "-aq", "--filter", filtro, check=False)
            redes = ejecutar(docker, "network", "ls", "-q", "--filter", filtro, check=False)
            limpio = (
                baja.returncode == contenedores.returncode == redes.returncode == 0
                and not contenedores.stdout.strip() and not redes.stdout.strip()
            )
            resultados.append(("Apagado sin contenedores ni redes del proyecto de prueba", limpio))
    return informar("STK", resultados)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docker", default="docker")
    parser.add_argument("-f", "--archivo", action="append", help="Archivo Compose; se puede repetir.")
    parser.add_argument("--sin-compilar", action="store_true", help="Usa imágenes ya construidas.")
    args = parser.parse_args()
    return verificar(shlex.split(args.docker), args.archivo or ["compose.yaml"], not args.sin_compilar)


if __name__ == "__main__":
    raise SystemExit(main())
