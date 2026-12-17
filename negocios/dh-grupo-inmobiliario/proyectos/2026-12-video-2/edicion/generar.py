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
        # "nosotros ya llevamos con el resto" -> por confirmar con el usuario
        ("c3", 6): "nos", ("c3", 7): "encargamos", ("c3", 8): "del", ("c3", 9): None}
# (clip, índices, visible, inicio mínimo en el archivo)
GRUPOS = [
    ("c1", [0, 1, 2], True, None), ("c1", [3, 4, 5], False, None), ("c1", [6, 7, 8], True, 1.0), ("c1", [9, 10], True, None),
    ("c2", [0, 1], True, None), ("c2", [2, 3], True, None), ("c2", [4, 5], False, None), ("c2", [6, 7, 8, 9, 10], False, None),
    ("c2", [11, 12], False, None), ("c2", [13, 14, 15], False, None), ("c2", [16, 17, 18], True, None),
    ("c3", [0, 1, 2, 3], False, None), ("c3", [4, 5, 6, 7], False, None), ("c3", [8, 9, 10], False, None),
    ("c3", [11, 12, 13], False, None), ("c3", [14, 15, 16, 17], True, None), ("c3", [18, 19, 20], True, None),
]
CLAVE = {"c1": {2, 8, 10}, "c2": {1, 3, 17, 18}, "c3": {17, 19, 20}}

el, an, sonidos = [], [], []
VOL = {"whoosh-texto": 0.35, "swish": 0.45, "whoosh": 0.35, "pop": 0.25, "click": 0.3, "impacto": 0.4, "riser": 0.28, "llaves": 0.4}
DUR_SFX = {"whoosh-texto": 0.38, "swish": 0.3, "whoosh": 0.6, "pop": 0.14, "click": 0.05, "impacto": 0.5, "riser": 1.2, "llaves": 0.6}


def sfx(nombre, t, vol=None):
    sonidos.append((nombre, round(max(0, t), 3), vol if vol is not None else VOL[nombre]))


# Tomas: marco (golpes de zoom) > seg (seguimiento) > video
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

# Golpes de zoom sobre palabras clave: (clip, tiempo, fuerza, vuelta)
PUNCH = [("c1", 0.48, 1.1, 0.4), ("c1", 3.12, 1.1, 0.25), ("c2", 0.55, 1.07, 0.4), ("c2", 1.2, 1.13, 0.45),
         ("c2", 5.84, 1.08, 0.4), ("c2", 6.64, 1.12, 0.4), ("c3", 6.96, 1.08, 0.45), ("c3", 8.08, 1.06, 0.4)]
for cid, rel, f, vuelta in PUNCH:
    t0 = A(cid, rel)
    an.append(f'tl.to("#m-{cid}", {{ scale: {f}, duration: 0.12, ease: "expo.out" }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ scale: 1, duration: {vuelta}, ease: "power2.inOut" }}, {round(t0 + 0.25, 3)});')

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
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ scale: 0.5, y: 30, opacity: 0 }}, '
                      f'{{ scale: 1, y: 0, opacity: 1, duration: 0.3, ease: "back.out(2.4)" }}, {ta});')
            sfx("whoosh-texto", ta - 0.16)
            sfx("pop", ta, 0.15)
        else:
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {ta});')
    el.append(f'<div id="g{gi}" class="sub clip" data-start="{round(t_ini, 3)}" data-duration="{round(t_fin - t_ini, 3)}" '
              f'data-track-index="20">{" ".join(spans)}</div>')
    an.append(f'tl.to("#g{gi}", {{ opacity: 0, duration: 0.12 }}, {round(t_fin - 0.12, 3)});')

# ---------------- Iconos (solo rojo, gris y blanco) ----------------
def edificios():
    s = []
    def torre(x, y, w, h, fill, ventana):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
        for r in range(int((h - 40) // 46)):
            for c in range(int((w - 20) // 40)):
                s.append(f'<rect class="vent" x="{x + 16 + c * 40}" y="{y + 22 + r * 46}" width="22" height="28" fill="{ventana}"/>')
    s.append('<g class="ed" id="ed1">'); torre(30, 190, 170, 330, GRIS, BLANCO); s.append('</g>')
    s.append('<g class="ed" id="ed2">'); torre(225, 40, 190, 480, ROJO, BLANCO); s.append('</g>')
    s.append('<g class="ed" id="ed3">'); torre(440, 250, 150, 270, GRIS, BLANCO); s.append('</g>')
    # reja del conjunto con portón y candado
    reja = [f'<rect x="0" y="440" width="620" height="10" fill="{GRIS}"/>', f'<rect x="0" y="505" width="620" height="10" fill="{GRIS}"/>']
    for i in range(0, 621, 30):
        if 240 <= i <= 380:
            continue
        reja.append(f'<rect x="{i}" y="420" width="9" height="100" rx="3" fill="{GRIS}"/>')
    reja.append(f'<rect x="240" y="410" width="140" height="112" rx="8" fill="none" stroke="{ROJO}" stroke-width="10"/>')
    reja.append(f'<line x1="310" y1="410" x2="310" y2="522" stroke="{ROJO}" stroke-width="8"/>')
    s.append(f'<g id="reja">{"".join(reja)}</g>')
    s.append(f'<g id="candado"><path d="M296 452 V440 a14 14 0 0 1 28 0 V452" fill="none" stroke="{GRIS}" stroke-width="7"/>'
             f'<rect x="288" y="450" width="44" height="36" rx="6" fill="{GRIS}"/><circle cx="310" cy="466" r="5" fill="{BLANCO}"/></g>')
    return f'<svg viewBox="0 0 620 530">{"".join(s)}</svg>'


CASA = (f'<svg viewBox="0 0 220 190"><path d="M20 92 L110 18 L200 92" fill="none" stroke="{ROJO}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<rect x="46" y="86" width="128" height="96" rx="6" fill="{ROJO}"/><rect x="94" y="122" width="34" height="60" rx="4" fill="{BLANCO}"/>'
        f'<rect x="58" y="104" width="26" height="24" rx="3" fill="{BLANCO}"/><rect x="138" y="104" width="26" height="24" rx="3" fill="{BLANCO}"/></svg>')
SYNC = (f'<svg viewBox="0 0 100 100"><path d="M78 40 A30 30 0 0 0 24 34" fill="none" stroke="{ROJO}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M14 26 L24 38 L36 24" fill="none" stroke="{ROJO}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M22 60 A30 30 0 0 0 76 66" fill="none" stroke="{GRIS}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M86 74 L76 62 L64 76" fill="none" stroke="{GRIS}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>')
FONO = (f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="{ROJO}"/>'
        f'<path d="M34 24 C30 26 26 30 27 38 C30 56 44 70 62 73 C70 74 74 70 76 66 L66 56 L58 62 C50 58 42 50 38 42 L44 34 Z" fill="{BLANCO}"/></svg>')
LLAVES = (f'<svg viewBox="0 0 120 170"><circle cx="60" cy="22" r="17" fill="none" stroke="{GRIS}" stroke-width="7"/>'
          f'<g transform="rotate(-14 60 40)"><circle cx="50" cy="62" r="20" fill="{ROJO}"/><circle cx="50" cy="62" r="7" fill="{BLANCO}"/>'
          f'<rect x="45" y="78" width="10" height="70" fill="{ROJO}"/><rect x="55" y="120" width="14" height="8" fill="{ROJO}"/><rect x="55" y="134" width="10" height="8" fill="{ROJO}"/></g>'
          f'<g transform="rotate(16 60 40)"><circle cx="72" cy="60" r="17" fill="{GRIS}"/><circle cx="72" cy="60" r="6" fill="{BLANCO}"/>'
          f'<rect x="68" y="74" width="9" height="62" fill="{GRIS}"/><rect x="77" y="112" width="12" height="7" fill="{GRIS}"/><rect x="77" y="124" width="9" height="7" fill="{GRIS}"/></g></svg>')
CHECK = (f'<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{BLANCO}"/><path d="M16 31 L26 41 L45 20" fill="none" stroke="{ROJO}" '
         f'stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def escena(nid, t0, t1, html, pista=45):
    el.append(f'<div id="{nid}" class="escena clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="{pista}">{html}</div>')


def tarjeta(nid, t0, t1, html, top=BANDA, sonido="whoosh"):
    el.append(f'<div id="{nid}" class="mg clip" style="top:{top}px" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="30">{html}</div>')
    an.append(f'tl.fromTo("#{nid} .tarj", {{ clipPath: "inset(0 100% 0 0 round 26px)", x: -40 }}, '
              f'{{ clipPath: "inset(0 0% 0 0 round 26px)", x: 0, duration: 0.45, ease: "expo.out" }}, {t0});')
    if t1 < TOTAL - 0.01:
        an.append(f'tl.to("#{nid}", {{ opacity: 0, y: 30, duration: 0.2, ease: "power2.in" }}, {round(t1 - 0.2, 3)});')
    if sonido:
        sfx(sonido, t0 - 0.15)


# ---------------- Escena 1 · conjunto cerrado (pantalla completa, fondo blanco) ----------------
E1a, E1b = A("c1", 0.95), A("c1", 2.0)
escena("e1", E1a, E1b, f'<div class="fondo-blanco"></div><div class="rejilla"></div>'
       f'<div class="e-tit gris" id="e1-t1">CONJUNTO</div><div class="e-tit rojo grande" id="e1-t2">CERRADO</div>'
       f'<div id="e1-ed">{edificios()}</div>')
# entra: barrido vertical rápido
an.append(f'tl.fromTo("#e1", {{ y: 1920 }}, {{ y: 0, duration: 0.28, ease: "expo.out" }}, {E1a});')
an.append(f'tl.fromTo("#e1", {{ filter: "blur(14px)" }}, {{ filter: "blur(0px)", duration: 0.28, ease: "power2.out" }}, {E1a});')
an.append(f'tl.fromTo("#e1-t1", {{ x: -500, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "expo.out" }}, {round(E1a + 0.1, 3)});')
an.append(f'tl.fromTo("#e1-t2", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {A("c1", 1.52)});')
an.append(f'tl.fromTo("#e1 .ed", {{ y: 560 }}, {{ y: 0, duration: 0.45, stagger: 0.08, ease: "back.out(1.4)" }}, {round(E1a + 0.12, 3)});')
an.append(f'tl.fromTo("#reja", {{ scaleX: 0, transformOrigin: "50% 50%" }}, {{ scaleX: 1, duration: 0.3, ease: "expo.out" }}, {round(E1a + 0.4, 3)});')
an.append(f'tl.fromTo("#candado", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "bounce.out" }}, {A("c1", 1.55)});')
sfx("swish", E1a - 0.12)
sfx("click", A("c1", 1.78))
sfx("impacto", A("c1", 1.52), 0.3)
# sale: zoom a través de la escena; la cara entra desde un plano más cerrado
an.append(f'tl.to("#e1", {{ scale: 2.4, opacity: 0, filter: "blur(16px)", duration: 0.26, ease: "power2.in" }}, {round(E1b - 0.26, 3)});')
an.append(f'tl.fromTo("#m-c1", {{ scale: 1.3 }}, {{ scale: 1, immediateRender: false, duration: 0.45, ease: "expo.out" }}, {round(E1b - 0.05, 3)});')
sfx("whoosh", E1b - 0.35)

# ---------------- Escena 2 · te acompañamos (contrato, fondo rojo) ----------------
E2a, E2b = A("c2", 1.84), A("c2", 3.9)
lineas = "".join(f'<div class="ln" style="width:{w}%"></div>' for w in (88, 72, 92, 64, 84, 58))
escena("e2", E2a, E2b, f'<div class="fondo-rojo"></div><div class="e-tit blanco" id="e2-t1">TE ACOMPAÑAMOS</div>'
       f'<div class="e-sub" id="e2-t2">en todo el proceso de arriendo</div>'
       f'<div id="hoja"><div class="h-tit">CONTRATO DE ARRIENDO</div>{lineas}'
       f'<svg id="firma" viewBox="0 0 300 90"><path d="M10 60 C40 10 60 80 90 40 S140 20 150 55 S200 70 220 30 S260 40 290 50" fill="none" '
       f'stroke="{GRIS}" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
       f'<div id="sello">DH</div></div>')
# entra: persiana (dos paneles blancos que cierran y abren)
el.append(f'<div id="persiana" class="capa clip" data-start="{round(E2a - 0.2, 3)}" data-duration="0.5" data-track-index="60">'
          f'<div class="pa arriba"></div><div class="pa abajo"></div></div>')
an.append(f'tl.fromTo("#persiana .arriba", {{ yPercent: -100 }}, {{ yPercent: 0, duration: 0.2, ease: "power3.in" }}, {round(E2a - 0.2, 3)});')
an.append(f'tl.fromTo("#persiana .abajo", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.2, ease: "power3.in" }}, {round(E2a - 0.2, 3)});')
an.append(f'tl.to("#persiana .arriba", {{ yPercent: -100, duration: 0.28, ease: "power3.out" }}, {E2a});')
an.append(f'tl.to("#persiana .abajo", {{ yPercent: 100, duration: 0.28, ease: "power3.out" }}, {E2a});')
sfx("swish", E2a - 0.2)
sfx("impacto", E2a - 0.02, 0.25)
an.append(f'tl.fromTo("#e2-t1", {{ y: -80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "expo.out" }}, {round(E2a + 0.08, 3)});')
an.append(f'tl.fromTo("#e2-t2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {A("c2", 2.7)});')
an.append(f'tl.fromTo("#hoja", {{ y: 700, rotation: 8 }}, {{ y: 0, rotation: -3, duration: 0.55, ease: "back.out(1.3)" }}, {round(E2a + 0.15, 3)});')
an.append(f'tl.fromTo("#hoja .ln", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.22, stagger: 0.09, ease: "power2.out" }}, {round(E2a + 0.55, 3)});')
an.append(f'tl.to("#firma path", {{ strokeDashoffset: 0, duration: 0.55, ease: "power1.inOut" }}, {round(E2a + 1.05, 3)});')
an.append(f'tl.fromTo("#sello", {{ scale: 3, opacity: 0, rotation: -30 }}, {{ scale: 1, opacity: 1, rotation: -12, duration: 0.22, ease: "power4.in" }}, {A("c2", 3.3)});')
sfx("whoosh", E2a + 0.05)
for i in range(6):
    sfx("click", E2a + 0.55 + i * 0.09, 0.15)
sfx("impacto", A("c2", 3.5))
# sale: paneo rápido a la izquierda; la cara entra desde la derecha
an.append(f'tl.to("#e2", {{ x: -1100, filter: "blur(18px)", duration: 0.22, ease: "power3.in" }}, {round(E2b - 0.22, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ x: 700, filter: "blur(18px)" }}, {{ x: 0, filter: "blur(0px)", immediateRender: false, duration: 0.35, ease: "expo.out" }}, {round(E2b - 0.02, 3)});')
sfx("swish", E2b - 0.2)

# Tarjeta: coordinamos con la administración
tarjeta("mg-adm", A("c2", 3.95), A("c2", 5.75), f'<div class="tarj"><span class="ic" id="sync" style="width:96px">{SYNC}</span>'
        f'<span class="tx"><small>COORDINAMOS CON</small><b>LA ADMINISTRACIÓN</b></span></div>')
an.append(f'tl.fromTo("#sync", {{ rotation: -180 }}, {{ rotation: 180, duration: 1.8, ease: "power1.inOut" }}, {A("c2", 3.95)});')
an.append(f'tl.fromTo("#mg-adm b", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power2.out" }}, {A("c2", 4.85)});')
sfx("whoosh-texto", A("c2", 4.7))

# ---------------- Escena 3 · tú pones el inmueble / nosotros el resto ----------------
E3a, E3b = A("c3", 0.0), A("c3", 2.95)
escena("e3", round(E3a - 0.3, 3), E3b,
       f'<div id="e3-arriba" class="mitad"><div class="fondo-blanco"></div><div id="casa">{CASA}</div>'
       f'<div class="e-tit gris chico" id="e3-a1">TÚ PONES</div><div class="e-tit rojo" id="e3-a2">EL INMUEBLE</div></div>'
       f'<div id="e3-abajo" class="mitad"><div class="fondo-rojo"></div>'
       f'<div class="e-tit blanco chico" id="e3-b1">NOSOTROS NOS ENCARGAMOS</div><div class="e-tit blanco" id="e3-b2">DEL RESTO</div>'
       f'<div id="e3-checks">' + "".join(f'<span class="ic chk" style="width:64px">{CHECK}</span>' for _ in range(3)) + '</div></div>')
# entra: mancha roja circular desde la cara (transición líquida)
el.append(f'<div id="liquido" class="capa clip" data-start="{round(E3a - 0.32, 3)}" data-duration="0.75" data-track-index="62"></div>')
an.append(f'tl.fromTo("#liquido", {{ clipPath: "circle(0% at 52% 34%)" }}, {{ clipPath: "circle(130% at 52% 34%)", duration: 0.32, ease: "power3.in" }}, {round(E3a - 0.32, 3)});')
an.append(f'tl.to("#liquido", {{ clipPath: "circle(0% at 50% 100%)", duration: 0.4, ease: "power3.out" }}, {E3a});')
sfx("swish", E3a - 0.2)
sfx("pop", E3a, 0.3)
an.append(f'tl.set("#e3-abajo", {{ xPercent: 100 }}, {round(E3a - 0.3, 3)});')
an.append(f'tl.fromTo("#e3-arriba", {{ xPercent: -100 }}, {{ xPercent: 0, duration: 0.35, ease: "expo.out" }}, {round(E3a + 0.02, 3)});')
an.append(f'tl.fromTo("#casa", {{ scale: 0, rotation: -15 }}, {{ scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2)" }}, {A("c3", 0.5)});')
an.append(f'tl.fromTo("#e3-a1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {A("c3", 0.12)});')
an.append(f'tl.fromTo("#e3-a2", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.35, ease: "power3.out" }}, {A("c3", 0.72)});')
an.append(f'tl.to("#e3-abajo", {{ xPercent: 0, duration: 0.35, ease: "expo.out" }}, {A("c3", 1.12)});')
an.append(f'tl.fromTo("#e3-b1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {A("c3", 1.25)});')
an.append(f'tl.fromTo("#e3-b2", {{ scale: 2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)" }}, {A("c3", 2.45)});')
an.append(f'tl.fromTo("#e3-checks .chk", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, stagger: 0.1, ease: "back.out(3)" }}, {A("c3", 1.7)});')
sfx("whoosh", A("c3", 0.0))
sfx("pop", A("c3", 0.5))
sfx("swish", A("c3", 1.0))
for i in range(3):
    sfx("click", A("c3", 1.7) + i * 0.1)
sfx("impacto", A("c3", 2.45), 0.32)
# sale: cuadrícula de píxeles que revela a la presentadora
cel = []
for r in range(10):
    for c in range(6):
        cel.append(f'<div class="px" style="left:{c * 180}px;top:{r * 192}px"></div>')
el.append(f'<div id="pixeles" class="capa clip" data-start="{round(E3b - 0.35, 3)}" data-duration="0.95" data-track-index="64">{"".join(cel)}</div>')
an.append(f'tl.fromTo("#pixeles .px", {{ scale: 0 }}, {{ scale: 1.02, duration: 0.22, ease: "power2.out", stagger: {{ each: 0.005, from: "start", grid: [10, 6] }} }}, {round(E3b - 0.35, 3)});')
an.append(f'tl.fromTo("#pixeles .px", {{ scale: 1.02 }}, {{ scale: 0, duration: 0.26, ease: "power2.in", immediateRender: false, stagger: {{ each: 0.005, from: "end", grid: [10, 6] }} }}, {round(E3b + 0.02, 3)});')
sfx("swish", E3b - 0.3)

# Datos finales sobre la presentadora (quedan hasta el final)
NUM = ["315", "415", "1693"]
num_html = " ".join(f'<span class="dg" id="dg{i}">{n}</span>' for i, n in enumerate(NUM))
T_TARJ = A("c3", 3.0)
tarjeta("mg-tel", T_TARJ, TOTAL, f'<div class="tarj grande"><span class="ic icono"><span id="fono">{FONO}</span><span id="llaves">{LLAVES}</span></span>'
        f'<span class="tx"><small>ESCRÍBENOS</small><b>{num_html}</b></span></div>', sonido="whoosh")
an.append(f'tl.fromTo("#fono", {{ rotation: -18 }}, {{ rotation: 18, duration: 0.08, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {round(T_TARJ + 0.4, 3)});')
an.append(f'tl.to("#fono", {{ rotation: 0, duration: 0.1 }}, {round(T_TARJ + 1.05, 3)});')
for i, rel in enumerate((3.76, 4.6, 5.45)):
    ta = A("c3", rel)
    an.append(f'tl.fromTo("#dg{i}", {{ opacity: 0, y: 40, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {ta});')
    sfx("click", ta)
    sfx("pop", ta, 0.18)
# llaves: el ícono del teléfono gira y se convierte en llaves
TK = A("c3", 6.96)
an.append(f'tl.to("#fono", {{ rotationY: 90, duration: 0.14, ease: "power2.in" }}, {round(TK - 0.1, 3)});')
an.append(f'tl.fromTo("#llaves", {{ rotationY: -90, opacity: 0 }}, {{ rotationY: 0, opacity: 1, duration: 0.2, ease: "back.out(2)", immediateRender: false }}, {round(TK + 0.04, 3)});')
an.append(f'tl.fromTo("#llaves svg", {{ rotation: 28 }}, {{ rotation: 0, duration: 1.3, ease: "elastic.out(1.4,0.25)" }}, {round(TK + 0.1, 3)});')
sfx("llaves", TK + 0.2)
an.append(f'tl.to("#mg-tel .tarj", {{ scale: 1.05, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {A("c3", 8.08)});')

# ---------------- Transiciones entre tomas ----------------
# inicio: entra desde un acercamiento desenfocado
an.append(f'tl.fromTo("#m-c1", {{ scale: 1.35, filter: "blur(16px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out" }}, 0);')
sfx("whoosh", 0, 0.3)
# c1 -> c2: zoom con desenfoque y destello rojo
t = INI["c2"]
an.append(f'tl.to("#m-c1", {{ scale: 1.6, filter: "blur(18px)", duration: 0.18, ease: "power2.in" }}, {round(t - 0.18, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ scale: 1.6, filter: "blur(18px)" }}, {{ scale: 1, filter: "blur(0px)", immediateRender: false, duration: 0.35, ease: "expo.out" }}, {t});')
el.append(f'<div id="destello" class="capa clip" data-start="{round(t - 0.15, 3)}" data-duration="0.4" data-track-index="61"></div>')
an.append(f'tl.fromTo("#destello", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, yoyo: true, repeat: 1, ease: "power1.inOut" }}, {round(t - 0.1, 3)});')
sfx("swish", t - 0.15)

# ---------------- Logo (blanco, arriba a la derecha, pequeño) ----------------
el.append(f'<img id="logo" class="clip" src="assets/logo-blanco.png" data-start="0" data-duration="{TOTAL}" data-track-index="80"/>')
an.append(f'tl.fromTo("#logo", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power2.out" }}, 0.3);')
an.append(f'tl.to("#logo", {{ scale: 1.25, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out" }}, {A("c2", 1.2)});')
# sobre fondos blancos el logo pasa a gris de marca
for a, b in ((E1a, E1b), (E3a - 0.3, E3b - 0.1)):
    an.append(f'tl.to("#logo", {{ filter: "brightness(0.35)", duration: 0.12 }}, {round(a, 3)});')
    an.append(f'tl.to("#logo", {{ filter: "brightness(1)", duration: 0.12 }}, {round(b, 3)});')

audios = []
for k, (nom, t0, vol) in enumerate(sorted(sonidos, key=lambda x: x[1])):
    audios.append(f'<audio id="sfx{k}" class="clip" src="assets/sonidos/{nom}.wav" data-start="{t0}" '
                  f'data-duration="{DUR_SFX[nom]}" data-track-index="{100 + k}" data-volume="{vol}"></audio>')

CSS = f'''
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {GRIS}; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; color: {BLANCO}; font-family: "{F_TXT}"; }}
      .capa {{ position: absolute; inset: 0; }}
      .marco {{ position: absolute; inset: 0; overflow: hidden; transform-origin: {FACE_X}px {FACE_Y}px; }}
      .seg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      .toma {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      #velo {{ z-index: 10; background: linear-gradient(180deg, rgba(0,0,0,0.28) 0%, rgba(0,0,0,0) 14%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.45) 80%, rgba(0,0,0,0.55) 100%); }}
      #logo {{ position: absolute; top: 70px; right: 46px; width: 170px; z-index: 80; }}

      /* Subtítulos */
      .sub {{ position: absolute; left: 90px; right: 190px; top: {SUB_TOP}px; z-index: 50; text-align: center; line-height: 1.15;
        font-weight: 700; font-size: 58px; text-shadow: 0 3px 0 rgba(0,0,0,0.55), 0 6px 20px rgba(0,0,0,0.55); }}
      .w {{ display: inline-block; }}
      .w.clave {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 68px; background: {ROJO}; color: {BLANCO}; padding: 2px 16px 6px;
        border-radius: 10px; text-shadow: none; box-shadow: 0 7px 0 {BLANCO}, 0 14px 28px rgba(0,0,0,0.4); margin: 6px 0 10px; }}

      /* Tarjetas sobre la presentadora */
      .mg {{ position: absolute; left: 90px; right: 190px; z-index: 30; display: flex; justify-content: center; }}
      .ic {{ display: inline-block; flex: none; }} .ic svg {{ display: block; width: 100%; height: auto; overflow: visible; }}
      .tarj {{ display: flex; align-items: center; gap: 22px; background: {BLANCO}; color: {GRIS}; border-radius: 26px; padding: 18px 34px 18px 22px;
        border-left: 14px solid {ROJO}; box-shadow: 0 18px 40px rgba(0,0,0,0.38); }}
      .tx {{ display: flex; flex-direction: column; line-height: 1.02; }}
      .tx small {{ font-family: "{F_TXT}"; font-weight: 700; font-size: 32px; letter-spacing: 0.12em; }}
      .tx b {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 56px; color: {ROJO}; }}
      .tarj.grande .tx b {{ font-size: 84px; letter-spacing: 0.01em; }}
      .dg {{ display: inline-block; }}
      .icono {{ position: relative; width: 120px; height: 120px; perspective: 600px; }}
      .icono > span {{ position: absolute; inset: 0; display: flex; justify-content: center; }}
      #llaves {{ opacity: 0; }} #llaves svg {{ height: 120px; width: auto; transform-origin: 50% 10%; }}

      /* Escenas de motion graphics a pantalla completa */
      .escena {{ position: absolute; inset: 0; z-index: 40; overflow: hidden; }}
      .fondo-blanco {{ position: absolute; inset: 0; background: {BLANCO}; }}
      .fondo-rojo {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 35%, #d93a3f 0%, {ROJO} 55%, #9e171c 100%); }}
      .rejilla {{ position: absolute; inset: 0; opacity: 0.08;
        background-image: linear-gradient({GRIS} 2px, transparent 2px), linear-gradient(90deg, {GRIS} 2px, transparent 2px); background-size: 90px 90px; }}
      .e-tit {{ position: absolute; left: 90px; right: 190px; text-align: center; font-family: "{F_TIT}"; font-weight: 900; font-size: 104px; line-height: 1; }}
      .e-tit.gris {{ color: {GRIS}; }} .e-tit.rojo {{ color: {ROJO}; }} .e-tit.blanco {{ color: {BLANCO}; text-shadow: 0 8px 24px rgba(0,0,0,0.25); }}
      .e-tit.grande {{ font-size: 150px; }} .e-tit.chico {{ font-size: 56px; letter-spacing: 0.06em; }}
      #e1-t1 {{ top: 360px; }} #e1-t2 {{ top: 470px; }}
      #e1-ed {{ position: absolute; left: 110px; top: 700px; width: 680px; }} #e1-ed svg {{ display: block; width: 100%; overflow: visible; }}
      #e2-t1 {{ top: 360px; font-size: 76px; white-space: nowrap; left: 40px; right: 140px; }}
      .e-sub {{ position: absolute; left: 90px; right: 190px; top: 460px; text-align: center; font-weight: 700; font-size: 44px; }}
      #hoja {{ position: absolute; left: 200px; top: 610px; width: 500px; height: 620px; background: {BLANCO}; border-radius: 18px; padding: 44px 40px;
        box-shadow: 0 30px 60px rgba(0,0,0,0.35); }}
      .h-tit {{ font-family: "{F_TIT}"; font-weight: 900; font-size: 30px; color: {ROJO}; letter-spacing: 0.04em; margin-bottom: 30px; }}
      .ln {{ height: 14px; border-radius: 7px; background: #d9d8d6; margin-bottom: 26px; transform-origin: 0 50%; }}
      #firma {{ position: absolute; left: 40px; bottom: 50px; width: 250px; }}
      #sello {{ position: absolute; right: 36px; bottom: 50px; width: 150px; height: 150px; border-radius: 50%; border: 10px solid {ROJO}; color: {ROJO};
        display: flex; align-items: center; justify-content: center; font-family: "{F_TIT}"; font-weight: 900; font-size: 64px; opacity: 0; }}
      .mitad {{ position: absolute; left: 0; width: 1080px; height: 960px; overflow: hidden; }}
      #e3-arriba {{ top: 0; }} #e3-abajo {{ top: 960px; }}
      #casa {{ position: absolute; left: 345px; top: 330px; width: 210px; }}
      #e3-a1 {{ top: 590px; }} #e3-a2 {{ top: 670px; }}
      #e3-b1 {{ top: 90px; font-size: 46px; }} #e3-b2 {{ top: 165px; font-size: 120px; }}
      #e3-checks {{ position: absolute; left: 90px; right: 190px; top: 330px; display: flex; justify-content: center; gap: 30px; }}

      /* Transiciones */
      #destello {{ z-index: 60; opacity: 0; mix-blend-mode: screen;
        background: radial-gradient(circle at 52% 34%, rgba(255,255,255,0.95) 0%, rgba(198,32,38,0.85) 35%, rgba(198,32,38,0.3) 60%, rgba(0,0,0,0) 85%); }}
      #persiana {{ z-index: 60; overflow: hidden; }}
      .pa {{ position: absolute; left: 0; width: 1080px; height: 960px; background: {BLANCO}; }}
      .pa.arriba {{ top: 0; border-bottom: 14px solid {ROJO}; }} .pa.abajo {{ top: 960px; border-top: 14px solid {ROJO}; }}
      #liquido {{ z-index: 62; background: radial-gradient(circle at 52% 34%, #d93a3f 0%, {ROJO} 50%, #9e171c 100%); clip-path: circle(0% at 52% 34%); }}
      #pixeles {{ z-index: 64; }} .px {{ position: absolute; width: 180px; height: 192px; background: {ROJO}; }}
      .px:nth-child(3n) {{ background: {BLANCO}; }} .px:nth-child(5n) {{ background: {GRIS}; }}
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
      {chr(10).join("      " + a for a in audios).lstrip()}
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
print("ok · total", TOTAL, "·", len(sonidos), "sonidos")
