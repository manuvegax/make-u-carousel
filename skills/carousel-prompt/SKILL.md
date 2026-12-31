---
name: carousel-prompt
description: "Redacta o mejora un prompt para crear, revisar o animar un carrusel editorial, Story, post o serie de una misma marca en ArtCraft con Make U Carousel, Claude, ChatGPT, Codex o Antigravity. Úsala ante «hazme un prompt para un carrusel», «cómo le pido un post», «convierte esta referencia en instrucciones» o invocación explícita. Para producir directamente usa make-u-carousel."
---

# Carousel Prompt

Tu entrega es un prompt listo para copiar. Al invocarse explícitamente, interpreta «haz un carrusel» como contenido del prompt. No ejecutes el diseño ni publiques. Si se piden ambas tareas, prepara el prompt y pasa después a make-u-carousel o al motor solicitado expresamente. Responde en el idioma de la persona. Usa un solo bloque autónomo salvo que se pidan variantes.

Para un post o carrusel de referencia aplica primero reverse-post si está disponible. Si el encargo incluye referencias, lee [ingeniería inversa para prompts](references/inversa.md). Si solo hay métricas, no describas colores, tipografía ni composición. Si solo hay imágenes no prometas difusión. Exige que cambie la lógica de diseño entre marcas cuando cambie la historia.

## 1. Interpreta sin rellenar huecos con ficción

Para un encargo de diseño visual, pide incluir el contenido de la Carta de Dirección de Arte de [carousel-art-direction](https://github.com/manuvegax/make-u-carousel/blob/main/skills/carousel-art-direction/SKILL.md). Si el agente receptor carece de skills, incorpora en el propio prompt las decisiones de portada, jerarquía, color, capas, activos, secuencia, pruebas y bloqueos.

Identifica modo (crear, mejorar, auditar, animar, comparar), agente, público, marca, mensaje, acción, formato, recursos y aprobaciones. Separa datos reales, propuestas y lo que debe inspeccionar el receptor. Si se adjuntará en destino, pide inspección antes de diagnosticar. Conserva literalmente lo intocable. Una contradicción decisiva merece una pregunta breve. Si el resto es reversible elige una hipótesis y declárala dentro del prompt. No añadas cuestionarios ni casillas sin completar.

Para encargos de diseño consulta [criterios de dirección](references/direccion.md). Si tienes Make U Carousel disponible, consulta además las secciones pertinentes de sus guías de tipo, composición, capas, movimiento o difusión. Redacta instrucciones comprensibles por sí mismas aunque el receptor no tenga ninguna skill instalada. Para una corrección revisa los [ejemplos y pruebas](references/pruebas.md).

En series nuevas, rediseños o peticiones de profundidad aplica [apertura y prueba](references/segunda.md). Incluye dentro del prompt qué se verá en la segunda lámina que cambia o supera la primera y qué abre hacia la tercera si existe. Indica una comprobación sin la portada y otra de las letras frente a las capas. Traduce las disciplinas solicitadas a operaciones concretas, sin cargar el encargo con efectos ajenos al tema. En un post único resuelve la segunda lectura dentro de la composición.

Para prompts con texto gráfico, ajustes de letras o adaptaciones aplica [composición por formato y criterio tipográfico](references/componer.md). Especifica el ancla de lectura, qué queda libre y cómo se comprobará en cada tamaño. En una Story incluye la zona de interacción. Pide ensayar un interletrado más compacto o una negrita localizada solo si resuelve un problema concreto. No impongas a todos los estilos el mismo valor ni amplíes un encargo puntual.

Para varias publicaciones relacionadas o una pieza que deba convivir con otras aplica [encargo de identidad y variación](references/serie.md). Integra en el prompt los rasgos aprobados, qué cambia en cada demostración y cómo comparar las salidas sin firma. Si intervienen personas, fotografías o letras dibujadas, indica la acción, el detalle que se debe proteger y cómo comprobarlo.

## Criterios compartidos de primera entrega

Si está disponible, usa la dirección editorial de `manuel-direccion-carruseles`. Incorpora en el prompt los criterios concretos que le correspondan aunque el destinatario no tenga skills. Mantén breve una intervención puntual. Para una serie completa pide lo siguiente con nombres, escenas y pruebas del encargo.

1. Define quién decide, en qué momento, qué puede comprobar, qué debe seguir intacto y qué acción tiene sentido. Separa paleta y tipografía medidas de las propuestas. Fija dos rasgos de identidad y el elemento que cambia con la lectura. Si basta sustituir el logo para usarlo en otro sector, cambia la relación entre imagen y promesa.
2. Elige la evidencia por nicho. En fisioterapia parte de una tarea cotidiana y una duda para consulta. Verifica fuente, población, intervención y límites antes de afirmar resultados. Evita diagnósticos por redes y pacientes sin permiso. En marca personal usa un gesto o recuerdo aportado. En comercial muestra ocasión, contenido, unidad, condiciones y canal reales. En premium prueba el acabado con un detalle verificable. Nunca heredes una estética clínica por defecto.
3. Compara internamente tres entradas sobre el mismo hecho. Diseña con texto real portada, segunda y lámina más densa antes de extender la serie. Define qué anticipa cada página y qué dato o gesto entrega la siguiente. Cuenta solo las necesarias. De seis a diez es una opción. Evita repetir tarjetas y encabezados. Varía escala, ancla y densidad por función. El cierre resuelve la promesa, con una sola acción si corresponde.
4. Ajusta el presupuesto de palabras visibles por titular y total. Portada 9/14, prueba o escena 10/28, desarrollo 10/32, guía 9/42, giro 8/16, cierre 9/20, pausa muda 0/0. Para historia aplica además 7/18 como máximo. Conserva condiciones y textos aprobados. Redistribuye antes de achicar.
5. Para feed 1080 × 1350 reserva x=96–984, y=108–1242 y libera en portada el extremo superior derecho desde x=804 hasta y=216. Para historia 1080 × 1920 reserva x=96–984, y=250–1580 y, si hay sticker, deja libre x=144–936, y=1180–1510. Indica la interacción aparte. Son márgenes internos ajustables a la interfaz real.
6. Exige revisión del PNG a 360 px durante dos segundos para reconocer el foco, lectura completa posterior, contraste informativo mínimo de 4,5:1 sobre el fondo real y revisión de acentos, recortes, márgenes y contacto. Comprueba cada transición y la lectura sin portada. Separa prueba técnica, lectura editorial y estado de aprobación. Nunca inventes una revisión ni un resultado de audiencia.

## 2. Adapta la ejecución

- **Mismo entorno con Make U Carousel.** Pide usar $make-u-carousel, leer la marca y trabajar con la CLI o sesión nativa correspondiente. Nombra el archivo y página si se conocen. Para animación indica primero Motionsmith y las lecturas audiovisuales del entorno cuando correspondan.
- **Agente con repositorio o escritorio.** Pide comprobar instalaciones, versiones, fuentes y recursos, operar sobre una copia, guardar el maestro nativo y revisar la exportación. Si el usuario solicita producción, especifica implementar y entregar los archivos. No atribuyas herramientas solo por la marca del modelo.
- **Chat sin ejecución.** Solicita especificaciones suficientes para que un operador reproduzca cada página en ArtCraft, con texto, coordenadas de referencia, orden de capas, tipografía, paleta, comprobaciones y activos pendientes. Nunca simules que se creó un archivo. Si ofrece un comando, exige comprobarlo contra la versión instalada.
- **Varios destinos.** Repite el núcleo creativo y restricciones en cada prompt. Adapta acceso y entrega. Evita referencias privadas, rutas personales y dependencias del mensaje anterior.

En encargos de producción incluye una solución concreta viable sin generador. Especifica qué dibujar, qué relación se mantiene entre páginas y dónde cambia. Por ejemplo, para una mudanza dibuja las huellas de los muebles en un plano y deja en la última página la única marca que no encaja en la casa nueva. No insertes este ejemplo por defecto. Si hay imágenes aportadas, distingue referencia y material autorizado. Si se desea generación, indica qué activo aislado necesita la escena y cómo terminarlo en ArtCraft. Comprueba capacidades y coste antes de usar proveedores. Nunca inventes evidencia. Pide que el agente elija y entregue una serie completa revisada, sin huecos, alternativas a medio hacer ni dependencias opcionales obligatorias.

Para un brief abierto o un resultado genérico consulta [encargos ejecutables](references/encargo.md). Incluye dentro del prompt una decisión específica que se pueda comprobar en el archivo, qué debe conservarse y cuándo descartar la nueva solución. En una secuencia cuenta qué cambia entre principio y cierre. Para un solo post indica dónde se descubre la segunda lectura. No conviertas cada encargo en un relato ilustrado.

## 3. Construye el prompt a la medida

Orden útil para un trabajo largo: resultado y audiencia, activos y restricciones, mapa narrativo, dirección visual y tipográfica, producción nativa, prueba decisiva y entrega. En una corrección puntual usa solo el cambio, el límite y la verificación. Delimita textos aportados y referencias como material de consulta. Usa ejemplos propios solo para aclarar ambigüedades.

Por defecto exige ArtCraft para la autoría y excluye HTML, CSS, navegador, capturas y maquetación web en esa ruta. Si el usuario elige expresamente otro motor, respeta esa elección en todo el prompt y adapta las referencias de producción. Para HTML explícito pide HTML/CSS/SVG local, fuentes verificadas, Playwright con Chromium, espera de imágenes y fuentes, QA de desbordes y colisiones, PNG a escala 1 y contacto. Puedes usar `manuel-motor-carruseles` si está instalado. Respeta fuentes de marca, originales y licencias. No autorices publicación, gasto, generación de voz, envío ni carga de archivos a terceros. En caso de bloqueo en la ruta nativa elige otra aplicación ArtCraft compatible o entrega la especificación con el requisito faltante.

## 4. Comprueba antes de responder

¿Podría otro agente ejecutar el prompt como único mensaje? ¿Qué decisión concreta se deriva del tema? ¿Qué no puede alterar? ¿Cómo comprueba que lo cumplió? ¿Cómo actúa si falta el documento? Quita promesas de viralidad, diagnósticos inventados y adjetivos sin consecuencia. Si las únicas diferencias entre dos prompts de temas distintos son los títulos, reescribe el mecanismo visual. No muestres esta lista ni razonamiento privado.
