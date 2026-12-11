import argparse

import httpx2

from casos import CASOS, ejecutar_caso


URL_LOCAL = "http://127.0.0.1:8000"


def ejecutar_tabla(url):
    resultados = []
    with httpx2.Client(base_url=url, timeout=5.0, trust_env=False) as cliente:
        for caso in CASOS:
            correcto, estado, _ = ejecutar_caso(cliente, caso)
            resultados.append((caso, estado, correcto))
    return resultados


def main():
    parser = argparse.ArgumentParser(description="Prueba la API mediante HTTP.")
    parser.add_argument("url", nargs="?", default=URL_LOCAL)
    args = parser.parse_args()
    try:
        resultados = ejecutar_tabla(args.url)
    except httpx2.RequestError as error:
        parser.exit(1, f"No se pudo consultar la API: {error}\n")
    for caso, estado, correcto in resultados:
        resultado = "PASA" if correcto else "FALLA"
        print(f"{resultado} {caso['id']} | HTTP {estado} | {caso['descripcion']}")
    cumplidos = sum(correcto for _, _, correcto in resultados)
    print(f"{cumplidos} de {len(resultados)} casos cumplidos")
    return 0 if cumplidos == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
