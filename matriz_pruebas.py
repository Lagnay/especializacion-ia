from escenarios import ESCENARIOS, consulta


POR_ID = {escenario["id"]: escenario for escenario in ESCENARIOS}
MATRIZ = (
    (("RF-01", "RF-02", "RF-04"), "válido", "Pregunta conocida en mayúsculas mediante la interfaz", POR_ID["E11"]),
    (("RF-01",), "inválido", "Cuerpo sin el campo pregunta", POR_ID["E09"]),
    (("RF-01", "RF-02"), "borde", "Pregunta de 500 caracteres sin evidencia",
     consulta("M03", "borde", "x" * 500, "información suficiente", [], "sin_evidencia")),
    (("RF-01",), "borde", "Pregunta de 501 caracteres",
     {"id": "M04", "categoria": "borde", "cuerpo": {"pregunta": "x" * 501}, "http": 422}),
    (("RF-03", "RF-04"), "válido", "Consulta de control entre los dos servicios",
     POR_ID["E01"]),
)
