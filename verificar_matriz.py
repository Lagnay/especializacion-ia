import re

from ejecutar_matriz import RUTA, huella
from matriz_pruebas import MATRIZ
from verificar_stack import informar


def verificar():
    texto = RUTA.read_text(encoding="utf-8")
    ids = [e["id"] for _, _, _, e in MATRIZ]
    filas = re.findall(r"(?m)^\| ([EM]\d+) \| .+ \| (PASA|FALLA) \| (.+) \|$", texto)
    return [
        ("Al menos cuatro escenarios con identificadores únicos", len(ids) == len(set(ids)) >= 4),
        ("Hay casos válidos, inválidos y de borde", {"válido", "inválido", "borde"} <= {t for _, t, _, _ in MATRIZ}),
        ("Los cuatro requisitos imprescindibles están representados",
         {f"RF-0{i}" for i in range(1, 5)} <= {r for rs, _, _, _ in MATRIZ for r in rs}),
        ("Huella de la matriz vigente", f"Huella SHA-256: `{huella()}`" in texto),
        ("Un resultado por escenario y hallazgo para cada falla",
         [fila[0] for fila in filas] == ids and all(e != "FALLA" or h != "—" for _, e, h in filas)),
        ("Todos los casos aprobados", len(filas) == len(MATRIZ) and all(e == "PASA" for _, e, _ in filas)),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("MAT", verificar()))
