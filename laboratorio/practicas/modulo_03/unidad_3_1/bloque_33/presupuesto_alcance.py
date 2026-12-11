import argparse
import math

FACTOR_NOVEDAD = 1.5
RESERVA_PRUEBAS_DOCS = 0.30
MARGEN_IMPREVISTOS = 0.20
CAPAS_OBLIGATORIAS = {"api", "rag", "contenedor"}

# Cada fila contiene: ID, nombre, horas base, capa, prioridad y si es nueva.
TAREAS = [
    ("RF-01", "API de consulta", 2, "api", "imprescindible", True),
    ("RF-02", "Adaptar el flujo RAG", 2, "rag", "imprescindible", False),
    ("RF-03", "Componer los servicios", 2.5, "contenedor", "imprescindible", True),
    ("RF-04", "Crear la interfaz mínima", 1.5, "interfaz", "imprescindible", True),
    ("RF-05", "Resumir tiempos por etapa", 1.5, "otra", "deseable", False),
]


def horas_ajustadas(tarea):
    horas_base = tarea[2]
    return horas_base * FACTOR_NOVEDAD if tarea[5] else horas_base


def main():
    parser = argparse.ArgumentParser(description="Presupuesto del MVP del laboratorio")
    parser.add_argument("--horas-disponibles", type=float, required=True)
    args = parser.parse_args()
    horas = args.horas_disponibles
    if not math.isfinite(horas) or horas <= 0:
        parser.error("Las horas disponibles deben ser un número positivo y finito.")

    neto = round(horas * (1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS), 2)
    orden = sorted(TAREAS, key=lambda t: (t[4] != "imprescindible", horas_ajustadas(t)))
    usado = 0.0
    pendientes = []
    capas_cubiertas = set()

    print(f"Horas totales: {horas:.2f} | Horas de construcción: {neto:.2f}")
    for tarea in orden:
        identificador, nombre, _, capa, prioridad, _ = tarea
        costo = horas_ajustadas(tarea)
        if prioridad == "deseable" and pendientes:
            print(f"Fuera: {identificador} {nombre} (MVP incompleto)")
        elif usado + costo <= neto:
            usado += costo
            capas_cubiertas.add(capa)
            print(f"Dentro: {identificador} {nombre} ({costo:.2f} h)")
        else:
            print(f"Fuera: {identificador} {nombre} (no cabe)")
            if prioridad == "imprescindible":
                pendientes.append(identificador)

    print("Fuera: RF-06 (requiere datos o sistemas reales)")
    print(f"Construcción asignada: {usado:.2f} h")
    faltantes = CAPAS_OBLIGATORIAS - capas_cubiertas
    if pendientes or faltantes:
        print("Imprescindibles pendientes:", ", ".join(pendientes) or "ninguno")
        print("Capas faltantes:", ", ".join(sorted(faltantes)) or "ninguna")
    else:
        print("Caben los imprescindibles y están cubiertas las tres capas obligatorias.")


if __name__ == "__main__":
    main()