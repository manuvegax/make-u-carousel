# Láminas con movimiento

Antes de hacer trabajo de video aplica la entrada y las lecturas de video del proyecto cuando existan. Coordina con Motionsmith para dirección y revisión. Mantén la ejecución en ArtCraft. Si se necesitan subtítulos aplica el flujo de subtítulos del entorno. No añadas música, voces o servicios por defecto.

## Diseñar para deslizar

Una persona puede pasar de página antes del final. El primer estado debe contener la idea o un punto de orientación real. Mantén la información esencial disponible en una imagen fija y haz que se comprenda en silencio. No presupongas avance automático, duración de lectura exacta ni sincronía entre clips independientes.

1. Establece qué se entiende mejor en movimiento. Para una comparación, revela el cambio conservando el objeto de referencia. Para una ilustración articulada, muestra la relación causa y efecto. En un post estático conserva el estado que mejor explica.
2. Marca pose inicial, disparador, cruce, primera lectura completa, reposo y salida. Define velocidad por distancia y peso, aceleración, trayectoria y lo que permanece quieto. Calcula tiempo de lectura con el texto real y reserva una pausa. Si el movimiento compite con la lectura acorta el recorrido o difiérelo.
3. Crea capas nativas separadas en AniCraft. Para fotomontajes y máscaras complejas consulta EffectCraft. Conserva los maestros de VectorCraft y PhotoCraft. Si al importar un SVG cambian textos o filtros, reconstruye solo lo perdido y documenta el intercambio.
4. Para una bisagra, pivota en la articulación. Para una punta que dibuja, deriva posición y longitud revelada del mismo avance. Para una forma cambiante, conserva orientación y huecos o dibuja una pose puente. Para una figura detrás de una palabra, limita la oclusión al tiempo fuera de lectura. Para un giro que descubre una cara nueva usa un dibujo nuevo o volumen real.
5. Un bucle continuo repite estado y dirección de velocidad sin duplicar el cuadro de frontera. Una pieza con conclusión puede terminar inmóvil. En clips separados deja un ancla en ambos extremos de cada página y comprueba el orden inverso de deslizamiento.

## Comprobar

Usa anicraft-cli info sobre la fuente y anicraft-cli render sobre distintas poses. En la versión probada el parámetro externo --frame comienza en 1, aunque el informe interno enumera desde 0. Comprueba este detalle si cambia la versión. El ejemplo poses.json verifica dos estados discretos, no representa una animación interpolada de entrega.

Para video usa la exportación nativa disponible y comprueba el resultado decodificado. Si solo hay secuencia de imágenes, conserva los fotogramas de ArtCraft y usa el codificador local autorizado para empaquetarlos cuando corresponda. Verifica orientación, duración, cadencia, cuadros repetidos, audio solicitado, legibilidad en pausa y a velocidad normal. Entrega junto al clip su fuente y una imagen de respaldo. Si el usuario pidió solo diseño o storyboard, detente ahí.
