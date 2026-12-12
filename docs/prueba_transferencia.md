# Prueba de transferencia

Modalidad: ensayo técnico desde un clon local separado.

Fecha: 2026-12-11

Huella SHA-256: `0ca3289ef6e43646f75ec9b0254e35c33640c65a2ed275a7490dd1a4b4ad123b`

| Paso | Acción | Evidencia esperada | Resultado |
| --- | --- | --- | --- |
| T01 | Preparar un clon | El clon contiene los archivos versionados y carece de credenciales o estado local. | PASA |
| T02 | Repetir las pruebas | El comando del README termina con la suite aprobada. | PASA |
| T03 | Levantar ambas aplicaciones | La API y la interfaz quedan saludables. | PASA |
| T04 | Enviar la consulta de ejemplo | La interfaz devuelve el dato y la fuente de la API. | PASA |
| T05 | Apagar el entorno | El proyecto de prueba queda sin contenedores ni redes. | PASA |

## Observaciones

| Paso | Tema | Causa | Resolución |
| --- | --- | --- | --- |
| T03 | Instalación de dependencias | La red interrumpió descargas durante ensayos previos. | Repetir el arranque con los paquetes fijados disponibles en una caché local. |
| T04 | Alcance de la consulta | Una paráfrasis puede quedar fuera del catálogo por coincidencia normalizada. | Registrar LIM-05 y conservar una prueba de abstención. |

Se ejecutaron las pruebas desde el clon con el entorno de desarrollo disponible. Durante la construcción se usaron las dependencias fijadas desde una caché local. La observación sobre paráfrasis se comprobó por separado con su prueba parcial.
