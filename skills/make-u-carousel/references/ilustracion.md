# Ilustración vectorial, gesto y continuidad

Para una ilustración narrativa define primero qué tiene que poder señalar el lector. Por ejemplo, la orientación de un corredor, la mano que entrega algo, una rueda que cambia de bicicleta. Si el tema es técnico, decide qué dato debe poder reconstruir el lector con la vista. Consulta también [capas](capas.md).

## Diseñar un personaje que pertenezca al proyecto

1. **Rasgo repetible.** Elige dos hitos de construcción y una señal discreta que pueda reencontrarse en el desenlace. Una proporción del casco, un mechón o el corte de una manga funcionan aun cuando no se ve el rostro. Registra una vista de perfil y un detalle si van a cambiar de escala. No confíes la continuidad solamente al color.
2. **Acción y apoyo.** Antes del volumen traza la trayectoria del gesto y dónde termina su peso. En una figura de pie identifica el pie de apoyo y comprueba dónde cae la pelvis. En bicicleta fija primero sillín, empuñaduras y pedales. Distingue el radio de la rueda del recorrido de la biela. Ninguna extremidad debe terminar en el aire cuando la tarea exige contacto.
3. **Proporciones propias.** Marca coronilla, base del cráneo, caja torácica, pelvis, rodillas y talones. Observa longitudes en la referencia disponible. No traslades proporciones de un personaje infantil a un adulto, ni unas medidas frontales a miembros en escorzo. Prueba el esqueleto de la figura con el objeto antes de definir musculatura.
4. **Giro.** Dibuja el eje del rostro sobre su volumen, y una curva transversal que pase por los ojos. El ojo alejado se estrecha al girar. Ubica oído y mandíbula según la inclinación del cráneo. Para un perfil simplifica el plano de nariz, una línea de párpado y el cambio real de dirección del labio. No pongas una segunda ceja completa detrás del puente nasal.
5. **Manos.** Construye palma, base del pulgar y arco de nudillos. El pulgar se opone al agarre. En una mano que toma una barra, sitúa primero los dedos de atrás, luego la barra, después la palma y los dedos que envuelven. Distingue sombra de hueco. Cuenta los dedos que deberían verse según el ángulo. En pequeño se pueden unificar masas sin añadir dedos ni ocultar cómo se sostiene el objeto.
6. **Silueta.** Oculta cara, estampados y músculos. Revisa separación de brazo y costado, pierna y cuadro, pelo y fondo. Una mano que parece brotar de otra persona requiere mover articulación, punto de vista o solape. No añadas un borde uniforme a toda la escena para resolver un único punto oscuro.

## Trazados con intención

- Dibuja masas mayores primero. Empieza con curvas largas entre cambios de tangente y añade nodos solo cuando cambie la forma. En el lomo de una curva suave los dos tiradores comparten dirección. En el pliegue de un codo o en una punta puedes romper la continuidad.
- En VectorCraft una curva como `M20 140 C45 25 148 20 190 96` contiene el origen, dos controles y el extremo. Prueba el trazo solo antes de cerrar la masa. En la CLI verifica la selección tras `path.create`, ajusta relleno o trazo y deselecciona. No hagas depender un personaje entero de una ruta plana de cientos de nodos.
- Para grosor de presión, dibuja el borde exterior y el interior de una forma cerrada. Modula en aceleraciones, apoyos y remates. Mantén un trazo vivo para elementos constructivos que necesiten ajuste. Prueba los trazos finos al reducir a un tercio y elimina los que vibran.
- Distingue volumen y ornamentación. El color local describe la prenda. Una masa de sombra describe el torso. El reflejo sigue la curvatura. Un dorsal se inclina con la espalda y queda por debajo de cualquier brazo anterior. Aumentar detalles no repara un cuerpo mal apoyado.

## Construir profundidad y perspectiva

| Necesidad | Construcción | Fallo que delata el truco |
|---|---|---|
| Objeto mecánico de perfil | Ejes, radios, alineación de centros, ejes de giro y piezas con holgura | Ruedas de diferente escala sobre el mismo plano sin explicación |
| Proyección paralela | Define una única transformación para todos los vértices. Dibuja por caras con orden de oclusión | Cada mueble utiliza otra inclinación o se mide desde su sombra |
| Escena con fuga | Fija horizonte y familias de paralelas. Ancla objetos al suelo y comprueba que los cercanos tapen a los lejanos | Elementos apoyados que flotan o cambian de altura con el encuadre |
| Caracterización de producto | Repite el contorno homologado antes de acercar el detalle | Cambiar la pieza entre vistas para que encaje en la composición |
| Paisaje impreso | Separa siluetas por valor, frecuencia de textura y coste del detalle | El bosque del fondo tiene más contraste que el objeto protagonista |

En una escena fija, el recorrido del primer plano puede no coincidir con el orden de las láminas. Ordena por profundidad dentro de la página y por causalidad en la serie. Si repites una parte, conserva una función o símbolo para el componente y parámetros visibles para posición, giro y escala. Un transformador que solo acepta pares absolutos no sirve para órdenes relativas, curvas elípticas ni arcos. Respeta su contrato.

## Continuidad deliberada

En ciclismo, el aro amarillo, el dorsal y el hueco de la rueda conectan tres distancias. El cartel final deja de ser un retrato deportivo para mostrar dos siluetas que se reúnen. En joyería, compara el diámetro del aro y el tamaño relativo de la perla entre la vista plana y la oreja. Una ilustración de concepto no sustituye la foto de un modelo real ni una ficha de medidas.

Para otra campaña elige qué permanece, qué cambia y qué tiene permiso para desaparecer. Si la prueba es emocional, asegúrate de que una pose pueda leerse sin el pie. Si es geométrica, pon a prueba la dimensión con datos antes de colocar el rótulo.

## Revisión de taller

Abre el archivo guardado. Aísla al menos un detalle en una copia y altera su estado sin desplazar el resto. Comprueba huecos, curvas al 100 %, caras ocultas, pies o manos en contacto, coherencia de luz y caída de sombras. Revisa la silueta en pequeño y el tramo de tres páginas que la contiene. Si al retirar la etiqueta ya no se entiende qué pasó, corrige el gesto o el encuadre. Para diagramas que precisan rótulos comprueba que cada etiqueta apunte a la pieza correcta.

## Manos y mirada en una acción concreta

Abre el [retrato de consulta](../gallery/edicion/salud.jpg) y el [intérprete](../gallery/edicion/musica.jpg). La libreta admite un perfil con contorno. En la trompeta se lee la separación de dedos por cortes de color dentro de una masa oscura. La decisión proviene del gesto y de la distancia de lectura.

**Construcción sobre el objeto.** Marca en una capa de trabajo los puntos de presión y dibuja el objeto rígido completo. Señala las dos esquinas visibles de la palma, la dirección del antebrazo y qué cara está más cerca. Traza el arco de los nudillos y proyecta cada falange hacia su punto de contacto. Un dedo que se acerca al ojo se acorta en proyección y tapa parte del siguiente. Varía la silueta de cada punta y deja en segundo plano los dedos que de verdad están detrás. Si no sabes cómo se agarra el objeto, utiliza una pose propia o una referencia autorizada del mismo agarre.

- En la **libreta**, una parte de la mano queda detrás del papel y las yemas pisan el borde derecho. Corta las líneas del papel bajo los dedos. Si todo el puño se sitúa por encima de la hoja, la mano parece pegada. Para una pieza de producto añade la presión o sombra corta en la zona de contacto.
- En el **instrumento**, establece primero boquilla y boca, después orientación del tubo y altura de los pistones, por último muñeca, articulaciones y brazo. Deja hueco entre algunos dedos para que se reconozca el apoyo. Un cartel puede simplificar la mecánica. Antes de enseñar una digitación hay que verificar una posición real y mostrar las manos necesarias.
- En el **diálogo**, conserva oído, puente de las gafas, mandíbula y nacimiento del pelo. Cambia solo los rasgos que se mueven con la intención. La expresión de duda al mirar la hoja cambia al pedir un ejemplo. Comprueba que la pupila sigue el foco, que la parte lejana de la montura sale detrás de la nariz y que la cola del globo apunta a quien habla.

**Prueba de desmontaje.** Apaga el objeto. Debe quedar una postura explicable. Apaga los dedos delanteros y verifica que el objeto tiene continuidad. Enciende todo y revisa codo, muñeca, apoyos y cantidad de dedos visibles a tamaño final y ampliado. Si la mano se confunde con otra, corrige primero la silueta. Si el tamaño dificulta contar los dedos pero el gesto ya es claro, no llenes la ilustración de líneas anatómicas.

## Personaje recurrente en varias distancias

En [El turno de Vera](../gallery/miga/turno.jpg) el rostro desaparece de la segunda página. La historia debe sostenerse con dos mangas, un agarre y la misma hogaza. En la tercera desaparece la hogaza y basta la cara para reconocer a Vera. Para conseguirlo construye el personaje por acciones y vistas.

### Ficha de construcción

- Elige una unidad local que aguante un cambio de encuadre, por ejemplo la distancia entre oreja y arranque de la nariz en la vista maestra. Guarda las coordenadas de coronilla, ceja, pómulo, barbilla, cuello y hombros respecto de esa vista. Conserva también la relación entre talla de la prenda y mano. Comprueba que la prenda siga al cuerpo al girar.
- Describe tres rasgos de tipos distintos. En Vera son el arco continuo de frente y nariz, el volumen del moño bajo el pañuelo y la asociación de pecas con pendiente. El color ayuda. La silueta necesita funcionar primero. Si el personaje corresponde a una persona real, conserva sus rasgos consentidos y evita exageraciones que cambien cómo se la representa.
- Registra derecha e izquierda propias. Una raya en el pelo, un pendiente en una sola oreja, una cicatriz o la mano dominante se pueden invertir al reflejar el dibujo. Si necesitas cambiar la dirección de lectura, redibuja la vista y restaura la lateralidad.
- Construye una vista nueva al pasar de perfil a tres cuartos. Dibuja la línea media que rodea el cráneo. Mueve el puente de la nariz respecto de la mejilla lejana, recupera el segundo ojo solo en la medida visible y deja que el pómulo oculte parte de la comisura. Comprueba mandíbula, implantación de oreja y eje del esternón en conjunto. El estrechamiento horizontal de la vista antigua aplana los volúmenes.
- Registra qué puede actuar. Estado de párpados, tensión de ceja, elevación del mentón, comisura, hombros y posición de manos. Cambia el mínimo necesario para el relato. En Vera se mantiene el perfil y se cierra el ojo cuando por fin llega el desayuno.

### Cómo probar contacto y peso

| Acción | Apoyo y fuerza | Capas y huecos que deben leerse | Señal de que hay que redibujar |
|---|---|---|---|
| Llevar una hogaza | Una palma recibe peso bajo la base, la otra estabiliza lateralmente | Brazo lejano, apoyo oculto, pan, dedos de delante, puño de tela | El borde del pan corta la mano entera o el peso descansa solo en la punta de un dedo |
| Sujetar una taza | Asa entre dedos, pulgar controla el giro y muñeca responde al peso | Hueco del asa, segmento de dedo que cruza, borde delantero | Todos los dedos se ven completos a través del material opaco |
| Entregar una tarjeta | Quien entrega pinza un extremo y deja el otro libre | Distingue las dos mangas y la esquina que recibe la segunda mano | Ambas manos parecen de la misma persona o tapan el único dato |
| Empujar una puerta | Palma apoya de plano o se cierra en el tirador. El torso anticipa el movimiento | Conserva contacto, bisagra y espacio de recorrido | Codo, antebrazo y tirador no pueden conectar en profundidad |
| Firmar o dibujar | Índice y pulgar guían, dedo medio sostiene, borde de la mano descansa | Sitúa punta, trazo y sombra de contacto antes de dibujar la manga | El trazo termina lejos de la punta o la muñeca está invertida |

Monta primero una maqueta con palma en cuña, dedo pulgar independiente y dedos agrupados según función. Traza la línea desde hombro a codo, muñeca, nudillos y contacto incluso cuando sale de la mesa. En escorzo decide qué falange tapa a cuál. Distingue el pliegue de la palma de una separación entre dedos. En un plano cercano añade articulaciones y presiones donde cambie la silueta. Evita decorar una mano imposible con uñas y brillos.

### Ensayo en tres pasadas

1. **Contorno y vacío.** Oculta facciones y texto en una copia. Comprueba el apoyo, el codo que entra desde fuera del plano y la cuña de aire entre cara y objeto. Si dos bordes solo se besan en un punto, crea una separación clara o un solape con intención.
2. **Apagado de capas.** Oculta el objeto sostenido. Deben aparecer las partes que continúan detrás y el volumen libre donde encaja. Vuelve a encenderlo y oculta los dedos delanteros. La trayectoria de cada mano tiene que seguir explicándose. Corrige en el grupo local compartido y revisa todas las vistas que lo instancian.
3. **Rostro sin pie.** Reduce a la escala real de lectura. Alterna principio y cierre. Identifica qué rasgo permanece y cuál cambia, sin apoyo del texto. Si no se entiende la emoción mueve un párpado, una ceja o la relación de cabeza y hombro antes de añadir símbolos. Si hay un salto temporal largo, muestra su causa en el guion.

En el código completo del estudio, `studio/miga/turno.py` separa perfil, hogaza y agarre. Se amplía el conjunto que sujeta el pan de 1,10 a 1,265 y se desplaza el origen. El pan conserva escala relativa a la mano. Al cerrar, el retrato usa el mismo perfil en otro estado. Estos cambios prueban continuidad de distancia y expresión. Una rotación real exige una vista adicional.
