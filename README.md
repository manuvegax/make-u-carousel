# Make U Carousel v3

Cuatro skills en español para analizar referencias, redactar el encargo, dirigir el arte y producir una publicación editable en ArtCraft. Sin maquetación web. No publican en redes.

| Skill | Cuándo usarla |
|---|---|
| [Carousel Prompt](skills/carousel-prompt/SKILL.md) | Preparar un prompt autónomo para otro agente, adaptar instrucciones o corregir un encargo fallido |
| [Carousel Art Direction](skills/carousel-art-direction/SKILL.md) | Convertir un encargo aprobado en una Carta de Dirección de Arte con portada, jerarquía, capas y límites de activos |
| [Make U Carousel](skills/make-u-carousel/SKILL.md) | Diseñar, mejorar, comparar o revisar un carrusel, un post único o páginas animadas |
| [Reverse Post](skills/reverse-post/SKILL.md) | Desarmar un post, imagen o carrusel página a página y trasladar el mecanismo a otra marca |

## Arquitectura de la suite

Usa solo los módulos que requiera el encargo. **reverse-post** analiza la referencia y **carousel-prompt** redacta instrucciones autónomas. Con el encargo aprobado, **carousel-art-direction** fija las decisiones visuales en una [carta de una página](skills/carousel-art-direction/references/carta-de-direccion.md). **make-u-carousel** coordina el trabajo y produce los originales editables en ArtCraft. Si falta la skill de dirección, utiliza sus propias guías.

**Fase 2 recomendada, aún sin implementar.** Se propone **carousel-evidence** para medir referencias y detectar outliers respecto al historial de cada creador, y **carousel-qa** para auditar de forma independiente los originales y las exportaciones finales frente a la carta.

### Dirección de arte antes de producir

> $carousel-art-direction Con el guion aprobado, elige una portada, protege el detalle que demuestra la idea y define tipografía, luz y capas. Indica qué se comprobará a 360 px y qué impide pasar a producción.

La [guía de sistemas y capas](skills/carousel-art-direction/references/sistemas-y-capas.md) distingue criterios de lectura e hipótesis de diseño. Consulta los [límites de la muestra](skills/carousel-art-direction/references/evidencia.md) antes de interpretar las medidas.

Para varias publicaciones de la misma marca, consulta [identidad de serie](skills/make-u-carousel/references/identidad.md) y el [estudio MIGA](studio/miga/LECTURA.md). El repositorio incluye el código, las fotos acreditadas y las [portadas sin firma](skills/make-u-carousel/gallery/miga/portadas-sin-firma.jpg). Las referencias al paquete de trabajo en el estudio describen su estructura local.

## Edición 2.3 · Doce nichos y cuatro formatos

[Descargar 47 originales de VectorCraft con sus PNG](https://github.com/manuvegax/make-u-carousel/releases/download/v2.3.0/Atlas-ArtCraft-2.3.zip) · [Textos alternativos y reproducción](studio/edicion/LECTURA.md) · [Obras y fuentes](studio/edicion/FUENTES.md)

Los doce carruseles nuevos suman 42 páginas. Con los seis del atlas anterior hay un ejemplo terminado por cada uno de los 18 contextos de [dirección por sector](skills/make-u-carousel/references/sector.md). Esta edición añade también cuatro adaptaciones de un post y una hoja tipográfica. Son estudios editoriales estáticos, sin resultados de campaña atribuidos.

### Antes de cambiar el tamaño, vuelve a componer

![Cianotipia de Anna Atkins en una ficha cuadrada, un post 4:5, una Story y una pieza horizontal](skills/make-u-carousel/gallery/formatos/hojas.jpg)

En el cuadrado el título tiene dos líneas y comparte espacio con la imagen. En la Story la fotografía puede salir de la mesa y el texto se mantiene dentro del área reservada. La guía de [colocación y formato](skills/make-u-carousel/references/formatos.md) explica cómo decidir el ancla, el recorte y el espacio de interacción.

En [cuatro muestras del mismo texto](skills/make-u-carousel/gallery/formatos/peso.jpg) la línea ocupa 840, 797, 813 o 856 píxeles según el interletrado y la negrita de una sola palabra. La [prueba de espaciado y peso](skills/make-u-carousel/references/espaciado.md) ayuda a elegir, incluso cuando conviene conservar el original. Hay indicaciones específicas para [pedir la composición a otro agente](skills/carousel-prompt/references/componer.md) y para [estudiarla a partir de una referencia](skills/reverse-post/references/componer.md).

### Galería de secuencias completas

Elige una tira para abrir las páginas en orden. En [variedad entre proyectos](skills/make-u-carousel/references/variedad.md) hay una dirección alternativa para cada caso y una prueba de lectura de las segundas sin sus portadas.

| | |
|---|---|
| **Moda** · Girar · [![La espalda revela hasta dónde llega la cola que la vista frontal oculta.](skills/make-u-carousel/gallery/edicion/moda.jpg)](skills/make-u-carousel/gallery/edicion/moda.jpg) | **Gastronomía** · Descomponer · [![Un limón da dos gestos distintos. La piel va a la copa y el gajo a la ostra.](skills/make-u-carousel/gallery/edicion/gusto.jpg)](skills/make-u-carousel/gallery/edicion/gusto.jpg) |
| **Viajes y territorio** · Localizar · [![Tres personas y dos figuras de pie identifican la góndola en el plano central.](skills/make-u-carousel/gallery/edicion/viajes.jpg)](skills/make-u-carousel/gallery/edicion/viajes.jpg) | **Marca personal** · Corregir · [![La versión corregida separa el título de la planta. Los dos originales permiten comprobarlo.](skills/make-u-carousel/gallery/edicion/firma.jpg)](skills/make-u-carousel/gallery/edicion/firma.jpg) |
| **Belleza** · Contrastar · [![Solo cambia el reflejo sobre la ilustración y se percibe otro acabado.](skills/make-u-carousel/gallery/edicion/belleza.jpg)](skills/make-u-carousel/gallery/edicion/belleza.jpg) | **Música y cultura** · Responder · [![Las trompetas toman turnos como dos voces. La segunda interrumpe el cierre de la primera.](skills/make-u-carousel/gallery/edicion/musica.jpg)](skills/make-u-carousel/gallery/edicion/musica.jpg) |
| **Software B2B** · Depurar · [![La repetición del pedido A-17 explica por qué tres filas producen dos envíos en este ejemplo.](skills/make-u-carousel/gallery/edicion/oficina.jpg)](skills/make-u-carousel/gallery/edicion/oficina.jpg) | **Investigación de mercado** · Contar · [![Cambiar un voto de diez mueve diez puntos porcentuales. Se ve cuál cambió.](skills/make-u-carousel/gallery/edicion/mercado.jpg)](skills/make-u-carousel/gallery/edicion/mercado.jpg) |
| **Impacto social** · Priorizar · [![La oferta ficticia se puede localizar por nombre, coste, lugar y hora.](skills/make-u-carousel/gallery/edicion/barrio.jpg)](skills/make-u-carousel/gallery/edicion/barrio.jpg) | **Salud y bienestar** · Preparar · [![Se pueden llevar dos preguntas concretas a la consulta y pedir otro ejemplo.](skills/make-u-carousel/gallery/edicion/salud.jpg)](skills/make-u-carousel/gallery/edicion/salud.jpg) |
| **Finanzas y educación económica** · Repartir · [![Doce sobres de 20 € completan una factura de 240 €. Con cuatro meses cambia la cuota.](skills/make-u-carousel/gallery/edicion/cuentas.jpg)](skills/make-u-carousel/gallery/edicion/cuentas.jpg) | **Venta local** · Medir · [![El asa cambia el ancho de 8 a 12 cm. Girarla cambia qué dimensión del hueco importa.](skills/make-u-carousel/gallery/edicion/tienda.jpg)](skills/make-u-carousel/gallery/edicion/tienda.jpg) |

Las doce series incluyen ilustración de personajes, acabado de cerámica y metal, carteles, dibujo espacial, comparación de datos y montaje de material de archivo. Siete se dibujan usando formas y texto. Cinco emplean fotografías, cianotipia o reproducciones de pinturas procedentes del programa [Open Access de The Met](https://www.metmuseum.org/policies/image-resources). No se necesita un generador de imágenes.

### Probar la edición

```sh
python skills/make-u-carousel/scripts/gallery.py --studies medir --full
python -m studio.edicion oficina musica salud --out work/estudios23
python -m studio.edicion.formatos --out work/tipos23
python skills/make-u-carousel/scripts/review.py openings --out work/chequeo23 work/estudios23/oficina work/estudios23/musica work/estudios23/salud
python skills/make-u-carousel/scripts/visibility.py --strict --insets 88 276 88 390 work/tipos23/formatos/03.vectorcraft
```

El buscador encuentra un estudio por acción, tema o técnica y sugiere otra industria con la que contrastarlo. El control de aperturas separa portadas, segundas y masas en gris. La [auditoría del texto](skills/make-u-carousel/references/visibilidad.md) mide contraste local, márgenes y posibles diferencias de tinta entre rótulos repetidos. Los márgenes del ejemplo pertenecen al ensayo de Story. Revisa los de tu propio destino antes de aprobar.

> $make-u-carousel Usa mis fotos y recomponlo para 4:5 y Story. Protege la mano y deja espacio para la encuesta. Prueba si el titular mejora con menos interletrado y si gana al destacar una sola palabra. Conserva la opción más clara.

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
