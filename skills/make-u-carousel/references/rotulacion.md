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
