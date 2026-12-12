"""Datos de la prueba de los pasos del README en una copia aislada."""


PASOS = (
    ("T01", "Preparar un clon", "El clon contiene los archivos versionados y carece de credenciales o estado local.",
     "Clon temporal sin credenciales ni estado local."),
    ("T02", "Repetir las pruebas", "El comando del README termina con la suite aprobada.",
     "PASA README-8"),
    ("T03", "Levantar ambas aplicaciones", "La API y la interfaz quedan saludables.",
     "PASA STK-3"),
    ("T04", "Enviar la consulta de ejemplo", "La interfaz devuelve el dato y la fuente de la API.",
     "PASA STK-5"),
    ("T05", "Apagar el entorno", "El proyecto de prueba queda sin contenedores ni redes.",
     "PASA STK-7"),
)
OBSERVACIONES = (
    ("T03", "Instalación de dependencias", "La red interrumpió descargas durante ensayos previos.",
     "Repetir el arranque con los paquetes fijados disponibles en una caché local."),
    ("T04", "Alcance de la consulta", "Una paráfrasis puede quedar fuera del catálogo por coincidencia normalizada.",
     "Registrar LIM-05 y conservar una prueba de abstención."),
)


def interpretar(evidencia):
    return {id_: marca in evidencia for id_, _, _, marca in PASOS}
