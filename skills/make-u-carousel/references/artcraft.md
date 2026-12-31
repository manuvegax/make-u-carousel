# Producción nativa con ArtCraft

Lee la guía local de cada aplicación realmente usada si está disponible. En un documento abierto identifica primero título, archivo y selección. Para cambiar la sesión del usuario usa la conexión explícita de esa app, no un proceso aislado. Si hay una respuesta incierta, inspecciona el estado antes de repetir una mutación. Para trabajo nuevo o independiente usa una copia y la CLI. No instales aplicaciones ni actives servicios de red por defecto.

## Descubrir y elegir

Ejecuta desde esta skill `python scripts/artcraft.py doctor`. Busca en PATH y en la instalación ArtCraft de Windows. Un resultado positivo indica una ruta, no prueba permisos o capacidades. Consulta --help y commands de la aplicación y revisa los campos de cada operación. Confirma versiones y fuentes antes de fijar medidas. No compartas nombres de comandos entre aplicaciones por analogía.

| Aplicación | Uso | Prueba |
|---|---|---|
| VectorCraft | Mesas, formas, tipografía, trazados, grupos y máscaras | Guardar .vectorcraft y reabrir para exportar PNG |
| PhotoCraft | Recortes, fotomontaje, tipografía display (`T⚡`), vidrio óptico y ajuste de color (ver [photoshop.md](photoshop.md)) | Conservar fuente `.pcraft` por capas y `fx` editables, revisar transparencia y bordes al 100 % |
| DesignCraft | Páginas, estilos y marcos enlazados si está disponible | Revisar desborde, fuentes y orden de páginas |
| AniCraft | Símbolos, línea temporal, fotogramas clave | Reabrir .anicraft e inspeccionar poses |
| EffectCraft o FilmCraft | Acabado por capas y montaje | Comprobar alfa, duración y reproducción |

Si DesignCraft no está, diseña una página por archivo en VectorCraft con estilos y posiciones comunes. Un documento multimesa exige comprobar que la exportación seleccione la mesa adecuada. El auxiliar incluido se limita a una página por llamada. No lo uses para exportar todas las mesas de un original multimesa.

## De un mapa a archivos

Usa una carpeta de trabajo versionada. En cada página registra medidas, fuente, texto, origen de la imagen, color, anclas, orden de capas y cambios. Convierte estas decisiones en comandos del registro instalado. En VectorCraft comprueba file.new, layer.new, shape.rectangle, shape.ellipse, paint.setFill, paint.setStroke, text.create y text.setStyle. No des por hecho que la posición de un texto es el borde superior de la tinta. Exporta una prueba tipográfica y corrige la línea base. Comprueba la selección antes de dar estilo. En ilustración compleja guarda las curvas y controles en el archivo fuente.

El [auxiliar de producción](../scripts/artcraft.py) usa Python 3.10 o superior y la CLI local. Desde la raíz del repositorio:

```sh
python skills/make-u-carousel/scripts/artcraft.py vector --steps examples/cover.json --out work/v01/01
python skills/make-u-carousel/scripts/artcraft.py animate --steps examples/poses.json --out work/v01/pose
```

Con la skill instalada sustituye el ejemplo por un archivo JSON local propio, revisado y adecuado al encargo. Cada paso vectorial tiene command y params. Por ejemplo, [{"command":"text.create","params":{"x":90,"y":260,"text":"Una prueba","size":90,"font":"Arial"}}]. En AniCraft usa cmd y params. La opción --source permite abrir una fuente existente y trabajar en una carpeta nueva. Especifica --width y --height del resultado esperado y --fps para una animación nueva. Si hay varias versiones usa --cli con la ruta al ejecutable elegido.

El auxiliar crea una carpeta inédita, guarda un original, lo vuelve a abrir para obtener preview.png y comprueba cabecera y medidas. No prueba por sí mismo la lectura ni la presencia de fuentes. Los lotes son instrucciones ejecutables, no los aceptes de terceros sin revisarlos. El filtro de comandos no es un entorno aislado. Para operaciones de importación, exportación avanzada o efectos que excedan este auxiliar usa el control nativo documentado. Si falla, conserva la evidencia, corrige el origen y usa otra versión.

Consulta [VectorCraft](https://github.com/storytold/vectorcraft/blob/main/docs/mcp.md), [AniCraft](https://github.com/storytold/anicraft/blob/main/docs/guide/working-headless.md) y el registro local antes de extrapolar sintaxis.
