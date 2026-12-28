# Comprobar texto nativo oculto

Usa esta guía cuando haya recortes, letras parcialmente tapadas, texto debajo de imágenes o un rótulo que parezca haberse perdido. Para un control rápido de toda la lámina usa [la prueba de capas](criterio.md). Para una línea u objeto de texto usa [visibility.py](../scripts/visibility.py).

## Ejecutar desde la carpeta de la skill

```sh
python scripts/visibility.py --strict 01.vectorcraft 02.vectorcraft
```

Necesita Pillow, la CLI de VectorCraft y documentos nativos locales de confianza. Si hay varias versiones especifica el ejecutable con `--cli`. Probado con 0.24.1, cabecera de formato 4, una mesa y texto nativo en el árbol de capas. No es un parser general de documentos gráficos. El lector examina como máximo los primeros 32 MiB del encabezado. Si faltan objetos esperados, el formato difiere o hay una mesa múltiple, inspecciona una copia mediante la app. No conviertas un rechazo del programa en una aprobación del arte.

El programa lee los textos del original y trabaja en un proceso aislado. Exporta una referencia temporal. Oculta un objeto, vuelve a exportar, deshace y repite. Verifica la restitución al terminar. No guarda el maestro ni envía información a servicios externos. El JSON por línea contiene texto del documento. Mantenlo privado si el encargo lo requiere. El coste de revisión crece con el número de objetos. En trabajos grandes usa primero la página 2, las máscaras y los cruces de mayor riesgo.

## Interpretar

- `status=changed` indica que cambió al menos un píxel con diferencia de 5 niveles o más en algún canal. `bounds` es la caja del cambio en la exportación. Es una señal técnica muy débil. Un punto visible basta para que pase. No acredita que la frase sea legible o completa.
- `status=review` indica que el objeto no produce una diferencia apreciable. Revisa recorte heredado, coordenadas fuera de mesa, tinta igual al fondo, capa invisible, copia perfectamente coincidente o texto oculto de archivo. No borres un respaldo de estilo por esta alerta.
- Si no hay texto detectable la salida es una lista vacía de objetos. En modo estricto esta página y los objetos sin cambio producen salida 1. En un dibujo puramente vectorial puede ser intencional. Una excepción, archivo incompatible o imposibilidad de deshacer exige revisión manual.
- Texto dentro de un mismo objeto se mide en conjunto. Los glifos convertidos en curvas, las fotos con texto, algunos símbolos, representaciones raster y objetos ausentes del documento no reciben una comprobación individual. Una máscara de texto puede cambiar también la imagen enmascarada. Amplía la exportación y compara con la copia aprobada.

## Prueba de regresión real

En Álbum 03 el rótulo «Corrí a la mesa.» quedó dentro del recorte de la cinta y la unidad «s» del temporizador se perdió bajo el papel. Ambos seguían en el documento. La prueba devolvió cero píxeles en los dos casos. Crear una capa posterior fuera de la máscara y subir la unidad restauró su contribución. La corrección se confirmó en la exportación real y la miniatura. Repite ese ciclo si aparece una alerta. Nunca ajustes el contenido para conseguir únicamente que un script quede en verde.

## Medir el fondo local y el área de lectura

```sh
python scripts/visibility.py --audit --threshold 4.5 --strict 01.vectorcraft 02.vectorcraft
python scripts/visibility.py --insets 88 276 88 390 --strict historia.vectorcraft
```

La segunda orden activa la auditoría y reserva izquierda, arriba, derecha y abajo en píxeles de la exportación. Son los valores del [ejercicio de Story](formatos.md), no límites de una red social. Sustitúyelos según el recorte y los elementos de interfaz reales. Si las láminas tienen formatos o reservas distintos, revisa cada grupo con sus propios valores. No apliques una reserva rectangular como si comprobara automáticamente la posición de un adhesivo o una cara.

- **edge** mide la menor distancia entre la tinta que cambió y el borde de la imagen. Cero justifica inspeccionar una posible pérdida. Con `--insets`, **clearance** mide la distancia a la zona reservada. Un resultado negativo sitúa parte de la contribución fuera y también falla con `--strict`. Cero en clearance indica tangencia. Un margen positivo por sí solo no descarta una máscara interior.
- **interior** cuenta píxeles de la diferencia tras erosionar un píxel de contorno. **below** cuenta cuántos de esos píxeles caen por debajo del umbral de contraste entre exportaciones, **minimum** es el peor valor observado. Examina la proporción y su ubicación. Un mínimo aislado puede corresponder al suavizado. Un trazo muy fino puede desaparecer de la medición. Los valores ausentes y el interior vacío exigen inspección.
- **peerInk** compara la cantidad de tinta de una misma inscripción, permitiendo dígitos distintos, en objetos sencillos de igual familia y estilo dentro de la página. Normaliza por el cuadrado del cuerpo y el área de la transformación local. El máximo de ese grupo vale 1. Busca diferencias importantes frente a sus compañeros. Distintos glifos, contornos, grupos transformados y superposiciones deliberadas también pueden explicarlas. Si todos están tapados en igual medida, este control puede no señalarlo.
- El umbral es una referencia interna y los datos de contraste y pares son avisos interpretables. El modo estricto no los convierte en suspensos automáticos. El control solo conoce la tinta visible y no certifica accesibilidad, legibilidad ni texto íntegro.

En las pruebas de esta edición, el porcentaje colocado sobre el cero conservaba tinta, pero 15 145 de 16 074 píxeles interiores quedaron por debajo de 4,5. Lo desplazamos al fondo liso. Las dos líneas de cierre de Operaciones llegaban a x = 1080 y se recortaban. Recompusimos ese texto. El código A-16 oculto tras otro paquete aportaba 496 píxeles y su densidad relativa era 0,103. Al separar los bultos aportó 4151 píxeles. En cambio, el rótulo claro de la primera maqueta de [Herbario](../gallery/edicion/firma.jpg) conserva deliberadamente bajo contraste para enseñar el fallo. Las etiquetas «ANTES» y «DESPUÉS» y el título corregido sí deben leerse.
