# Antes de entregar

## Inspección editorial

Lee solo las portadas o las primeras líneas. ¿Se identifica el tema y el beneficio? Vuelve a leer la segunda página de forma aislada. ¿Añade prueba? Recorre la secuencia completa. Confirma el cumplimiento de la promesa, voz, cifras, tildes, nombres, atribuciones y condiciones. Revisa que el pie añada contexto y no sea imprescindible para descifrar el diseño. Si procede, redacta texto alternativo por página con mensaje, información visual necesaria y relaciones clave de los datos.

## Inspección de archivos

Ejecuta `python scripts/review.py sheet --out revision.png 01.png 02.png` desde la skill, con archivos en el orden de publicación. Requiere Pillow. Abre el resultado y cada exportación relevante al 100 %. Cada columna muestra una página de 360 px de ancho. Esta simulación no acredita pruebas en un teléfono. El comando falla con medidas heterogéneas, duplicados exactos o archivos dañados. Si una repetición es deliberada, justifícala y comprueba por separado las páginas únicas.

1. Revisa en miniatura foco, orden, densidad, tamaño de notas esenciales, lectura de cifras y recorte de portada.
2. A tamaño real busca halos, uniones de máscaras, letras truncadas, ligaduras, texto residual, capas de guía y cambios de color. En panoramas coteja los píxeles a ambos lados de la unión.
3. Abre el maestro, comprueba grupos y texto modificable. Cambiar una palabra en una copia es una prueba útil de editabilidad. Si el original solo era una imagen, no afirmes que recuperaste capas inexistentes.
4. Si cambió solo una página compara las exportaciones no afectadas con el original. Marca las diferencias intencionadas. Si existe video revisa también la guía de movimiento.

## Intersecciones con texto

Si una pieza emplea recortes, relieve o fotomontaje, sigue la [prueba por objeto](visibilidad.md). Haz la verificación visual de glifos parciales y de palabras dibujadas. En una primera entrega, abre la segunda lámina sola. Reúne después la portada, la segunda y el cierre y verifica que la primera ofrece una pregunta específica, la segunda añade una relación comprobable y el cierre modifica la lectura o permite actuar.

## Contraste

Para colores sólidos sRGB usa `python scripts/review.py contrast 171716 F4EFDF`. Objetivo inicial de trabajo de 4,5:1 en información esencial, usando [WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum) como referencia. No certifiques conformidad o legibilidad a partir del color por sí solo. En imagen variable exporta fondo compuesto sin texto, máscara de los glifos y arte final a idéntica escala. Usa `python scripts/review.py local final.png fondo.png mascara.png`. La máscara debe ser opaca en escala de grises con blanco para el núcleo y negro fuera. El comando considera valores desde 250 sobre 255 y compara la tinta final con el fondo en los mismos puntos. Revisa manualmente los mínimos y evita cambios de registro. Si el texto se pierde, busca otra zona, cambia encuadre o modifica solo el fondo receptor antes de añadir contornos.

En series con formatos diferentes verifica cada zona útil según [la adaptación](formatos.md). Inspecciona sujetos, logos y texto por separado. Comprueba el fondo local y los márgenes de la tinta mediante [visibility.py](visibilidad.md). Para una colección compara en [dos hojas de contacto](variedad.md) cómo funciona cada segunda lámina sin su portada.

## Veredicto

Para cada fallo indica página, evidencia, causa, arreglo y nueva comprobación. Distingue «comprobado», «requiere ajuste» y «sin verificar». Entrega archivos ordenados. Una puntuación estética inventada no sustituye la comparación real.
