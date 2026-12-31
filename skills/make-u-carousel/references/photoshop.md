# Principios de Photoshop aplicados a PhotoCraft (tipografía pro, profundidad y vidrio óptico)

Usa esta guía cuando la pieza se construya en **PhotoCraft** (`.pcraft`) y necesite acabado editorial de estudio: tipografía con presencia de afiche profesional, jerarquía de planos en eje Z y superficies de **vidrio ahumado o Liquid Glass** sin caer en estética gamer ni de IA genérica.

## 1. Por qué la tipografía profesional en Photoshop se siente distinta

Cinco decisiones separan un texto «colocado» de una composición editorial de estudio:

1. **Dynamic Text (`type.dynamicText.block` · icono `T⚡`).** Convierte un bloque titular de varias líneas en bloque dinámico para que cada línea escale proporcionalmente hasta llenar el mismo ancho exacto de borde a borde. Controla la densidad con `type.dynamicText.set` (`lineSpacing` entre `12` y `18`, `wordSpacing` entre `88` y `96`). Ideal en láminas interiores de alto impacto o segundas portadas.
2. **Escala óptica por línea sin bajar la composición.** Si una portada de 3 líneas tiene una primera línea larga y dos cortas, evita empujar todo hacia abajo pasando a 4 líneas si rompe el aire del sujeto. Ajusta tamaños ópticos diferenciados por línea y cierra el interletraje en display (`−24` a `−38`) para que crezca el peso visual sin hundir el subtítulo ni invadir la foto.
3. **Contraste auténtico de peso (no abusar de `fauxBold`).** Un `fauxBold` uniforme sobre toda la pieza empasta los ojos de `a`, `e`, `o` y aplana la voz. Reserva el grosor máximo solo al golpe principal y deja la premisa o el contexto en corte Regular limpio (`fauxBold: false`) o cursiva auténtica. Usa `antialias: "crisp"` en display, tracking negativo (`−20` a `−36`) en titulares y tracking abierto (`+55` a `+95`) en rótulos técnicos pequeños.
4. **Relieve 3D mínimo aislado en una sola palabra pivote.** Cuando una marca, cifra o palabra necesita despegarse ligeramente del fondo, sepárala en su **propia capa editable** y aplica allí exclusivamente: `layer.layerStyle.stroke` exterior fino (`1,2–1,5 px`, en blanco suave `28–35 %` sobre fondos oscuros —nunca negro sobre negro— o blanco `65–75 %` sobre papel claro), `layer.layerStyle.bevelEmboss` suave (`style: "inner"`, `size: 3–3,5`, `soften: 1`, mayor profundidad en oscuro para que el bisel se lea) y `layer.layerStyle.dropShadow` corta y firme. Mantén el resto del titular limpio y plano para preservar el contraste editorial.
5. **Medición real antes de aprobar.** No des por válida una línea por cálculo mental: inspecciona la exportación real al 100 % y en miniatura (`360 px`) para corregir encuentros de descendentes, tachados y márgenes.

## 2. Vidrio óptico (Liquid Glass / vidrio ahumado) y profundidad en eje Z

En una imagen fija no existe movimiento parallax, pero sí **profundidad óptica en eje Z** (planos nítidos, plano translúcido con refracción y borde especular). Para que una caja parezca **vidrio real de estudio** —y nunca un rectángulo gris ni un efecto neón/gamer— aplica estas cuatro capas físicas en orden:

1. **Objeto real cruzando parcialmente por detrás del borde.** Coloca una fotografía nítida real (envase, pastilla, mano, textura de producto) de modo que una esquina se meta ~40–80 px detrás del borde del cristal. Fuera del panel permanece 100 % nítida; al cruzar el canto se vuelve esmerilada. Esa transición física es la señal que convence al ojo de que hay vidrio real.
2. **Base de máscara + refracción recortada (`layer.createClippingMask`).**
   - Crea la silueta del cristal (`roundedRect` con radio amplio, p. ej. `24–28 px`) con degradado ahumado oscuro neutro y sombra profunda de apoyo (`dropShadow`). Esta capa actúa como base de recorte.
   - Encima, recorta con `layer.createClippingMask` una copia del objeto trasero en el mismo registro con **+4 % a +5 % de escala** (refracción óptica leve), `filter.blur.gaussianBlur` (`radius: 12–16`) y opacidad controlada (`65–80 %`).
   - Recorta también dentro de la misma máscara un arco curvo de reflejo superior (`blend: "screen"`, suavizado de forma no destructiva con `layer.vectorMask.edit {"feather": 12..18}`) y un rebote interno cálido sutil en la esquina opuesta a la luz principal. **Nunca** dejes manchas borrosas saliendo fuera del contorno del cristal.
3. **Borde especular y grosor físico (`Fill Opacity` vs. `Opacity`).**
   - Secreto clave de Photoshop: duplica el contorno del cristal encima de la pila recortada y ajusta `layer.layerStyle.blendingOptions` con `fillOpacity: 3..8` y `opacity: 100`. Así el interior deja ver intacta toda la refracción mientras los estilos de borde trabajan al 100 %.
   - Aplica `layer.layerStyle.stroke` interior (`1,5–2 px`) con `fillType: "gradient"` a `135–138°`: blanco especular alto (`85–92 %`) en la esquina iluminada → neutro suave en el centro (`15–24 %`) → tono cálido reflejado (`45–65 %`) en la esquina opuesta.
   - Suma `layer.layerStyle.bevelEmboss` (`style: "inner"`, `size: 4–5`, `soften: 2`), `layer.layerStyle.innerShadow` blanco superior en modo `screen` (`distance: 2–3`, `size: 4`) e `innerGlow` perimetral muy suave (`opacity: 10–14`).
4. **Doble bisel concéntrico (Double-Bezel) y física distinta en fondo claro vs. oscuro.**
   - Añade un marco interior concéntrico (`inset: 8–9 px`, radio `r − 8`) con `fillOpacity: 10–15` y trazo interior `1 px` muy tenue para dar sensación de bandeja mecanizada.
   - **Sobre fondo claro (Light Liquid Glass):** el vidrio solo se lee como cristal real cuando **algo con color, contraste o fotografía real cruza por detrás del borde** (nítido afuera, esmerilado y ampliado `+6–8 %` dentro con `layer.createClippingMask` + `feather` o `gaussianBlur`), y cuando las fichas interiores dejan aire de vidrio visible alrededor (`fillOpacity` 80–85 % en fichas oscuras y 30–35 % en fichas claras grabadas, nunca tapar el 90 % del cristal con bloques opacos). Completa con velo blanco translúcido (`35–40 %`), arco reflejo superior + menisco de luz inferior y bisel óptico grueso (`size: 8–10`, `depth: 180–220`) con borde degradado `blanco 100 % → piedra oscura 48 % → blanco 100 %`.
   - Las fichas o datos activos van **encima** del vidrio con contraste pleno (marfil sobre vidrio ahumado oscuro; obsidiana `#171614` sobre vidrio claro), mientras que los elementos descartados o apagados van como vidrio grabado hundido (`innerShadow`).

## 3. Comandos nativos comprobados en PhotoCraft (`0.23.1`)

| Operación | Comando | Notas prácticas |
|---|---|---|
| Bloque dinámico (`T⚡`) | `type.dynamicText.block` + `type.dynamicText.set` | Requiere capa creada con `box: [x,y,w,h]`; ajustar `lineSpacing` tras activar |
| Máscara de recorte | `layer.createClippingMask` | Recorta cada capa consecutiva a la silueta base inferior; cero fugas al margen |
| Transparencia de relleno | `layer.layerStyle.blendingOptions` | Usar `fillOpacity` bajo (`3–10`) con `opacity: 100` para cristal sin apagar bordes |
| Trazo especular degradado | `layer.layerStyle.stroke` | Admite `fillType: "gradient"`, `stops`, `opacityStops`, `angle` y `position: "inside"` |
| Desenfoque óptico (foto / Smart Object) | `filter.blur.gaussianBlur` | Aplicar sobre copias Smart Object o píxel recortadas dentro del vidrio (`radius: 10–16`) |
| Suavizado no destructivo (forma vectorial) | `layer.vectorMask.edit` | Usar `{"feather": 10..20}` en capas de forma (`Shape`), ya que `gaussianBlur` requiere píxel o Smart Object |
| Integración de luz en recortes | `layer.newAdjustmentLayer.light` | Con `clipToPrevious: true` (`exposure: -0.08..0`, `contrast: 8..10`, `highlights: -8..-10`) para que fotos claras no parezcan pegadas sobre grafito oscuro |
| Grano editorial cinematográfico | `layer.newAdjustmentLayer.grain` | Capa de ajuste superior no destructiva (`amount: 5..6`, `size: 12`, `roughness: 45`, `opacity: 0.36..0.42`) que une foto, vidrio y tipografía sin tocar negros ni blancos puros |

## 4. Qué evitar para no perder elegancia editorial

- **Cero neón cian/morado** ni brillos exteriores saturados alrededor de la caja: el vidrio editorial solo refleja luz cálida/neutra coherente con el soporte.
- **Cero texto clave sobre refracción ruidosa:** cualquier cifra o dato imprescindible se apoya sobre una ficha limpia o sobre una zona calmada del vidrio con contraste verificado (`>= 4,5:1`).
- **Cero estilos globales sin función:** no aplicar el mismo bisel 3D a todos los textos, cajas y marcos de la lámina; el contraste entre zonas planas y una sola zona óptica es lo que da aspecto de estudio.
- **Comprobación obligatoria:** conservar todas las capas y `fx` editables en `.pcraft`, inspeccionar la costura vidrio/objeto al 100 % y validar en miniatura (`360 px`) que la refracción suma claridad en vez de ruido.
