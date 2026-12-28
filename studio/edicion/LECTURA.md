# Doce estudios y un ensayo de formatos

Hay 42 páginas en doce carpetas, más cuatro adaptaciones y una prueba tipográfica en formatos. Cada archivo de VectorCraft tiene un PNG de referencia con el mismo número. Las imágenes de archivo van incrustadas y los motivos dibujados se conservan en trazados. Las fuentes no se incluyen. Consulta los [créditos y fuentes](FUENTES.md).

## Lectura y texto alternativo por página

### moda · El vestido de House of Worth

1. Un vestido de satén claro con mangas abullonadas visto de frente ocupa el lado derecho. El lomo azul pregunta dónde acaba.
2. Vista trasera. La falda se prolonga en una cola central. Una línea curva señala el bajo.
3. Ampliación del escote. El bordado forma una segunda V dentro de su contorno.
4. Una cinta interior lleva la firma de la casa. Vestido de noche de 1895–96, The Met, 35.134.2a, b.

### gusto · El menú de un cuadro

1. Un bodegón con copa, piel de limón, ostras y uvas sirve de carta imaginaria.
2. La piel del limón cae junto a la copa y el gajo acompaña a la ostra. Dos recortes se responden en diagonal.
3. Las uvas cierran la comida dentro de una ventana circular. Detalle de Jan Davidsz de Heem, hacia 1640.

### viajes · Una búsqueda en Venecia

1. En la orilla del Gran Canal, busca una góndola con tres personas.
2. Una flecha apunta a la góndola del primer plano. Dos figuras están de pie y otra sentada.
3. La orilla continúa bajo una hilera de arcos. La pregunta invita a buscar su extremo.
4. La banda panorámica reúne las tres vistas. Dos círculos señalan el grupo en el agua y la arquería derecha. Detalle de Canaletto, década de 1730.

### firma · Dos cubiertas de Herbario

1. El bloque del título tapa parte de la planta en una cianotipia azul.
2. La primera cubierta deja que la palabra Herbario se pierda en las hojas. La segunda le da espacio propio por encima de la imagen.
3. Una flecha identifica la diagonal de las hojas que se preservó de la obra de Anna Atkins.
4. La maqueta terminada da espacio al título, a la planta y al número de volumen.

### belleza · Efecto del reflejo

1. Una barra de labios roja y un tubo metálico introducen una prueba de luz.
2. Dos bocas dibujadas con el mismo pigmento. Una capa de reflejos vuelve brillante la segunda.
3. Una línea señala el reflejo ampliado. La pieza identifica el acabado como simulación ilustrada.

### musica · Soplo

1. Un músico de perfil toca la trompeta bajo las letras del ciclo ficticio Soplo.
2. Dos trompetas se orientan en sentidos opuestos. La primera pregunta y la segunda toma el final de la frase.
3. El público se distribuye a ambos lados del dúo. Las flechas representan los turnos de los instrumentos. Estudio gráfico sin audio.

### oficina · Tres filas de pedidos

1. Una caja lleva A-16 y dos llevan A-17. ¿Hay que preparar tres envíos?
2. Las dos entradas de A-17 coinciden en cliente y destino. En este ejemplo se prepara un envío para A-17 y otro para A-16.
3. Si una entrada dice Sur y otra Norte, se pausa el envío para revisar el conflicto.
4. Agrupa los datos de prueba por identificador, compara cliente y destino y separa las discrepancias. Conserva las filas originales.

### mercado · La base del porcentaje

1. En un sondeo simulado el 80 % prefiere la opción A. Falta saber a cuánta gente preguntaron.
2. Ocho de diez votos pasan a siete de diez al cambiar una respuesta. El porcentaje baja del 80 al 70.
3. Entre cien votos hay ochenta afirmativos. Un cambio desplaza un punto porcentual.
4. Antes de citar el porcentaje pregunta por número de participantes, selección y pregunta original. El tamaño por sí solo no indica representatividad.

### barrio · El cartel del comedor

1. Un papel amarillo sobre una foto histórica de Carlo Ponti invita a leer desde la otra acera.
2. Cartel ficticio de comedor vecinal gratuito. Sábado de 13 a 15 h en el patio de la biblioteca, sin inscripción.
3. La revisión pide alejarse, reconocer servicio, coste, horario y ubicación, y repetirlos en el pie.

### salud · Preguntas para la consulta

1. Una mujer con gafas y una libreta intenta recordar qué iba a preguntar en la consulta.
2. La hoja sugiere dos preguntas de ejemplo. ¿Para qué sirve esta prueba? ¿Cuándo tendré los resultados?
3. La paciente pregunta si podrían darle un ejemplo. Orientación general sobre comunicación con el médico.

### cuentas · Una factura al año

1. En el calendario de diciembre se lee 240 €. El primer sobre corresponde a enero.
2. Doce sobres de 20 € suman 240 € cuando se parte de cero.
3. Si solo se dispone de cuatro aportaciones iguales, la misma cantidad requiere 60 € por aportación.
4. Si ya se reservaron 80 €, faltan 160 €. En cuatro meses equivalen a 40 € al mes. Ejemplo sin intereses ni recargos.

### tienda · ASA

1. Una taza verde de cerámica se presenta bajo una marca dibujada. ¿Cabe en la repisa?
2. El diámetro es de 8 cm y el ancho con asa llega a 12 cm.
3. Dos dibujos a la misma escala muestran un hueco de 10 por 13 cm. El asa lateral sobresale. Girada hacia el frente, la taza cabe en planta. Modelo ficticio sin cálculo de altura ni holguras de uso.

### formatos · Hojas en azul

1. Cuadrado de 1080 × 1080 con la planta a la derecha y el título en dos líneas a la izquierda.
2. Post de 1080 × 1350 con cabecera de una línea, cianotipia y ficha inferior.
3. Story de 1080 × 1920 con ventana circular, título bajo la imagen y crédito dentro de la zona de lectura del ejercicio.
4. Horizontal de 1920 × 1080 con foto a la izquierda y título alineado por la derecha en dos líneas.
5. Cuatro muestras de «Hojas en azul» a cuerpo 142. En Arial regular los anchos de tinta son 840 y 797 px al pasar de 0 a −25. Con negrita solo en «azul» son 813 px a −25 y 856 px a 0.

## Reproducción desde el repositorio

Desde la raíz del clon completo usa Python 3.10 o posterior, Pillow 10 o posterior y la CLI de VectorCraft. Probado en Windows con Python 3.13 y VectorCraft 0.24.1. Usa un destino nuevo para conservar los originales. Si el programa no se detecta, añade `--cli` con la ruta del ejecutable a los comandos de producción. Se usan familias instaladas como Arial, Times New Roman, Impact, Georgia, Segoe UI, Segoe Print, Trebuchet MS, Verdana, Bahnschrift, Consolas y Courier New. Si el entorno sustituye un estilo, revisa las métricas y compara con los PNG de referencia.

```sh
python -m studio.edicion all --out work/edicion
python -m studio.edicion viajes --out work/detalle --pages 2 3
python -m studio.edicion.formatos --out work/ensayo
python skills/make-u-carousel/scripts/review.py openings --out work/lectura work/edicion/tienda work/edicion/mercado work/edicion/salud
python skills/make-u-carousel/scripts/visibility.py --audit --strict work/edicion/oficina/01.vectorcraft
python skills/make-u-carousel/scripts/visibility.py --strict --insets 88 276 88 390 work/ensayo/formatos/03.vectorcraft
```

El archivo descargable permite inspeccionar y editar las piezas sin ejecutar el código. La producción por script usa el repositorio completo. Las medidas son comprobaciones de exportación y las decisiones creativas son hipótesis editoriales. No se ha medido rendimiento social.
