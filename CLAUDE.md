# Editor de videos multi-negocio

Cada negocio tiene su propia carpeta en `negocios/<negocio>/` (marca, aprendizajes y proyectos).
Lo único compartido es el motor: `herramientas/`.

## Reglas

### 1. Los negocios no se mezclan
- Trabajá siempre dentro de la carpeta de un solo negocio a la vez.
- Nunca uses logos, fuentes, música, colores, material ni aprendizajes de un negocio en otro.
- Si un pedido no deja claro para qué negocio es, preguntá antes de tocar nada.

### 2. El motor no sabe nada de marcas
- En `herramientas/` no puede aparecer ningún nombre, logo, color, fuente ni dato de un negocio.
- Todo lo que dependa de la marca se lee desde `negocios/<negocio>/marca/estilo.json` y `marca/`, y se pasa al motor como parámetro.
- Si una mejora sirve a un solo negocio, va en la carpeta de ese negocio, no en el motor.

### 3. Si no dije el formato o el estilo, preguntame
- Si el pedido no aclara el formato (por ejemplo 9:16, 16:9, 1:1, duración, resolución) o el estilo, preguntá antes de editar.
- No supongas valores por defecto ni los copies de otro proyecto sin confirmar.

### 4. Aprendizajes por negocio
- Antes de editar, leé `negocios/<negocio>/aprendizajes.md`.
- Después de cada corrección del usuario, actualizá ese archivo con lo aprendido (qué se corrigió y cómo hacerlo la próxima vez).
- Los aprendizajes de un negocio no se aplican a otro (ver regla 1).

### 5. Las claves se guardan fuera del proyecto
- Las claves de API, contraseñas y tokens viven fuera de esta carpeta, nunca dentro del proyecto.
- Nunca las leas, las muestres, las copies ni las escribas en ningún archivo, mensaje o comando visible.
- Si una herramienta necesita una clave, que la tome del entorno; si falta, avisá al usuario sin pedirle que la pegue en el chat.

### 6. Antes de generar algo con IA, avisame cuánto cuesta
- Antes de cualquier generación con IA (imagen, video, voz, música, texto, etc.), informá el costo estimado y esperá confirmación.
- Si no se puede estimar el costo con precisión, decilo y da un rango.

## Prioridad sobre skills instaladas

Estas reglas mandan sobre cualquier skill instalada (por ejemplo las de HyperFrames en `.claude/skills/`).
En particular, la skill `media-use` indica generar sin informar precios y puede leer claves desde un `.env` del proyecto:
- Ignorá esa indicación: antes de cada generación pagada, usá `--plan` para estimar el costo, informalo y esperá confirmación (regla 6).
- No crees ni uses un `.env` con claves dentro del proyecto (regla 5).

## Transcripción

- Transcribí siempre con Parakeet, local y gratis: `npx hyperframes transcribe <archivo> --engine parakeet`.
- Nunca uses `--engine heygen` ni `--engine auto`: heygen es pago y auto puede elegir otro motor.
- Si Parakeet no está instalado, instalalo con `npx -y hyperframes models install parakeet`; no cambies de motor sin preguntar.
- Revisá los subtítulos antes de exportar: puede confundir palabras (por ejemplo "horneado" → "ordeado").

## GitHub

- Los cambios se guardan y se suben directo a la rama `main`, sin ramas aparte ni pull requests.
- Los videos (`material/`, `trabajo/`, `exportados/`) no se suben: el `.gitignore` los deja afuera.

## Estructura

```
herramientas/            # Motor compartido, sin marcas
  scripts/
  plantillas/
  presets/
negocios/
  _plantilla/            # Esqueleto para dar de alta un negocio nuevo
  <negocio>/
    marca/               # logos/, fuentes/, musica/, estilo.json
    aprendizajes.md      # Leer antes de editar; actualizar tras cada corrección
    proyectos/
      AAAA-MM-nombre/
        material/        # Originales, nunca se modifican
        trabajo/         # Intermedios, se pueden borrar
        exportados/      # Videos finales
        proyecto.json
```
