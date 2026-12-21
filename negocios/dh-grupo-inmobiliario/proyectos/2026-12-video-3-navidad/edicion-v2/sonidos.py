# Efectos de sonido (v4): un sonido para cada cosa que aparece en pantalla.
# Se ejecuta desde generar.py después de personajes.py (usa A, INI, TOTAL, el, GRUPOS, CLAVE, palabras).
# v5: pack de efectos que entregó el usuario (marca/sonidos/pack/, preparar_pack.py) para todos los movimientos,
# más acentos navideños propios (marca/sonidos/navidad/: campanitas, cascabeles, brillo, latido).
# Cada sonido se alinea por su pico: el golpe del sonido cae justo en el momento de la animación.
# Volúmenes bajos a propósito: la voz siempre manda (aprendizajes, corrección de audio 2026-12-21).
import wave as _wave
import numpy as _np

_DIR = AQUI / "assets" / "sonidos"
_PICO = {}


def _pico(nombre):
    if nombre not in _PICO:
        with _wave.open(str(_DIR / f"{nombre}.wav")) as w:
            n, sr = w.getnframes(), w.getframerate()
            d = _np.frombuffer(w.readframes(n), dtype=_np.int16).reshape(-1, w.getnchannels())
        _PICO[nombre] = (round(int(_np.abs(d).max(axis=1).argmax()) / sr, 3), round(n / sr, 3))
    return _PICO[nombre]


_sfx = []


def sfx(nombre, momento, vol):
    pico, dur = _pico(nombre)
    ini = round(max(0.0, momento - pico), 3)
    dur = round(min(dur, TOTAL - ini), 3)
    if dur > 0.05:
        _sfx.append((ini, nombre, dur, vol))


V = 0.32   # volumen base de efectos (bajo la voz)

# --- Intro: cascabeles al aparecer la toma
sfx("navidad/cascabeles", 0.25, V)

# --- Personajes: soplo de nieve al asomar; swish al irse
for t0, t1, final in ((A("c1", 0.35), INI["c2"] + 0.05, False), (A("c2", 2.55), A("c2", 6.18) + 0.05, False),
                      (A("c3", 4.85), A("c3", 9.7), False), (A("c3", 9.95), A("c3", 14.77) + 0.05, False),
                      (A("c4", 0.45), TOTAL, True), (A("c4", 5.4), TOTAL, True)):
    sfx("pack/whoosh-suave", t0 + 0.3, V)
    if not final and t1 < TOTAL - 0.5:
        sfx("pack/swish-2", t1 - 0.3, V * 0.8)

# --- Palabras clave resaltadas en los subtítulos: whoosh corto de texto
_claves = []
for cid, idx, visible in GRUPOS:
    if visible:
        ws = palabras(cid)
        _claves += [A(cid, ws[i]["start"]) for i in idx if i in CLAVE[cid]]
OCUPADO = []  # momentos con otro efecto fuerte, para no amontonar sonidos


def libre(t, margen=0.3):
    return all(abs(t - o) > margen for o in OCUPADO)


# --- c1: título 3D "¡Gracias!"
t = A("c1", 2.55)
sfx("pack/whoomp", t + 0.35, V * 0.9); sfx("navidad/brillo", t + 0.45, V); OCUPADO += [t + 0.35]
# guiño de Papá Noel
sfx("pack/burbuja", A("c1", 2.75), V * 0.6)

# --- c1 -> c2: ráfaga de nieve
t = INI["c2"]
sfx("pack/whoosh-fuerte", t - 0.05, V * 1.1); OCUPADO += [t]

# --- c2: regalo que cae, se abre la tapa y sale "DH"
T0 = A("c2", 0.3)
sfx("pack/swish", T0 + 0.15, V * 0.8)
sfx("pack/whoomp", T0 + 0.42, V * 0.6); OCUPADO += [T0 + 0.42]
sfx("pack/pop", A("c2", 1.15), V); sfx("navidad/brillo", A("c2", 1.25), V); OCUPADO += [A("c2", 1.15)]
# muñeco señala la casa
sfx("pack/burbuja", A("c2", 4.7), V * 0.5)
# casa 3D
sfx("pack/pop", A("c2", 4.6), V); sfx("navidad/brillo", A("c2", 4.75), V * 0.9); OCUPADO += [A("c2", 4.6)]

# --- c2 -> c3: cinta de regalo
sfx("pack/tela", INI["c3"] - 0.02, V * 1.2); OCUPADO += [INI["c3"]]

# --- c3: bola de nieve y sus textos
sfx("pack/zoom", A("c3", 2.05), V * 0.8); sfx("navidad/brillo", A("c3", 2.3), V * 0.8); OCUPADO += [A("c3", 2.05)]
sfx("pack/texto-1", A("c3", 2.2), V * 0.6)
sfx("pack/texto-2", A("c3", 3.7), V * 0.8); OCUPADO += [A("c3", 3.7)]
sfx("pack/swish", A("c3", 4.6), V * 0.7)

# --- c3: esferas (una campanita distinta por valor) + check en la tabla de Papá Noel
for i, rel in enumerate((6.8, 7.52, 8.48)):
    ta = A("c3", rel) - 0.12
    sfx(f"navidad/campanita-{i + 1}", ta + 0.3, V * 1.1)
    sfx("pack/burbuja", A("c3", rel) + 0.1, V * 0.6)
    OCUPADO += [ta + 0.3]
sfx("pack/whoosh-fuerte", A("c3", 9.75) - 0.25, V * 0.8)  # esferas suben y se van
sfx("pack/pop", A("c3", 8.85), V * 0.5)           # puño en alto

# --- c3: muñeco se estira hacia arriba
sfx("pack/whoosh-suave", A("c3", 11.5) + 0.1, V * 0.6)
# estrella 3D
sfx("pack/whoomp", A("c3", 13.0) + 0.1, V * 0.8); sfx("navidad/brillo", A("c3", 13.25), V); OCUPADO += [A("c3", 13.1)]
# muñeco celebra
sfx("navidad/cascabeles", A("c3", 14.0), V * 0.8)

# --- c3 -> c4: luces bokeh
sfx("pack/riser", INI["c4"], V * 0.8); sfx("navidad/brillo", INI["c4"] + 0.05, V * 0.8); OCUPADO += [INI["c4"]]

# --- c4: corazón de Papá Noel
sfx("pack/burbuja", A("c4", 0.45) + 0.6, V * 0.8)
for rel in (0.72, 3.04):
    sfx("navidad/latido", A("c4", rel), V * 1.6); OCUPADO += [A("c4", rel)]
sfx("navidad/brillo", A("c4", 4.4), V * 0.8)
sfx("pack/swish", A("c4", 5.15), V * 0.8)  # el corazón sale volando

# --- c4: "¡Feliz Navidad!" en 3D
t = A("c4", 5.1)
sfx("pack/whoomp", t + 0.35, V); sfx("navidad/cascabeles", t + 0.45, V); OCUPADO += [t + 0.35]

# palabras clave, solo donde no hay otro efecto cerca
for n, tk in enumerate(_claves):
    if libre(tk):
        sfx(f"pack/texto-{1 + n % 2}", tk + 0.08, V * 0.55)
        OCUPADO.append(tk)

_sfx.sort()
for k, (ini, nombre, dur, vol) in enumerate(_sfx):
    el.append(f'<audio id="sfx{k}" class="clip" src="assets/sonidos/{nombre}.wav" data-start="{ini}" data-duration="{dur}" '
              f'data-track-index="{100 + k}" data-volume="{round(vol, 3)}"></audio>')
print("efectos de sonido:", len(_sfx))
