from servicio.cadena import Fragmento, generar


def test_contrato_generar_devuelve_textos_en_orden():
    contexto = (Fragmento("a.md", "Primero"), Fragmento("b.md", "Segundo"))
    assert generar(contexto) == ("Primero", "Segundo")


def test_generar_sin_contexto():
    assert generar(()) == ()


def test_generar_conserva_el_dato_original():
    assert generar((Fragmento("a.md", "Dos segundos."),)) == ("Dos segundos.",)
