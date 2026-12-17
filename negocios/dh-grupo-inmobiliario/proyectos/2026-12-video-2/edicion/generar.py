#!/usr/bin/env python3
"""DH Grupo Inmobiliario · video 2 (arrendar en conjunto cerrado). Genera index.html (HyperFrames).

Editar acá y volver a correr:  python3 -I generar.py
Estilo de marca: negocios/dh-grupo-inmobiliario/marca/estilo.json (rojo + blanco, gris de apoyo; Lato + Outfit).
Formato pedido: 9:16, lo que duren las tomas, sin outro, sin música (la pone el usuario).
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
MARCA = json.loads((PROY.parent.parent / "marca" / "estilo.json").read_text())
ROJO = MARCA["colores"]["primario"]
GRIS = MARCA["colores"]["secundario"]
BLANCO = MARCA["colores"]["texto"]
F_TIT = MARCA["tipografias"]["titulos"]
F_TXT = MARCA["tipografias"]["texto"]

W, H = 1080, 1920
FACE_Y = 660          # la cara queda arriba; subtítulos y tarjetas van debajo del mentón (nada cerca de la cara)
FACE_X = 540
SUB_TOP = 1290
BANDA = 1020          # franja de tarjetas, entre el mentón y los subtítulos

# ---------------- Tomas ----------------
CLIPS = [("c1", "1_hook", 0.0, 3.85),
         ("c2", "2_problema", 0.0, 7.15),
         ("c3", "3_cta", 0.0, 8.61)]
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


# ---------------- Seguimiento de rostro ----------------
ESCALA = {
    "c1": [(0.0, 1.15), (3.85, 1.38)],                                  # acercamiento lento en el gancho
    "c2": [(0.0, 1.2), (3.8, 1.3), (4.0, 1.12), (7.15, 1.32)],          # salta a plano abierto bajo la escena del contrato
    "c3": [(0.0, 1.3), (2.85, 1.3), (3.05, 1.1), (8.61, 1.24)],         # se abre para los datos finales
}


def caras(cid):
    d = json.loads((PROY / "trabajo" / "caras" / f"{ARCH[cid]}.json").read_text())
    pts = [(b["t"], b["box"][0] + b["box"][2] / 2, b["box"][1] + b["box"][3] / 2, b["box"][3]) for b in d["boxes"] if b.get("box")]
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
        sm.append((ok[i][0], sum(v[1] for v in vec) / len(vec), sum(v[2] for v in vec) / len(vec), sum(v[3] for v in vec) / len(vec)))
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


# ---------------- Subtítulos ----------------
def palabras(cid):
    return json.loads((PROY / "trabajo" / "transcripciones" / ARCH[cid] / "transcript.json").read_text())


# Correcciones de Parakeet (clip, índice) -> texto ; None = no se muestra
CORR = {("c1", 8): "arrendarlo",
        # Parakeet oyó "nosotros ya llevamos con el resto"; confirmado: "nos encargamos del resto"
        ("c3", 6): "nos", ("c3", 7): "encargamos", ("c3", 8): "del", ("c3", 9): None}
# (clip, índices, visible, inicio mínimo en el archivo)
GRUPOS = [
    ("c1", [0, 1, 2], True, None), ("c1", [3, 4, 5], False, None), ("c1", [6, 7, 8], True, 2.0), ("c1", [9, 10], True, None),
    ("c2", [0, 1], True, None), ("c2", [2, 3], True, None), ("c2", [4, 5], False, None), ("c2", [6, 7, 8, 9, 10], False, None),
    ("c2", [11, 12], False, None), ("c2", [13, 14, 15], False, None), ("c2", [16, 17, 18], True, None),
    ("c3", [0, 1, 2, 3], False, None), ("c3", [4, 5, 6, 7], False, None), ("c3", [8, 9, 10], False, None),
    ("c3", [11, 12, 13], False, None), ("c3", [14, 15, 16, 17], True, None), ("c3", [18, 19, 20], True, None),
]
CLAVE = {"c1": {2, 8, 10}, "c2": {1, 3, 17, 18}, "c3": {17, 19, 20}}

el, an = [], []
# v2: sin efectos de sonido (pedido del usuario). Gráficos "naturales": trazos blancos que se dibujan
# sobre la toma desenfocada, textos de peso mixto, tarjetas de vidrio; nada de pantallas de color planas.
FOCO_OFF = 'filter: "blur(0px) brightness(1)"'
FOCO_ON = 'filter: "blur(12px) brightness(0.5)"'

# Tomas: marco (golpes de zoom y foco) > seg (seguimiento) > video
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

# Golpes de zoom suaves sobre palabras clave: (clip, tiempo, fuerza, vuelta)
PUNCH = [("c1", 0.48, 1.07, 0.5), ("c1", 3.12, 1.07, 0.3), ("c2", 0.55, 1.05, 0.5), ("c2", 1.2, 1.09, 0.5),
         ("c2", 5.84, 1.06, 0.5), ("c2", 6.64, 1.08, 0.45), ("c3", 6.96, 1.06, 0.5), ("c3", 8.08, 1.04, 0.4)]
for cid, rel, f, vuelta in PUNCH:
    t0 = A(cid, rel)
    an.append(f'tl.to("#m-{cid}", {{ scale: {f}, duration: 0.2, ease: "power3.out" }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ scale: 1, duration: {vuelta}, ease: "power2.inOut" }}, {round(t0 + 0.3, 3)});')

# Subtítulos tipo karaoke
for gi, (cid, idx, visible, desde) in enumerate(GRUPOS):
    if not visible:
        continue
    ws = palabras(cid)
    sig = GRUPOS[gi + 1] if gi + 1 < len(GRUPOS) else None
    t_ini = A(cid, max(ws[idx[0]]["start"], desde or 0)) - 0.05
    if sig and sig[0] == cid:
        t_fin = min(A(cid, ws[sig[1][0]]["start"]) - 0.05, A(cid, ws[idx[-1]]["end"]) + 0.6)
    else:
        t_fin = INI[cid] + DUR[cid]
    t_ini = max(t_ini, INI[cid])
    spans = []
    for i in idx:
        txt = CORR.get((cid, i), ws[i]["text"])
        if txt is None:
            continue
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


# ---------------- Dibujos de línea (trazo blanco, un acento rojo) ----------------
def trazo(d, rojo=False, ancho=5):
    return (f'<path class="tz" d="{d}" fill="none" stroke="{ROJO if rojo else BLANCO}" stroke-width="{ancho}" '
            f'stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')


def svg(vb, paths):
    return f'<svg viewBox="{vb}">{"".join(paths)}</svg>'


def ventanas(x, y, cols, filas, dx=34, dy=40):
    return " ".join(f"M{x + c * dx} {y + r * dy} h14" for r in range(filas) for c in range(cols))


EDIFICIOS = svg("0 0 600 430", [
    trazo("M20 400 H580"),
    trazo("M70 400 V210 H190 V400"), trazo(ventanas(98, 250, 3, 4), ancho=4),
    trazo("M230 400 V70 H370 V400"), trazo("M230 70 L300 30 L370 70", rojo=True), trazo(ventanas(258, 120, 4, 7), ancho=4),
    trazo("M410 400 V170 H530 V400"), trazo(ventanas(438, 210, 3, 5), ancho=4),
    trazo("M30 400 V360 M60 400 V360 M90 400 V360 M120 400 V360 M480 400 V360 M510 400 V360 M540 400 V360 M570 400 V360 M20 372 H130 M470 372 H580", ancho=4),
    trazo("M250 400 V340 A50 50 0 0 1 350 340 V400", rojo=True),
])
CONTRATO = svg("0 0 360 470", [
    trazo("M40 20 H250 L320 90 V450 H40 Z"), trazo("M250 20 V90 H320"),
    trazo("M85 150 H275 M85 200 H255 M85 250 H275 M85 300 H210", ancho=6),
    trazo("M85 395 C110 340 125 420 150 380 S185 350 200 390 S240 400 275 360", rojo=True, ancho=6),
])
CASA = svg("0 0 300 280", [trazo("M30 140 L150 40 L270 140", ancho=7), trazo("M62 116 V262 H238 V116", ancho=7),
                           trazo("M124 262 V192 H176 V262", rojo=True, ancho=7)])
SYNC = svg("0 0 100 100", [trazo("M80 42 A31 31 0 0 0 24 34 M14 24 L24 37 L37 26"), trazo("M20 58 A31 31 0 0 0 76 66 M86 76 L76 63 L63 74", rojo=True)])
FONO = svg("0 0 100 100", [trazo("M33 18 C26 22 20 28 21 38 C25 60 42 77 63 80 C72 81 78 75 81 70 L70 58 L60 64 C51 60 41 50 37 41 L43 31 Z")])
LLAVES = svg("0 0 100 100", [trazo("M50 14 A12 12 0 1 1 50 38 A12 12 0 1 1 50 14"), trazo("M50 38 V86 M50 64 H62 M50 76 H58", rojo=True)])


def foco(cid, t0, t1):
    """Desenfoca y oscurece la toma (sin tapar con un color plano) mientras dura la escena."""
    an.append(f'tl.fromTo("#m-{cid}", {{ {FOCO_OFF} }}, {{ {FOCO_ON}, duration: 0.35, ease: "power2.out", immediateRender: false }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ {FOCO_OFF}, duration: 0.35, ease: "power2.inOut" }}, {round(t1 - 0.3, 3)});')


def escena(nid, t0, t1, html):
    el.append(f'<div id="{nid}" class="escena clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="45">{html}</div>')
    an.append(f'tl.to("#{nid}", {{ opacity: 0, y: -30, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }}, {round(t1 - 0.3, 3)});')


def texto_entra(sel, t, dur=0.5):
    an.append(f'tl.fromTo("{sel}", {{ opacity: 0, y: 34, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: {dur}, ease: "power3.out" }}, {round(t, 3)});')


def dibuja(sel, t, dur=0.7, stagger=0.08):
    an.append(f'tl.to("{sel} .tz", {{ strokeDashoffset: 0, duration: {dur}, stagger: {stagger}, ease: "power2.inOut" }}, {round(t, 3)});')


# Escena 1 · conjunto cerrado
E1a, E1b = A("c1", 0.95), A("c1", 2.05)
escena("e1", E1a, E1b, f'<div class="e-txt ligera" id="e1-t1" style="top:400px">conjunto</div>'
       f'<div class="e-txt fuerte" id="e1-t2" style="top:480px;font-size:150px">cerrado</div>'
       f'<div class="dib" style="left:170px;top:760px;width:640px">{EDIFICIOS}</div>')
foco("c1", E1a - 0.1, E1b)
an.append(f'tl.fromTo("#m-c1", {{ scale: 1 }}, {{ scale: 1.08, duration: 1.1, ease: "power1.out", immediateRender: false }}, {E1a});')
texto_entra("#e1-t1", E1a)
texto_entra("#e1-t2", A("c1", 1.5))
dibuja("#e1", E1a + 0.05, 0.6, 0.04)

# Escena 2 · te acompañamos en el proceso
E2a, E2b = A("c2", 1.84), A("c2", 3.95)
escena("e2", E2a, E2b, f'<div class="e-txt fuerte" id="e2-t1" style="top:390px;font-size:96px">te acompañamos</div>'
       f'<div class="e-txt ligera" id="e2-t2" style="top:510px;font-size:46px">en todo el proceso de arriendo</div>'
       f'<div class="dib" style="left:320px;top:640px;width:340px">{CONTRATO}</div>')
foco("c2", E2a - 0.1, E2b)
texto_entra("#e2-t1", E2a + 0.05)
texto_entra("#e2-t2", A("c2", 2.75))
dibuja("#e2", E2a + 0.2, 0.75, 0.22)

# Escena 3 · tú pones el inmueble / nosotros nos encargamos del resto
E3a, E3b = A("c3", 0.0), A("c3", 2.95)
escena("e3", E3a, E3b, f'<div class="dib" id="e3-casa" style="left:400px;top:360px;width:180px">{CASA}</div>'
       f'<div class="e-txt ligera" id="e3-a1" style="top:560px">tú pones</div>'
       f'<div class="e-txt fuerte" id="e3-a2" style="top:635px;font-size:116px">el inmueble</div>'
       f'<div class="dib" id="e3-linea" style="left:290px;top:815px;width:400px">{svg("0 0 400 10", [trazo("M5 5 H395", rojo=True, ancho=4)])}</div>'
       f'<div class="e-txt ligera" id="e3-b1" style="top:860px;font-size:58px">nosotros nos encargamos</div>'
       f'<div class="e-txt fuerte" id="e3-b2" style="top:935px;font-size:132px">del resto</div>')
texto_entra("#e3-a1", A("c3", 0.12))
dibuja("#e3-casa", A("c3", 0.25), 0.6, 0.1)
texto_entra("#e3-a2", A("c3", 0.7))
dibuja("#e3-linea", A("c3", 1.1), 0.4)
texto_entra("#e3-b1", A("c3", 1.2))
texto_entra("#e3-b2", A("c3", 2.4), 0.45)
an.append(f'tl.to("#m-c3", {{ {FOCO_OFF}, duration: 0.35, ease: "power2.inOut" }}, {round(E3b - 0.3, 3)});')


# ---------------- Tarjetas de vidrio sobre la presentadora ----------------
def tarjeta(nid, t0, t1, html, top=BANDA):
    el.append(f'<div id="{nid}" class="mg clip" style="top:{top}px" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="30">{html}</div>')
    an.append(f'tl.fromTo("#{nid} .tarj", {{ opacity: 0, y: 40, filter: "blur(10px)" }}, '
              f'{{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "power3.out" }}, {t0});')
    if t1 < TOTAL - 0.01:
        an.append(f'tl.to("#{nid}", {{ opacity: 0, y: 20, duration: 0.3, ease: "power2.in" }}, {round(t1 - 0.3, 3)});')


tarjeta("mg-adm", A("c2", 3.95), A("c2", 5.8), f'<div class="tarj"><span class="ic" id="sync" style="width:84px">{SYNC}</span>'
        f'<span class="tx"><small>coordinamos con</small><b>la administración</b></span></div>')
dibuja("#mg-adm", A("c2", 4.05), 0.7, 0.15)
an.append(f'tl.to("#sync", {{ rotation: 360, duration: 1.6, ease: "power2.inOut" }}, {A("c2", 4.2)});')

NUM = ["315", "415", "1693"]
num_html = " ".join(f'<span class="dg" id="dg{i}">{n}</span>' for i, n in enumerate(NUM))
T_TARJ = A("c3", 3.0)
tarjeta("mg-tel", T_TARJ, TOTAL, f'<div class="tarj grande"><span class="ic icono"><span id="fono">{FONO}</span><span id="llaves">{LLAVES}</span></span>'
        f'<span class="tx"><small>escríbenos</small><b>{num_html}</b></span></div>')
dibuja("#fono", T_TARJ + 0.1, 0.6)
for i, rel in enumerate((3.76, 4.6, 5.45)):
    texto_entra(f"#dg{i}", A("c3", rel), 0.4)
TK = A("c3", 6.96)
an.append(f'tl.to("#fono", {{ opacity: 0, scale: 0.6, duration: 0.25, ease: "power2.in" }}, {round(TK - 0.15, 3)});')
an.append(f'tl.fromTo("#llaves", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, immediateRender: false }}, {round(TK + 0.05, 3)});')
dibuja("#llaves", TK + 0.05, 0.6, 0.15)
an.append(f'tl.fromTo("#llaves svg", {{ rotation: 18 }}, {{ rotation: 0, duration: 1.4, ease: "elastic.out(1,0.35)" }}, {round(TK + 0.1, 3)});')

# ---------------- Transiciones entre tomas (limpias) ----------------
# inicio: la toma se asienta desde un acercamiento desenfocado
an.append(f'tl.fromTo("#m-c1", {{ scale: 1.25, filter: "blur(14px) brightness(1)" }}, {{ scale: 1, {FOCO_OFF}, duration: 0.6, ease: "power3.out" }}, 0);')
# c1 -> c2: zoom de empuje con desenfoque
t = INI["c2"]
an.append(f'tl.to("#m-c1", {{ scale: 1.35, filter: "blur(14px) brightness(1.15)", duration: 0.2, ease: "power2.in" }}, {round(t - 0.2, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ scale: 1.35, filter: "blur(14px) brightness(1.15)" }}, {{ scale: 1, {FOCO_OFF}, duration: 0.45, ease: "power3.out", immediateRender: false }}, {t});')
# c2 -> c3: paneo rápido que aterriza ya desenfocado en la escena 3
t = INI["c3"]
an.append(f'tl.to("#m-c2", {{ x: -600, filter: "blur(16px) brightness(0.8)", duration: 0.22, ease: "power3.in" }}, {round(t - 0.22, 3)});')
an.append(f'tl.fromTo("#m-c3", {{ x: 600, filter: "blur(16px) brightness(0.8)" }}, {{ x: 0, {FOCO_ON}, duration: 0.4, ease: "power3.out", immediateRender: false }}, {t});')

# ---------------- Logo (blanco, arriba a la derecha, pequeño) ----------------
el.append(f'<img id="logo" class="clip" src="assets/logo-blanco.png" data-start="0" data-duration="{TOTAL}" data-track-index="80"/>')
an.append(f'tl.fromTo("#logo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, 0.3);')

CSS = f'''
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #111; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; color: {BLANCO}; font-family: "{F_TXT}"; }}
      .capa {{ position: absolute; inset: 0; }}
      .marco {{ position: absolute; inset: 0; overflow: hidden; transform-origin: {FACE_X}px {FACE_Y}px; }}
      .seg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      .toma {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #velo {{ z-index: 10; background: linear-gradient(180deg, rgba(0,0,0,0.25) 0%, rgba(0,0,0,0) 14%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.4) 80%, rgba(0,0,0,0.5) 100%); }}
      #logo {{ position: absolute; top: 70px; right: 46px; width: 160px; z-index: 80; opacity: 0.95; }}

      /* Subtítulos */
      .sub {{ position: absolute; left: 90px; right: 190px; top: {SUB_TOP}px; z-index: 50; text-align: center; line-height: 1.15;
        font-weight: 700; font-size: 58px; text-shadow: 0 3px 0 rgba(0,0,0,0.5), 0 6px 20px rgba(0,0,0,0.5); }}
      .w {{ display: inline-block; }}
      .w.clave {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 66px; background: {ROJO}; color: {BLANCO}; padding: 2px 16px 6px;
        border-radius: 12px; text-shadow: none; box-shadow: 0 10px 26px rgba(0,0,0,0.35); margin: 6px 0 8px; }}

      /* Escenas: texto y dibujos sobre la toma desenfocada */
      .escena {{ position: absolute; inset: 0; z-index: 40; }}
      .e-txt {{ position: absolute; left: 40px; right: 140px; text-align: center; line-height: 1; white-space: nowrap; text-shadow: 0 6px 30px rgba(0,0,0,0.35); }}
      .ligera {{ font-family: "{F_TXT}"; font-weight: 300; font-size: 72px; letter-spacing: 0.01em; }}
      .fuerte {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 120px; letter-spacing: -0.01em; }}
      .dib {{ position: absolute; }} .dib svg {{ display: block; width: 100%; height: auto; overflow: visible; filter: drop-shadow(0 6px 18px rgba(0,0,0,0.3)); }}

      /* Tarjetas de vidrio */
      .mg {{ position: absolute; left: 90px; right: 190px; z-index: 30; display: flex; justify-content: center; }}
      .ic {{ display: inline-block; flex: none; }} .ic svg {{ display: block; width: 100%; height: auto; overflow: visible; }}
      .tarj {{ display: flex; align-items: center; gap: 22px; background: rgba(18,18,18,0.42); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
        border: 1.5px solid rgba(255,255,255,0.28); border-radius: 30px; padding: 20px 36px 22px 26px; box-shadow: 0 20px 50px rgba(0,0,0,0.3); }}
      .tx {{ display: flex; flex-direction: column; line-height: 1.04; }}
      .tx small {{ font-family: "{F_TXT}"; font-weight: 400; font-size: 32px; letter-spacing: 0.04em; opacity: 0.9; }}
      .tx small::before {{ content: ""; display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: {ROJO}; margin-right: 12px; vertical-align: 4px; }}
      .tx b {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 54px; }}
      .tarj.grande .tx b {{ font-size: 82px; }}
      .dg {{ display: inline-block; }}
      .icono {{ position: relative; width: 100px; height: 100px; }}
      .icono > span {{ position: absolute; inset: 0; }}
      #llaves {{ opacity: 0; }} #llaves svg {{ transform-origin: 50% 14%; }}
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
print("ok · total", TOTAL, "· sin efectos de sonido")
