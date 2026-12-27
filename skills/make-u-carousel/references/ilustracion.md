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
