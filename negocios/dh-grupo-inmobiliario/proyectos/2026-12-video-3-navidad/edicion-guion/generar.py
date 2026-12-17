#!/usr/bin/env python3
"""DH Grupo Inmobiliario · video 3, versión con guion por escenas (Navidad). Genera index.html (HyperFrames).

Escena 1: ella a cámara. Escenas 2 y 3: tomas del apartamento de DH (sin IA) con gráficos 3D. Escena 4: ella + logo DH.

Editar acá y volver a correr:  python3 -I generar.py
Pedido: 9:16, sin outro, sin logo, estilo navideño con objetos 3D, nieve, música navideña de fondo,
cortes limpios, zooms, transiciones creativas, palabras clave y subtítulos. Sin efectos de sonido.
Música: musica.py (Jingle Bells, dominio público, arreglo propio por código) -> trabajo/audio/musica_duck.wav
"""
import json
import math
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
MARCA = json.loads((PROY.parent.parent / "marca" / "estilo.json").read_text())
ROJO = MARCA["colores"]["primario"]
GRIS = MARCA["colores"]["secundario"]
BLANCO = MARCA["colores"]["texto"]
F_TIT = MARCA["tipografias"]["titulos"]
F_TXT = MARCA["tipografias"]["texto"]
ROJO_OSC = "#8e1519"   # sombra/extrusión del rojo de marca

W, H = 1080, 1920
FACE_Y = 800
FACE_X = 540
SUB_TOP = 1290
ARRIBA = 210           # franja de gráficos sobre la cabeza (el árbol queda detrás)

CLIPS = [("c1", "1_hook", 0.0, 3.67),
         ("c2", "2_desarrollo", 0.0, 6.18),
         ("c3", "3_solucion", 0.0, 14.77),
         ("c4", "4_cta", 0.0, 8.45)]
INI, t = {}, 0.0
for cid, arch, a, b in CLIPS:
    INI[cid] = round(t, 3)
    t += b - a
TOTAL = round(t, 3)
OFF = {cid: a for cid, _, a, _ in CLIPS}
DUR = {cid: round(b - a, 3) for cid, _, a, b in CLIPS}
ARCH = {cid: arch for cid, arch, _, _ in CLIPS}


def A(cid, rel):
    return round(INI[cid] + rel - OFF[cid], 3)


ESCALA = {
    "c1": [(0.0, 1.25), (3.67, 1.5)],
    "c2": [(0.0, 1.5), (6.18, 1.32)],
    "c3": [(0.0, 1.38), (1.85, 1.4), (2.0, 1.1), (4.6, 1.1), (4.75, 1.32), (9.6, 1.42), (9.75, 1.25), (14.77, 1.45)],
    "c4": [(0.0, 1.38), (5.0, 1.48), (5.15, 1.18), (8.45, 1.24)],
}


def caras(cid):
    d = json.loads((PROY / "trabajo" / "caras" / f"{ARCH[cid]}.json").read_text())
    pts = [(b["t"], b["box"][0] + b["box"][2] / 2, b["box"][1] + b["box"][3] / 2) for b in d["boxes"] if b.get("box")]
    ok = []
    for i, p in enumerate(pts):
        vec = pts[max(0, i - 2):i + 3]
        mx = sorted(v[1] for v in vec)[len(vec) // 2]
        my = sorted(v[2] for v in vec)[len(vec) // 2]
        if abs(p[1] - mx) < 0.06 and abs(p[2] - my) < 0.06:
            ok.append(p)
    sm = []
    for i in range(len(ok)):
        vec = ok[max(0, i - 2):i + 3]
        sm.append((ok[i][0], sum(v[1] for v in vec) / len(vec), sum(v[2] for v in vec) / len(vec)))
    return sm


def interp(pts, t, k):
    if t <= pts[0][0]:
        return pts[0][k]
    for a, b in zip(pts, pts[1:]):
        if a[0] <= t <= b[0]:
            f = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
            return a[k] + (b[k] - a[k]) * f
    return pts[-1][k]


def seguimiento(cid):
    pts = caras(cid)
    a, b = OFF[cid], OFF[cid] + DUR[cid]
    tiempos, x = [], a
    while x < b - 1e-6:
        tiempos.append(round(x, 3))
        x += 0.25
    tiempos.append(round(b, 3))
    out = []
    for tt in tiempos:
        fx, fy = interp(pts, tt, 1), interp(pts, tt, 2)
        s = interp(ESCALA[cid], tt, 1)
        tx = max(W - s * W, min(0, FACE_X - s * fx * W))
        ty = max(H - s * H, min(0, FACE_Y - s * fy * H))
        out.append((tt, round(tx, 1), round(ty, 1), round(s, 3)))
    return out


def palabras(cid):
    return json.loads((PROY / "trabajo" / "transcripciones" / ARCH[cid] / "transcript.json").read_text())


CORR = {("c4", 16): "a DH"}
# (clip, índices, visible)
GRUPOS = [
    ("c1", [0, 1, 2], True), ("c1", [3, 4, 5], True), ("c1", [6], False),
    ("c2", [0, 1, 2], True), ("c2", [3, 4], True), ("c2", [5, 6, 7], True), ("c2", [8, 9, 10], True),
    ("c2", [11, 12, 13], True), ("c2", [14, 15, 16, 17], True),
    ("c3", [0, 1, 2, 3], True), ("c3", [4, 5, 6], False), ("c3", [7, 8, 9], False), ("c3", [10, 11, 12], False),
    ("c3", [13, 14, 15], True), ("c3", [16, 17, 18], True), ("c3", [19], False), ("c3", [20, 21, 22], False),
    ("c3", [23, 24, 25, 26], True), ("c3", [27, 28, 29, 30], True), ("c3", [31, 32, 33, 34], True), ("c3", [35, 36, 37, 38, 39], True),
    ("c4", [0, 1, 2], True), ("c4", [3, 4, 5, 6], True), ("c4", [7, 8, 9], True), ("c4", [10, 11, 12], True),
    ("c4", [13, 14, 15, 16], True), ("c4", [17, 18], True),
]
CLAVE = {"c1": {5}, "c2": {2, 4, 7, 14, 17}, "c3": {15, 30, 34, 38, 39}, "c4": {2, 9, 12, 16}}

el, an = [], []
FOCO_OFF = 'filter: "blur(0px) brightness(1)"'
FOCO_ON = 'filter: "blur(12px) brightness(0.55)"'

for k, (cid, arch, a, b) in enumerate(CLIPS):
    s0, d = INI[cid], DUR[cid]
    el.append(f'<div id="m-{cid}" class="marco"><div id="s-{cid}" class="seg">'
              f'<video id="{cid}" class="toma clip" src="assets/clips/{arch}.mp4" muted playsinline data-start="{s0}" '
              f'data-duration="{d}" data-media-start="{a}" data-track-index="{k % 2}"></video></div></div>')
    el.append(f'<audio id="v-{cid}" class="clip" src="assets/voz/{arch}.wav" data-start="{s0}" data-duration="{d}" '
              f'data-media-start="{a}" data-track-index="{5 + k % 2}" data-volume="1"></audio>')
    tr = seguimiento(cid)
    an.append(f'tl.set("#s-{cid}", {{ x: {tr[0][1]}, y: {tr[0][2]}, scale: {tr[0][3]} }}, 0);')
    for (ta, *_), (tb, xb, yb, sb) in zip(tr, tr[1:]):
        an.append(f'tl.to("#s-{cid}", {{ x: {xb}, y: {yb}, scale: {sb}, duration: {round(tb - ta, 3)}, ease: "sine.inOut" }}, {A(cid, ta)});')
el.append(f'<audio id="musica" class="clip" src="assets/voz/musica_duck.wav" data-start="0" data-duration="{TOTAL}" '
          f'data-track-index="8" data-volume="1"></audio>')


# ---------------- Escenas 2 y 3: tomas de proyectos DH (cámara lenta, tono cálido) ----------------
BROLL = [("b1", "sala_comedor", A("c2", 0.0), A("c2", 2.1), 0.0, "in"),
         ("b2", "cocina", A("c2", 2.1), A("c2", 4.3), 0.3, "izq"),
         ("b3", "cuarto_1", A("c2", 4.3), INI["c3"], 0.0, "out"),
         ("b4", "cuarto_2", A("c3", 0.0), A("c3", 1.9), 0.2, "der"),
         ("b5", "sala_comedor", A("c3", 1.9), A("c3", 4.75), 0.3, "in"),
         ("b6", "sala_comedor", A("c3", 4.75), A("c3", 6.7), 2.6, "izq"),
         ("b7", "cocina", A("c3", 6.7), A("c3", 9.75), 2.9, "in"),
         ("b8", "cuarto_1", A("c3", 9.75), A("c3", 12.4), 2.4, "der")]
for k, (bid, arch, t0, t1, ms, mov) in enumerate(BROLL):
    el.append(f'<div id="w-{bid}" class="broll"><div id="kb-{bid}" class="kb"><video class="clip" src="assets/broll/{arch}.mp4" muted playsinline '
              f'data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-media-start="{ms}" data-track-index="{2 + k % 2}"></video></div></div>')
    d = round(t1 - t0, 3)
    desde, hasta = {"in": ("scale: 1.0", "scale: 1.12"), "out": ("scale: 1.14", "scale: 1.0"),
                    "izq": ("scale: 1.12, x: 50", "scale: 1.12, x: -50"), "der": ("scale: 1.12, x: -50", "scale: 1.12, x: 50")}[mov]
    an.append(f'tl.fromTo("#kb-{bid}", {{ {desde} }}, {{ {hasta}, duration: {d}, ease: "none" }}, {t0});')
an.append(f'tl.fromTo("#w-b1", {{ scale: 1.3, filter: "blur(12px) brightness(1.3)" }}, {{ scale: 1, filter: "blur(0px) brightness(1)", duration: 0.5, ease: "power3.out", immediateRender: false }}, {INI["c2"]});')
an.append(f'tl.fromTo("#w-b4", {{ scale: 1.15 }}, {{ scale: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, {INI["c3"]});')
# vuelta a la presentadora: iris que se cierra sobre la última toma
T_IRIS = A("c3", 12.4)
an.append(f'tl.fromTo("#w-b8", {{ clipPath: "circle(150% at 50% 42%)" }}, {{ clipPath: "circle(0% at 50% 42%)", duration: 0.5, ease: "power3.in", immediateRender: false }}, {round(T_IRIS - 0.5, 3)});')
an.append(f'tl.fromTo("#m-c3", {{ scale: 1.15 }}, {{ scale: 1, duration: 0.7, ease: "power3.out", immediateRender: false }}, {round(T_IRIS - 0.4, 3)});')

PUNCH = [("c1", 1.84, 1.07, 0.5), ("c3", 14.08, 1.06, 0.2), ("c4", 0.72, 1.07, 0.5), ("c4", 3.04, 1.07, 0.5), ("c4", 4.4, 1.06, 0.4)]
for cid, rel, f, vuelta in PUNCH:
    t0 = A(cid, rel)
    an.append(f'tl.to("#m-{cid}", {{ scale: {f}, duration: 0.2, ease: "power3.out" }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ scale: 1, duration: {vuelta}, ease: "power2.inOut" }}, {round(t0 + 0.3, 3)});')

# Subtítulos tipo karaoke (palabra clave en caja roja con "nieve" encima)
for gi, (cid, idx, visible) in enumerate(GRUPOS):
    if not visible:
        continue
    ws = palabras(cid)
    sig = GRUPOS[gi + 1] if gi + 1 < len(GRUPOS) else None
    t_ini = max(A(cid, ws[idx[0]]["start"]) - 0.05, INI[cid])
    if sig and sig[0] == cid:
        t_fin = min(A(cid, ws[sig[1][0]]["start"]) - 0.05, A(cid, ws[idx[-1]]["end"]) + 0.6)
    else:
        t_fin = INI[cid] + DUR[cid]
    spans = []
    for i in idx:
        txt = CORR.get((cid, i), ws[i]["text"])
        clave = i in CLAVE[cid]
        spans.append(f'<span id="g{gi}w{i}" class="{"w clave" if clave else "w"}">{txt.upper() if clave else txt}</span>')
        ta = max(A(cid, ws[i]["start"]), t_ini)
        if clave:
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ scale: 0.7, y: 20, opacity: 0 }}, '
                      f'{{ scale: 1, y: 0, opacity: 1, duration: 0.3, ease: "back.out(1.7)" }}, {ta});')
        else:
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {ta});')
    el.append(f'<div id="g{gi}" class="sub clip" data-start="{round(t_ini, 3)}" data-duration="{round(t_fin - t_ini, 3)}" '
              f'data-track-index="20">{" ".join(spans)}</div>')
    an.append(f'tl.to("#g{gi}", {{ opacity: 0, duration: 0.12 }}, {round(t_fin - 0.12, 3)});')

# ---------------- Nieve (tres profundidades, todo el video) ----------------
copos = []
semilla = 11


def azar():
    global semilla
    semilla = (semilla * 1103515245 + 12345) % 2147483648
    return semilla / 2147483648


for capa, (n, tam, vel, op, desen) in enumerate([(42, (4, 8), (7.5, 10), 0.55, 0), (26, (9, 14), (5.0, 6.5), 0.75, 0),
                                                  (9, (18, 28), (3.2, 4.2), 0.85, 2.5)]):
    for i in range(n):
        cid = f"nv{capa}_{i}"
        x = azar() * 1080
        s = tam[0] + azar() * (tam[1] - tam[0])
        dur = vel[0] + azar() * (vel[1] - vel[0])
        fase = azar() * dur
        copos.append(f'<div class="copo" id="{cid}" style="left:{x:.0f}px;width:{s:.1f}px;height:{s:.1f}px;opacity:{op};'
                     f'filter:blur({desen}px)"></div>')
        y0 = -60 + 2050 * fase / dur
        an.append(f'tl.fromTo("#{cid}", {{ y: {y0:.0f} }}, {{ y: 1990, duration: {dur - fase:.2f}, ease: "none" }}, 0);')
        rep = math.ceil(TOTAL / dur) + 1
        an.append(f'tl.fromTo("#{cid}", {{ y: -60 }}, {{ y: 1990, duration: {dur:.2f}, ease: "none", repeat: {rep}, immediateRender: false }}, {dur - fase:.2f});')
        balanceo = 20 + azar() * 40
        bd = 1.6 + azar() * 1.6
        an.append(f'tl.fromTo("#{cid}", {{ x: {-balanceo:.0f} }}, {{ x: {balanceo:.0f}, duration: {bd:.2f}, ease: "sine.inOut", '
                  f'yoyo: true, repeat: {math.ceil(TOTAL / bd) + 1} }}, 0);')
el.append(f'<div id="nieve" class="capa clip" data-start="0" data-duration="{TOTAL}" data-track-index="35">{"".join(copos)}</div>')


# ---------------- Piezas 3D ----------------
def destellos(pref, n, ancho, alto):
    out = []
    for i in range(n):
        x, y, s = azar() * ancho, azar() * alto, 18 + azar() * 22
        out.append(f'<span class="brillo {pref}" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px">'
                   f'<svg viewBox="0 0 40 40"><path d="M20 0 C22 14 26 18 40 20 C26 22 22 26 20 40 C18 26 14 22 0 20 C14 18 18 14 20 0 Z" fill="#fff"/></svg></span>')
    return "".join(out)


def anima_destellos(pref, t0, t1):
    an.append(f'tl.fromTo(".{pref}", {{ scale: 0, rotation: -40, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.35, '
              f'stagger: {{ each: 0.07, repeat: {max(1, int((t1 - t0) / 0.7))}, yoyo: true }}, ease: "sine.inOut" }}, {t0});')


def titulo_3d(nid, t0, t1, texto, top, tam=150, sub=None):
    capas = "".join(f"{i}px {i}px 0 {ROJO_OSC}," for i in range(1, 13))
    sombra = capas + "14px 20px 30px rgba(0,0,0,0.45)"
    s = f'<div class="t3d-sub">{sub}</div>' if sub else ""
    el.append(f'<div id="{nid}" class="t3d clip" style="top:{top}px" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="44">'
              f'<div class="t3d-in"><div class="t3d-txt" style="font-size:{tam}px;text-shadow:{sombra}">{texto}</div>{s}</div>'
              f'{destellos(nid + "b", 7, 800, 260)}</div>')
    an.append(f'tl.fromTo("#{nid} .t3d-in", {{ rotationX: -95, opacity: 0, transformOrigin: "50% 100%" }}, '
              f'{{ rotationX: 0, opacity: 1, duration: 0.7, ease: "back.out(1.6)" }}, {t0});')
    an.append(f'tl.fromTo("#{nid} .t3d-in", {{ rotationY: -8 }}, {{ rotationY: 8, duration: {round(t1 - t0, 2)}, ease: "sine.inOut" }}, {t0});')
    anima_destellos(nid + "b", t0 + 0.3, t1)
    if t1 < TOTAL - 0.01:
        an.append(f'tl.to("#{nid}", {{ opacity: 0, y: -40, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }}, {round(t1 - 0.3, 3)});')


def cubo(cls, w, h, d, caras):
    """Caja 3D con CSS: caras = dict(frente, atras, izq, der, arriba, abajo) -> estilo css."""
    tr = {"frente": f"translateZ({d / 2}px)", "atras": f"rotateY(180deg) translateZ({d / 2}px)",
          "der": f"rotateY(90deg) translateZ({w / 2}px)", "izq": f"rotateY(-90deg) translateZ({w / 2}px)",
          "arriba": f"rotateX(90deg) translateZ({h / 2}px)", "abajo": f"rotateX(-90deg) translateZ({h / 2}px)"}
    out = []
    for k, est in caras.items():
        ww = d if k in ("der", "izq") else w
        hh = d if k in ("arriba", "abajo") else h
        out.append(f'<div class="cara" style="width:{ww}px;height:{hh}px;margin-left:{-ww / 2}px;margin-top:{-hh / 2}px;'
                   f'transform:{tr[k]};{est}"></div>')
    return f'<div class="{cls} cubo">{"".join(out)}</div>'


def cinta(base, brillo):
    return (f'background: linear-gradient(90deg, transparent 43%, #fff 43%, #fff 57%, transparent 57%), '
            f'linear-gradient(0deg, transparent 43%, #fff 43%, #fff 57%, transparent 57%), {base}; filter: brightness({brillo});')


ROJO_GRAD = f"linear-gradient(160deg, #e0383e 0%, {ROJO} 55%, #a3181d 100%)"

# c1 · "¡Gracias!" en 3D
titulo_3d("t-gracias", A("c1", 2.55), A("c1", 3.67) + 0.05, "¡Gracias!", ARRIBA + 10, 160)

# c2 · regalo 3D que se abre al decir "DH"
T0, T1 = A("c2", 0.3), A("c2", 2.7)
caja = cubo("caja", 170, 150, 170, {k: cinta(ROJO_GRAD, b) for k, b in
                                     (("frente", 1), ("atras", 0.7), ("der", 0.8), ("izq", 0.75), ("abajo", 0.5))})
tapa = cubo("tapa", 186, 34, 186, {k: cinta(ROJO_GRAD, b) for k, b in
                                    (("frente", 1.05), ("atras", 0.75), ("der", 0.85), ("izq", 0.8), ("arriba", 1.15), ("abajo", 0.5))})
lazo = ('<div class="lazo"><svg viewBox="0 0 160 80"><path d="M80 70 C40 10 0 20 20 60 C30 78 60 74 80 70 Z M80 70 C120 10 160 20 140 60 '
        'C130 78 100 74 80 70 Z" fill="#fff"/><circle cx="80" cy="66" r="12" fill="#fff"/></svg></div>')
el.append(f'<div id="regalo" class="escena3d clip" style="top:{ARRIBA}px" data-start="{T0}" data-duration="{round(T1 - T0, 3)}" data-track-index="44">'
          f'<div class="mundo"><div class="giro" id="regalo-giro">{caja}<div class="tapa-g" id="tapa-g">{tapa}{lazo}</div></div></div>'
          f'<div class="sale" id="regalo-dh">DH</div>{destellos("rgb", 6, 700, 260)}</div>')
an.append(f'tl.fromTo("#regalo .mundo", {{ y: -500, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.6, ease: "bounce.out" }}, {T0});')
an.append(f'tl.fromTo("#regalo-giro", {{ rotationY: -30, rotationX: -18 }}, {{ rotationY: 330, rotationX: -18, duration: {round(T1 - T0, 2)}, ease: "power1.inOut" }}, {T0});')
an.append(f'tl.to("#tapa-g", {{ y: -120, rotationZ: -25, opacity: 0, duration: 0.5, ease: "power2.out" }}, {A("c2", 1.1)});')
an.append(f'tl.fromTo("#regalo-dh", {{ y: 80, scale: 0.3, opacity: 0 }}, {{ y: -40, scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }}, {A("c2", 1.15)});')
anima_destellos("rgb", A("c2", 1.2), T1)
an.append(f'tl.to("#regalo", {{ opacity: 0, scale: 0.8, filter: "blur(8px)", duration: 0.3 }}, {round(T1 - 0.3, 3)});')

# c2 · casa 3D nevada en "invertir en tu futuro"
T0, T1 = A("c2", 4.55), A("c2", 6.18) + 0.05
def fachada(osc):
    return (f'<svg viewBox="0 0 240 230"><path d="M30 100 L120 26 L210 100 V220 H30 Z" fill="#f4f1ec" style="filter:brightness({osc})"/>'
            f'<path d="M14 108 L120 20 L226 108" fill="none" stroke="{ROJO}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M14 100 L120 12 L226 100" fill="none" stroke="#fff" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<rect x="104" y="150" width="34" height="70" rx="4" fill="{ROJO_OSC}"/><circle cx="130" cy="186" r="3" fill="#fff"/>'
            f'<rect x="52" y="122" width="36" height="34" rx="3" fill="#fff3d0"/><rect x="152" y="122" width="36" height="34" rx="3" fill="#fff3d0"/>'
            f'<path d="M70 122 V156 M52 139 H88 M170 122 V156 M152 139 H188" stroke="{GRIS}" stroke-width="3"/>'
            f'<circle cx="120" cy="72" r="12" fill="#fff3d0"/><rect x="22" y="214" width="196" height="12" rx="6" fill="#fff"/></svg>')


capas_casa = "".join(f'<div class="capa-casa" style="transform:translateZ({-z}px)">{fachada(1 - z / 70)}</div>' for z in range(28, -1, -4))
el.append(f'<div id="casa" class="escena3d clip" style="top:{ARRIBA + 10}px" data-start="{T0}" data-duration="{round(T1 - T0, 3)}" data-track-index="44">'
          f'<div class="mundo"><div class="giro" id="casa-giro">{capas_casa}</div></div>{destellos("csb", 6, 700, 260)}</div>')
an.append(f'tl.fromTo("#casa .mundo", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.55, ease: "back.out(1.8)" }}, {T0});')
an.append(f'tl.fromTo("#casa-giro", {{ rotationY: -35, rotationX: -8 }}, {{ rotationY: 30, rotationX: -8, duration: {round(T1 - T0, 2)}, ease: "power1.out" }}, {T0});')
anima_destellos("csb", T0 + 0.3, T1)
an.append(f'tl.to("#casa", {{ opacity: 0, y: -40, duration: 0.3 }}, {round(T1 - 0.3, 3)});')


# ---------------- Escena: bola de nieve (toma desenfocada) ----------------
def foco(cid, t0, t1):
    an.append(f'tl.fromTo("#m-{cid}", {{ {FOCO_OFF} }}, {{ {FOCO_ON}, duration: 0.35, ease: "power2.out", immediateRender: false }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ {FOCO_OFF}, duration: 0.35, ease: "power2.inOut" }}, {round(t1 - 0.3, 3)});')


T0, T1 = A("c3", 1.9), A("c3", 4.75)
casita = ('<svg class="mini" viewBox="0 0 200 170"><path d="M20 80 L100 20 L180 80 Z" fill="' + ROJO + '"/>'
          '<path d="M14 84 L100 18 L186 84" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
          '<rect x="40" y="80" width="120" height="80" fill="#f4f2ee"/><rect x="88" y="110" width="26" height="50" fill="' + ROJO_OSC + '"/>'
          '<rect x="54" y="96" width="24" height="22" fill="#fff3d0"/><rect x="124" y="96" width="24" height="22" fill="#fff3d0"/></svg>')
pinos = ('<svg class="pinos" viewBox="0 0 400 120"><path d="M40 110 L70 30 L100 110 Z M300 110 L335 20 L370 110 Z" fill="#e9eef0" opacity="0.9"/></svg>')
copos_bola = "".join(f'<span class="cb" id="cb{i}" style="left:{40 + azar() * 360:.0f}px;top:{40 + azar() * 300:.0f}px"></span>' for i in range(34))
el.append(f'<div id="bola" class="escena clip" data-start="{T0}" data-duration="{round(T1 - T0, 3)}" data-track-index="45">'
          f'<div class="e-txt ligera" id="b-t1" style="top:{ARRIBA + 40}px;font-size:58px">tus sueños y tu inversión</div>'
          f'<div id="globo"><div class="vidrio"><div class="suelo"></div>{pinos}{casita}{copos_bola}<div class="reflejo"></div></div>'
          f'<div class="peana"><div class="peana-top"></div><div class="peana-cuerpo"></div></div></div>'
          f'<div class="e-txt fuerte" id="b-t2" style="top:1180px;font-size:104px">en nuestras manos</div></div>')
an.append(f'tl.fromTo("#w-b5", {{ {FOCO_OFF} }}, {{ {FOCO_ON}, duration: 0.35, ease: "power2.out", immediateRender: false }}, {T0});')
an.append(f'tl.fromTo("#globo", {{ y: 400, scale: 0.6, opacity: 0 }}, {{ y: 0, scale: 1, opacity: 1, duration: 0.7, ease: "power3.out" }}, {T0});')
an.append(f'tl.fromTo("#globo", {{ rotation: -6 }}, {{ rotation: 6, duration: 0.7, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {T0 + 0.2});')
for i in range(34):
    an.append(f'tl.fromTo("#cb{i}", {{ y: {-120 - azar() * 120:.0f}, x: {azar() * 60 - 30:.0f} }}, {{ y: {60 + azar() * 160:.0f}, x: {azar() * 60 - 30:.0f}, '
              f'duration: {1.8 + azar() * 1.2:.2f}, ease: "sine.out" }}, {T0 + 0.1:.2f});')
an.append(f'tl.fromTo("#b-t1", {{ opacity: 0, y: 30, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }}, {A("c3", 2.0)});')
an.append(f'tl.fromTo("#b-t2", {{ opacity: 0, y: 30, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }}, {A("c3", 3.55)});')
an.append(f'tl.to("#bola", {{ opacity: 0, scale: 1.08, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }}, {round(T1 - 0.3, 3)});')

# ---------------- Esferas navideñas 3D con los valores ----------------
T1 = A("c3", 9.75)
ESF = [("compromiso", 6.8, 200, "roja"), ("dedicación", 7.52, 470, "blanca"), ("responsabilidad", 8.48, 755, "plata")]
html = []
for i, (pal, rel, x, tipo) in enumerate(ESF):
    html.append(f'<div class="esfera-g" id="es{i}" style="left:{x}px"><div class="hilo"></div><div class="gancho"></div>'
                f'<div class="esfera {tipo}"><div class="brillo-esf"></div></div><div class="etq">{pal}</div></div>')
T0 = A("c3", ESF[0][1]) - 0.15
el.append(f'<div id="esferas" class="capa-alta clip" data-start="{T0}" data-duration="{round(T1 - T0, 3)}" data-track-index="44">{"".join(html)}</div>')
for i, (pal, rel, x, tipo) in enumerate(ESF):
    ta = A("c3", rel) - 0.12
    an.append(f'tl.fromTo("#es{i}", {{ y: -520 }}, {{ y: 0, duration: 0.7, ease: "elastic.out(1,0.5)" }}, {ta});')
    an.append(f'tl.fromTo("#es{i}", {{ rotation: {8 if i % 2 else -8} }}, {{ rotation: {-5 if i % 2 else 5}, duration: 1.1, yoyo: true, '
              f'repeat: {int((T1 - ta) / 1.1)}, ease: "sine.inOut" }}, {ta});')
    an.append(f'tl.fromTo("#es{i} .etq", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, {round(ta + 0.25, 3)});')
    an.append(f'tl.fromTo("#es{i} .brillo-esf", {{ x: -18, y: -10 }}, {{ x: 10, y: 6, duration: 1.4, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {ta});')
an.append(f'tl.to("#esferas", {{ y: -560, duration: 0.45, ease: "power3.in" }}, {round(T1 - 0.45, 3)});')

# Estrella 3D en "de la mejor manera"
T0, T1 = A("c3", 13.0), A("c3", 14.77) + 0.05
estrella = ('<svg viewBox="0 0 200 200"><defs><linearGradient id="ge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/>'
            '<stop offset="0.55" stop-color="#e6e6e6"/><stop offset="1" stop-color="#9a9a9a"/></linearGradient></defs>'
            '<path d="M100 8 L124 74 L194 76 L139 118 L158 186 L100 146 L42 186 L61 118 L6 76 L76 74 Z" fill="url(#ge)" stroke="#fff" stroke-width="3"/>'
            '<path d="M100 8 L100 146 M6 76 L139 118 M194 76 L61 118" stroke="rgba(0,0,0,0.12)" stroke-width="3"/></svg>')
el.append(f'<div id="estrella" class="escena3d clip" style="top:{ARRIBA}px" data-start="{T0}" data-duration="{round(T1 - T0, 3)}" data-track-index="44">'
          f'<div class="mundo"><div class="giro" id="est-giro"><div class="est">{estrella}</div></div></div>{destellos("esb", 8, 700, 260)}</div>')
an.append(f'tl.fromTo("#estrella .mundo", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }}, {T0});')
an.append(f'tl.fromTo("#est-giro", {{ rotationY: 0 }}, {{ rotationY: 540, duration: {round(T1 - T0, 2)}, ease: "power2.out" }}, {T0});')
anima_destellos("esb", T0 + 0.2, T1)

# c4 · final: "¡Feliz Navidad!" en 3D sobre la presentadora, hasta el final
titulo_3d("t-navidad", A("c4", 5.1), TOTAL, "¡Feliz Navidad!", ARRIBA - 10, 118)
# Escena 4: logo DH (blanco) que gira en 3D cuando ella dice "DH Grupo Inmobiliario"
T_LOGO = A("c4", 6.1)
el.append(f'<img id="logo-fin" class="clip" src="assets/logo-blanco.png" data-start="{T_LOGO}" data-duration="{round(TOTAL - T_LOGO, 3)}" data-track-index="46"/>')
an.append(f'tl.fromTo("#logo-fin", {{ rotationY: -100, opacity: 0, transformPerspective: 900 }}, {{ rotationY: 0, opacity: 1, duration: 0.8, ease: "back.out(1.4)" }}, {T_LOGO});')

# ---------------- Transiciones creativas entre tomas ----------------
# inicio: la toma se asienta desde un acercamiento desenfocado
an.append(f'tl.fromTo("#m-c1", {{ scale: 1.25, filter: "blur(14px) brightness(1)" }}, {{ scale: 1, {FOCO_OFF}, duration: 0.6, ease: "power3.out" }}, 0);')
# c1 -> c2: ráfaga de nieve (copos que vuelan hacia la cámara)
t = INI["c2"]
rafaga = "".join(f'<span class="rf" id="rf{i}"></span>' for i in range(40))
el.append(f'<div id="rafaga" class="capa clip" data-start="{round(t - 0.35, 3)}" data-duration="0.8" data-track-index="60"><div class="flash"></div>{rafaga}</div>')
for i in range(40):
    ang = azar() * 2 * math.pi
    r = 500 + azar() * 900
    an.append(f'tl.fromTo("#rf{i}", {{ x: 0, y: 0, scale: 0.2, opacity: 0 }}, {{ x: {math.cos(ang) * r:.0f}, y: {math.sin(ang) * r:.0f}, '
              f'scale: {1.5 + azar() * 3:.1f}, opacity: 1, duration: 0.55, ease: "power2.in" }}, {round(t - 0.35 + azar() * 0.1, 3)});')
an.append(f'tl.fromTo("#rafaga .flash", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.inOut" }}, {round(t - 0.18, 3)});')
an.append(f'tl.to("#m-c1", {{ scale: 1.3, filter: "blur(12px) brightness(1.3)", duration: 0.3, ease: "power2.in" }}, {round(t - 0.3, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ scale: 1.3, filter: "blur(12px) brightness(1.3)" }}, {{ scale: 1, {FOCO_OFF}, duration: 0.5, ease: "power3.out", immediateRender: false }}, {t});')
# c2 -> c3: cinta de regalo que barre en diagonal
t = INI["c3"]
el.append(f'<div id="cinta" class="capa clip" data-start="{round(t - 0.32, 3)}" data-duration="0.7" data-track-index="60"><div class="banda"></div></div>')
an.append(f'tl.fromTo("#cinta .banda", {{ x: -2600 }}, {{ x: 2600, duration: 0.66, ease: "power2.inOut" }}, {round(t - 0.32, 3)});')
an.append(f'tl.fromTo("#m-c3", {{ scale: 1.15 }}, {{ scale: 1, duration: 0.6, ease: "power3.out", immediateRender: false }}, {t});')
# c3 -> c4: luces bokeh que encandilan y se disuelven
t = INI["c4"]
bok = "".join(f'<span class="bk {"bkr" if i % 3 == 0 else ""}" id="bk{i}" style="left:{azar() * 1080:.0f}px;top:{azar() * 1920:.0f}px;'
              f'width:{120 + azar() * 260:.0f}px"></span>' for i in range(22))
el.append(f'<div id="bokeh" class="capa clip" data-start="{round(t - 0.45, 3)}" data-duration="1.0" data-track-index="60">{bok}<div class="flash"></div></div>')
an.append(f'tl.fromTo("#bokeh .bk", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 0.85, duration: 0.4, stagger: 0.012, ease: "power2.out" }}, {round(t - 0.45, 3)});')
an.append(f'tl.to("#bokeh .bk", {{ scale: 1.6, opacity: 0, duration: 0.45, stagger: 0.01, ease: "power2.in" }}, {round(t + 0.05, 3)});')
an.append(f'tl.fromTo("#bokeh .flash", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {round(t - 0.2, 3)});')
an.append(f'tl.to("#m-c3", {{ scale: 1.2, filter: "blur(14px) brightness(1.35)", duration: 0.4, ease: "power2.in" }}, {round(t - 0.4, 3)});')
an.append(f'tl.fromTo("#m-c4", {{ scale: 1.2, filter: "blur(14px) brightness(1.35)" }}, {{ scale: 1, {FOCO_OFF}, duration: 0.55, ease: "power3.out", immediateRender: false }}, {t});')

CSS = f'''
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #111; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; color: {BLANCO}; font-family: "{F_TXT}"; }}
      .capa {{ position: absolute; inset: 0; }}
      .marco {{ position: absolute; inset: 0; overflow: hidden; transform-origin: {FACE_X}px {FACE_Y}px; }}
      .seg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      .toma {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #velo {{ z-index: 10; background: radial-gradient(ellipse at 50% 40%, rgba(0,0,0,0) 55%, rgba(20,6,8,0.35) 100%),
        linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0) 18%, rgba(0,0,0,0) 58%, rgba(0,0,0,0.4) 80%, rgba(0,0,0,0.5) 100%); }}

      .broll {{ position: absolute; inset: 0; z-index: 5; overflow: hidden; }}
      .kb {{ position: absolute; inset: 0; }}
      .kb video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: saturate(1.08) sepia(0.14) brightness(1.02) contrast(1.04); }}
      #logo-fin {{ position: absolute; left: 340px; top: {ARRIBA + 170}px; width: 300px; z-index: 46; filter: drop-shadow(0 6px 20px rgba(0,0,0,0.6)); }}

      /* Nieve */
      #nieve {{ z-index: 36; overflow: hidden; pointer-events: none; }}
      .copo {{ position: absolute; top: 0; border-radius: 50%; background: radial-gradient(circle, #fff 0 45%, rgba(255,255,255,0.4) 62%, rgba(255,255,255,0) 72%); }}

      /* Subtítulos; la palabra clave lleva "nieve" encima */
      .sub {{ position: absolute; left: 90px; right: 190px; top: {SUB_TOP}px; z-index: 50; text-align: center; line-height: 1.2;
        font-weight: 700; font-size: 58px; text-shadow: 0 3px 0 rgba(0,0,0,0.5), 0 6px 20px rgba(0,0,0,0.5); }}
      .w {{ display: inline-block; }}
      .w.clave {{ position: relative; font-family: "{F_TIT}"; font-weight: 900; font-size: 66px; background: linear-gradient(180deg, #d42a30, {ROJO} 60%, #a3181d);
        color: {BLANCO}; padding: 6px 16px 6px; border-radius: 12px; text-shadow: 0 3px 0 {ROJO_OSC}; box-shadow: 0 10px 26px rgba(0,0,0,0.35); margin: 12px 0 8px; }}
      .w.clave::before {{ content: ""; position: absolute; left: -5px; right: -5px; top: -9px; height: 16px; border-radius: 10px; background: #fff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.15); }}
      .w.clave::after {{ content: ""; position: absolute; left: 4px; right: 4px; top: 3px; height: 14px;
        background: radial-gradient(circle at 9px 0, #fff 8px, transparent 9px) 0 0 / 26px 14px repeat-x; }}

      /* Títulos 3D */
      .t3d {{ position: absolute; left: 40px; right: 140px; z-index: 44; perspective: 900px; text-align: center; }}
      .t3d-in {{ transform-style: preserve-3d; }}
      .t3d-txt {{ font-family: "{F_TIT}"; font-weight: 900; line-height: 1; color: #fff; letter-spacing: -0.01em; white-space: nowrap; }}
      .t3d-sub {{ margin-top: 26px; font-family: "{F_TXT}"; font-weight: 400; font-size: 40px; letter-spacing: 0.04em; text-shadow: 0 4px 18px rgba(0,0,0,0.6); }}
      .brillo {{ position: absolute; display: block; filter: drop-shadow(0 0 8px rgba(255,255,255,0.9)); }} .brillo svg {{ width: 100%; height: 100%; display: block; }}

      /* Escenas 3D (regalo, casa, estrella) */
      .escena3d {{ position: absolute; left: 90px; right: 190px; height: 300px; z-index: 44; }}
      .mundo {{ position: absolute; left: 50%; top: 130px; width: 0; height: 0; perspective: 1000px; }}
      .giro {{ position: absolute; left: 0; top: 0; transform-style: preserve-3d; }}
      .cubo {{ position: absolute; left: 0; top: 0; transform-style: preserve-3d; }}
      .cara {{ position: absolute; left: 0; top: 0; backface-visibility: hidden; }}
      .tapa-g {{ position: absolute; left: 0; top: -92px; transform-style: preserve-3d; }}
      .lazo {{ position: absolute; left: -80px; top: -96px; width: 160px; transform: translateZ(0); filter: drop-shadow(0 4px 6px rgba(0,0,0,0.25)); }} .lazo svg {{ width: 100%; display: block; }}
      .sale {{ position: absolute; left: 0; right: 0; top: 10px; text-align: center; font-family: "{F_TIT}"; font-weight: 900; font-size: 110px; color: #fff;
        text-shadow: {"".join(f"{i}px {i}px 0 {ROJO_OSC}," for i in range(1, 9))} 10px 16px 26px rgba(0,0,0,0.45); opacity: 0; }}
      .capa-casa {{ position: absolute; width: 240px; height: 230px; left: -120px; top: -125px; filter: drop-shadow(0 10px 18px rgba(0,0,0,0.25)); }}
      .capa-casa svg {{ width: 100%; height: 100%; display: block; }}
      .techo {{ position: absolute; left: 0; top: 0; transform-style: preserve-3d; }}
      .agua {{ position: absolute; width: 230px; height: 112px; margin-left: -115px; top: -65px; background: linear-gradient(180deg, #fff 0 22%, {ROJO} 23%, #a3181d 100%);
        border-radius: 6px; backface-visibility: visible; }}
      .a1 {{ transform: translateY(-70px) translateZ(42px) rotateX(48deg); transform-origin: 50% 100%; }}
      .a2 {{ transform: translateY(-70px) translateZ(-42px) rotateX(-48deg); transform-origin: 50% 100%; }}
      .hastial {{ position: absolute; width: 150px; height: 80px; margin-left: -75px; top: -145px; background: #f1eee9; clip-path: polygon(50% 0, 100% 100%, 0 100%); }}
      .h1 {{ transform: rotateY(90deg) translateZ(100px); filter: brightness(0.85); }} .h2 {{ transform: rotateY(-90deg) translateZ(100px); filter: brightness(0.8); }}
      .est {{ position: absolute; width: 210px; height: 210px; left: -105px; top: -105px; filter: drop-shadow(0 0 24px rgba(255,255,255,0.7)); }} .est svg {{ width: 100%; height: 100%; }}

      /* Bola de nieve */
      .escena {{ position: absolute; inset: 0; z-index: 45; }}
      .e-txt {{ position: absolute; left: 40px; right: 140px; text-align: center; line-height: 1; white-space: nowrap; text-shadow: 0 6px 30px rgba(0,0,0,0.4); }}
      .ligera {{ font-family: "{F_TXT}"; font-weight: 300; font-size: 72px; }}
      .fuerte {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 120px; }}
      #globo {{ position: absolute; left: 240px; top: 420px; width: 500px; height: 720px; transform-origin: 50% 90%; }}
      .vidrio {{ position: absolute; left: 30px; top: 0; width: 440px; height: 440px; border-radius: 50%; overflow: hidden;
        background: radial-gradient(circle at 50% 40%, rgba(255,255,255,0.10), rgba(255,255,255,0.18) 60%, rgba(255,255,255,0.45) 100%);
        box-shadow: inset 0 0 40px rgba(255,255,255,0.5), 0 30px 60px rgba(0,0,0,0.35); }}
      .suelo {{ position: absolute; left: -20px; right: -20px; bottom: -10px; height: 120px; border-radius: 50% 50% 0 0; background: #fbfbfb; }}
      .pinos {{ position: absolute; left: 20px; bottom: 80px; width: 400px; }}
      .mini {{ position: absolute; left: 120px; bottom: 70px; width: 200px; }}
      .cb {{ position: absolute; width: 9px; height: 9px; border-radius: 50%; background: #fff; box-shadow: 0 0 6px rgba(255,255,255,0.8); }}
      .reflejo {{ position: absolute; left: 70px; top: 40px; width: 140px; height: 220px; border-radius: 50%; transform: rotate(28deg);
        background: linear-gradient(180deg, rgba(255,255,255,0.55), rgba(255,255,255,0)); }}
      .peana {{ position: absolute; left: 50px; top: 400px; width: 400px; }}
      .peana-top {{ height: 40px; border-radius: 50%; background: linear-gradient(180deg, #d9d9d9, #8f8f8f); }}
      .peana-cuerpo {{ margin-top: -20px; height: 110px; clip-path: polygon(4% 0, 96% 0, 100% 100%, 0 100%); border-radius: 0 0 30px 30px;
        background: linear-gradient(90deg, #7d1014, {ROJO} 35%, #e0383e 50%, {ROJO} 65%, #7d1014); }}

      /* Esferas navideñas */
      .capa-alta {{ position: absolute; left: 0; right: 0; top: 0; height: 560px; z-index: 44; }}
      .esfera-g {{ position: absolute; top: 0; width: 0; transform-origin: 0 0; }}
      .hilo {{ position: absolute; left: -1px; top: 0; width: 2px; height: 250px; background: rgba(255,255,255,0.85); }}
      .gancho {{ position: absolute; left: -18px; top: 246px; width: 36px; height: 24px; border-radius: 6px; background: linear-gradient(90deg, #8a8a8a, #f2f2f2, #8a8a8a); }}
      .esfera {{ position: absolute; left: -75px; top: 262px; width: 150px; height: 150px; border-radius: 50%; overflow: hidden; box-shadow: 0 18px 30px rgba(0,0,0,0.35); }}
      .esfera.roja {{ background: radial-gradient(circle at 35% 30%, #ff8d90 0, #e0383e 18%, {ROJO} 45%, #5e0c0f 100%); }}
      .esfera.blanca {{ background: radial-gradient(circle at 35% 30%, #fff 0, #f6f6f6 25%, #d2d2d2 65%, #8f8f8f 100%); }}
      .esfera.plata {{ background: radial-gradient(circle at 35% 30%, #fff 0, #e2e2e2 18%, #a9a9a9 50%, #3e3e3e 100%); }}
      .brillo-esf {{ position: absolute; left: 30px; top: 22px; width: 46px; height: 30px; border-radius: 50%; background: rgba(255,255,255,0.75); filter: blur(4px); transform: rotate(-30deg); }}
      .etq {{ position: absolute; left: -150px; width: 300px; top: 424px; text-align: center; font-family: "{F_TIT}"; font-weight: 900; font-size: 34px;
        text-shadow: 0 3px 0 {ROJO_OSC}, 0 6px 18px rgba(0,0,0,0.6); }}

      /* Transiciones */
      #rafaga {{ z-index: 60; overflow: hidden; }}
      .rf {{ position: absolute; left: 520px; top: 780px; width: 40px; height: 40px; border-radius: 50%;
        background: radial-gradient(circle, #fff 0 40%, rgba(255,255,255,0.5) 60%, rgba(255,255,255,0) 72%); }}
      .flash {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 42%, rgba(255,255,255,0.98), rgba(255,255,255,0.85) 45%, rgba(255,255,255,0.5) 100%); opacity: 0; }}
      #cinta {{ z-index: 60; overflow: hidden; }}
      .banda {{ position: absolute; left: -760px; top: -800px; width: 2600px; height: 3600px; transform: rotate(-22deg);
        background: linear-gradient(90deg, rgba(255,255,255,0) 0, #fff 6%, {ROJO} 8%, {ROJO} 46%, #fff 46%, #fff 54%, {ROJO} 54%, {ROJO} 92%, #fff 94%, rgba(255,255,255,0) 100%); }}
      #bokeh {{ z-index: 60; overflow: hidden; }}
      .bk {{ position: absolute; aspect-ratio: 1; border-radius: 50%; margin: -100px 0 0 -100px; filter: blur(6px);
        background: radial-gradient(circle, rgba(255,248,232,0.95) 0 35%, rgba(255,248,232,0.5) 60%, rgba(255,248,232,0) 72%); }}
      .bk.bkr {{ background: radial-gradient(circle, rgba(230,70,75,0.9) 0 35%, rgba(198,32,38,0.45) 60%, rgba(198,32,38,0) 72%); }}
'''

HTML = f'''<!doctype html>
<html lang="es">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <!-- ARCHIVO GENERADO por generar.py: editar ese archivo y volver a generar. -->
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      {chr(10).join("      " + e for e in el).lstrip()}
      <div id="velo" class="capa clip" data-start="0" data-duration="{TOTAL}" data-track-index="10"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + a for a in an).lstrip()}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
(AQUI / "index.html").write_text(HTML)
print("ok · total", TOTAL)
