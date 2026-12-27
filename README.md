# Make U Carousel

Dos skills en español para pasar de una idea a una publicación editable en ArtCraft. Una escribe el encargo y la otra lo ejecuta. Sin maquetación web. No publican en redes.

| Skill | Cuándo usarla |
|---|---|
| [Carousel Prompt](skills/carousel-prompt/SKILL.md) | Preparar un prompt autónomo para otro agente, adaptar instrucciones o corregir un encargo fallido |
| [Make U Carousel](skills/make-u-carousel/SKILL.md) | Diseñar, mejorar, comparar o revisar un carrusel, un post único o páginas animadas |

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
