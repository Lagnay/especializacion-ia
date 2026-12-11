import pytest

from servicio.cadena import Fragmento, construir_contexto


def test_contrato_contexto_conserva_fuente_y_texto():
    fragmento = Fragmento("manual.md", "La espera es de dos segundos.")
    assert construir_contexto((fragmento,)) == (fragmento,)


def test_contexto_quita_duplicados():
    fragmento = Fragmento("manual.md", "La espera es de dos segundos.")
    assert construir_contexto((fragmento, fragmento)) == (fragmento,)


def test_contexto_rechaza_fuente_vacia():
    with pytest.raises(ValueError, match="Fragmento inválido"):
        construir_contexto((Fragmento("", "Texto"),))
