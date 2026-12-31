# Acabados, tinta, papel, superficie y luz

Elige el proceso que justifica la apariencia y el nivel de detalle que sobrevive a la publicación. Para un carrusel digital se simula un material. No llames separación de imprenta a un archivo RGB con textura. Si se pide impresión física, confirma medidas, perfil, márgenes, sangrado, sistema de tintas, soporte y pruebas con la imprenta antes de declarar el arte listo.

## Pila de acabado

1. Papel o base. Decide si la luz máxima será blanco, marfil o un reflejo. Identifica zonas de reserva sin tinta.
2. Masas de color. Trabaja primero con siluetas claras en dos valores. Define qué formas comparten plancha y qué zonas quedan protegidas.
3. Tinta secundaria o tono reflejado. Sitúalo según volumen, registro y material. Si una sobreimpresión oscurece un rótulo demasiado, abre reserva o aparta la textura.
4. Detalle por superficie. Una veta, un pliegue o una trama describe el soporte que lo contiene. Enmascara el detalle antes de duplicar una textura por toda la página.
5. Tinta de lectura. Mantén cuerpo, cifras, signos y condiciones esenciales separados de grano, desregistro y luces de alto contraste. Desactiva los efectos y revisa que el diseño siga teniendo una razón de ser.

## Seis talleres de superficie

### Estampa de dos o tres tintas

Escoge una tinta que construye la silueta, una que separa los planos y otra de acento si aporta información. El color del papel es una decisión activa. Reserva huecos para las luces y utiliza planos de sombra compartidos entre objetos. En pantalla puedes dibujar la intersección explícitamente en un color acordado. No asumas que mezclar capas con modo multiplicar iguala el resultado de dos tintas físicas.

Para un pequeño desregistro en pantalla, prueba desplazar solo una tinta secundaria unos pocos píxeles en un borde amplio a 1080. Inspecciona a 360. Si parece una letra borrosa vuelve al registro exacto. En Luna la placa rojiza queda ligeramente detrás del disco y la segunda impresión del título se aparta de la tinta principal. El cuerpo explicativo queda intacto.

### Trama y apariencia de risografía

Define una malla con centros separados por una distancia p. Alterna filas medio paso y modula el radio según el tono. Como arranque digital, una separación de 12 px en la mesa produce unos 4 px a un tercio de tamaño. Prueba dos escalas y revisa el PNG reducido. Si aparece un tercer patrón, elimina interferencias entre mallas o aumenta p. No afirmes que esa cifra es una lineatura de imprenta.

En una superficie curva distribuye el patrón dentro de una silueta y modula su densidad en la dirección de la luz. Mantén la semilla de la irregularidad para repetir el registro. Usa trazados compuestos por regiones para que los puntos puedan recolorearse sin generar miles de capas. Separa cada plancha por función. En el ejemplo de Luna la textura está en los propios trazados y el círculo conserva un borde identificable.

### Grabado, xilografía y rayado

Dibuja una forma negra sólida y piensa qué parte retirarías con la herramienta. Los cortes largos siguen la dirección principal del plano. Los secundarios describen un pliegue o una variación de luz. En una cordillera, cambia longitud y frecuencia de las incisiones entre masas. Mantén una zona de cielo continua. Prueba en monocromo. Si todo parece pelo o ruido, hay demasiadas direcciones de corte con el mismo peso.

### Papel recortado, pliegue y cinta

Establece el espesor y la luz de la escena. La sombra cercana es estrecha donde el papel está pegado. Se abre bajo la esquina levantada. Una rasgadura lleva dos ritmos, un contorno largo irregular y fibras puntuales. Reserva una cara intacta. Si aparece un patrón en dientes de sierra, cambia la distribución o emplea un corte recto. Una cinta debe fijar algo visible y respetar la acción. Evita tapar signos, ojos o cifras. El borde puede interrumpir un título solo cuando siga siendo legible.

### Metal, esmalte y nácar

Los metales necesitan algo que reflejar. Traza bandas irregulares de oscuro, medio, reflejo estrecho y transición cálida. Mantén una dirección de luz coherente en piezas vecinas. Separa la sombra proyectada del propio perfil del metal. Si seccionas un aro para pasarlo por delante del título, localiza el corte en una transición natural o en una unión del diseño.

Para nácar, parte de una esfera y desplaza el foco radial hacia la fuente. Ensaya una transición cálida, otra fría, un lateral oscuro y una luz de rebote. Reserva un destello pequeño en el lado iluminado. Comprueba en miniatura que se percibe la forma sin depender de una estrella decorativa. En Orbe se mantienen separados el aro posterior, las letras, el frente, la unión y el colgante. Un acabado ilustrado no certifica material, pureza ni calidad comercial.

### Tinta limpia para datos y documentos

En planos y gráficos prioriza cota, unidad, dirección y escala. Usa un segundo canal como trama diagonal para el área de conflicto. Evita sobreimprimir una línea sobre las cifras y gestiona el fondo de las etiquetas. La textura del mueble puede acercar el plano al objeto, pero detén la trama donde empieza la medida. Una superficie limpia también es una elección de acabado.

## Descarte y entrega

Compara la pieza con efectos, sin ellos, al 100 % y al ancho previsto. Comprueba puntos empastados, halos claros, degradados con bandas, contornos que tiemblan, cruces de máscaras y pérdida de acentos. Inspecciona la salida móvil después de comprimir cuando se conozca la ruta. Corrige en la fuente y conserva la receta editable. Para usar el ejemplo como biblioteca del repositorio completo, consulta las funciones dots y mountain en `studio/atlas/luna.py`, clipping en `album.py` y hoop y pearl en `orbe.py`. No dependas de estos archivos si solo se instaló la skill.

## Dirigir la luz por material

Antes del acabado, dibuja en un margen de trabajo la fuente dominante, el plano de apoyo y una franja de entorno susceptible de reflejarse. Prueba el material sobre una pequeña porción del objeto y míralo al tamaño final. Mantén el borde exterior, el giro de la forma y la sombra de contacto en capas distintas. Cambia una propiedad cada vez. Si al apagar el grano la taza pierde el volumen, todavía falta modelar la forma.

| Superficie | Construcción en el maestro | Señal que pide corregir |
|---|---|---|
| Metal pulido | Coloca una secuencia de bandas del entorno, con una transición estrecha entre claro y oscuro. Recorta cada banda por pieza y adapta la dirección al borde curvo | Un bisel idéntico en toda la silueta hace que parezca una pegatina |
| Cera y pigmento | Una masa de color, variación suave hacia el canto, plano de corte y destello corto donde cambia la inclinación | Mismo reflejo duro que el tubo metálico o plano de corte sin espesor |
| Superficie húmeda | Conserva el tono de base. Interrumpe el trazo brillante cuando cambia la normal y agrupa puntos pequeños cerca de la cresta | Trazar todo el contorno en blanco inventa otra forma |
| Esmalte cerámico | Cuerpo de transición amplia, interior más oscuro, luz del borde elíptico y reflejo discontinuo que describe la curvatura. Reserva un pie de barro más mate | El asa parece de otro material, la boca es plana o el moteado sigue recto sobre el hueco |
| Tela y bordado | Conserva de la foto los pliegues largos y el relieve corto de los hilos. Recorta un motivo identificable antes de acercarte más. Si se ilustra, las líneas siguen la caída | Los motivos cruzan las costuras sin desviarse o se repiten como una trama plana |
| Vidrio ahumado / Liquid Glass | Base de recorte + objeto trasero recortado con desenfoque y +4–5 % de escala (refracción), reflejo curvo superior en `screen` y capa de borde especular degradado con `fillOpacity` bajo (ver [photoshop.md](photoshop.md)) | Neón cian/morado, borrones fuera del contorno del cristal o texto sin contraste sobre la refracción |

**Control de comparación.** En [Belleza](../gallery/edicion/belleza.jpg) las dos bocas proceden del mismo trazado y pigmento. La segunda añade solamente los reflejos. Oculta ese grupo y superpón las siluetas. En [Tienda](../gallery/edicion/tienda.jpg) el moteado conserva una semilla y unas coordenadas locales al cambiar de escala. Debe acompañar al objeto. Evita redistribuirlo al azar en cada lámina si representa una pieza única.

**Geometría después del acabado.** Una sombra no forma parte de una cota. Sitúa las guías en los extremos de la silueta y mide desde ellas. En la taza, 640 unidades de dibujo representan 8 cm y el extremo del asa llega a 960 unidades, 12 cm. La segunda usa 76 píxeles por centímetro y las dos plantas usan 41. Cambiar de escala entre vistas exige acotar de nuevo. Dentro de la comparación las dos escalas coinciden.
