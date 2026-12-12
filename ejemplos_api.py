from casos import PREGUNTAS


EJEMPLOS = (
    ("GET", "/salud", None, 200),
    ("POST", "/consultas", {"pregunta": PREGUNTAS["R01"]}, 200),
    ("POST", "/consultas", {"pregunta": PREGUNTAS["R12"]}, 200),
    ("POST", "/consultas", {"pregunta": "   "}, 422),
)
