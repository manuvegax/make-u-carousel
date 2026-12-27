# Make U Carousel

Tres skills en español para analizar referencias, escribir el encargo y producir una publicación editable en ArtCraft. Sin maquetación web. No publican en redes.

| Skill | Cuándo usarla |
|---|---|
| [Carousel Prompt](skills/carousel-prompt/SKILL.md) | Preparar un prompt autónomo para otro agente, adaptar instrucciones o corregir un encargo fallido |
| [Make U Carousel](skills/make-u-carousel/SKILL.md) | Diseñar, mejorar, comparar o revisar un carrusel, un post único o páginas animadas |
| [Reverse Post](skills/reverse-post/SKILL.md) | Desarmar un post, imagen o carrusel página a página y trasladar el mecanismo a otra marca |

## Atlas 2.2 · Seis formas de resolver la segunda página

[Descargar 26 maestros de VectorCraft, 26 PNG y textos alternativos](https://github.com/manuvegax/make-u-carousel/releases/download/v2.2.0/Atlas-ArtCraft-2.2.zip) · [Leer las decisiones de diseño](skills/make-u-carousel/references/atlas.md) · [Reproducir los estudios](studio/atlas/LECTURA.md)

La primera lámina abre una pregunta. La segunda permite reconocer una causa, probar una frase, medir una colisión o ver dos usos de un producto. Las seis tiras viajan con la skill. Cinco series se construyen con geometría y texto. Álbum incorpora dos imágenes sintéticas del repositorio. Las escenas de deporte y familia son ficticias. Las piezas de producto e interiorismo son conceptos. No son resultados de campañas.

### Teatro · lo que cambia una coma

![Rótulo, contraste entre dos pronunciaciones, dirección de escena y ejercicio](skills/make-u-carousel/gallery/atlas/teatro.jpg)

### Ciclismo · el compañero que no aparece en la clasificación como ganador

![El dorsal 41 gana con la rueda del 12](skills/make-u-carousel/gallery/atlas/ciclismo.jpg)

### Álbum · la persona detrás de la cámara

![Una silla vacía, el reflejo en el objetivo, un temporizador y la foto compartida](skills/make-u-carousel/gallery/atlas/album.jpg)

### Cocina · cuando dos aperturas se solapan

![La planta revela el problema imposible de ver con los cajones cerrados](skills/make-u-carousel/gallery/atlas/cocina.jpg)

### Luna · de la estampa al modelo físico

![Día y noche en la Luna, experimento y distinción de un eclipse](skills/make-u-carousel/gallery/atlas/luna.jpg)

### Orbe · cuánto cuenta el detalle de una joya

![Aro entrelazado con letras, prueba de dos usos, detalle del colgante y perfil](skills/make-u-carousel/gallery/atlas/orbe.jpg)

### Cómo usar las guías

- Si el contenido se agota tras la portada empieza por [la segunda lámina](skills/make-u-carousel/references/segunda.md). Al solicitar un prompt autónomo usa [Carousel Prompt](skills/carousel-prompt/references/segunda.md) y para el análisis de una referencia consulta [Reverse Post](skills/reverse-post/references/profundidad.md).
- Para dirigir una pieza nueva elige [la evidencia propia del sector](skills/make-u-carousel/references/sector.md). Selecciona las técnicas que necesite el encargo entre [lettering y profundidad](skills/make-u-carousel/references/rotulacion.md), [ilustración vectorial](skills/make-u-carousel/references/ilustracion.md), [fotomontaje](skills/make-u-carousel/references/montaje.md) y [acabados](skills/make-u-carousel/references/acabados.md).
- Si trabajas con máscaras y texto nativo comprueba [qué desaparece en el render](skills/make-u-carousel/references/visibilidad.md). La prueba detecta objetos sin contribución visible. No sustituye la lectura en pequeño ni la revisión de glifos parcialmente cubiertos.

> $make-u-carousel Diseña una serie para una editorial sobre la diferencia entre papel estucado y sin estucar. Usa mis muestras autorizadas. Quiero que en la segunda lámina pueda comparar el mismo fragmento impreso en ambos soportes. Conserva la voz de la marca y entrega archivos editables.

> $reverse-post Mira este post que me gusta. Dime qué entiendo en la segunda página que no sabía en la primera, cómo está construido el cruce de letras y fondo y qué cambiarías para mi producto.

## Taller 2.1 · Dos rediseños

[Descarga los ocho originales de VectorCraft con sus exportaciones](https://github.com/manuvegax/make-u-carousel/releases/download/v2.1.0/Taller-2.1.zip). Las dos series se producen con trazados, formas y texto nativo. No requieren fotos ni generadores.

**Andén** · En la primera [versión de productividad](studio/previews/mesa.jpg) seis objetos rodeaban la pregunta. Ahora el plazo marca la estructura. Un panel da la hora, el billete sirve de borrador y el último vagón se lleva al pasajero.

![El tiempo disponible pasa de diecisiete a ocho minutos y la última pregunta se guarda para mañana](studio/previews/anden.jpg)

**Habitación 306** · La primera [lección de escritura](studio/previews/palabras.jpg) empezaba dando la instrucción. Aquí la palabra se descubre en una escena. La puerta se mantiene cerrada para que el lector entienda qué la vuelve inquietante.

![Un ojo, una puerta de hotel y la corrección de un adjetivo preceden a la sombra bajo la puerta](studio/previews/hotel.jpg)

### Reproducir y revisar

Se probaron con VectorCraft 0.24.1 en Windows, Python 3.13, Pillow, Impact, Times New Roman, Courier New y Arial. Las fuentes no se distribuyen. Ejecuta desde la raíz con destinos nuevos.

```sh
python studio/editorial.py all --out work/taller
python skills/make-u-carousel/scripts/proof.py --out work/lectura.png work/taller/hotel/01.vectorcraft work/taller/hotel/02.vectorcraft work/taller/hotel/03.vectorcraft work/taller/hotel/04.vectorcraft
```

La primera fila contiene el diseño completo. En la segunda se oculta el texto nativo seleccionable. Permite revisar el efecto del dibujo sobre la lectura. No asigna puntuaciones de calidad. Consulta [criterio de edición](skills/make-u-carousel/references/criterio.md), [encargos ejecutables](skills/carousel-prompt/references/encargo.md) y [análisis de referencias](skills/reverse-post/references/contraprueba.md).

## Estudios anteriores · 2.0

[Descargar los 29 documentos de VectorCraft y sus PNG](https://github.com/manuvegax/make-u-carousel/releases/download/v2.0.0/Estudios-ArtCraft.zip) · [Catálogo de 24 ideas](skills/make-u-carousel/gallery/catalog.json) · [Cómo pasar de una referencia a otra marca](skills/make-u-carousel/references/transferencia.md)

**Ventanas** · Un intercambio de luz entre dos casas. Cuando alguien se muda, el encuadre cambia. Toda la escena se construye con geometría editable.

![Dos ventanas se encienden por turnos y la última llega por mensaje](studio/previews/ventanas.jpg)

**Palabras** · La edición de una frase se convierte en la ilustración. Tres objetos abren dos historias posibles.

![Lección de escritura mediante un tachado, tres elementos y una pregunta](studio/previews/palabras.jpg)

**Trayectos** · Una variable cambia la decisión. Las unidades y el tiempo de espera se muestran en la comparación.

![Rutas A y B comparadas por distancia, velocidad y espera](studio/previews/trayectos.jpg)

**Higo** · Del color de una fruta a la proporción en que aparece en una habitación.

![Higos y plato, paleta, manta y butaca](studio/previews/higo.jpg)

**Bosque** · Una secuencia de escalas sigue la semilla en lugar de enumerar etapas.

![Piña, semilla alada, raíz y brote con textura de grabado](studio/previews/bosque.jpg)

**Cena** · Una ausencia se cuenta dos veces. Primero con un plato y después con una silla.

![Dos escenas por página dan paso a un mensaje y una silla disponible](studio/previews/cena.jpg)

**Mesa** · El tiempo se acorta y desaparecen los objetos que compiten por la atención.

![De un escritorio lleno a una acción que se puede retomar](studio/previews/mesa.jpg)

### Cómo reproducirlos

Con el repositorio completo, Python 3.10+, la CLI de VectorCraft y fuentes Arial, Arial Black, Georgia y Courier New disponibles, ejecuta desde la raíz en una carpeta de salida nueva. Se probó en Windows con VectorCraft 0.24.1. Si la CLI está en otra ubicación usa la opción --cli con su ruta.

```sh
python studio/design.py ventanas --out work/ilustracion
python studio/design.py all --out work/estudios
python skills/make-u-carousel/scripts/gallery.py arquitectura --full
python skills/reverse-post/scripts/compare.py skills/reverse-post/examples/synthetic.csv --metric saves
```

Ventanas, Palabras y Trayectos funcionan incluso sin la carpeta de imágenes. Las otras cuatro series integran recursos raster generados para estos estudios, incluidos en studio/assets. El texto y las formas nativas son editables. Las fotos e ilustraciones raster no están vectorizadas. La reconstrucción no utiliza servicios de generación. Los ejemplos son experimentos editoriales, sin resultados de campaña atribuidos.

Para un encargo nuevo lee [dirección con recursos reales](skills/make-u-carousel/references/recursos.md). Elige una forma de explicar la idea que sea posible en tu entorno. Las referencias de Pinterest y los generadores son opcionales. Si una foto acredita un hecho, pide la original cuando sea indispensable.

### Estudiar un post

> $reverse-post Analiza las páginas adjuntas. Identifica en cuál cambia lo que espero del final. Usa esa operación para enseñar restauración de muebles con un corte vectorial y entrega el carrusel en ArtCraft.

Usa archivos propios o el [conector opcional de Top Carousels](https://topcarousels.com/connect-to-ai) siguiendo sus [condiciones](https://topcarousels.com/terms). Consulta el [procedimiento de inspección](skills/reverse-post/references/mcp.md). La galería no redistribuye las publicaciones estudiadas. El [indicador relativo](https://topcarousels.com/blog/what-is-an-outlier-carousel) no mide retención por página. Para comparar guiones lee [medición](skills/reverse-post/references/medicion.md). El CSV de ejemplo es sintético.

## Ejemplos

> $carousel-prompt Quiero un prompt para Claude Code. Enseña con un carrusel por qué dos titulares con las mismas palabras pueden provocar lecturas distintas. Usa ArtCraft y deja el texto editable.

> $make-u-carousel Haz ese carrusel. Tú eliges la dirección de arte. El lector debe poder aplicar la regla del cierre a su próxima portada.

> $make-u-carousel Mejora solo el contraste de la tercera página. Mantén fotos, textos y las demás láminas.

> $make-u-carousel Anima en AniCraft únicamente el paso de una palabra de primer plano al fondo. Conserva la versión estática.

## Instalación

Copia cada carpeta de skills en el directorio de skills de tu agente, por ejemplo ~/.codex/skills o ~/.claude/skills, y abre una nueva sesión. Si usas enlaces de directorio al clon local, las actualizaciones se comparten. Conserva tus cambios antes de actualizar. Las guías son independientes. El generador no necesita ArtCraft para redactar un prompt.

Para producir, instala las aplicaciones de [ArtCraft](https://github.com/storytold/vectorcraft) que necesites y consulta su registro de comandos. El asistente de archivos usa Python 3.10+ y las CLI de VectorCraft o AniCraft. Para el control de exportaciones se necesita Pillow 10 o superior. Las aplicaciones, fuentes, material del usuario y servicios externos no se incluyen.

## Prueba local desde la raíz

```sh
python skills/make-u-carousel/scripts/artcraft.py doctor
python skills/make-u-carousel/scripts/artcraft.py vector --steps examples/cover.json --out work/cover
python skills/make-u-carousel/scripts/artcraft.py animate --steps examples/poses.json --out work/poses
python skills/make-u-carousel/scripts/review.py sheet --out work/mobile.png work/cover/preview.png
python skills/make-u-carousel/scripts/review.py contrast 171716 F4EFDF
python -m unittest discover -s tests
```

Usa un destino nuevo en cada ejecución. La portada de demostración utiliza Arial si está disponible. El ejemplo de AniCraft es una prueba mínima de dos poses. El informe de contraste usa sRGB y 4,5:1 como referencia interna. Para fondos complejos consulta la [guía de revisión](skills/make-u-carousel/references/revision.md). Revisa todo lote antes de ejecutarlo. Los auxiliares no son una caja de arena.

## Guías de producción

[Tipografía](skills/make-u-carousel/references/tipo.md) · [Composición](skills/make-u-carousel/references/composicion.md) · [Ilustración y capas](skills/make-u-carousel/references/capas.md) · [Narrativa y difusión](skills/make-u-carousel/references/editorial.md) · [Producción nativa](skills/make-u-carousel/references/artcraft.md) · [Movimiento](skills/make-u-carousel/references/movimiento.md) · [Revisión](skills/make-u-carousel/references/revision.md)

El alcance depende del público y de la distribución. Las reglas de difusión se evalúan como hipótesis con datos autorizados. No hay garantía de viralidad.
