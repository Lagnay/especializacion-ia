import pytest

from servicio.cadena import Fragmento, formatear


def test_contrato_formatear_devuelve_estado_texto_y_fuentes():
    contexto = (Fragmento("a.md", "Dos."), Fragmento("b.md", "Tres."))
    assert formatear(contexto, ("Dos.", "Tres.")) == (
        "completada", "Dos. [1] Tres. [2]", ["a.md", "b.md"],
    )


def test_formatear_sin_contexto_no_cita():
    estado, _, fuentes = formatear((), ())
    assert estado == "sin_evidencia"
    assert fuentes == []


def test_formatear_rechaza_respuesta_incompleta():
    with pytest.raises(ValueError, match="Respuesta inválida"):
        formatear((Fragmento("a.md", "Dos."),), ())
