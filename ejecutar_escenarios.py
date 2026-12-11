"""Ejecuta los escenarios contra la API o la interfaz del laboratorio."""

import argparse
import json
import time

import httpx2

from escenarios import ESCENARIOS


def correr(url="http://127.0.0.1:8080", ruta="/preguntar", escenarios=ESCENARIOS):
    resultados = []
    with httpx2.Client(base_url=url, timeout=8, trust_env=False) as cliente:
        for escenario in escenarios:
            inicio = time.perf_counter()
            respuesta = cliente.post(ruta, json=escenario["cuerpo"])
            cuerpo = respuesta.json()
            motivos = []
            if respuesta.status_code != escenario["http"]:
                motivos.append("estado HTTP inesperado")
            if escenario["http"] == 200:
                if cuerpo.get("estado") != escenario["estado"]:
                    motivos.append("estado de consulta inesperado")
                if not all(t in cuerpo.get("respuesta", "") for t in escenario["textos"]):
                    motivos.append("falta un dato de la respuesta esperada")
                if cuerpo.get("fuentes") != escenario["fuentes"]:
                    motivos.append("fuentes inesperadas")
                if not cuerpo.get("trace_id"):
                    motivos.append("falta el identificador de consulta")
            resultados.append({
                "id": escenario["id"], "categoria": escenario["categoria"],
                "http": respuesta.status_code, "estado": cuerpo.get("estado"),
                "respuesta": cuerpo.get("respuesta"), "fuentes": cuerpo.get("fuentes"),
                "motivos": motivos, "ms": round((time.perf_counter() - inicio) * 1000, 2),
            })
    return resultados


def firma(resultados):
    return [{k: v for k, v in fila.items() if k != "ms"} for fila in resultados]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8080")
    parser.add_argument("--ruta", default="/preguntar")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    resultados = correr(args.url, args.ruta)
    total = sum(not fila["motivos"] for fila in resultados)
    if args.json:
        print(json.dumps(resultados, ensure_ascii=False))
    else:
        for fila in resultados:
            estado = "FALLA" if fila["motivos"] else "PASA"
            print(f"{estado} {fila['id']} | HTTP {fila['http']} | {fila['ms']:.2f} ms")
        print(f"{total} de {len(resultados)} escenarios cumplidos")
    return 0 if total == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
