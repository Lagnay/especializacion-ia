# Diario de fricción

| Momento | Observación | Efecto | Resolución |
| --- | --- | --- | --- |
| Construcción | La descarga directa desde PyPI se interrumpió durante la instalación de las versiones fijadas. | La API no llegó a iniciar en la primera construcción. | Se reconstruyó con los mismos paquetes desde una caché local. El README incluye la revisión de conectividad y el comando de construcción. |
| Configuración | El ejemplo previo incluía un marcador en el campo de la credencial y los puertos no estaban descritos en ese archivo. | Era difícil distinguir la configuración del ensayo de la utilizada por otros ejercicios. | Se agregaron los puertos y se dejó el campo de la credencial vacío. |
| Verificación | El arranque manual y la prueba de Compose publican los mismos puertos de referencia. | Mantener el arranque manual abierto impide que el verificador vuelva a publicar los puertos. | El README indica cómo detener la composición previa antes de ejecutar la prueba. |
