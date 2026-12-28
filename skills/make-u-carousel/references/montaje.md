# Fotomontaje editorial y dirección fotográfica

Antes de recortar decide qué relación existe entre las imágenes. Un documento necesita conservar su contexto. Una ficción puede superponer tiempos. Una ficha comercial necesita proteger el producto real. Elige una sola lógica de integración por escena. Consulta [recursos](recursos.md) para permisos, calidad y alternativas locales.

## Mesa de material

Haz una lista privada con original, uso permitido, papel en la secuencia, resolución después del recorte, luz principal, punto de vista, dirección de mirada y zona libre de detalle. Revisa el archivo completo antes de elegir miniaturas. Distingue una referencia de estilo, un activo para publicar y una prueba documental.

| Lo que pide la pieza | Qué recoger | Qué evitar |
|---|---|---|
| Retrato intervenido | Cabello y hombros con margen, textura de piel real, orientación de la mirada | Cambiar gesto, cuerpo o identidad para rellenar un hueco |
| Producto con una prueba | Vista de conjunto, ángulo verificable y macro del detalle | Fabricar un beneficio con retoque o cambiar el color del SKU |
| Álbum o memoria | Dos momentos vinculados por un objeto, una anotación o la persona que toma la foto | Anonimizar una historia ajena y presentarla como experiencia propia |
| Collage deliberado | Un corte heroico, un fragmento que aporta contexto y una regla de papel o escala | Pegar añadidos que no modifican la lectura |
| Comparación de proceso | Origen y resultado en condiciones comparables | Alterar contraste o escala de forma que fabrique una mejora |

Si una foto es una reconstrucción o un recurso sintético identifícalo en la entrega y, si se podría confundir con evidencia, también en la pieza o pie. No envíes material a otro servicio sin permiso.

## Construir un recorte que aguante el primer plano

1. **Encuadre.** Localiza el borde más informativo. Estima el área útil en píxeles. Para un destino de 900 × 600 y un recorte de 450 × 300 cada eje se amplía por dos. Prueba el detalle real, reduce el uso o cambia la técnica. Una interpolación mayor no recupera detalle. Declara las ampliaciones relevantes.
2. **Pila.** Conserva el original al margen de los derivados. Para contornos duros como metal, cerámica o papel recortado, usa curvas editables. Para pelo, tejidos translúcidos, humo o desenfoque elige una máscara de valores en PhotoCraft si está disponible. No endurezcas todo el perímetro. Para material opaco agujereado comprueba los huecos reales.
3. **Descontaminación.** Mira el recorte sobre claro, oscuro y un color complementario. Si hay franja blanca, comprueba si viene de la cobertura semitransparente del fondo original o de un trazado demasiado amplio. Corrige solo el tramo afectado y conserva reflejos legítimos. El halo irregular no se arregla aplicando la misma contracción a todo el objeto.
4. **Perspectiva.** Mantén un plano de apoyo y una escala compartidos. Un cilindro tiene coherencia de eje entre sus elipses. Una sombra de apoyo nace junto a la base. Si mezclas tiempos o tamaños incompatibles, deja explícito el mecanismo de collage, como una copia pegada sobre otra o una doble exposición.
5. **Luz.** Localiza el lado iluminado y el valor más oscuro de cada foto. Decide un fondo, luego la exposición, la temperatura y la saturación del sujeto. Separa una sombra de contacto corta de una sombra proyectada más larga que sigue la superficie. Una sombra que envuelve igual todos los lados sugiere pegatina. Úsala solo si ese es el objeto.
6. **Integración.** Empata escala de textura y foco por plano. Mantén el texto principal fuera de la textura destructiva. Para un reflejo delimita la superficie, conserva un destello de esa superficie e introduce la segunda escena dentro de la máscara. Evita afirmar que el reflejo existía en un documento real.
7. **Salida.** Reabre sin depender de rutas privadas. Si el material está vinculado incluye los activos autorizados con rutas recuperables. Si está incrustado, revisa licencias y metadatos igualmente. En una publicación pública evita originales privados en capas ocultas, comentarios, rutas de usuario y metadatos de localización.

## Tres recetas con decisión de capas

**Fotografía que atraviesa una frase.** Fondo completo → titular real → recorte parcial del sujeto en registro → texto de apoyo en aire. Los huecos entre dedos o cabello muestran las letras de detrás. Si no hay un borde que se justifique, integra en el espacio negativo del original.

**Imagen dentro de un objeto.** Papel → sombra de la cámara → recorte de la cámara → foto registrada dentro del objetivo → borde óptico y destello → texto en una capa nueva. La serie Álbum utiliza dos recursos raster del estudio. Los trazados de cámara y cinta corresponden a esos archivos específicos. Con otra fotografía hay que volver a dibujar las máscaras. El enfoque deliberadamente suave conserva la idea de una copia doméstica.

**Comparación de archivo.** Registra dos imágenes por un punto físico común. Conserva una porción fija del encuadre en las dos páginas y amplía solo el cambio. Diferencia fotografía, simulación y anotación. Para documentos históricos conserva el pie y atribución originales cuando proceda.

## Trampa de máscara en VectorCraft

En la versión ensayada se utilizó una capa nueva, `file.place` con `link=false`, `object.cropImage`, `object.setBounds`, un contorno superior y `layer.clippingMask.toggle`. La capa continúa recortando lo que añadas a continuación. Crea otra capa para el rótulo exterior y comprueba que no siga dentro de la máscara. La forma puede estar en el archivo y desaparecer en el PNG. Compruébalo con [la prueba por objeto](visibilidad.md) y visualmente sobre el exportado.

Un documento que contiene fotografías incrustadas y geometría editable sigue siendo mixto. No anuncies que recuperaste vectores, detalle o profundidad de campo que no están en el material.

## Editar una secuencia a partir de un archivo limitado

Separa el tipo de imagen de la operación de montaje. Un bodegón pintado puede enseñar a componer un díptico gastronómico, pero no documenta el plato de un restaurante. Una cianotipia funciona como objeto gráfico. El crédito pertenece a la obra, y la cubierta de libro que se diseña con ella es una propuesta distinta.

| Intención | Mantener | Cambiar | Control |
|---|---|---|---|
| [Catálogo de moda](../gallery/edicion/moda.jpg) | Proporción, orientación, color y relación con el borde inferior | Vista frontal, trasera, detalle, etiqueta | No igualar alturas recortando la cola. Tampoco deducir medidas de fotos tomadas a escalas diferentes |
| [Bodegón editorial](../gallery/edicion/gusto.jpg) | Indicios de que los detalles pertenecen al mismo cuadro | Plano amplio, ventanas diagonales y recorte circular | Los rótulos deben quedar junto al detalle que explican. Una descripción creativa debe poder distinguirse del crédito |
| [Cianotipia](../gallery/edicion/firma.jpg) | Eje de la rama y procedencia | Ocupación de la cubierta, espacio del título | Comparar las dos cubiertas al mismo tamaño. El ejemplo fallido queda confinado a la zona indicada |
| [Escena de calle](../gallery/edicion/barrio.jpg) | Escala de personas, inclinación y contexto del muro | El nuevo cartel se superpone y luego ocupa toda la mesa | Diferenciar la intervención contemporánea del archivo y verificar el texto de servicio fuera de la foto |
| Retrato documental autorizado | Expresión, detalles identificativos consentidos y relación de la mirada con el espacio | Plano de contexto, gesto, entorno que lo explica | El primer plano conserva el contexto suficiente para evitar atribuir una emoción o un testimonio falso |
| Producto real en uso | Iluminación y distancia comparables, tono fiel en la medida posible | Plano limpio, punto de contacto, detalle de desgaste | Si una imagen no demuestra la afirmación, cambia la afirmación o pide el original necesario |

## Encuadre reversible y panorámica continua

En cada mesa coloca el original incrustado. Para un recorte de origen (izquierda, arriba, ancho, alto) y destino (x, y, ancho final), calcula una sola escala k = ancho final / ancho. El origen de la imagen completa queda en (x − izquierda × k, y − arriba × k). Escala ambas dimensiones del original por k. Una máscara de ancho final y alto × k limita la vista. Cierra la máscara y abre otra capa para los textos. Conserva una copia sin recorte si luego se requiere reencuadrar.

En [Venecia](../gallery/edicion/viajes.jpg) se eligió una banda de 3120 × 1300 píxeles de la pintura. Las tres ventanas arrancan en x = 90, 1130 y 2170 con y = 648. Cada una mide 1040 × 1300 en el original. El límite derecho de una coincide con el izquierdo de la siguiente. El cierre reúne exactamente la misma banda. Comprueba orillas, arcos, horizonte y escala en los contactos. El texto deja libre la costura útil. Diseña para que siga funcionando si la plataforma muestra una separación entre páginas.

Antes de ampliar un recorte revisa su resolución efectiva. En este ejemplo pasar de 1040 a 1080 implica una pequeña ampliación. La textura visible procede del original. No prometas recuperar información ausente. Si una costura exige recomponer o extender una imagen que sirve como evidencia, conserva los límites del archivo y cambia de dirección.
