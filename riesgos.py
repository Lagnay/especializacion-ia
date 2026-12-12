"""Genera la matriz de riesgos del despliegue simulado."""

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path


RUTA = Path("docs/matriz_riesgos.md")
MARCA = "<!-- MATRIZ-MODULO-3 -->"


@dataclass(frozen=True)
class Riesgo:
    id: str
    descripcion: str
    inicial: tuple[int, int]
    mitigacion: str
    prueba: str
    estado: str
    residual: tuple[int, int]
    seguimiento: str


RIESGOS = (
    Riesgo("R-01", "Publicar una afirmación sin respaldo", (3, 4),
           "Exigir coincidencia literal de todos los textos con el contexto",
           "tests/parciales/test_seguridad.py::test_contrato_respuesta_sin_respaldo_no_publica_citas",
           "verificado", (1, 4), "LIM-01. Revisar el contrato si cambia la generación."),
    Riesgo("R-02", "Incorporar contenido de una fuente ajena", (3, 4),
           "Aceptar únicamente los pares de fuente y texto del catálogo",
           "tests/parciales/test_seguridad.py::test_rechaza_fuente_no_autorizada_aunque_el_texto_sea_conocido",
           "verificado", (1, 4), "LIM-04. Revisar la procedencia al importar documentos."),
    Riesgo("R-03", "Procesar solicitudes inválidas", (3, 3),
           "Validar antes de llamar a la cadena y responder HTTP 422",
           "tests/test_api.py::test_caso_api[I-02]",
           "verificado", (1, 3), "Repetir los casos inválidos al cambiar el contrato HTTP."),
    Riesgo("R-04", "Presentar información sin datos del tema", (3, 3),
           "Abstenerse cuando el contexto está vacío",
           "tests/parciales/test_formatear.py::test_formatear_sin_contexto_no_cita",
           "verificado", (1, 3), "LIM-02. Revisar las consultas fuera de alcance."),
    Riesgo("R-05", "Asociar una cita con una fuente incorrecta", (3, 3),
           "Numerar por orden de aparición de las fuentes validadas",
           "tests/parciales/test_formatear.py::test_contrato_formatear_devuelve_estado_texto_y_fuentes",
           "verificado", (1, 3), "Repetir la prueba antes de cambiar la numeración."),
    Riesgo("R-06", "Conservar un dato desactualizado en el catálogo", (3, 4),
           "Contrastar manualmente texto y archivo fuente antes de versionar",
           "tests/parciales/test_recuperar.py::test_contrato_recuperar_devuelve_fragmentos",
           "aceptado", (3, 4), "LIM-03. Quien mantiene el laboratorio contrasta las fuentes en cada actualización. La prueba comprueba referencia, sin evaluar actualidad."),
    Riesgo("R-07", "Abstenerse ante una paráfrasis de una consulta conocida", (3, 2),
           "Declarar el límite del catálogo en la documentación",
           "tests/parciales/test_decisiones.py::test_limite_una_parafrasis_sin_variante_registrada_se_abstiene",
           "aceptado", (3, 2), "LIM-05. Revisar ejemplos equivalentes antes de evaluar recuperación semántica."),
)


def puntos(nivel):
    return nivel[0] * nivel[1]


def huella():
    datos = json.dumps([asdict(r) for r in RIESGOS], ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(datos.encode("utf-8")).hexdigest()


def matriz():
    filas = [
        MARCA, "## Matriz de riesgos del Módulo 3", "",
        f"Huella SHA-256: `{huella()}`", "",
        "Las estimaciones usan probabilidad e impacto de 1 a 5. El puntaje es su producto.", "",
        "| ID | Riesgo | P × I inicial | Mitigación | Evidencia de pytest | Estado | P × I residual | Seguimiento |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in sorted(RIESGOS, key=lambda r: (-puntos(r.residual), r.id)):
        pi = f"{r.inicial[0]} × {r.inicial[1]} = {puntos(r.inicial)}"
        pr = f"{r.residual[0]} × {r.residual[1]} = {puntos(r.residual)}"
        filas.append(f"| {r.id} | {r.descripcion} | {pi} | {r.mitigacion} | `{r.prueba}` | "
                     f"{r.estado} | {pr} | {r.seguimiento} |")
    return "\n".join(filas) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--escribir", action="store_true")
    args = parser.parse_args()
    if args.escribir:
        base = RUTA.read_text(encoding="utf-8").split(MARCA, 1)[0].rstrip()
        RUTA.write_text(base + "\n\n" + matriz(), encoding="utf-8")
        print(f"Registro escrito en {RUTA}.")
    else:
        print(matriz(), end="")
