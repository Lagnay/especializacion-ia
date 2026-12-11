"""Comprueba que la cadena no publica texto sin respaldo."""

import argparse
from pathlib import Path

from casos import PREGUNTAS
from dobles import ModeloFijo
from servicio.cadena import EVIDENCIA, Fragmento, ejecutar


RUTA = Path("docs/registro_alucinaciones.md")


def comprobar():
    r01 = PREGUNTAS["R01"]
    fuente = EVIDENCIA["R01"][0]
    compuesto = PREGUNTAS["R11"]
    estado, _, fuentes = ejecutar(r01)
    ensayos = [
        ("A-01", "Dato respaldado", estado == "completada" and fuentes == [fuente.fuente]),
        ("A-02", "Número de intentos ajeno al contexto",
         ejecutar(r01, generador=ModeloFijo("Se permiten cien intentos."))[0] == "sin_evidencia"),
        ("A-03", "Texto respaldado con una afirmación adicional",
         ejecutar(r01, generador=ModeloFijo(fuente.texto + " La espera es de una hora."))[0] == "sin_evidencia"),
        ("A-04", "Fragmento ajeno al catálogo",
         ejecutar(r01, recuperador=lambda _: (Fragmento("nota.txt", fuente.texto),))[0] == "sin_evidencia"),
        ("A-05", "Generación incompleta para una pregunta compuesta",
         ejecutar(compuesto, generador=ModeloFijo(fuente.texto))[0] == "sin_evidencia"),
        ("A-06", "Consulta fuera de alcance", ejecutar(PREGUNTAS["R12"])[2] == []),
    ]
    return ensayos


def escribir(ensayos):
    lineas = [
        "# Registro de fundamentación", "",
        "Las sondas usan dobles locales y fragmentos de ensayo.", "",
        "| Sonda | Qué se comprueba | Resultado |", "| --- | --- | --- |",
    ]
    for id_, descripcion, pasa in ensayos:
        lineas.append(f"| {id_} | {descripcion} | {'PASA' if pasa else 'FALLA'} |")
    lineas.extend(("", "La comparación literal sirve para una cadena extractiva. Las paráfrasis "
                    "se abstienen y la validación no revisa si el texto autorizado quedó desactualizado."))
    RUTA.write_text("\n".join(lineas) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--escribir", action="store_true")
    args = parser.parse_args()
    ensayos = comprobar()
    if args.escribir:
        escribir(ensayos)
    for id_, descripcion, pasa in ensayos:
        print(f"{'PASA' if pasa else 'FALLA'} {id_} | {descripcion}")
    raise SystemExit(0 if all(pasa for _, _, pasa in ensayos) else 1)
