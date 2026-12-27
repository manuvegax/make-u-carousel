# Atlas 2.2 · Seis pruebas para Make U Carousel

Hay un documento nativo de VectorCraft por página y una imagen PNG para comparar la salida. Los archivos se ordenan por número dentro de cada serie. Al editar el maestro conserva una copia de control. Los ejemplos se crearon para ensayar distintas soluciones. No representan campañas publicadas ni métricas reales.

La tipografía de lectura es editable. El NO de Teatro, la coma de énfasis y el rótulo principal de Orbe son curvas dibujadas a mano. Se pueden editar por nodos. Las imágenes raster de Álbum son sintéticas, ya incluidas en el repositorio desde la versión 2.0. Se incrustan en los maestros con sus recortes. No son fotos documentales. Las demás series se generan sin imágenes fuente.

## Cómo abrir y adaptar

Usa VectorCraft compatible con el formato nativo 4. Se probó en Windows con VectorCraft 0.24.1. Las fuentes del sistema utilizadas en el conjunto incluyen Arial, Georgia, Impact, Times New Roman, Courier New, Consolas y Segoe Print. No se redistribuyen. Si la aplicación sustituye una, compara la tinta con los PNG. Ajusta saltos, tamaño y espaciado antes de publicar. Suprimir o cambiar una fuente puede mover una intersección o una cota.

Al trasladar una idea, respeta la procedencia de los activos y sustituye datos de ejemplo por los verificados. A continuación hay sugerencias de lectura accesible. Conservan los elementos de la imagen que hacen avanzar la historia. Adáptalas si cambias el arte.

## Teatro · 4 páginas

1. Una gran palabra NO y una coma naranja enmarcan la pregunta del taller de voz. ¿Se queda o se va?
2. «No quiero irme» indica que se queda. Con una coma después de «no», «No, quiero irme» indica que se va.
3. Primera toma. A «¿Te vas?» responde de un tirón «No quiero irme». Segunda toma. A «¿Te quedas?» responde «No», espera un pulso y sigue con «quiero irme».
4. Una coma enorme aparece detrás de «No quiero verte». El ejercicio consiste en pronunciarlo dos veces, primero para romper una relación y luego para pedir una cita.

## Ciclismo · 5 páginas

Relato ficticio. Ninguna posición ni dorsal identifica un resultado deportivo real.

1. Un ciclista con el dorsal 41 y la rueda delantera amarilla gana la carrera.
2. Una vista ampliada revela el dorsal 12 en la rueda. El 41 ganó con la rueda del 12, que no llegó a la meta.
3. A tres kilómetros de la meta el 41 pinchó. Su compañero se detuvo y le dio su rueda. Queda una bicicleta sin rueda delantera.
4. La clasificación del relato dice «41, primero» y «12, abandono». ¿Dónde se anota la ayuda?
5. Los dos corredores se reúnen al atardecer. El 12 volvió a pie. El 41 lo esperaba.

## Álbum · 4 páginas

Ficción ilustrada mediante fotomontaje.

1. Una silla vacía, marcada con tinta sobre una copia familiar, plantea dónde estaba mamá.
2. Una cámara refleja la mesa en el objetivo. Mamá hizo todas las fotos. Por eso nunca salía en ninguna.
3. El narrador pone la cámara en la repisa con un temporizador de diez segundos, invita a mamá a sentarse y corre a la mesa.
4. La foto muestra a los dos riendo. A los ocho segundos ya estaban sentados. A los diez ya se reían.

## Cocina · 4 páginas

Caso geométrico hipotético. Es un ejercicio de apertura simultánea, no una recomendación de medidas para construir.

1. Una cocina tiene dos frentes separados 90 cm. Con los cajones cerrados todo parece caber.
2. Dos cajones enfrentados a igual altura salen 55 cm cada uno. La planta muestra una intersección de 20 cm, marcada con rayas.
3. Uno se desplaza un módulo de 60 cm a lo largo del mueble. El pasillo mide lo mismo y las huellas quedan desplazadas.
4. Ambos aparecen abiertos en la vista espacial. Queda por comprobar el espacio que necesitará la persona para usarlos.

## Luna · 5 páginas

Estampa digital. El modelo de lámpara y pelota es una analogía. Las orientaciones son ilustrativas y el esquema del eclipse no está a escala. Fuentes de comprobación del contenido astronómico, [NASA sobre fases](https://science.nasa.gov/moon/moon-phases/) y [NASA sobre eclipses](https://science.nasa.gov/moon/eclipses/).

1. Se ve un arco iluminado de la Luna sobre una cordillera. ¿Quién se comió la Luna?
2. En la parte oscura es de noche. El Sol ilumina la mitad de la Luna. A lo largo del mes vemos más o menos de esa mitad iluminada.
3. Una lámpara ilumina una pelota. Mantén ambas fijas y camina alrededor para ver cómo cambia la porción iluminada que ves.
4. Un esquema muestra el Sol, la Tierra y la Luna. Cuando la Luna entra en la sombra de la Tierra vemos un eclipse lunar.
5. El contorno discontinuo completa el disco de una luna fina. La parte que no vemos sigue ahí.

## Orbe · 4 páginas

Concepto ilustrado de joyería. La forma y el sistema de anilla son propuestas gráficas. No se han fabricado ni ensayado.

1. Un aro dorado atraviesa las letras de Orbe. De él cuelga una perla. ¿Un aro o dos?
2. El mismo aro se muestra con perla y sin ella. El colgante se retira al abrir el cierre.
3. La ampliación señala la anilla que pasa por el aro y sujeta el colgante.
4. Una ilustración de perfil muestra cómo se vería la pieza con la perla puesta.

## Reproducción desde el repositorio completo

```sh
python -m studio.atlas all --out work/atlas
python -m studio.atlas cocina --out work/plantas --pages 2 3
python skills/make-u-carousel/scripts/visibility.py --strict work/atlas/album/03.vectorcraft
python -B -m unittest discover -s tests
```

Se necesitan Python 3.10+, Pillow 10+ para revisar exportaciones y la CLI nativa de VectorCraft. Usa una carpeta de salida nueva. Si hay varias versiones instaladas usa la opción --cli con su ruta. Para una sola serie sustituye all por teatro, ciclismo, album, cocina, luna u orbe. El ZIP de editables puede abrirse sin Python.

Las vistas reducidas son simulaciones de lectura, no pruebas con usuarios ni con un teléfono físico. En la prueba de contribución cada texto nativo se oculta individualmente, se exporta, se deshace el cambio y se coteja el resultado. Esto no acredita que se vean todas las letras ni que el guion atraiga a una audiencia.
