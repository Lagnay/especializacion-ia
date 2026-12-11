from casos import PREGUNTAS
from servicio.cadena import Fragmento, recuperar


def test_contrato_recuperar_devuelve_fragmentos():
    fragmentos = recuperar(PREGUNTAS["R01"])
    assert isinstance(fragmentos, tuple)
    assert all(isinstance(fragmento, Fragmento) for fragmento in fragmentos)
    assert fragmentos[0].fuente == "src/cliente.py"


def test_recuperar_sin_dato():
    assert recuperar(PREGUNTAS["R12"]) == ()


def test_recuperar_consulta_compuesta():
    assert len(recuperar(PREGUNTAS["R11"])) == 2


def test_recuperar_acepta_mayusculas_y_signos_opcionales():
    pregunta = PREGUNTAS["R07"]
    assert recuperar(pregunta.upper().strip("¿?")) == recuperar(pregunta)
