"""Comprueba las reglas del Bloque 37 antes de construir la imagen."""

import argparse
import re
from pathlib import Path


def comprobar(ruta: Path) -> list[tuple[str, bool]]:
    texto = re.sub(r"\\\r?\n\s*", " ", ruta.read_text(encoding="utf-8"))
    instrucciones = [
        (clave.upper(), valor)
        for clave, valor in re.findall(r"(?m)^\s*([A-Za-z]+)[ \t]+(.+)$", texto)
    ]
    bases = [valor for clave, valor in instrucciones if clave == "FROM"]
    copias = [(i, valor) for i, (clave, valor) in enumerate(instrucciones) if clave == "COPY"]
    instalaciones = [
        i for i, (clave, valor) in enumerate(instrucciones)
        if clave == "RUN" and "pip install" in valor and "requirements.txt" in valor
    ]
    usuarios = [valor for clave, valor in instrucciones if clave == "USER"]
    arranques = [valor for clave, valor in instrucciones if clave == "CMD"]
    variables = (valor for clave, valor in instrucciones if clave in {"ENV", "ARG"})
    archivo_ignore = ruta.with_name(".dockerignore")
    ignorados = set(archivo_ignore.read_text(encoding="utf-8").splitlines()) if archivo_ignore.is_file() else set()

    return [
        ("Imagen base con versión fija", bool(bases) and all(
            re.match(r"python:\d+\.\d+(?:\.\d+)?(?:[-@\s]|$)", base) is not None
            for base in bases
        )),
        ("Dependencias antes del código", bool(instalaciones) and len(copias) > 1
         and copias[0][1].startswith("requirements.txt ")
         and copias[0][0] < instalaciones[0] < copias[1][0]),
        ("Uvicorn escucha en 0.0.0.0", bool(arranques)
         and all(valor in arranques[-1] for valor in ("uvicorn", "--host", "0.0.0.0"))),
        ("Usuario sin privilegios", bool(usuarios)
         and usuarios[-1].split(":")[0].strip() not in {"root", "0"}),
        ("Sin variables de credenciales", not any(
            re.search(r"(?i)(?:^|\s)[^=\s]*(?:key|token|password|secret)[^=\s]*(?:=|\s|$)", valor)
            for valor in variables
        )),
        (".dockerignore excluye secretos, Git y entornos virtuales",
         {".env", ".git", "venv", ".venv"} <= ignorados),
        ("Healthcheck consulta /salud", any(
            clave == "HEALTHCHECK" and "/salud" in valor
            for clave, valor in instrucciones
        )),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dockerfile", nargs="?", type=Path, default=Path("Dockerfile"))
    args = parser.parse_args()
    try:
        resultados = comprobar(args.dockerfile)
    except OSError as error:
        parser.exit(1, f"No se pudo leer el Dockerfile: {error}\n")
    for i, (descripcion, pasa) in enumerate(resultados, 1):
        print(f"{'PASA' if pasa else 'FALLA'} DF-{i} | {descripcion}")
    aprobadas = sum(pasa for _, pasa in resultados)
    print(f"{aprobadas} de {len(resultados)} reglas cumplidas")
    return 0 if aprobadas == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
