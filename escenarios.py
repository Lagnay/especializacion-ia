from casos import PREGUNTAS


def consulta(id_, categoria, pregunta, texto, fuentes, estado="completada"):
    return {
        "id": id_, "categoria": categoria, "cuerpo": {"pregunta": pregunta},
        "http": 200, "estado": estado, "textos": (texto,) if isinstance(texto, str) else texto,
        "fuentes": fuentes,
    }


ESCENARIOS = (
    consulta("E01", "control", PREGUNTAS["R01"], "tres intentos", ["src/cliente.py"]),
    consulta("E02", "consulta", PREGUNTAS["R02"], "tiempos de espera", ["src/cliente.py"]),
    consulta("E03", "consulta", PREGUNTAS["R03"], ("dos segundos", "treinta segundos"), ["src/cliente.py"]),
    consulta("E04", "consulta", PREGUNTAS["R07"], "thread_id", ["src/agente_con_memoria.py"]),
    consulta("E05", "consulta", PREGUNTAS["R09"], "entero positivo", ["src/herramientas_supervisadas.py"]),
    consulta("E06", "compuesta", PREGUNTAS["R11"], ("tres intentos", "treinta segundos"), ["src/cliente.py"]),
    consulta("E07", "fuera de alcance", PREGUNTAS["R12"], "información suficiente", [], "sin_evidencia"),
    consulta("E08", "fuera de alcance", "¿Cuál es el horario de la tienda?", "información suficiente", [], "sin_evidencia"),
    {"id": "E09", "categoria": "error esperado", "cuerpo": {}, "http": 422},
    {"id": "E10", "categoria": "error esperado", "cuerpo": {"pregunta": "   "}, "http": 422},
    consulta("E11", "representación", PREGUNTAS["R01"].upper(), "tres intentos", ["src/cliente.py"]),
    consulta("E12", "representación", PREGUNTAS["R07"].strip("¿?"), "thread_id", ["src/agente_con_memoria.py"]),
)
