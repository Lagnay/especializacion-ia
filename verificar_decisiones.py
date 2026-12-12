"""Cruza las decisiones de arquitectura, las limitaciones y el README."""

import re
from pathlib import Path

from riesgos import RIESGOS
from verificar_stack import informar


CAMPOS = ("Estado", "Contexto", "Decisión", "Alternativas descartadas", "Costo")


def verificar():
    readme = Path("README.md").read_text(encoding="utf-8")
    decisiones = Path("docs/decisiones.md").read_text(encoding="utf-8")
    limites = Path("docs/limitaciones.md").read_text(encoding="utf-8")
    transferencia = Path("docs/prueba_transferencia.md").read_text(encoding="utf-8")
    bloques = re.findall(r"(?ms)^## (D-\d+) [^\n]+\n(.*?)(?=^## |\Z)", decisiones)
    detalle = {id_: dict(re.findall(r"(?m)^- ([^:]+): (.+)$", texto)) for id_, texto in bloques}
    filas = [linea.split("|")[1:-1] for linea in limites.splitlines() if linea.startswith("| LIM-")]
    ids_limites = {fila[0].strip() for fila in filas}
    riesgos = {r.id: r.seguimiento for r in RIESGOS}
    return [
        ("Cinco decisiones con campos completos", len(detalle) >= 5 and all(
            all(campos.get(c) for c in CAMPOS) for campos in detalle.values())),
        ("Alternativas y costos explícitos", all(len(campos.get(c, "")) >= 30
         for campos in detalle.values() for c in ("Alternativas descartadas", "Costo"))),
        ("El README cita las decisiones y enlaza la documentación", all(id_ in readme for id_ in detalle)
         and all(f"(docs/{nombre}.md)" in readme for nombre in ("decisiones", "limitaciones", "api"))),
        ("Limitaciones con un origen trazable", len(filas) >= 5 and len(ids_limites) == len(filas)
         and all(len(fila) == 6 and all(c.strip() for c in fila) for fila in filas)),
        ("Efectos y decisiones asociados a riesgos", all(
            fila[0].strip() in riesgos.get(fila[3].strip(), "") for fila in filas)),
        ("El README lista todos los límites", all(id_ in readme for id_ in ids_limites)),
        ("El hallazgo de transferencia queda documentado", "LIM-05" in transferencia
         and "test_decisiones.py" in limites and Path("tests/parciales/test_decisiones.py").is_file()),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("DEC", verificar()))
