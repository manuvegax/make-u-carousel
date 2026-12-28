# Decidir el interletrado, el peso y la interlínea

En una pieza nueva prueba con las palabras reales y la fuente disponible. En una corrección conserva una referencia al original. Las preferencias de marca orientan el primer intento. «A veces cierro un poco las letras» da permiso para ensayar una línea más compacta, sin imponerla a todas las líneas del proyecto.

## Qué parámetro resolver primero

| Síntoma observado a tamaño de lectura | Prueba concreta | Cuándo volver atrás |
|---|---|---|
| Un título grande parece una sucesión de letras sueltas | Mantén familia, corte, caja y cuerpo. Compara el valor de origen con −10 y −20 milésimas de em. Si la palabra resiste, prueba un paso adicional | Dos letras se tocan, «rn» se lee como «m», los grupos se apelmazan o la palabra pierde su personalidad |
| Hay un agujero local en «AV», «Ta», «To», «Yo», una comilla o una diagonal | Examina el kerning del par y el ajuste óptico. Corrige ese encuentro antes de alterar la línea entera | Al cerrar el resto las parejas que ya funcionaban se deterioran |
| Una palabra cambia la conclusión y pasa inadvertida | Prueba un semibold o bold auténtico solo en esa palabra, conservando la línea y el color. Lee también la frase con el resto oculto | Se destaca un sustantivo genérico, se pierde una negación o el énfasis altera una cita |
| Un bloque oscuro se cierra en miniatura | Comprueba huecos de a, e, o, B y 8. Retrocede un peso, devuelve aire o aumenta el tamaño aparente | El texto se rompe en trazos demasiado finos. Compara también la versión clara sobre oscuro |
| El rótulo pequeño en versales parece una mancha | Compara su valor inicial con +25 y +50. Si es un crédito breve, prueba más aire dentro de su caja. Conserva el espacio entre palabras | Una etiqueta parece una hilera de iniciales o se desvincula de su dato |
| El párrafo se desborda o queda una palabra suelta | Cambia anchura de columna, salto o edición permitida. Si hace falta, compara un corte más estrecho al mismo alto aparente | El cuerpo necesita apretarse para que quepa la última palabra. Recupera legibilidad y redistribuye |
| Dos líneas compiten o no se reconocen como título | Comprueba el blanco real entre la descendente de una y la ascendente o tilde de la siguiente. Ajusta la distancia entre líneas base | Una «j» toca el separador, las tildes se pierden o la bajada parece parte de otra unidad |

El tracking o interletrado cambia la separación de un tramo completo. El kerning interviene sobre parejas. El peso modifica el dibujo y el ancho que puede ocupar. La interlínea separa líneas base. El ancho de familia o eje de condensación cambia las proporciones de los glifos. No uses una operación para disimular el problema de otra. En escrituras conectadas o complejas conserva la composición propia del idioma y sus ligaduras. No traslades automáticamente ajustes del alfabeto latino.

## Prueba controlada en VectorCraft

![Cuatro pruebas de una misma frase con interletrado y peso diferentes](../gallery/formatos/peso.jpg)

Texto «Hojas en azul», Arial, cuerpo 142, misma posición horizontal. Se midió la caja de tinta visible al ocultar cada objeto en la exportación de 1080 × 1350. Los valores se refieren a este motor y esta instalación.

| Muestra | Interletrado | Peso | Ancho de tinta |
|---|---:|---|---:|
| 1 | 0 | Regular | 840 px |
| 2 | −25 | Regular | 797 px |
| 3 | −25 | Bold en «azul» | 813 px |
| 4 | 0 | Bold en «azul» | 856 px |

La segunda gana 43 píxeles. La tercera devuelve 16 al acentuar la palabra que explica la técnica. En una caja de 820 px la tercera puede entrar sin cambiar el cuerpo. Solo sobran siete píxeles en total. Comprueba además los márgenes y el espacio óptico. Con otra familia, tamaño o fondo, repite la comparación. Para una lectura serena, una caja más ancha o una palabra ya muy compacta puede convenir la primera.

**Cómo decidir.** En trabajos con libertad, mira las primeras dos muestras sin etiquetas, elige cuál se lee mejor y después comprueba la tercera. Compara la cuarta si el cambio de peso altera el ritmo. Mantén la corrección mínima que resuelve el problema. En un titular de cinco palabras es posible que solo una necesite negrita y ninguna precise un cambio de interletrado. Si la jerarquía ya funciona por posición y escala, conserva el peso.

**Prueba de sentido.** En «No repitas el envío» poner el acento únicamente en «repitas» o «envío» puede producir una lectura equivocada por barrido. Prueba «No repitas» como unidad. En una oferta, conserva juntos importe, unidad y condición. En un relato se puede señalar la pausa mediante un salto y dejar las dos líneas en regular. La negrita no es una lista de palabras clave.

## Ajuste al tamaño de la pieza

Con t en milésimas de em, cuerpo s y n intervalos, el cambio aproximado de avance es n × s × t / 1000. Hay doce intervalos en «Hojas en azul». A 142 y −25 la estimación es −42,6 px. Kerning, signos, ligaduras, sustitución de fuente y extremos de tinta pueden cambiar la medición. No uses esta fórmula para convertir a ciegas entre aplicaciones.

- Para el cuadrado de [Hojas en azul](formatos.md), la primera línea mide 396 px y la segunda 409 px. Se equilibran con cuerpos 169 y 131, y espaciado −25 y −20. El hueco de tinta entre líneas es 26 px. Esa relación funciona con estas palabras. Una tilde o una nueva descendente obliga a volver a medir.
- Al pasar al formato horizontal se aumenta el titular y se alinea por la derecha. La primera línea usa −35 y la segunda −20. En el pie se conserva una lectura tranquila. En la Story, el rótulo breve se abre sobre una banda y el título lleva −20. Deja al texto secundario su propio ritmo.
- Cuando cambies fuente, ancho, espaciado, peso o tamaño de salida, revisa de nuevo saltos, pares y márgenes. Si la pieza va a reencuadrarse, mide también la palabra en negrita más cercana al recorte. Ante un conflicto conserva la exactitud y la legibilidad.

## Usar texto nativo

En VectorCraft 0.24.1 la CLI acepta `text.setStyle` con `tracking` en milésimas de em. `text.setRangeStyle` acepta estilo por tramo y kerning. Comprueba siempre el catálogo de tu versión y que el estilo esté disponible. Los límites start y end de estos rangos se expresan en bytes. Calcula el prefijo y la selección codificados en UTF-8. En «Más azul», «azul» empieza en 5 y termina en 9. Una cuenta de caracteres ordinaria desplazaría el rango. Una palabra repetida necesita una ocurrencia identificada expresamente.

Secuencia sobre una mesa de prueba, con un único objeto de texto recién creado y seleccionado. En «Hojas en azul» el tramo 9…13 lleva la negrita.

```json
[
  {"command":"text.create","params":{"text":"Hojas en azul","font":"Arial","style":"Regular","size":142,"x":54,"y":200,"color":"#062d37"}},
  {"command":"text.setStyle","params":{"tracking":-25}},
  {"command":"text.setRangeStyle","params":{"start":9,"end":13,"style":"Bold"}},
  {"command":"select.none"}
]
```

Reabre y compara el maestro con el PNG. Si el motor ignora un ajuste o sustituye el corte, resuelve primero la fuente. No conviertas una línea a curvas solo para salvar la apariencia de una negrita que debía ser editable. Si solo se encargó un retoque puntual, controla que los otros textos y el encuadre conserven la versión aprobada.
