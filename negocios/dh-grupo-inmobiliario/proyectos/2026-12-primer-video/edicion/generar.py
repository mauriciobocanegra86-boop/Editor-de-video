#!/usr/bin/env python3
"""Genera index.html del primer video de DH (v2).

Uso (desde esta carpeta):  python3 -I generar.py
La composición base (estilos y funciones de animación) está en plantilla.tpl;
todo lo que tiene tiempo (clips, tomas de ambientes, textos, subtítulos, transiciones)
se define acá como datos. index.html es el resultado: no editarlo a mano.

Tiempos de las palabras: transcripción local con Parakeet, corregida a mano.
Zona del rostro: medida con `hyperframes measure face` en cada clip; los textos de cada
tramo van en la franja superior o inferior que queda libre (ver ZONA).
"""
import html, json

e = html.escape


def r(x):
    return round(x, 3)


# ---------------- Clips de la presentadora (en orden, con su voz) ----------------
CLIPS = [  # id, archivo, duración usada, volumen (clip 3 grabado ~4 dB más bajo)
    ("c1", "assets/clips/1_inicio_hook.mp4", 6.38, 1.0),
    ("c2", "assets/clips/2_recorrido.mp4", 17.5, 1.0),
    ("c3", "assets/clips/3_zonas_comunes.mp4", 8.4, 1.6),
    ("c4", "assets/clips/4_ubicacion.mp4", 9.98, 1.0),
    ("c5", "assets/clips/5_cierre_cta.mp4", 5.24, 1.0),
]
CIERRE = 3.0
INI, t = {}, 0.0
for cid, _, dur, _ in CLIPS:
    INI[cid] = r(t)
    t += dur
FIN = r(t)
TOTAL = r(FIN + CIERRE)


def T(cid, x):
    """Tiempo relativo a un clip → tiempo del video."""
    return r(INI[cid] + x)


# Franjas libres de texto por clip (y en px del lienzo 1080x1920), según la cara medida + margen.
ZONA = {
    "c1": {"arriba": 300, "abajo": 1090},  # cara 740–1020
    "c2": {"arriba": 300, "abajo": 1010},  # cara 580–940 (lejos en casi todo el recorrido)
    "c3": {"arriba": 300, "abajo": 940},   # cara 470–870
    "c4": {"arriba": 300, "abajo": 1040},  # cara 490–975
    "c5": {"arriba": 300, "abajo": 980},   # cara 550–906
}

# ---------------- Tomas rápidas de ambientes (sobre el audio del clip 2) ----------------
# id, archivo, desde, hasta (relativo al clip 2), inicio dentro de la toma, transición de entrada
BROLL = [
    ("b1", "assets/broll/b_sala_comedor.mp4", 2.24, 4.48, 0.4, "zoom"),
    ("b2", "assets/broll/b_cuarto_1.mp4", 5.60, 6.50, 0.6, "iris"),
    ("b3", "assets/broll/b_cuarto_2.mp4", 6.50, 7.36, 0.3, "empuje"),
    ("b4", "assets/broll/b_bano.mp4", 7.36, 8.80, 0.5, "diagonal"),
    ("b5", "assets/broll/b_cocina.mp4", 8.80, 10.10, 0.4, "persiana"),
]
SOLAPE = 0.35  # cada toma queda debajo de la siguiente mientras entra

# ---------------- Subtítulos palabra por palabra (franja inferior) ----------------
SUBS = {
    "c1": [[("Mira", 4.32, 4.72), ("este.", 4.72, 5.60)]],
    "c2": [
        [("En", 0.00, 0.08), ("Ciudad", 0.08, 0.48), ("La Salle", 0.56, 1.12)],
        [("tenemos", 1.28, 1.60), ("este", 1.60, 1.84), ("hermoso", 1.84, 2.24)],
        # 2.24–10.1: tomas de ambientes; los textos grandes cuentan lo que dice, sin subtítulos.
        [("que", 4.48, 4.64), ("cuenta", 4.64, 5.12), ("con", 5.12, 5.44)],
        [("y", 10.08, 10.24), ("además", 10.24, 10.72)],
        [("zona", 10.72, 11.12), ("de", 11.12, 11.20), ("lavado", 11.20, 11.52)],
        [("independiente.", 11.68, 12.48)],
        # "Lo mejor: se te entrega encortinado" lo cuentan el título y la píldora roja.
    ],
    "c5": [
        [("Todo", 0.16, 0.40), ("lo", 0.40, 0.48), ("que", 0.48, 0.64), ("necesitas", 0.64, 0.96)],
        [("para", 1.04, 1.20), ("vivir", 1.20, 1.44), ("cómodo", 1.60, 2.08)],
        [("y", 2.08, 2.24), ("conectado", 2.24, 2.72)],
        [("en", 2.80, 2.96), ("un", 2.96, 3.12), ("solo", 3.12, 3.20), ("lugar.", 3.36, 3.52)],
        [("Agenda", 3.60, 3.92), ("tu", 3.92, 4.00), ("visita", 4.08, 4.40)],
        [("ya", 4.48, 4.56), ("con", 4.64, 4.80), ("DH.", 4.80, 5.20)],
    ],
}

# ---------------- Íconos ----------------
IC = {
    "cama": '<path d="M8 44V20"/><path d="M8 34h48v10"/><path d="M56 44v-6"/><path d="M14 34v-7a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v7"/><path d="M30 34v-5a3 3 0 0 1 3-3h18a5 5 0 0 1 5 5v3"/>',
    "ducha": '<path d="M14 54V14a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v2"/><path d="M22 20h16"/><path d="M26 26v4M30 26v6M34 26v4M28 34v4M32 34v4"/><path d="M8 54h48"/>',
    "cocina": '<rect x="10" y="14" width="44" height="40" rx="3"/><path d="M10 24h44"/><circle cx="20" cy="19" r="1.5"/><circle cx="28" cy="19" r="1.5"/><circle cx="36" cy="19" r="1.5"/><rect x="18" y="31" width="28" height="16" rx="2"/>',
    "lavadora": '<rect x="12" y="8" width="40" height="48" rx="4"/><path d="M12 18h40"/><circle cx="20" cy="13" r="1.5"/><circle cx="32" cy="37" r="11"/><path d="M25 39c4-3 10 1 14-2"/>',
}
CHECK = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#fff"/><path d="M19 33l9 9 17-19" fill="none" stroke="#C62026" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PIN = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#fff"/><path d="M32 50S20 37 20 28a12 12 0 0 1 24 0c0 9-12 22-12 22z" fill="#C62026"/><circle cx="32" cy="28" r="4.5" fill="#fff"/></svg>'


def icono(nombre, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{IC[nombre]}</svg>'


# ---------------- Animaciones por tipo (se escriben sólo las que se usan) ----------------
def _ent(sel, t, desde, hasta, dur, ease):
    return [f'      tl.fromTo("{sel}", {desde}, {{ {hasta}, duration: {dur}, ease: "{ease}" }}, {t});',
            f'      tl.to("{sel}", {{ scale: 1.06, duration: 1.4, ease: "none" }}, {r(t + dur + 0.02)});']


ENTRADAS = {
    "zoom": lambda s, t: _ent(s, t, '{ scale: 1.6, clipPath: "inset(30% 20% 30% 20%)" }', 'scale: 1.0, clipPath: "inset(0% 0% 0% 0%)"', 0.5, "expo.out"),
    "iris": lambda s, t: _ent(s, t, '{ scale: 1.15, clipPath: "circle(0% at 50% 45%)" }', 'scale: 1.0, clipPath: "circle(80% at 50% 45%)"', 0.45, "power3.inOut"),
    "empuje": lambda s, t: [f'      tl.fromTo("{s}", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.35, ease: "expo.out" }}, {t});',
                            f'      tl.fromTo("{s}", {{ scale: 1.0 }}, {{ scale: 1.06, duration: 1.4, ease: "none" }}, {r(t + 0.37)});'],
    "diagonal": lambda s, t: _ent(s, t, '{ scale: 1.0, clipPath: "polygon(0% 0%, 0% 0%, 0% 0%, 0% 0%)" }', 'scale: 1.0, clipPath: "polygon(0% 0%, 200% 0%, 0% 200%, 0% 0%)"', 0.45, "power3.inOut"),
    "persiana": lambda s, t: _ent(s, t, '{ scale: 1.1, clipPath: "inset(0% 50% 0% 50%)" }', 'scale: 1.0, clipPath: "inset(0% 0% 0% 0%)"', 0.4, "expo.out"),
}
GRANDE = {
    "golpe": lambda s, t: f'      tl.fromTo("{s}", {{ scale: 2.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "expo.out", stagger: 0.08 }}, {t});',
    "sube": lambda s, t: f'      tl.fromTo("{s}", {{ y: 90, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "back.out(1.8)", stagger: 0.08 }}, {t});',
    "lado": lambda s, t: f'      tl.fromTo("{s}", {{ x: -160, opacity: 0, skewX: -12 }}, {{ x: 0, opacity: 1, skewX: 0, duration: 0.35, ease: "expo.out", stagger: 0.07 }}, {t});',
}


# ---------------- Generación ----------------
H, J = [], []  # HTML y JS


def clip_div(id_, ini, dur, cls, contenido, pista, tipo="graphics", style=""):
    st = f' style="{style}"' if style else ""
    H.append(f'      <div id="{id_}" class="clip {cls}"{st} data-start="{r(ini)}" data-duration="{r(dur)}" data-track-index="{pista}" data-track-kind="{tipo}">{contenido}</div>')


# Videos de la presentadora
for k, (cid, src, dur, vol) in enumerate(CLIPS):
    H.append(f'      <video id="{cid}" class="clip toma" src="{src}" data-has-audio="true" data-volume="{vol}" playsinline data-start="{INI[cid]}" data-duration="{dur}" data-track-index="{k % 2}"></video>')

# Tomas de ambientes (mudas), cada una se queda un poco debajo de la siguiente
for k, (bid, src, a, b, desde, trans) in enumerate(BROLL):
    extra = SOLAPE if k + 1 < len(BROLL) else 0
    H.append(f'      <video id="{bid}" class="clip toma broll" src="{src}" muted playsinline data-media-start="{desde}" data-start="{T("c2", a)}" data-duration="{r(b - a + extra)}" data-track-index="{2 + k % 2}" style="z-index:{10 + k}"></video>')
    J.extend(ENTRADAS[trans](f"#{bid}", T("c2", a)))
# salida de la última toma: se cierra en círculo y vuelve la presentadora
J.append(f'      salidaIris("#{BROLL[-1][0]}", {T("c2", BROLL[-1][3] - 0.35)});')

# Velo y logo (logo en la esquina, más chico)
H.append(f'      <div id="velo" class="clip" data-start="0" data-duration="{FIN}" data-track-index="4"></div>')
H.append(f'      <img id="logo" class="clip" src="assets/logo-blanco.png" alt="DH Grupo Inmobiliario" data-start="0" data-duration="{FIN}" data-track-index="5" />')

# ---- 1. Gancho (franja de arriba, la cara empieza en y 740) ----
clip_div("gancho", 0, 4.3, "sombra", (
    '<div id="g-l1"><span class="pal" id="g-w1">¿Buscas</span> <span class="pal" id="g-w2">apartamento</span></div>'
    '<div id="g-chips"><div class="chip" id="g-ch1">Moderno</div><div class="chip" id="g-ch2">Funcional</div></div>'
    '<div id="g-caja"><span id="g-l2">cerca de la 170?</span></div>'), 6, style=f"top:{ZONA['c1']['arriba'] + 80}px")
J.append('''      tl.fromTo("#g-w1", { y: 60, opacity: 0, rotation: -6 }, { y: 0, opacity: 1, rotation: 0, duration: 0.35, ease: "back.out(2)" }, 0);
      tl.fromTo("#g-w2", { y: 60, opacity: 0, rotation: 6 }, { y: 0, opacity: 1, rotation: 0, duration: 0.35, ease: "back.out(2)" }, 0.56);
      tl.fromTo("#g-ch1", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }, 1.28);
      tl.fromTo("#g-ch2", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }, 1.92);
      tl.fromTo("#g-caja", { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "expo.out" }, 2.72);
      tl.fromTo("#g-l2", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.3, ease }, 2.82);
      tl.to("#g-caja", { scale: 1.08, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }, 3.36);
      tl.to("#gancho", { y: -40, opacity: 0, duration: 0.22, ease: "power2.in" }, 4.08);''')

# ---- 2. Recorrido ----
c2a = ZONA["c2"]["arriba"]
clip_div("salle", T("c2", 0.08), 2.1, "sombra arriba",
         f'{PIN}<div><b>Ciudad La Salle</b><span>Bogotá</span></div>', 6, style=f"top:{c2a + 20}px")
J.append(f'      tl.fromTo("#salle svg", {{ y: -70, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "bounce.out" }}, {T("c2", 0.08)});')
J.append(f'      tl.fromTo("#salle div", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease }}, {T("c2", 0.25)});')

# Sobre las tomas de ambientes no hay cara: textos grandes al centro que cambian con cada toma.
GRANDES = [  # id, desde, hasta (rel. c2), html, animación
    ("gr-m2", 2.24, 3.04, '<small>Apartamento de</small>', "sube"),
    ("gr-m2b", 3.04, 4.48, '<b class="num">41<span>m²</span></b>', "golpe"),
    ("gr-hab1", 5.60, 6.50, f'{icono("cama", "ico")}<b class="num">2</b><small>habitaciones</small>', "golpe"),
    ("gr-hab2", 6.50, 7.36, f'{icono("cama", "ico")}<b>Habitación</b><small>auxiliar</small>', "lado"),
    ("gr-bano", 7.36, 8.80, f'{icono("ducha", "ico")}<b>Baño</b><small>completo</small>', "sube"),
    ("gr-coc", 8.80, 10.10, f'{icono("cocina", "ico")}<b>Cocina</b><small>moderna</small>', "lado"),
]
for gid, a, b, cont, anim in GRANDES:
    clip_div(gid, T("c2", a), b - a, "grande sombra", cont, 6)
    J.append(GRANDE[anim](f"#{gid} > *", T("c2", a)))

# De vuelta en la presentadora (cara lejos, y ~760–900): etiqueta arriba
clip_div("lavado", T("c2", 10.6), 1.95, "etiqueta arriba",
         f'{icono("lavadora")}<div><b>Zona de lavado</b><span>independiente</span></div>', 6, style=f"top:{c2a + 20}px")
J.append(f'      etiqueta("#lavado", {T("c2", 10.65)});')
clip_div("lomejor", T("c2", 12.56), 4.94, "sombra arriba", '<div id="lm-t">Lo mejor</div>', 6, style=f"top:{c2a + 20}px")
J.append(f'      tl.fromTo("#lm-t", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "expo.out" }}, {T("c2", 12.56)});')
clip_div("cort", T("c2", 13.2), 4.3, "pildora abajo", f'{CHECK}<span>Entrega encortinado</span>', 7, style="bottom:700px")
J.append(f'      pildora("#cort", {T("c2", 13.2)}, 1);')

# ---- 3. Zonas comunes: título arriba (cara desde y 470), un ítem a la vez abajo ----
clip_div("zc-tit", T("c3", 0.5), 7.9, "titulo arriba", '<span>Zonas comunes</span>', 6, style=f"top:{ZONA['c3']['arriba'] + 10}px")
J.append(f'      titulo("#zc-tit", {T("c3", 0.5)});')
ZC = [(1.76, 2.96, "Zona de juegos"), (2.96, 3.84, "Gimnasio"), (3.84, 5.68, "Coworking"), (5.68, 8.4, "2 ascensores por torre")]
for k, (a, b, txt) in enumerate(ZC, 1):
    clip_div(f"zc{k}", T("c3", a), b - a, "pildora abajo", f'{CHECK}<span>{e(txt)}</span>', 7, style="bottom:700px")
    J.append(f'      pildora("#zc{k}", {T("c3", a)}, {"-1" if k % 2 else "1"});')

# ---- 4. Ubicación ----
clip_div("ub-tit", T("c4", 0.3), 9.68, "titulo arriba", '<span>Ubicación</span>', 6, style=f"top:{ZONA['c4']['arriba'] + 10}px")
J.append(f'      titulo("#ub-tit", {T("c4", 0.3)});')
UB = [(1.92, 3.04, "Carrera 9ª"), (3.04, 5.2, "Calle 170"), (5.2, 7.76, "Colegios y universidades"), (7.76, 9.98, "PriceSmart y Éxito")]
for k, (a, b, txt) in enumerate(UB, 1):
    clip_div(f"ub{k}", T("c4", a), b - a, "pildora abajo", f'{PIN}<span>{e(txt)}</span>', 7, style="bottom:700px")
    J.append(f'      pildora("#ub{k}", {T("c4", a)}, {"1" if k % 2 else "-1"});')

# ---- 5. Cierre de la presentadora: títulos arriba (cara desde y 550) ----
clip_div("vive", T("c5", 1.2), 2.3, "titulo arriba blanco", '<span>Cómodo y conectado</span>', 6, style=f"top:{ZONA['c5']['arriba'] + 10}px")
J.append(f'      titulo("#vive", {T("c5", 1.2)});')
clip_div("agenda", T("c5", 3.6), 1.64, "titulo arriba", '<span>Agenda tu visita</span>', 6, style=f"top:{ZONA['c5']['arriba'] + 10}px")
J.append(f'      titulo("#agenda", {T("c5", 3.6)});')
J.append(f'      tl.to("#agenda", {{ scale: 1.06, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {T("c5", 4.4)});')

# ---- Subtítulos (franja de abajo) ----
n = 0
for cid, grupos in SUBS.items():
    for gi, g in enumerate(grupos):
        n += 1
        ini = T(cid, g[0][1])
        sig = T(cid, grupos[gi + 1][0][1]) if gi + 1 < len(grupos) else T(cid, g[-1][2] + 0.5)
        fin = min(sig, T(cid, g[-1][2] + 0.6))
        if cid == "c2":  # un subtítulo no sigue en pantalla cuando entra una toma de ambiente
            fin = min([fin] + [T("c2", b[2]) for b in BROLL if T("c2", b[2]) > ini])
        ws = "".join(f'<div class="w"><i></i><span>{e(w[0])}</span></div>' for w in g)
        clip_div(f"sub{n}", ini, fin - ini, "sub", ws, 8, "captions")
        J.append(f'      subtitulo("#sub{n}", {json.dumps([[T(cid, w[1]), T(cid, w[2])] for w in g])});')

# ---- Transiciones entre clips: paneles rojo/gris DH, una forma distinta en cada corte ----
CORTES = [("c2", "barrido"), ("c3", "diagonal"), ("c4", "circulo"), ("c5", "persianas")]
for k, (cid, forma) in enumerate(CORTES, 1):
    t0 = INI[cid]
    if forma == "persianas":
        cont = "".join(f'<div class="tira" style="left:{i * 216}px"></div>' for i in range(5))
    elif forma == "circulo":
        cont = '<div class="disco"></div>'
    else:
        cont = '<div class="hoja r"></div><div class="hoja g"></div>'
    clip_div(f"tr{k}", t0 - 0.3, 0.65, f"trans {forma}", cont, 9)
    J.append(f'      transicion("#tr{k}", "{forma}", {r(t0 - 0.3)});')
    J.append(f'      tl.fromTo("#{cid}", {{ scale: 1.18 }}, {{ scale: 1.0, duration: 0.8, ease: "expo.out" }}, {r(t0)});')

# Cierre rojo
J.append(f'      cierre({FIN});')

base = open("plantilla.tpl", encoding="utf-8").read()
salida = (base.replace("{{TOTAL}}", str(TOTAL)).replace("{{FIN}}", str(FIN)).replace("{{CIERRE}}", str(CIERRE))
          .replace("{{ELEMENTOS}}", "\n".join(H)).replace("{{ANIMACIONES}}", "\n".join(J)))
assert "{{" not in salida, "quedó un marcador sin reemplazar"
open("index.html", "w", encoding="utf-8").write(salida)
print(f"index.html generado: {TOTAL} s (clips hasta {FIN} s + cierre {CIERRE} s)")
print("inicios:", INI)
