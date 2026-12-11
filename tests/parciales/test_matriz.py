import pytest

from ejecutar_matriz import generar, huella
from matriz_pruebas import MATRIZ


def resultados():
    return [{"id": e["id"], "http": e["http"], "motivos": []} for _, _, _, e in MATRIZ]


def test_contrato_matriz_registra_huella_y_resultados():
    texto = generar(resultados())
    assert huella() in texto
    assert texto.count("| PASA |") == len(MATRIZ)


def test_matriz_describe_el_hallazgo_si_falla_un_caso():
    datos = resultados()
    datos[0]["motivos"] = ["fuentes inesperadas"]
    assert "| FALLA | fuentes inesperadas |" in generar(datos)


def test_matriz_rechaza_resultados_de_otra_tabla():
    with pytest.raises(ValueError, match="no corresponden"):
        generar(resultados()[1:])
