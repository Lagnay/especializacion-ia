"""Comprueba que la evidencia del ensayo coincide con sus pasos declarados."""

import re

from registrar_transferencia import RUTA, huella
from transferencia import OBSERVACIONES, PASOS
from verificar_stack import informar


def verificar(texto):
    filas = re.findall(r"(?m)^\| (T\d+) \| .+ \| (PASA|FALLA) \|$", texto)
    ids = [p[0] for p in PASOS]
    return [
        ("Modalidad y fecha declaradas", "Modalidad:" in texto and bool(re.search(r"Fecha: \d{4}-\d\d-\d\d", texto))),
        ("Huella coincide con los datos", huella() in texto),
        ("Hay una fila por paso", [id_ for id_, _ in filas] == ids),
        ("Todos los pasos se comprobaron", len(filas) == len(PASOS) and all(e == "PASA" for _, e in filas)),
        ("Observaciones asociadas a pasos", all(o[0] in ids for o in OBSERVACIONES)),
        ("Hallazgos con causa y resolución", all("| " + " | ".join(o) + " |" in texto for o in OBSERVACIONES)),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("TRA", verificar(RUTA.read_text(encoding="utf-8"))))
