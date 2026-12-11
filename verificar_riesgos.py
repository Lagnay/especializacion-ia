import re
import subprocess
import sys

from riesgos import MARCA, RIESGOS, RUTA, matriz, puntos
from verificar_mitigaciones import RUTA as SONDAS, comprobar
from verificar_stack import informar


def verificar():
    referencias = sorted({r.prueba for r in RIESGOS})
    pruebas = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", *referencias], check=False)
    evidencia = SONDAS.read_text(encoding="utf-8")
    limites = set(re.findall(r"\bLIM-\d+\b", " ".join(r.seguimiento for r in RIESGOS)))
    for_sondas = all(pasa and f"| {id_} | {nombre} | PASA |" in evidencia
                    for id_, nombre, pasa in comprobar())
    return [
        ("Al menos seis riesgos completos", len({r.id for r in RIESGOS}) == len(RIESGOS) >= 6
         and all(r.descripcion and r.mitigacion and r.prueba and r.seguimiento
                 and all(1 <= v <= 5 for v in (*r.inicial, *r.residual)) for r in RIESGOS)),
        ("Valoración residual coherente", all(
            (r.estado == "aceptado" and r.residual == r.inicial)
            or (r.estado == "verificado" and puntos(r.residual) < puntos(r.inicial)) for r in RIESGOS)),
        ("Evidencias ejecutadas y sondas registradas", pruebas.returncode == 0 and for_sondas),
        ("Limitaciones asociadas a la matriz", {"LIM-01", "LIM-02", "LIM-03", "LIM-04"} <= limites),
        ("Riesgos altos con seguimiento", all(
            "cada actualización" in r.seguimiento for r in RIESGOS if puntos(r.residual) >= 9)),
        ("Registro y huella vigentes", RUTA.read_text(encoding="utf-8").partition(MARCA)[1]
         + RUTA.read_text(encoding="utf-8").partition(MARCA)[2] == matriz()),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("RIE", verificar()))
