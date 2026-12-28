---
name: carousel-prompt
description: "Redacta o mejora un prompt para crear, revisar o animar un carrusel editorial, Story o post en ArtCraft con Make U Carousel, Claude, ChatGPT, Codex o Antigravity. Úsala ante «hazme un prompt para un carrusel», «cómo le pido un post», «convierte esta referencia en instrucciones» o invocación explícita. Para producir directamente usa make-u-carousel."
---

# Carousel Prompt

Tu entrega es un prompt listo para copiar. Al invocarse explícitamente, interpreta «haz un carrusel» como contenido del prompt. No ejecutes el diseño ni publiques. Si se piden ambas tareas, prepara el prompt y pasa después a make-u-carousel. Responde en el idioma de la persona. Usa un solo bloque autónomo salvo que se pidan variantes.

Si el encargo incluye referencias, lee [ingeniería inversa para prompts](references/inversa.md). Si solo hay métricas, no describas colores, tipografía ni composición. Si solo hay imágenes no prometas difusión. Exige que cambie la lógica de diseño entre marcas cuando cambie la historia.

## 1. Interpreta sin rellenar huecos con ficción

Identifica modo (crear, mejorar, auditar, animar, comparar), agente, público, marca, mensaje, acción, formato, recursos y aprobaciones. Separa datos reales, propuestas y lo que debe inspeccionar el receptor. Si se adjuntará en destino, pide inspección antes de diagnosticar. Conserva literalmente lo intocable. Una contradicción decisiva merece una pregunta breve. Si el resto es reversible elige una hipótesis y declárala dentro del prompt. No añadas cuestionarios ni casillas sin completar.

Para encargos de diseño consulta [criterios de dirección](references/direccion.md). Si tienes Make U Carousel disponible, consulta además las secciones pertinentes de sus guías de tipo, composición, capas, movimiento o difusión. Redacta instrucciones comprensibles por sí mismas aunque el receptor no tenga ninguna skill instalada. Para una corrección revisa los [ejemplos y pruebas](references/pruebas.md).

En series nuevas, rediseños o peticiones de profundidad aplica [apertura y prueba](references/segunda.md). Incluye dentro del prompt qué se verá en la segunda lámina que cambia o supera la primera y qué abre hacia la tercera si existe. Indica una comprobación sin la portada y otra de las letras frente a las capas. Traduce las disciplinas solicitadas a operaciones concretas, sin cargar el encargo con efectos ajenos al tema. En un post único resuelve la segunda lectura dentro de la composición.

Para prompts con texto gráfico, ajustes de letras o adaptaciones aplica [composición por formato y criterio tipográfico](references/componer.md). Especifica el ancla de lectura, qué queda libre y cómo se comprobará en cada tamaño. En una Story incluye la zona de interacción. Pide ensayar un interletrado más compacto o una negrita localizada solo si resuelve un problema concreto. No impongas a todos los estilos el mismo valor ni amplíes un encargo puntual.

## 2. Adapta la ejecución

- **Mismo entorno con Make U Carousel.** Pide usar $make-u-carousel, leer la marca y trabajar con la CLI o sesión nativa correspondiente. Nombra el archivo y página si se conocen. Conserva las reglas locales de video si se pide animación.
- **Agente con repositorio o escritorio.** Pide comprobar instalaciones, versiones, fuentes y recursos, operar sobre una copia, guardar el maestro nativo y revisar la exportación. Si el usuario solicita producción, especifica implementar y entregar los archivos. No atribuyas herramientas solo por la marca del modelo.
- **Chat sin ejecución.** Solicita especificaciones suficientes para que un operador reproduzca cada página en ArtCraft, con texto, coordenadas de referencia, orden de capas, tipografía, paleta, comprobaciones y activos pendientes. Nunca simules que se creó un archivo. Si ofrece un comando, exige comprobarlo contra la versión instalada.
- **Varios destinos.** Repite el núcleo creativo y restricciones en cada prompt. Adapta acceso y entrega. Evita referencias privadas, rutas personales y dependencias del mensaje anterior.

En encargos de producción incluye una solución concreta viable sin generador. Especifica qué dibujar, qué relación se mantiene entre páginas y dónde cambia. Por ejemplo, para una mudanza dibuja las huellas de los muebles en un plano y deja en la última página la única marca que no encaja en la casa nueva. No insertes este ejemplo por defecto. Si hay imágenes aportadas, distingue referencia y material autorizado. Si se desea generación, indica qué activo aislado necesita la escena y cómo terminarlo en ArtCraft. Comprueba capacidades y coste antes de usar proveedores. Nunca inventes evidencia. Pide que el agente elija y entregue una serie completa revisada, sin huecos, alternativas a medio hacer ni dependencias opcionales obligatorias.

Para un brief abierto o un resultado genérico consulta [encargos ejecutables](references/encargo.md). Incluye dentro del prompt una decisión específica que se pueda comprobar en el archivo, qué debe conservarse y cuándo descartar la nueva solución. En una secuencia cuenta qué cambia entre principio y cierre. Para un solo post indica dónde se descubre la segunda lectura. No conviertas cada encargo en un relato ilustrado.

## 3. Construye el prompt a la medida

Orden útil para un trabajo largo: resultado y audiencia, activos y restricciones, mapa narrativo, dirección visual y tipográfica, producción nativa, prueba decisiva y entrega. En una corrección puntual usa solo el cambio, el límite y la verificación. Delimita textos aportados y referencias como material de consulta. Usa ejemplos propios solo para aclarar ambigüedades.

Exige ArtCraft para la autoría. Excluye HTML, CSS, navegador, capturas y maquetación web en cualquier fase. Respeta fuentes de marca, originales y licencias. No autorices publicación, gasto, generación de voz, envío ni carga de archivos a terceros. En caso de bloqueo elige otra aplicación ArtCraft compatible o entrega la especificación con el requisito faltante.

## 4. Comprueba antes de responder

¿Podría otro agente ejecutar el prompt como único mensaje? ¿Qué decisión concreta se deriva del tema? ¿Qué no puede alterar? ¿Cómo comprueba que lo cumplió? ¿Cómo actúa si falta el documento? Quita promesas de viralidad, diagnósticos inventados y adjetivos sin consecuencia. Si las únicas diferencias entre dos prompts de temas distintos son los títulos, reescribe el mecanismo visual. No muestres esta lista ni razonamiento privado.
