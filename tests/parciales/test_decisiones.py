from casos import PREGUNTAS
from generar_api_md import generar
from servicio.cadena import ejecutar
from verificar_decisiones import CAMPOS


def test_limite_una_parafrasis_sin_variante_registrada_se_abstiene():
    assert ejecutar(PREGUNTAS["R01"])[0] == "completada"
    estado, _, fuentes = ejecutar("¿Cuántas veces vuelve a probar el cliente REST?")
    assert estado == "sin_evidencia"
    assert fuentes == []


def test_api_md_incluye_ejemplos_y_error_de_validacion():
    referencia = generar()
    assert "POST /consultas · HTTP 422" in referencia
    assert "ENTRADA_INVALIDA" in referencia
    assert "src/cliente.py" in referencia


def test_decisiones_conserva_los_campos_de_la_pauta():
    assert {"Estado", "Contexto", "Decisión", "Alternativas descartadas", "Costo"} == set(CAMPOS)
