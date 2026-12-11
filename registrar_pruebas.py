import argparse
from datetime import datetime, timezone
from pathlib import Path

import httpx2

from casos import CASOS
from cliente_externo import URL_LOCAL, ejecutar_tabla


RUTA = Path(__file__).resolve().parent / "docs/registro_pruebas.md"


def verificar_cobertura():
    validos = [caso for caso in CASOS if caso["id"].startswith("V-")]
    invalidos = [caso for caso in CASOS if caso["id"].startswith("I-")]
    if len(validos) < 3 or len(invalidos) < 5:
        raise ValueError("Se requieren al menos 3 casos válidos y 5 inválidos.")
    estados = {caso["estado"] for caso in invalidos}
    if not {404, 405, 422} <= estados:
        raise ValueError("Los casos inválidos deben cubrir HTTP 404, 405 y 422.")


def main():
    parser = argparse.ArgumentParser(description="Genera el registro de pruebas HTTP.")
    parser.add_argument("url", nargs="?", default=URL_LOCAL)
    args = parser.parse_args()
    try:
        verificar_cobertura()
        resultados = ejecutar_tabla(args.url)
    except (ValueError, httpx2.RequestError) as error:
        parser.exit(1, f"No se pudo generar el registro: {error}\n")

    fallos = [caso["id"] for caso, _, correcto in resultados if not correcto]
    if fallos:
        parser.exit(1, f"Fallaron los casos {', '.join(fallos)}.\n")
    fecha = datetime.now(timezone.utc).date().isoformat()
    lineas = [
        "# Registro de pruebas HTTP",
        "",
        f"Fecha de ejecución (UTC): {fecha}",
        "",
        "Servicio: API FastAPI del laboratorio, con respuestas simuladas.",
        "",
        f"Resultado: {len(resultados)} de {len(resultados)} casos cumplidos.",
        "",
        "| Caso | Descripción | Petición | HTTP esperado | HTTP obtenido | Resultado |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for caso, estado, _ in resultados:
        linea = (
            f"| {caso['id']} | {caso['descripcion']} | `{caso['metodo']} {caso['ruta']}` "
            f"| {caso['estado']} | {estado} | PASA |"
        )
        lineas.append(linea)
    RUTA.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"Registro escrito: {RUTA.relative_to(RUTA.parent.parent)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
