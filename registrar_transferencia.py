"""Escribe la evidencia del ensayo en una copia aislada."""

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

from transferencia import OBSERVACIONES, PASOS, interpretar


RUTA = Path("docs/prueba_transferencia.md")


def huella():
    datos = json.dumps({"pasos": PASOS, "observaciones": OBSERVACIONES}, ensure_ascii=False)
    return hashlib.sha256(datos.encode("utf-8")).hexdigest()


def generar(evidencia):
    resultados = interpretar(evidencia)
    salida = [
        "# Prueba de transferencia", "",
        "Modalidad: ensayo técnico desde un clon local separado.", "",
        f"Fecha: {datetime.now().astimezone().date().isoformat()}", "",
        f"Huella SHA-256: `{huella()}`", "",
        "| Paso | Acción | Evidencia esperada | Resultado |",
        "| --- | --- | --- | --- |",
    ]
    for id_, accion, esperado, _ in PASOS:
        salida.append(f"| {id_} | {accion} | {esperado} | {'PASA' if resultados[id_] else 'FALLA'} |")
    salida += ["", "## Observaciones", "", "| Paso | Tema | Causa | Resolución |",
               "| --- | --- | --- | --- |"]
    salida += ["| " + " | ".join(fila) + " |" for fila in OBSERVACIONES]
    salida += [
        "", "Se ejecutaron las pruebas desde el clon con el entorno de desarrollo disponible. "
        "Durante la construcción se usaron las dependencias fijadas desde una caché local. "
        "La observación sobre paráfrasis se comprobó por separado con su prueba parcial.",
    ]
    return "\n".join(salida) + "\n", all(resultados.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidencia", type=Path, help="Salida del ensayo en frío")
    args = parser.parse_args()
    texto, pasa = generar(args.evidencia.read_text(encoding="utf-8-sig"))
    RUTA.write_text(texto, encoding="utf-8")
    print(f"Registro escrito en {RUTA}.")
    raise SystemExit(0 if pasa else 1)
