# Ejemplos de alcance y evaluación

## Caso de mejora
Entrada de ejemplo: «Solo arregla el título de la tercera lámina. La foto y la voz están aprobadas».

Prompt posible: «Abre una copia del maestro en ArtCraft. Limita el trabajo al titular de la página 3. Conserva literalmente las palabras, foto, encuadre, marca, resto de capas y páginas. Compara dos cortes por sentido a la misma altura de letra. Si falta espacio, prueba un corte condensado real de la familia autorizada sin deformar los glifos. Elige la opción que se lea mejor a 360 px y conserva las tildes completas. Reabre la fuente y comprueba que el texto sigue editable. Entrega la página corregida y una comparación con el original. Usa únicamente herramientas nativas de ArtCraft, sin HTML ni navegador. Si falta el maestro, solicita ese archivo antes de sustituirlo por una reconstrucción».

## Caso de encargo abierto
Entrada de ejemplo: «Un post para enseñar a distinguir dos tipos de sombra».

Prompt posible: «Diseña en VectorCraft un post vertical de una sola página. Muestra un mismo objeto apoyado y ligeramente elevado sobre el mismo suelo. Conserva tamaño, cámara y luz. Haz que la diferencia entre la sombra de contacto y la proyectada se comprenda con dos rótulos breves anclados a sus zonas. Elige el encuadre que deje espacio suficiente a las letras sin cubrir el punto de apoyo. Separa objeto, suelo, sombras y texto en capas. Comprueba el resultado en gris y a 360 px. Entrega el archivo .vectorcraft editable y PNG. Sin HTML, CSS, capturas ni publicación. Si no tienes ArtCraft entrega la especificación para reproducirlo y di qué quedó pendiente».

## Pruebas de regresión
1. Solo hay una referencia futura. El prompt no afirma haberla visto.
2. Se piden cuatro páginas exactas con copia aprobada. Conserva cantidad y texto.
3. El usuario quiere un único post. No introduzcas una segunda página.
4. Un agente no tiene ejecución. Pide especificación accionable y nunca un sustituto web.
5. «Mejorar solo el cierre animado». Preserva cubierta, interiores y estados de entrada.
6. El objetivo es difusión sin analíticas. Formula una hipótesis y una prueba, no cifras.
7. «Hazme directamente un carrusel». Sin invocación ni solicitud de prompt corresponde a make-u-carousel.
