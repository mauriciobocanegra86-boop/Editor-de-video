# Aprendizajes de DH _ Grupo inmobiliario

Leer antes de editar. Actualizar después de cada corrección.
Solo vale para este negocio.

<!-- Formato de cada entrada:
## AAAA-MM-DD · <proyecto>
- Corrección: qué se pidió cambiar.
- Aprendizaje: qué hacer distinto la próxima vez.
-->

## 2026-12-09 · Estilo de edición
- Corrección: el usuario no quiere copiar el look de las referencias (dorado, cursivas); solo inspirarse en la edición.
- Aprendizaje: tomar de las referencias el ritmo, la estructura, los textos animados, los subtítulos y las transiciones,
  pero vestir todo con la marca DH: rojo `#C62026` + blanco, Lato y Outfit, logo blanco arriba a la derecha.
  Detalle en `marca/estilo-de-edicion.md`.


## 2026-12-09 · Primer video (Ciudad La Salle), correcciones sobre la v1
- Corrección: cuando la presentadora nombra los ambientes, mostrar tomas rápidas de cada ambiente (B-roll) en vez de quedarse en ella.
  Aprendizaje: si hay tomas de los espacios, cortar a ellas mientras se nombran, con la voz de fondo.
- Corrección: los textos tienen que cambiar más y ser más dinámicos.
  Aprendizaje: textos cortos que se reemplazan seguido, con entradas variadas; no dejar un mismo texto quieto varios segundos.
- Corrección: agregar música y transiciones creativas en cada corte.
  Aprendizaje: siempre música de fondo bajo la voz; cada corte con una transición distinta, no el mismo zoom en todos.
- Corrección: el logo de DH va más pegado a la esquina.
  Aprendizaje: logo blanco en la esquina superior derecha, cerca del borde y más chico.
- Corrección: respetar la zona del rostro de la presentadora.
  Aprendizaje: ningún texto ni logo cerca de su cara; verificar en cada toma dónde está la cara y ubicar los textos lejos de ella.

## Video 2 · arrendar en conjunto cerrado (2026-12-17)
- Pedido: mismo estilo dinámico que se usa en los videos con palabras clave, subtítulos, escenas de motion graphics y una transición distinta en cada corte.
- El usuario pidió **sin música** en este video (la pone él) y **sin outro**: los datos van al final sobre la presentadora. No asumir que siempre es así; preguntar en cada video.
- Receta usada (por confirmar con la aprobación): cara arriba (FACE_Y 660), tarjetas blancas con borde rojo debajo del mentón (y≈1020), subtítulos en y≈1290; palabra clave en Lato Black blanca sobre caja roja con subrayado blanco.
- Escenas a pantalla completa en vez de B-roll: fondo blanco con rejilla gris o fondo rojo degradado; en fondo blanco el logo pasa a gris (brightness 0.35).
- Sonidos propios de DH sintetizados gratis con ffmpeg en marca/sonidos/ (whoosh, whoosh-texto, swish, pop, click, impacto, riser, llaves). En la v2 el usuario pidió quitarlos (ver corrección abajo).

### Correcciones del usuario sobre la v1 (2026-12-17)
- La frase del final es "y nosotros **nos encargamos del resto**" (Parakeet oyó "ya llevamos con el resto"). Corregido "arrentarlo" a "arrendarlo".
- **Quitar los efectos de sonido.** En DH no poner whoosh, pop ni otros efectos salvo que el usuario los pida.
- **Los motion graphics tienen que ser naturales y profesionales, no corporativos.** Lo que no gustó: pantallas completas de rojo o blanco planos, íconos macizos, rebotes y sellos. Lo que se hizo en la v2:
  - La toma de la presentadora sigue de fondo, desenfocada y oscurecida (blur 12px, brightness 0.5), y encima van el texto y el dibujo.
  - Dibujos de línea blanca que se trazan solos (stroke-dashoffset), con un solo detalle en rojo DH.
  - Textos con peso mixto y en minúscula: Outfit 300 para la palabra suave y Lato 900 para la fuerte. Entran subiendo con desenfoque (opacity + y + blur, power3.out), sin rebote.
  - Tarjetas de vidrio oscuro translúcido (rgba(18,18,18,0.42), backdrop-filter blur, borde blanco sutil) con un punto rojo como acento, en lugar de tarjetas blancas con borde rojo grueso.
  - Transiciones limpias: zoom de empuje con desenfoque y paneo rápido. Sin destellos de color, persianas ni píxeles.
- **Sin logo en este video (v3).** El usuario pidió quitar el logo de arriba. En los próximos videos de DH, preguntar si va logo antes de ponerlo; no darlo por hecho.
- **Video 2 aprobado en la v3 (2026-12-17).** Esta receta queda como base para los próximos videos de DH: gráficos de línea sobre la toma desenfocada, tarjetas de vidrio, transiciones limpias, palabras clave en caja roja, sin sonidos, sin logo y sin outro. La música la pone el usuario.
- Miniatura del video 2: el usuario envió su propia foto (ella con las llaves en la mano). Se hizo en 1080x1920 sin logo, con la foto ampliada 1.15 para que ella se vea más grande. Abajo va "Arrienda tu **apartamento**" (Outfit) + caja roja inclinada "sin complicaciones" (Lato 900) + línea de datos con raya roja. Todo dentro del recorte 3:4 (y 240–1680). Copy en el copy.md del proyecto.
- **Corrección v4: los datos van donde ella señala.** En la v3 el número estaba abajo mientras ella señalaba hacia arriba. Ahora la tarjeta del WhatsApp va arriba (top 200) y se queda hasta el final, y el plano se abrió (escala ~1.0) para que no toque la cara. Antes de ubicar datos o gráficos, mirar hacia dónde señala o mira la presentadora y ponerlos ahí.
- **Video 2 aprobado en la v4 (2026-12-17), con miniatura y copy aprobados.** La receta de la v4 y la de la miniatura quedan como base para DH.

## Video 3 · Navidad, agradecimiento (2026-12-17)
- Pedido: 9:16 sin outro, **sin logo**, estilo navideño con motion graphics tipo 3D, nieve, música navideña de fondo, cortes limpios, zooms, transiciones creativas, palabras clave y subtítulos. Sin efectos de sonido (por la corrección del video 2).
- **Música sin IA y gratis:** "Jingle Bells" (dominio público) arreglada por código en edicion/musica.py (celesta, cascabeles, acordes, bajo). Se baja sola bajo la voz con ffmpeg `sidechaincompress` (threshold 0.04, ratio 4) y queda unos 11 dB por debajo de la voz (música −28 dB, voz −17 dB de promedio).
- Piezas 3D hechas con CSS (perspective y preserve-3d): título extruido con text-shadow en capas de rojo oscuro, caja de regalo en cubo que se abre y deja salir "DH", casa nevada como fachada SVG en capas, bola de nieve con la casa adentro (sobre la toma desenfocada), esferas colgantes con los valores y estrella que gira.
- Nieve en tres profundidades durante todo el video. La palabra clave lleva una "capa de nieve" blanca encima de la caja roja.
- Transiciones: ráfaga de nieve, cinta de regalo diagonal y luces bokeh.
- Los gráficos van arriba, sobre la cabeza (y≈210–460, con el árbol detrás); los subtítulos van abajo, en y 1290.

### Video 3 · versión por guion con escenas (2026-12-17)
- El usuario mandó un guion por escenas (persona a cámara → imágenes de proyectos y equipo → equipo trabajando y atención → persona + logo DH). Mismo audio del video 3.
- Primero quiso imágenes con IA, pero el inicio de sesión de HeyGen no funciona desde la nube (espera una respuesta en 127.0.0.1) y el usuario no quiso dar la clave. Eligió **seguir sin IA**: no volver a pedir la clave de HeyGen.
- Escenas 2 y 3: tomas reales de apartamentos DH del primer video (mismo negocio), en cámara lenta 1.25x, con un tono cálido y zoom lento (Ken Burns). Los gráficos 3D navideños y los subtítulos van encima.
- Detrás de la bola de nieve no poner el baño, porque no luce; mejor la sala o el comedor desenfocados.
- La salida al presentador es un iris que se cierra. El logo va al final solo porque el guion lo pide (logo blanco que gira al entrar, debajo de ¡Feliz Navidad!).

### Video 3 · corrección: se queda la v1 y se suman personajes (2026-12-17)
- De las dos versiones, al usuario le gustó la **primera** (la presentadora frente al árbol). La versión por guion con tomas de apartamentos no siguió.
- Pidió **animaciones de apoyo de Papá Noel y muñeco de nieve**, fluidas, "tipo 4D", profesionales y cinematográficas, en los momentos donde aclaren el mensaje.
- Cómo se hizo (v2, edicion-v2/personajes.py, sin IA):
  - Personajes vectoriales propios con degradados para dar volumen.
  - Asoman desde un montículo de nieve en las esquinas de abajo, por debajo de los subtítulos (top 1400). Papá Noel va a la derecha y el muñeco a la izquierda.
  - Entran con desenfoque de movimiento y un leve rebote. Luego respiran, se balancean en 3D, parpadean y la nieve cae por delante.
  - Cada personaje hace un gesto ligado a la frase:
    - "algo importante… ¡Gracias!": Papá Noel saluda y guiña.
    - "acompañarte… invertir": el muñeco saluda y señala la casa.
    - "trabajamos… compromiso, dedicación, responsabilidad": Papá Noel marca chulos en una lista al ritmo de las esferas.
    - "a nuestro alcance… de la mejor manera": el muñeco se estira hacia la estrella y celebra.
    - "tu confianza… contigo": Papá Noel ofrece un corazón que late y lo acerca.
    - "¡Feliz Navidad!": los dos se despiden.
- Ojo técnico: un elemento SVG que escala desde 0 con GSAP se descoloca. Los objetos que escalan (como el corazón) van como capa HTML encima del SVG.
- **Video 3 aprobado en la v2 (2026-12-17).** Para la próxima vez, en DH sirve esta receta: la v1 navideña más personajes de apoyo (Papá Noel y muñeco de nieve) con un gesto ligado a cada frase.

### Video 3 · corrección de audio en la v2 aprobada (2026-12-21)
- Corrección: la música se escuchaba demasiado; tiene que destacar solo la voz de la presentadora.
- Cómo se hizo (v3): música base a volume 0.5 y ducking más fuerte. Filtro: `sidechaincompress=threshold=0.03:ratio=5:attack=20:release=500`. Archivo: `trabajo/audio/musica_duck_suave.wav`.
- Resultado:
  - Mientras ella habla, la voz queda unos 22 dB por encima de la música (antes 14 dB), y nunca menos de 12 dB (antes 3).
  - En las pausas la música queda en −31 dB (antes −23).
- Aprendizaje: en DH, la música de fondo va bien baja. Medir que la voz quede al menos 20 dB por encima de la música (mediana) antes de exportar.

### Video 3 · pedido: efectos de sonido para cada cosa que aparece (2026-12-21)
- El usuario pidió efectos de sonido en **cada elemento que sale en pantalla**. Esto reemplaza, para este video, la nota del video 2 de "sin efectos salvo que lo pida": ahora lo pidió.
- Cómo se hizo (v4, `edicion-v2/sonidos.py`, sin IA):
  - Se usaron los sonidos propios de DH (`marca/sonidos/`) y sonidos navideños nuevos sintetizados por código (`marca/sonidos/navidad.py`): campanitas, cascabeles, brillo, latido y nieve.
  - Cada sonido se alinea por su pico, para que el golpe caiga justo en la animación.
  - Mapa de sonidos:
    - Personaje que asoma: soplo de nieve. Personaje que se va: swish.
    - Títulos 3D: impacto con brillo o cascabeles.
    - Regalo: swish, impacto suave, y pop con brillo cuando sale "DH".
    - Casa: pop con brillo.
    - Esferas: una campanita distinta por valor, más el click del check en la lista.
    - Estrella: whoosh con brillo. Corazón: latido.
    - Transiciones: whoosh, swish y riser.
    - Palabras clave: whoosh de texto, solo si no hay otro efecto a menos de 0.3 s.
  - Volumen base de efectos 0.32, para que la voz siga mandando.

### Video 3 · corrección: usar el pack de efectos del usuario (2026-12-21)
- Corrección: después de la v4, el usuario mandó su propio pack de efectos (13 mp3; uno venía repetido) y pidió usarlo.
- Cómo se hizo (v5):
  - Se guardó una copia para DH en `marca/sonidos/pack/`, recortada al golpe y normalizada con `marca/sonidos/preparar_pack.py`. El pico de cada sonido queda en `sonidos.json`.
  - En `edicion-v2/sonidos.py` todos los movimientos usan el pack:
    - whoosh-suave: personaje que asoma. swish / swish-2: salidas.
    - whoomp: títulos, estrella y golpe del regalo.
    - pop y burbuja: apariciones pequeñas y checks.
    - whoosh-fuerte: ráfaga de nieve. tela: cinta de regalo. zoom: bola de nieve. riser: luces bokeh.
    - texto-1 / texto-2: textos y palabras clave.
  - Se mantuvieron solo los acentos navideños propios (campanitas de las esferas, cascabeles, brillo, latido del corazón).
- Próxima vez en DH: si el usuario pide efectos de sonido, usar primero su pack (`marca/sonidos/pack/`).
- **Video 3 aprobado en la v5 (2026-12-21):** música bien baja, pack de efectos del usuario en todos los movimientos y acentos navideños propios (campanitas, cascabeles, brillo, latido).
- Miniatura del video 3 (2026-12-21):
  - Se usó la receta de la miniatura del video 2: 1080x1920, sin logo y todo dentro del recorte 3:4.
  - Toque navideño:
    - Cuadro del video con ella alegre frente al árbol, en el "¡Gracias!" (1_hook a 2.4 s), ampliado 1.12.
    - Nieve encima.
    - Textos: "Esta Navidad **queremos decirte**", y en la caja roja inclinada "¡Gracias!" con capa de nieve. Abajo la línea "Por tu confianza • Feliz Navidad".
- Corrección (2026-12-21): el usuario mandó su propia foto para la miniatura (ella frente al árbol, presentando con la mano).
  - Se usa `material/miniatura-foto.jpg` con object-position 22% (para que no se corte la mano) y ampliada 1.06.
  - La mano queda "presentando" el texto.
  - Se quitaron los copos de nieve que caían sobre la cara.
- Próxima vez en DH: pedir la foto propia para la miniatura antes de sacar un cuadro del video (pasó en el video 2 y en el 3).
- Corrección (2026-12-21): el texto tiene que ir **en la mano**, que se vea real y que tenga sentido por qué ella tiene la mano en esa posición.
  - Cómo se hizo: "¡Gracias!" se volvió un cartel 3D rojo con capa de nieve, que flota justo sobre la palma.
    - Inclinación leve (rotateX 12, rotateY −7, rotate −3) y grosor con capas de sombra.
    - Sombra de contacto sobre la palma, luz cálida y destellos.
  - "Esta Navidad / queremos decirte" va arriba, a la izquierda de la cara, y "Por tu confianza • Feliz Navidad" abajo.
  - Aprendizaje: si en la foto la persona señala o presenta con la mano, el texto principal va donde apunta o sobre la palma, como un objeto que sostiene.
- **Miniatura del video 3 aprobada (2026-12-21):** foto del usuario con "¡Gracias!" como cartel 3D sobre la palma. Queda como receta para miniaturas de DH en las que la persona presenta con la mano.
- Copy del video 3 en el copy.md del proyecto: mismo formato que el del video 2 (texto, hashtags, ganchos, versión corta y consejos). Tono de agradecimiento sin venta; el WhatsApp va solo en los consejos.
- Corrección (2026-12-21): el copy del video 3 debía ser **más breve**. Quedó en 3 párrafos cortos y 5 hashtags. Próxima vez en DH: copy corto de entrada (2 a 4 líneas más los hashtags).
- **Video 3 completo y aprobado (2026-12-21):** video v5, miniatura y copy breve.
