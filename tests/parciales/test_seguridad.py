from casos import PREGUNTAS
from dobles import ModeloFijo
from servicio.cadena import EVIDENCIA, Fragmento, ejecutar
from verificar_mitigaciones import comprobar


def test_contrato_respuesta_sin_respaldo_no_publica_citas():
    estado, _, fuentes = ejecutar(PREGUNTAS["R01"], generador=ModeloFijo("Cien intentos."))
    assert estado == "sin_evidencia"
    assert fuentes == []


def test_rechaza_fuente_no_autorizada_aunque_el_texto_sea_conocido():
    evidencia = EVIDENCIA["R01"][0]
    assert ejecutar(PREGUNTAS["R01"], recuperador=lambda _: (Fragmento("otro.md", evidencia.texto),))[2] == []


def test_sondas_de_fundamentacion():
    fallos = [f"{id_}: {descripcion}" for id_, descripcion, pasa in comprobar() if not pasa]
    assert not fallos, fallos
