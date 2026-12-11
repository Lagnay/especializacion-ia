from verificar_readme import rutas_documentadas, secciones_faltantes, variables_documentadas


def test_readme_detecta_seccion_ausente():
    faltantes = secciones_faltantes("## Requisitos\n")
    assert "requisitos" not in faltantes
    assert "problemas frecuentes" in faltantes


def test_readme_solo_revisa_rutas_a_archivos():
    assert rutas_documentadas("`servicio/cadena.py` y `/salud`") == {"servicio/cadena.py"}


def test_readme_exige_el_tipo_de_cada_variable():
    assert variables_documentadas("`API_PORT` (configuración)", {"API_PORT"})
    assert not variables_documentadas("`API_PORT` está en el archivo.", {"API_PORT"})
