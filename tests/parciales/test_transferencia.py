from registrar_transferencia import generar, huella
from transferencia import PASOS, interpretar
from verificar_transferencia import verificar


def evidencia_completa():
    return "\n".join(paso[3] for paso in PASOS)


def test_transferencia_detecta_pasos_observados():
    assert all(interpretar(evidencia_completa()).values())


def test_transferencia_no_da_por_hecho_el_apagado():
    assert interpretar("PASA STK-3")["T05"] is False


def test_transferencia_registro_incluye_huella():
    texto, completo = generar(evidencia_completa())
    assert completo and huella() in texto


def test_transferencia_registro_muestra_un_paso_incompleto():
    texto, completo = generar("PASA STK-3")
    assert not completo and "| FALLA |" in texto


def test_transferencia_verifica_el_registro_completo():
    texto, _ = generar(evidencia_completa())
    assert all(pasa for _, pasa in verificar(texto))
