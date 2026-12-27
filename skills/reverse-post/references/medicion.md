# Rendimiento y guion

Un post de una galería de éxitos fue seleccionado por su resultado. Aunque todos los ejemplos contengan una técnica, se desconoce cuántos fracasos la contienen también. No calcules tasas de éxito con ese conjunto.

## Lectura de evidencia

| Evidencia | Alcance permitido |
|---|---|
| Solo imágenes | Diagnóstico de composición y escritura |
| Imágenes y múltiplo de la plataforma | Descripción del rendimiento relativo según su definición |
| Historial autorizado, misma ventana y controles comparables | Asociación local y excepciones |
| Experimento bien asignado con hipótesis previa | Estimación del cambio medido en esas condiciones |

La documentación pública de Top Carousels explica un múltiplo basado en likes y comentarios respecto de la mediana de hasta veinte carruseles cercanos de la cuenta. No mide lectura, envíos, guardados ni conversiones. Una base diminuta puede inflar el cociente. Verifica la definición vigente en [la fuente](https://topcarousels.com/blog/what-is-an-outlier-carousel).

## Evaluación con historial propio

Usa `python scripts/compare.py datos.csv --metric saves` desde la skill. Encabezado de ejemplo en [el CSV ficticio](../examples/synthetic.csv). Una fila por post, sin datos personales. Codifica el mecanismo antes de mirar resultados. Mantén una misma cuenta, formato, tema, objetivo, ventana, distribución, colaboración, incentivo y periodo comparable dentro de cada grupo. Incluye todas las piezas elegibles en ese periodo, incluso las que no funcionaron. Marca los datos que falten como vacíos. En campaign usa un bloque temporal o campaña comparable, no un ID diferente en cada publicación.

El auxiliar informa por patrón del tamaño y mediana de eventos por mil cuentas alcanzadas, comparados con el resto de patrones del mismo grupo. Muestra ambos lados de la mediana. La cifra mínima por lado es una precaución descriptiva configurable y nunca acredita significación. Una mediana de control cero impide calcular un múltiplo. Conserva la diferencia absoluta. Si la cuenta cambió mucho, acota el periodo.

Para descubrir un fallo revisa un ejemplo alto y uno bajo del mismo mecanismo. ¿Cambió la primera prueba, la legibilidad, el tema, la comunidad que lo recibió, una colaboración o la oferta? Formula una hipótesis rival. Si se quiere aislar la apertura deja constantes cuerpo, arte, cierre, audiencia y ventana. Define con antelación la métrica y el coste secundario máximo. Distingue una prueba orgánica exploratoria de una asignación aleatoria. Nunca atribuyas automáticamente una caída a una página sin datos de navegación.

Una pieza de baja difusión puede convertir bien. Si faltan los datos de negocio, déjalo abierto. No intercambies comentarios por ventas. No fabriques indicadores de retención.
