"""Comprueba la coherencia del registro de ejecución."""

import re

from buscar_secretos import PATRON
from escenarios import ESCENARIOS
from registrar_ejecucion import ALCANCE, FIN, INICIO, RUTA, git
from verificar_stack import informar


def verificar():
    texto = RUTA.read_text(encoding="utf-8")
    zona, separador, notas = texto.partition(FIN)
    commit = re.search(r"Commit de ejecución: `([a-f0-9]{40})`", zona)
    pruebas = re.search(r"Pruebas: (\d+) aprobadas", zona)
    cifra = re.search(r"Escenarios: (\d+) de (\d+)", zona)
    filas = dict(re.findall(r"(?m)^\| (E\d+) \| .+? \| \d+ \| (PASA|FALLA) \|", zona))
    esperados = {escenario["id"] for escenario in ESCENARIOS}
    actuales = re.findall(r"(?ms)^## ([^\n]+)\n(.*?)(?=^## |\Z)", notas)
    secciones = dict(actuales)
    vigente = (
        bool(commit) and not git("status", "--porcelain", "--", *ALCANCE)
        and not git("diff", "--name-only", commit.group(1), "HEAD", "--", *ALCANCE)
    )
    return [
        ("Zona automática delimitada", texto.count(INICIO) == texto.count(FIN) == 1 and bool(separador)),
        ("Tres secciones manuales escritas", all(
            len(secciones.get(nombre, "").strip()) >= 40 and "[COMPLETAR" not in secciones[nombre]
            for nombre in ("Qué se observó", "Qué no se probó", "Siguiente paso"))),
        ("El registro corresponde al código vigente", vigente),
        ("Cifras de pruebas y escenarios coherentes", bool(pruebas and cifra)
         and int(pruebas.group(1)) > 0 and set(filas) == esperados
         and tuple(map(int, cifra.groups())) == (sum(e == "PASA" for e in filas.values()), len(esperados))),
        ("Modo simulado declarado", "Modelo: simulado" in zona and "simulada" in secciones.get("Qué no se probó", "")),
        ("Sin patrones de credenciales en el registro", not PATRON.search(texto)),
    ]


if __name__ == "__main__":
    raise SystemExit(informar("REG", verificar()))
