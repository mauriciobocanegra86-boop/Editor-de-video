# Aprendizajes de Comunicacell (tienda de celulares)

Leer antes de editar. Actualizar después de cada corrección.
Solo vale para este negocio.

<!-- Formato de cada entrada:
## AAAA-MM-DD · <proyecto>
- Corrección: qué se pidió cambiar.
- Aprendizaje: qué hacer distinto la próxima vez.
-->

## 2026-12-15 · Video 1 Navidad (v1 → v2)
- Corrección: el gancho dice "¿Todavía estás **pensando** qué regalar…?" (Parakeet escribió "esperando"); "para el mozo" sí es correcto.
  Aprendizaje: si una palabra del transcript es dudosa, preguntarla antes de exportar.
- Corrección: pidió más efectos de sonido: whoosh en cada palabra clave resaltada y swish en las transiciones.
  Aprendizaje: en Comunicacell, cada texto resaltado lleva `whoosh-texto` (+ pop suave) y cada transición lleva `swish`
  (los dos en `marca/sonidos/`).
- Base que se usó (sin manual ni logo): azul eléctrico/lila del feed, Anton + Poppins, nombre COMUNICACELL con carrito dibujado,
  seguimiento de rostro, subtítulos karaoke con palabras clave en caja amarilla, motion graphics y una transición distinta por corte.
- Aprobado: `exportados/comunicacell-navidad-v2.mp4`. Usar esta edición (`edicion/generar.py`) como base para los próximos videos de Comunicacell.

## 2026-12-15 · Video 1 Navidad, miniatura y copy
- Aprobados sin cambios: `exportados/comunicacell-navidad-miniatura.jpg` (fuente en `miniatura/`) y `copy.md`.
  Aprendizaje: miniatura 1080x1920 con la foto que manda el usuario a pantalla completa, degradado azul arriba con
  el nombre + gancho grande (blanco y amarillo), sello amarillo de beneficio, píldora blanca con WhatsApp abajo,
  todo dentro del recorte 3:4. Copy: gancho con la duda del cliente, identificación, beneficios con ✅, CTA único a WhatsApp,
  pedido de etiquetar/comentar, comentario fijado, historias y horarios.

## 2026-12-16 · Video 2 Preguntas con Johanna
- Corrección: la entrevistada se escribe **Johanna** y es **CEO** (Parakeet la escribió Joana/Yoana/Yohanna).
  Aprendizaje: en las etiquetas de nombre poner "JOHANNA · CEO · Comunicacell"; preguntar nombre y cargo de cada persona nueva.
- Formato de entrevista (dos personas en plano): zoom tipo multicámara a quien habla (presentadora = derecha, Johanna = izquierda),
  plano abierto en los momentos compartidos, tarjetas "PREGUNTA #n" con sonido de quiz, chistes cortos en motion graphics
  (boing / caja registradora) y tomas de apoyo de vitrina y letrero como cortes rápidos con swish suave.

## 2026-12-18 · Videos 1 y 2: cambio de efectos de sonido
- Corrección: el usuario mandó su propio paquete de efectos y pidió reemplazar todos los sonidos anteriores, con buen volumen y cada efecto donde tenga sentido.
  Aprendizaje: los efectos de Comunicacell ahora están en `marca/sonidos/pack/`. Cada archivo está recortado al golpe y normalizado a -1 dB. `sonidos.json` guarda el `pico` de cada uno, y `sfx(nombre, momento)` lo alinea para que el golpe caiga justo en el momento.
  Mapa usado:
  - Palabra clave: `texto` (alterna texto-1/texto-2) + `burbuja` suave.
  - Tarjeta que entra: `whoosh-suave`.
  - Título grande con zoom: `whoomp`.
  - Tarjeta de PREGUNTA: `zoom` + `burbuja`.
  - Listas, chulos y métodos de pago: `pop`. Chistes: `burbuja`.
  - Transiciones:
    - zoom → `zoom`
    - glitch → `whoosh-fuerte`
    - mancha líquida → `swish` + `burbuja`
    - barrido de luz → `swoosh-largo`
    - píxeles al cierre → `riser` (pico en el corte) + `whoomp`
  - Tomas de apoyo rápidas: alternan `whoosh-fuerte` y `tela`.
  - Golpes de zoom: `tela`, solo si no hay otro efecto a menos de 0.35 s.
  - Los sonidos viejos (campana, caja, boing, pregunta, glitch, click) ya no se usan.
- Aprobado (2026-12-18): el usuario aprobó los efectos nuevos en los dos videos (v3). Este mapa de sonidos queda como base para los próximos videos de Comunicacell.

## 2026-12-18 · Video 2 Preguntas, frases, miniatura y copy
- El usuario confirmó que "plan retoma" y "¿qué le dirías a la gente…?" están bien escritas.
- Miniatura: el video no traía foto aparte, así que usé un cuadro del video (2_preguntas, 6.8 s, las dos sonriendo) con un leve realce de color. Va con la misma receta del video 1:
  - Título "AÑO NUEVO, / CELULAR NUEVO" y debajo "PREGUNTAS CON JOHANNA · CEO" en lila.
  - Sello amarillo con el beneficio estrella ("PLAN RETOMA"), puesto sobre la vitrina para no tapar caras.
  - Destellos de año nuevo en lugar de copos.
- Copy: mismo esquema del video 1, más una invitación a dejar preguntas para Johanna (sirve para el próximo video de preguntas).
- Aprobado (2026-12-18): video 2 v3, miniatura y copy. La receta del formato de preguntas queda como base para los próximos videos de entrevista de Comunicacell.
- Corrección (2026-12-18): el usuario mandó su propia foto para la miniatura del video 2 (las dos sonriendo detrás de la vitrina). Se cambió el cuadro del video por esa foto, ampliada 1.2x para que ellas se vean más grandes. El sello va sobre el vidrio de la vitrina y el resto del diseño no cambió.
  Aprendizaje: para cada miniatura de Comunicacell, preguntar primero si hay foto propia; sacar un cuadro del video solo si no la hay.
- Aprobada (2026-12-18): miniatura del video 2 con la foto del usuario.
