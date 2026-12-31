# Lettering, tipografía experimental y profundidad

Lee esta guía para titulares que deban funcionar como imagen, marcas originales de estudio, numerales protagonistas o elementos entrelazados. Para texto corriente basta [tipo](tipo.md). Respeta siempre una marca entregada. No reconstruyas su logotipo con una fuente parecida.

## Del sonido a la forma

Empieza con la palabra exacta y lo que debe hacer al pronunciarse. Dibuja dos siluetas al mismo ancho visible, antes del color. Una puede extender las letras sobre un solo eje. La otra puede introducir una pausa, una ligadura o una contraforma que se activa al mirar de nuevo. La palabra que altera el sentido manda sobre el resto. En cuerpo de lectura, protege la forma habitual de cada carácter.

| Gesto | Operación | Rasgo que no puedes perder |
|---|---|---|
| Decir algo de un tirón | Continuar una barra o emparejar terminales | Límite entre letras y espacios de palabra |
| Detener la voz | Separar un signo y darle una masa independiente | Signo y su pertenencia a la frase |
| Prolongar | Extender una barra horizontal diseñada a mano | Ritmo de los otros blancos |
| Cambiar de registro | Alternar una romana con una cursiva real del mismo tamaño óptico | Voz principal reconocible y línea base |
| Hacer tangible el volumen | Construir cara, canto y punto de contacto | Aperturas y diferencia entre letras semejantes |
| Mostrar un atributo del producto | Intercalar un elemento físico con su nombre | Silueta del artículo y nombre recuperables de inmediato |

## Construir una palabra propia en VectorCraft

1. Dibuja línea base, altura de mayúsculas, ascendentes y límites de acento en guías. Usa un módulo relativo a la altura de la palabra. Decide si el grueso será constante o si habrá contraste. Para una primera prueba funciona diseñar una recta, una curva y una diagonal antes del alfabeto entero.
2. Traza el esqueleto. Al diseñar **N** decide dónde se junta la diagonal con ambos fustes. Al diseñar **O** enfrenta el blanco interior al de los lados. En el ejemplo de teatro el óvalo rebasa las rectas por arriba y abajo para compensar su menor masa de contacto. No apliques un porcentaje fijo a todos los estilos.
3. Haz los contornos con extremos horizontales y verticales donde la curva cambia de dirección. Conserva tiradores colineales en empalmes suaves. Para vértices utiliza un nodo angular. Evita duplicar nodos en uniones y revisa el contorno sin pintura. Una Z final cierra la forma sin un punto casi coincidente.
4. Abre contraformas reales con subtrazados en sentido inverso o una regla de relleno probada. Coloca una banda de otro color detrás para confirmar que el hueco muestra el fondo. Un falso hueco pintado de blanco fracasa al mover la pieza.
5. Ajusta primero el blanco **dentro** de las letras. Después recorre pares, grupos de tres y la palabra completa en miniatura. Una unión entre dos letras debe añadir un gesto y mantener ambas lecturas. Si B se confunde con R o se pierde el punto de una i, vuelve al esqueleto.
6. Guarda cada glifo original en curvas con su función reconocible. Conserva texto editable para las frases y el nombre accesible en una capa de texto o transcripción adjunta. Rotulación dibujada a mano es geometría editable, no una fuente reinstalable. No distribuyas archivos de fuentes sin permiso.

## Profundidad que sobrevive al cambio de texto

Elige plano de fondo, palabra, elemento que cruza y primer plano. No añadas los cuatro si con dos basta. Dibuja una línea mental desde el ojo hasta la escena y decide en cada intersección cuál objeto tapa al otro. Mueve la pieza en una copia para confirmar que se mantiene la relación.

**Arco que teje el título.** Separa en dos el elemento que pasa de atrás hacia delante. Coloca el arco posterior bajo el nombre y el anterior encima. Usa las mismas coordenadas y tangentes para los extremos de ambas mitades. Si hay metal, alinea los reflejos o justifica la unión con una bisagra real. Evita que una luz coincida con el único trazo que distingue la E de la F.

**Persona frente al titular.** Coloca primero la imagen completa. Sitúa el texto donde haya contraste. Duplica solo el sujeto de primer plano en registro exacto. Máscara y fotografía deben compartir escala, origen y rotación. Si el retrato cubre ojos de letras, pruebas de fecha, una negación o los rasgos de una marca, ajusta el salto o la imagen antes de añadir contorno. Mira los dos bordes a magnificación y confirma que en el móvil no aparezca una cabeza con halo.

**Volumen gráfico.** En un rótulo de tinta plana, prueba perfil desplazado, interlínea de papel y cara. Mantén una sola dirección de fuga. En una extrusión continua une las caras visibles y reconstruye los huecos. En un efecto de impresión intencionalmente escalonado conserva el ritmo de copias. Nunca apliques el desplazamiento al cuerpo de lectura.

**Escala de distancia.** Diferencia fondo, medio y frente mediante tamaño relativo, nitidez, contraste local y oclusión. Un fondo de mucho contraste se adelanta aunque esté debajo en la pila. Revisa también sin color. Una sombra de contacto pertenece al borde que recibe la sombra, no a toda la caja de texto.

## Control en cuatro vistas

- Solo contornos, para verificar nodos, aperturas, tildes y zonas comunes.
- Solo palabra a tamaño de lectura, para comprobar la transcripción. Prueba explícitamente «NO» y «NO,» en el estudio de voz.
- Palabra con primer plano, para asegurar que cambia la profundidad sin perder el mensaje. Oculta el frente y examina la diferencia.
- Exportación final a 360 px y detalle a tamaño real. Comprueba pares problemáticos, finos, transparencias, cruces y punto de lectura. Usa [visibilidad](visibilidad.md) para detectar texto nativo completamente oculto. Los glifos dibujados exigen prueba visual.

En el repositorio completo, `studio/atlas/teatro.py` contiene los trazados N, O y coma. `studio/atlas/orbe.py` muestra los cuatro glifos con contraformas y el arco dividido. Las dos soluciones resuelven problemas distintos. No las conviertas en logotipos de la siguiente marca.

## Tres maneras de hacer que el texto gobierne el espacio

**La palabra como objeto.** En [ASA](../gallery/edicion/tienda.jpg) dibuja primero los dos apoyos y la contraforma de la A. Repite la geometría de la segunda A y compensa los blancos frente a las dos curvas de la S. Interrumpe una unión si el encuentro destruye el contorno legible. Conserva la grafía exacta en el nombre de capa o en una copia editable cuando pases a curvas. El resto de datos debe poder corregirse sin rehacer el rótulo.

**La palabra como bisagra.** En [Moda](../gallery/edicion/moda.jpg) «De frente» y «Por detrás» rotan en lados opuestos. La rotación hace de lomo. El vestido permanece en su orientación documentada. Mantén horizontal la frase que explica el detalle si la acción depende de leer deprisa. Verifica márgenes desde el glifo ya rotado y la tilde de DETRÁS. Si la tipografía real ocupa otro ancho, cambia el cuerpo, la caja o un corte autorizado antes de deformar caracteres.

**La palabra como plano intermedio.** En [Música](../gallery/edicion/musica.jpg) el músico pasa delante del extremo de la S. Se conserva el arranque de la palabra, la curva interna y la lectura de las dos oes. Antes de llevar una silueta al frente identifica la parte irreemplazable de cada letra. Deja intactos puntos decimales, porcentajes, diacríticos, códigos y contraformas decisivas. Revisa también el contraste sobre cada zona que atraviesa la tinta.

## Corte, ancho y compensación

Prueba con el texto final más largo, el más corto, un número y una línea con acentos. Mide el ancho de tinta y los huecos ópticos en el archivo exportado. En un titular que ocupa varias líneas ensaya dos particiones leídas en voz alta. Conserva juntas unidad y cifra, negación y verbo, preposición y término si la pausa los rompe. Una palabra sola merece línea propia cuando cambia el sentido.

Elige un condensado real si los caracteres necesitan altura para poder leerse a distancia. En una línea corta prueba una familia más ancha antes de abrir el espaciado. Para cifras comparables alinea unidades y separadores. Una palabra de gran tamaño puede parecer más pesada que su compañera con el mismo cuerpo. Ajusta por superficie de tinta, ascendentes, inclinación y remates. Compara al 100 % y en miniatura. Para un cambio de fuente repite además la prueba con la línea más próxima a cada borde.

## Experimentar con una palabra sin perder su lectura

Haz un testigo con texto editable y el significado completo. Nombra la idea física que probarás, como dividir, entrelazar, comprimir, sostener o dejar pasar luz. Elige una palabra que contenga el conflicto y deja los demás mensajes en tipos que se puedan corregir. Si se puede intercambiar el efecto con el de cualquier otro título sin perder el sentido, vuelve al verbo.

### Cuándo diseñar letras nuevas

| Problema | Primer ensayo | Condición para conservarlo |
|---|---|---|
| Un titular no cabe | Compara partición, familia condensada real, eje de ancho disponible e interletrado óptico. Cambia una sola variable por prueba | La línea sigue teniendo huecos interiores, signos y pausas reconocibles |
| Una acción atraviesa el nombre | Localiza los trazos que admiten interrupción y dibuja un frente y un fondo independientes | La palabra se recupera aun si el lector empieza mirando el objeto |
| Dos términos se responden | Empareja alturas aparentes con dibujos de contraste distinto o un cambio controlado de peso | Se sigue leyendo la relación y las dos voces no compiten por todas las palabras |
| La cifra es el motivo | Conserva dos rasgos que la distingan, ensaya el cruce y repite cifra y unidad en texto | La cifra se lee fuera de contexto y el dato completo se puede copiar |
| Una letra funciona como ventana | Prueba la foto completa debajo, el contorno compuesto sobre ella y el dato fuera de la máscara | El detalle visible sigue aportando información y la contraforma conserva su dirección |
| La palabra necesita un gesto original | Dibuja primero los dos glifos difíciles y una letra que fije el grosor. Construye el resto en relación con ellos | Puede leerse en una tinta, antes de aplicar textura o profundidad |

### Taller de MEDIA

La propuesta de [Media hogaza](../gallery/miga/media.jpg) corta la palabra y permite pedir media. Guarda la grafía literal también fuera de los contornos. El estudio la recupera en «Con media basta» y «Media hogaza». Las cinco letras son vectores editables por nodos. El texto de servicio se conserva como texto nativo.

1. Prueba la palabra entera y luego las filas ME y DIA. La primera fila tiene dos masas anchas. La segunda compensa la I estrecha con el volumen de D y A. Alinea por extremos visibles en vez de dar la misma anchura a cada caja.
2. Fija los hitos. La M necesita el ángulo interior y dos apoyos, la E los tres brazos, la D su contraforma curva y el asta, la I una barra separada y la A un ojo abierto y su travesaño. Ajusta separaciones mirando el blanco resultante. Protege tildes y puntos en otras palabras.
3. Dibuja en una tinta. Invierte el recorrido de los huecos cuando lo precise la regla de relleno. Revisa D y A sobre dos fondos. Si el hueco se rellena, corrige el trazado compuesto antes de duplicar la palabra.
4. Genera dos instancias del mismo dibujo. Deja la clara completa y limita la amarilla con un plano diagonal. En otra capa abre una franja del color del soporte. En esta mesa de 1080 la franja mide unos 45 px en vertical. Su ángulo corta bordes de E y D sin borrar el centro de la A. En un fondo fotográfico usa una máscara que realmente deje ver el soporte.
5. Prueba el cruce al ancho de publicación y a 360 px. Si la I parece un fragmento de D, recupera separación. Si la E se vuelve F, baja el cruce o ensancha su pie. Si se perciben dos palabras independientes, reduce el salto vertical, recupera una alineación o vuelve a la línea completa.
6. Haz que el siguiente plano responda al gesto. La miga expuesta enseña la superficie del corte. En el cierre se mantiene la silueta y cambia el rebanado. El corte tipográfico ya terminó su trabajo.

### Taller de la cifra atravesada

En [Horno](../gallery/miga/horno.jpg) dos aros hacen el ocho. El de abajo es más ancho. Una faja inclinada cruza la cintura y la línea «Recién salido» sigue su ángulo. Sus contraformas quedan libres. Tapa la línea inferior y comprueba qué se interpreta. En un comercio el ocho podría ser precio, hora, cantidad o aniversario. La pregunta «¿A qué hora?» resuelve la categoría. En la segunda página los dos aros pasan a ser relojes. Las cifras digitales permiten distinguir mañana y tarde sin depender de la aguja.

Cuando el encargo requiera comunicar una hora exacta ya en la portada, escribe la hora completa en texto nativo junto al motivo. Nunca ocultes decimales, signos de moneda, porcentajes, plazos, negaciones o unidades bajo el argumento del juego visual.

### Banco de sustitución y decisión

- Para cada rótulo vivo guarda familia y variante reales, cuerpo, ancho de tinta, tracking, separación entre líneas, altura de mayúscula y distancia al borde relevante. Indica la unidad del programa. Un valor de tracking no se traslada literalmente entre motores.
- Compara tres exportaciones con la misma caja. Una original, una con espaciado ajustado y otra con la palabra decisiva en peso superior. Si el peso nuevo se adueña del primer foco sin justificación, vuelve al anterior. Si se cierran pares puntuales, corrígelos antes de abrir la línea entera.
- Ensaya una sustitución difícil. En un cartel de día cambia «hoy» por «miércoles» en una copia. En una promoción prueba 8 y 18 con su unidad. Decide qué remonta a otra línea, qué parte admite una variante más estrecha y cuándo toca dibujar otro rótulo. Nunca liberes el archivo de prueba como oferta real.
- Haz una lectura literal sin contexto y una segunda lectura con la pieza completa. En glifos dibujados revisa especialmente B/8, O/0, I/l/1 y el interior de R, A y D. Un informe automático de objetos de texto no examina esas formas. Si una lectura alternativa afecta el dato, corrige la portada aunque se aclare al deslizar.

Los estudios completos están en `studio/miga/media.py` y `studio/miga/horno.py` dentro del repositorio. Para decidir una negrita o condensación antes de dibujar consulta [pruebas de espaciado](espaciado.md).
