#!/usr/bin/env python3
"""Comunicacell · video 2 (preguntas con Johana). Genera index.html (HyperFrames).

Base: la edición aprobada del video 1 (mismo negocio). Editar acá y correr:  python3 generar.py
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
MARCA = json.loads((PROY.parent.parent / "marca" / "estilo.json").read_text())
COL = MARCA["colores"]
AZUL, NAVY, FONDO, AMARILLO, LILA, ROJO = (COL[k] for k in ("primario", "secundario", "fondo", "acento", "lila", "navidad"))
W, H = 1080, 1920
FACE_X, FACE_Y = 540, 820
NOMBRE = "Johanna"   # confirmado por el usuario: Johanna, CEO

# ---------------- Tomas ----------------
CLIPS = [("c1", "1_hook", 0.0, 7.5), ("c2", "2_preguntas", 0.0, 22.5), ("c3", "3_cta", 0.0, 30.0)]
INI, t = {}, 0.0
for cid, arch, a, b in CLIPS:
    INI[cid] = round(t, 3)
    t += b - a
FIN_TOMAS = round(t, 3)
CIERRE = 3.8
TOTAL = round(FIN_TOMAS + CIERRE, 3)
OFF = {cid: a for cid, _, a, _ in CLIPS}
DUR = {cid: round(b - a, 3) for cid, _, a, b in CLIPS}
ARCH = {cid: arch for cid, arch, _, _ in CLIPS}


def A(cid, rel):
    return round(INI[cid] + rel - OFF[cid], 3)


# ---------------- Cámara: a quién se le hace zoom ----------------
# Objetivo por tramo (tiempo en el archivo): "auto" = la cara principal, "H" = presentadora (derecha),
# "J" = Johana (izquierda), "2" = las dos.
FOCO = {
    "c1": [(0, 99, "auto")],
    "c2": [(0, 5.7, "auto"), (5.7, 6.4, "2"), (6.4, 8.0, "H"), (8.0, 10.5, "J"), (10.5, 13.3, "H"),
           (13.3, 15.1, "J"), (15.1, 16.9, "2"), (16.9, 22.5, "J")],
    "c3": [(0, 2.25, "H"), (2.25, 7.4, "J"), (7.4, 8.6, "2"), (8.6, 11.0, "J"), (11.0, 16.55, "H"), (16.55, 20.4, "J"),
           (20.4, 21.6, "2"), (21.6, 25.6, "J"), (25.6, 28.3, "H"), (28.3, 30.0, "2")],
}


def serie(nombre, xr, yr):
    p = PROY / "trabajo" / "caras" / f"{nombre}.json"
    d = json.loads(p.read_text())
    off = {"izq": 0, "der": 605}.get(nombre.rsplit("_", 1)[-1])
    pts = []
    for b in d["boxes"]:
        if not b.get("box"):
            continue
        x, y, w, h = b["box"]
        cx = x + w / 2
        if off is not None:
            cx = (off + cx * 835) / 1440
        cy = y + h / 2
        if xr[0] <= cx <= xr[1] and yr[0] <= cy <= yr[1]:
            pts.append((b["t"], cx, cy, h))
    sm = []
    for i in range(len(pts)):
        v = pts[max(0, i - 1):i + 2]
        sm.append((pts[i][0], *(sum(q[k] for q in v) / len(v) for k in (1, 2, 3))))
    return sm


def interp(pts, t, k):
    if t <= pts[0][0]:
        return pts[0][k]
    for a, b in zip(pts, pts[1:]):
        if a[0] <= t <= b[0]:
            f = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0
            return a[k] + (b[k] - a[k]) * f
    return pts[-1][k]


SERIES = {
    "c1": {"auto": serie("1_hook", (0.2, 0.8), (0.3, 0.55))},
    "c2": {"auto": serie("2_preguntas", (0.2, 0.8), (0.3, 0.55)),
           "J": serie("2_preguntas_izq", (0.25, 0.52), (0.4, 0.53)), "H": serie("2_preguntas_der", (0.58, 0.82), (0.4, 0.53))},
    "c3": {"J": serie("3_cta_izq", (0.25, 0.52), (0.4, 0.53)), "H": serie("3_cta_der", (0.58, 0.82), (0.4, 0.53))},
}


def foco(cid, t):
    for a, b, f in FOCO[cid]:
        if a <= t < b:
            return f
    return FOCO[cid][-1][2]


def camara(cid):
    a, b = OFF[cid], OFF[cid] + DUR[cid]
    ts, x = [], a
    while x < b - 1e-6:
        ts.append(round(x, 3))
        x += 0.2
    ts.append(round(b, 3))
    out = []
    for tt in ts:
        f = foco(cid, tt)
        S = SERIES[cid]
        if f == "2":
            fx = (interp(S["J"], tt, 1) + interp(S["H"], tt, 1)) / 2
            fy = (interp(S["J"], tt, 2) + interp(S["H"], tt, 2)) / 2
            s = 1.12
        else:
            ser = S[f]
            fx, fy, fh = interp(ser, tt, 1), interp(ser, tt, 2), interp(ser, tt, 3)
            s = max(1.05, min(1.35, 0.17 / fh)) if f == "auto" else max(1.35, min(1.6, 0.155 / fh))
        tx = max(W - s * W, min(0, FACE_X - s * fx * W))
        ty = max(H - s * H, min(0, FACE_Y - s * fy * H))
        out.append((tt, f, tx, ty, s))
    # suavizar dentro de cada tramo (los cambios de persona quedan como corte rápido)
    lis = []
    for i, (tt, f, *_v) in enumerate(out):
        vec = [o for o in out[max(0, i - 1):i + 2] if o[1] == f]
        lis.append((tt, round(sum(o[2] for o in vec) / len(vec), 1), round(sum(o[3] for o in vec) / len(vec), 1),
                    round(sum(o[4] for o in vec) / len(vec), 3)))
    return lis


# ---------------- Subtítulos ----------------
def palabras(cid):
    return json.loads((PROY / "trabajo" / "transcripciones" / ARCH[cid] / "transcript.json").read_text())


CORR = {("c1", 10): "Comunicacell",
        ("c2", 11): "Comunicacell", ("c2", 19): f"{NOMBRE}.", ("c2", 20): f"{NOMBRE},", ("c2", 30): "18",
        ("c2", 57): "6%", ("c2", 58): None, ("c2", 59): None,
        ("c3", 0): f"{NOMBRE},", ("c3", 1): "yo", ("c3", 5): "retoma,", ("c3", 6): "¿qué", ("c3", 9): "retoma?",
        ("c3", 36): f"{NOMBRE},", ("c3", 38): "le dirías", ("c3", 52): "Comunicacell"}
CLAVE = {"c1": {1, 3, 5, 6, 10, 21, 27},
         "c2": {2, 6, 8, 11, 19, 30, 31, 44, 45, 47, 48, 57},
         "c3": {4, 5, 8, 9, 19, 22, 31, 34, 52, 59, 60, 67, 69, 74, 80, 81, 82, 83}}


def grupos(cid):
    ws = palabras(cid)
    gs, cur = [], []
    for i, w in enumerate(ws):
        if CORR.get((cid, i), w["text"]) is None:
            if cur:
                cur.append(i)
            continue
        if cur and (len([j for j in cur if CORR.get((cid, j), "x") is not None]) >= 4 or w["start"] - ws[cur[-1]]["end"] > 0.3):
            gs.append(cur)
            cur = []
        cur.append(i)
        txt = CORR.get((cid, i), w["text"])
        if txt and txt[-1] in ".,?" and i + 1 < len(ws):
            gs.append(cur)
            cur = []
    if cur:
        gs.append(cur)
    return gs


# ---------------- Salida ----------------
el, an, sonidos = [], [], []
SFX = json.loads((PROY.parent.parent / "marca" / "sonidos" / "pack" / "sonidos.json").read_text())
# Volumen de cada efecto (los archivos están normalizados a -1 dB de pico)
VOL = {"texto-1": 0.42, "texto-2": 0.42, "burbuja": 0.38, "pop": 0.4, "whoosh-suave": 0.55, "swish": 0.6, "swoosh-largo": 0.55,
       "whoosh-fuerte": 0.5, "tela": 0.32, "whoomp": 0.7, "riser": 0.5, "zoom": 0.6}
_alterna = [0]
REALCE = 1.45  # subida general: el usuario pidió que los efectos se escuchen claro


def sfx(n, momento, vol=None):
    """Pone el efecto n de modo que su golpe (pico) caiga justo en 'momento'."""
    if n == "texto":  # alterna los dos whoosh de texto para que no suene repetido
        n = "texto-1" if _alterna[0] % 2 == 0 else "texto-2"
        _alterna[0] += 1
    v = min(1.0, (vol if vol is not None else VOL[n]) * REALCE)
    sonidos.append((n, round(max(0, momento - SFX[n]["pico"]), 3), round(v, 3)))


for k, (cid, arch, a, b) in enumerate(CLIPS):
    s0, d = INI[cid], DUR[cid]
    el.append(f'<div id="m-{cid}" class="marco"><div id="s-{cid}" class="seg">'
              f'<video id="{cid}" class="toma clip" src="assets/clips/{arch}.mp4" muted playsinline data-start="{s0}" '
              f'data-duration="{d}" data-media-start="{a}" data-track-index="{k % 2}"></video></div></div>')
    el.append(f'<audio id="v-{cid}" class="clip" src="assets/voz/{arch}.wav" data-start="{s0}" data-duration="{d}" '
              f'data-media-start="{a}" data-track-index="{5 + k % 2}" data-volume="1"></audio>')
    tr = camara(cid)
    _, x0, y0, s0_ = tr[0]
    an.append(f'tl.set("#s-{cid}", {{ x: {x0}, y: {y0}, scale: {s0_} }}, 0);')
    for (ta, *_), (tb, xb, yb, sb) in zip(tr, tr[1:]):
        ease = "power3.inOut" if foco(cid, ta) != foco(cid, tb) else "none"
        an.append(f'tl.to("#s-{cid}", {{ x: {xb}, y: {yb}, scale: {sb}, duration: {round(tb - ta, 3)}, ease: "{ease}" }}, {A(cid, ta)});')

# Golpes de zoom (cuando hablan fuerte o se ríen)
PUNCH = [("c1", 1.44, 1.1), ("c1", 2.48, 1.12), ("c2", 1.6, 1.08), ("c2", 8.96, 1.14), ("c2", 10.0, 1.06),
         ("c2", 14.4, 1.06), ("c2", 15.6, 1.1), ("c2", 20.8, 1.12), ("c3", 1.36, 1.1), ("c3", 9.68, 1.06),
         ("c3", 14.6, 1.08), ("c3", 17.84, 1.1), ("c3", 27.28, 1.1), ("c3", 28.72, 1.14)]
for cid, rel, f in PUNCH:
    t0 = A(cid, rel)
    an.append(f'tl.to("#m-{cid}", {{ scale: {f}, duration: 0.12, ease: "expo.out" }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ scale: 1, duration: 0.45, ease: "power2.inOut" }}, {round(t0 + 0.3, 3)});')

# Tomas de apoyo (clip, desde, hasta [tiempo en el archivo], toma, inicio en la toma)
BROLL = [("c1", 4.05, 5.35, "b1", 0.5), ("c2", 0.4, 1.55, "b2", 0.3), ("c2", 9.0, 10.5, "b3", 1.0),
         ("c3", 6.7, 8.3, "b2", 3.5), ("c3", 17.7, 19.4, "b3", 3.0), ("c3", 22.2, 23.6, "b1", 3.5), ("c3", 25.7, 27.2, "b2", 5.5)]
for k, (cid, d0, d1, arch, ms) in enumerate(BROLL):
    t0, t1 = A(cid, d0), A(cid, d1)
    el.append(f'<video id="br{k}" class="toma broll clip" src="assets/trabajo/{arch}.mp4" muted playsinline data-start="{t0}" '
              f'data-duration="{round(t1 - t0, 3)}" data-media-start="{ms}" data-track-index="2"></video>')
    an.append(f'tl.fromTo("#br{k}", {{ scale: 1.18 }}, {{ scale: 1.03, duration: {round(t1 - t0, 3)}, ease: "power2.out" }}, {t0});')
    sfx("whoosh-fuerte" if k % 2 == 0 else "tela", t0, 0.4 if k % 2 == 0 else 0.45)  # cortes rápidos: alterna whoosh fuerte y tela

# Subtítulos karaoke
gi = 0
for cid, *_ in CLIPS:
    ws = palabras(cid)
    gs = grupos(cid)
    for n, idx in enumerate(gs):
        t_ini = max(A(cid, ws[idx[0]]["start"]) - 0.05, INI[cid])
        t_fin = A(cid, ws[gs[n + 1][0]]["start"]) - 0.05 if n + 1 < len(gs) else min(A(cid, ws[idx[-1]]["end"]) + 0.6, INI[cid] + DUR[cid])
        spans = []
        for i in idx:
            txt = CORR.get((cid, i), ws[i]["text"])
            if txt is None:
                continue
            ta = max(A(cid, ws[i]["start"]), t_ini)
            if i in CLAVE[cid]:
                spans.append(f'<span id="g{gi}w{i}" class="w clave">{txt.upper()}</span>')
                an.append(f'tl.fromTo("#g{gi}w{i}", {{ scale: 0.4, rotation: -6, opacity: 0 }}, '
                          f'{{ scale: 1, rotation: -2, opacity: 1, duration: 0.28, ease: "back.out(2.6)" }}, {ta});')
                sfx("texto", ta)
                sfx("burbuja", ta + 0.02, 0.3)
            else:
                spans.append(f'<span id="g{gi}w{i}" class="w">{txt}</span>')
                an.append(f'tl.fromTo("#g{gi}w{i}", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {ta});')
        el.append(f'<div id="g{gi}" class="sub clip" data-start="{round(t_ini, 3)}" data-duration="{round(t_fin - t_ini, 3)}" '
                  f'data-track-index="20">{" ".join(spans)}</div>')
        gi += 1

# ---------------- Iconos ----------------
CHECK = f'<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{AMARILLO}"/><path d="M16 31 L26 41 L45 20" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CARRO = (f'<svg viewBox="0 0 140 120"><path d="M6 14 H28 L44 78 H112 L128 30 H36" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<rect x="60" y="2" width="36" height="58" rx="7" fill="#fff"/><rect x="65" y="9" width="26" height="40" rx="3" fill="{AZUL}"/>'
         f'<circle cx="52" cy="102" r="11" fill="#fff"/><circle cx="104" cy="102" r="11" fill="#fff"/></svg>')
CHAT = ('<svg viewBox="0 0 120 110"><path d="M60 6 C29 6 6 26 6 51 C6 64 12 75 22 83 L16 104 L40 92 C46 94 53 95 60 95 C91 95 114 76 114 51 C114 26 91 6 60 6 Z" fill="#25C26A"/>'
        '<path d="M42 34 C40 44 52 62 70 68 L78 60 L70 52 L64 56 C58 52 54 48 52 42 L56 36 L48 28 Z" fill="#fff"/></svg>')
ESCUDO = f'<svg viewBox="0 0 100 120"><path d="M50 4 L92 20 V56 C92 84 72 106 50 116 C28 106 8 84 8 56 V20 Z" fill="{AZUL}" stroke="#fff" stroke-width="6"/><path d="M30 60 L45 75 L72 44" fill="none" stroke="{AMARILLO}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BILLETE = '<svg viewBox="0 0 120 70"><rect x="3" y="3" width="114" height="64" rx="8" fill="#2fbf71" stroke="#fff" stroke-width="5"/><circle cx="60" cy="35" r="16" fill="none" stroke="#fff" stroke-width="5"/><text x="60" y="44" font-family="Anton" font-size="24" fill="#fff" text-anchor="middle">$</text></svg>'
TARJ = f'<svg viewBox="0 0 120 80"><rect x="3" y="3" width="114" height="74" rx="10" fill="{AZUL}" stroke="#fff" stroke-width="5"/><rect x="3" y="18" width="114" height="14" fill="{NAVY}"/><rect x="14" y="48" width="26" height="16" rx="3" fill="{AMARILLO}"/></svg>'
TRANSF = f'<svg viewBox="0 0 90 120"><rect x="6" y="4" width="78" height="112" rx="14" fill="{NAVY}" stroke="#fff" stroke-width="5"/><path d="M26 50 H62 L52 40 M64 72 H28 L38 82" fill="none" stroke="{AMARILLO}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
FLECHAS = f'<svg viewBox="0 0 120 120"><g fill="none" stroke="{AMARILLO}" stroke-width="12" stroke-linecap="round"><path d="M100 60 A40 40 0 0 1 30 88"/><path d="M20 60 A40 40 0 0 1 90 32"/></g><path d="M78 14 L98 34 L72 42 Z" fill="{AMARILLO}"/><path d="M42 106 L22 86 L48 78 Z" fill="{AMARILLO}"/></svg>'
VIEJO = '<svg viewBox="0 0 70 130"><rect x="3" y="3" width="64" height="124" rx="12" fill="#8a8f99" stroke="#fff" stroke-width="4"/><rect x="10" y="14" width="50" height="98" rx="6" fill="#3b3f47"/><path d="M18 30 L36 52 L28 66 L50 92 M36 52 L52 46" stroke="#cfd3da" stroke-width="3" fill="none"/></svg>'
NUEVO = f'<svg viewBox="0 0 70 130"><rect x="3" y="3" width="64" height="124" rx="14" fill="{AZUL}" stroke="#fff" stroke-width="4"/><rect x="10" y="12" width="50" height="104" rx="8" fill="#9db4ff"/><rect x="26" y="7" width="18" height="5" rx="2.5" fill="#111"/><path d="M22 60 L32 70 L50 50" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def ic(svg, w):
    return f'<span class="ic" style="width:{w}px">{svg}</span>'


def mg(nid, t0, t1, html, top, entra="abajo", sonido="whoosh-suave", izq=None, ancho=None):
    est = f"top:{top}px;" + (f"left:{izq}px;right:auto;" if izq is not None else "") + (f"width:{ancho}px;" if ancho else "")
    el.append(f'<div id="{nid}" class="mg clip" style="{est}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="30">{html}</div>')
    desde = {"abajo": "y: 80", "izq": "x: -500", "der": "x: 500", "zoom": "scale: 0.3"}[entra]
    an.append(f'tl.fromTo("#{nid}", {{ {desde}, opacity: 0 }}, {{ x: 0, y: 0, scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {t0});')
    an.append(f'tl.to("#{nid}", {{ opacity: 0, scale: 0.85, duration: 0.2, ease: "power2.in" }}, {round(t1 - 0.2, 3)});')
    if sonido:
        sfx(sonido, t0 + (0.12 if sonido == "whoosh-suave" else 0.06))


def confeti(nid, t0, n=26):
    cols = [AMARILLO, "#fff", AZUL, LILA, ROJO]
    piezas = "".join(f'<i class="cf" id="{nid}p{i}" style="background:{cols[i % 5]}"></i>' for i in range(n))
    el.append(f'<div id="{nid}" class="capa clip conf" data-start="{t0}" data-duration="2.2" data-track-index="31">{piezas}</div>')
    for i in range(n):
        ang = i * 137.5
        dx = round(460 * __import__("math").cos(__import__("math").radians(ang)) * (0.5 + (i % 4) / 6), 1)
        dy = round(-520 * abs(__import__("math").sin(__import__("math").radians(ang))) * (0.5 + (i % 3) / 4), 1)
        an.append(f'tl.fromTo("#{nid}p{i}", {{ x: 0, y: 0, rotation: 0, opacity: 1 }}, {{ keyframes: [{{ x: {dx}, y: {dy}, rotation: {200 + i * 30}, duration: 0.6, ease: "power2.out" }}, '
                  f'{{ y: {dy + 900}, rotation: {500 + i * 40}, opacity: 0, duration: 1.4, ease: "power1.in" }}] }}, {t0});')


def pregunta(nid, t0, t1, num, texto):
    mg(nid, t0, t1, f'<div class="preg"><div class="pn">PREGUNTA <b>#{num}</b></div><div class="pt">{texto}</div></div>', 330, entra="zoom", sonido="zoom")
    sfx("burbuja", t0 + 0.3, 0.35)
    an.append(f'tl.fromTo("#{nid} .pn", {{ rotation: -8 }}, {{ rotation: -3, duration: 0.5, ease: "elastic.out(1.3,0.4)" }}, {t0});')


# ---- c1 · gancho
mg("mg-2027", A("c1", 1.2), A("c1", 2.45), '<div class="ano"><span>AÑO NUEVO</span><b>2027</b></div>', 330, entra="zoom", sonido="whoomp")
confeti("cf1", A("c1", 1.3))
sfx("pop", A("c1", 1.5), 0.35)
mg("mg-marca", A("c1", 2.48), A("c1", 4.1), f'<div class="marca">{ic(CARRO, 110)}<span>COMUNICACELL</span></div>', 340, entra="zoom", sonido="whoomp")
mg("mg-hist", A("c1", 4.5), A("c1", 7.5), '<div class="pildora azul"><span>TE CONTAMOS LA HISTORIA</span></div>', 360, entra="izq")

# ---- c2 · preguntas 1 y 2
mg("mg-resp", A("c2", 1.6), A("c2", 4.7), f'<div class="pildora">{ic(ESCUDO, 58)}<span>RESPALDO <i>+</i> CONFIANZA</span></div>', 360, entra="izq")
mg("mg-nombre", A("c2", 5.84), A("c2", 8.3), f'<div class="nombre"><b>{NOMBRE.upper()}</b><span>CEO · Comunicacell</span></div>', 1180, entra="izq", sonido="whoosh-suave", izq=70, ancho=520)
pregunta("q1", A("c2", 6.4), A("c2", 8.6), 1, "¿Cuánto llevan en el mercado?")
t0 = A("c2", 8.96)
mg("mg-18", t0, A("c2", 10.6), '<div class="anos"><div class="num">+<span id="cnt">18</span></div><div class="lbl">AÑOS EN EL<br/>MERCADO</div>'
   '<div class="chiste">más que muchos noviazgos, jaja</div></div>', 390, entra="zoom", sonido="whoomp")
an.append(f'(function(){{ const o = {{ v: 0 }}; tl.to(o, {{ v: 18, duration: 0.7, ease: "power2.out", onUpdate: () => {{ const e = document.getElementById("cnt"); if (e) e.textContent = Math.round(o.v); }} }}, {t0}); }})();')
an.append(f'tl.fromTo("#mg-18 .chiste", {{ opacity: 0, rotation: 0 }}, {{ opacity: 1, rotation: -4, duration: 0.3, ease: "back.out(3)" }}, {round(t0 + 0.8, 3)});')
sfx("burbuja", t0 + 0.8, 0.45)
pregunta("q2", A("c2", 10.56), A("c2", 13.4), 2, "¿Qué métodos de pago reciben?")
pagos = [("EFECTIVO", BILLETE, 14.4), ("TARJETA DE CRÉDITO", TARJ, 15.2), ("TRANSFERENCIA", TRANSF, 16.96)]
filas = "".join(f'<div class="pago" id="pg{i}">{ic(svg, 74)}<span>{n}</span></div>' for i, (n, svg, _) in enumerate(pagos))
mg("mg-pagos", A("c2", 14.3), A("c2", 18.9), f'<div class="pagos">{filas}</div>', 320, entra="abajo", sonido=None)
for i, (_, _, rel) in enumerate(pagos):
    ta = A("c2", rel)
    an.append(f'tl.fromTo("#pg{i}", {{ x: -120, opacity: 0, scale: 0.7 }}, {{ x: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {ta});')
    sfx("pop", ta + 0.05)
t0 = A("c2", 19.12)
mg("mg-6", t0, A("c2", 22.5), f'<div class="seis"><div class="sc">{ic(TARJ, 120)}<b>+6%</b></div>'
   '<div class="chiste">letra pequeña… ¡pero te la decimos en GRANDE!</div></div>', 320, entra="der")
an.append(f'tl.fromTo("#mg-6 b", {{ scale: 3, opacity: 0, rotation: 20 }}, {{ scale: 1, opacity: 1, rotation: -8, duration: 0.35, ease: "back.out(2)" }}, {A("c2", 20.8)});')
an.append(f'tl.fromTo("#mg-6 .chiste", {{ opacity: 0 }}, {{ opacity: 1, rotation: -3, duration: 0.3 }}, {A("c2", 21.2)});')
sfx("burbuja", A("c2", 20.8), 0.45)

# ---- c3 · preguntas 3 y 4, cierre
pregunta("q3", A("c3", 0.0) + 0.35, A("c3", 2.3), 3, "¿Qué es el Plan Retoma?")
t0 = A("c3", 2.32)
mg("mg-retoma", t0, A("c3", 4.6), f'<div class="retoma">{ic(FLECHAS, 120)}<span>PLAN<br/><b>RETOMA</b></span></div>', 330, entra="zoom", sonido="whoomp")
an.append(f'tl.fromTo("#mg-retoma .ic", {{ rotation: 0 }}, {{ rotation: 360, duration: 2.2, ease: "power1.inOut" }}, {t0});')
t0 = A("c3", 4.64)
mg("mg-cambio", t0, A("c3", 9.3), f'<div class="cambio"><div class="tels"><span id="tv">{ic(VIEJO, 90)}</span><span class="flecha">➜</span>'
   f'<span id="tn">{ic(NUEVO, 100)}</span></div><div class="cl">TU CELULAR ANTIGUO<br/><b>= PARTE DE PAGO</b></div></div>', 310, entra="abajo")
an.append(f'tl.fromTo("#tv", {{ rotation: -20, x: -60 }}, {{ rotation: 6, x: 0, duration: 0.5, ease: "back.out(2)" }}, {t0});')
an.append(f'tl.fromTo("#tn", {{ scale: 0, rotation: 30 }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.5)" }}, {A("c3", 5.6)});')
an.append(f'tl.to("#tn", {{ y: -14, duration: 0.4, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {A("c3", 6.2)});')
sfx("pop", A("c3", 5.6))
mg("mg-nu", A("c3", 9.44), A("c3", 11.0), '<div class="chips"><span id="ch1">NUEVO</span><i>o</i><span id="ch2">USADO</span></div>', 360, entra="abajo", sonido=None)
an.append(f'tl.fromTo("#ch1", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {A("c3", 9.68)});')
an.append(f'tl.fromTo("#ch2", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {A("c3", 10.4)});')
pregunta("q4", A("c3", 11.04), A("c3", 16.5), 4, "¿Por qué comprar en Comunicacell?")
mg("mg-18b", A("c3", 17.84), A("c3", 20.4), '<div class="pildora azul"><span>+18 AÑOS EN EL MERCADO</span></div>', 360, entra="der")
razones = [("Confianza", 20.56), ("Credibilidad", 21.76), ("Buena asesoría", 24.32)]
filas = "".join(f'<div class="fila" id="rz{i}">{ic(CHECK, 50)}<span>{n}</span></div>' for i, (n, _) in enumerate(razones))
mg("mg-razones", A("c3", 20.5), A("c3", 25.6), f'<div class="lista">{filas}</div>', 320, entra="izq", sonido=None, izq=90, ancho=470)
for i, (_, rel) in enumerate(razones):
    ta = A("c3", rel)
    an.append(f'tl.fromTo("#rz{i}", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "back.out(2)" }}, {ta});')
    sfx("pop", ta + 0.1, 0.32)
t0 = A("c3", 27.28)
mg("mg-final", t0, A("c3", 30.0), '<div class="final"><span>AÑO NUEVO,</span><b>CELULAR NUEVO</b></div>', 330, entra="zoom", sonido="whoomp")
confeti("cf2", t0 + 0.1, 34)
sfx("pop", t0 + 0.3, 0.35)

# ---------------- Transiciones ----------------
t = INI["c2"]
barras = "".join(f'<div class="barra" id="ba{i}" style="top:{i * 160 + (i * 37) % 60}px;height:{30 + (i * 23) % 90}px"></div>' for i in range(12))
el.append(f'<div id="glitch" class="capa clip" data-start="{round(t - 0.2, 3)}" data-duration="0.45" data-track-index="40">{barras}</div>')
for i in range(12):
    an.append(f'tl.fromTo("#ba{i}", {{ x: {(-1) ** i * 400}, opacity: 0.9 }}, {{ x: {(-1) ** (i + 1) * 300}, opacity: 0, duration: 0.42, ease: "steps(5)" }}, {round(t - 0.2, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ x: 40, filter: "hue-rotate(90deg) saturate(2)" }}, {{ x: 0, filter: "hue-rotate(0deg) saturate(1)", duration: 0.3, ease: "steps(4)" }}, {t});')
an.append(f'tl.to("#m-c1", {{ x: -40, filter: "hue-rotate(-90deg) saturate(2)", duration: 0.2, ease: "steps(3)" }}, {round(t - 0.2, 3)});')
sfx("whoosh-fuerte", t)
t = INI["c3"]
el.append(f'<div id="liquido" class="capa clip" data-start="{round(t - 0.32, 3)}" data-duration="0.7" data-track-index="40"></div>')
an.append(f'tl.fromTo("#liquido", {{ clipPath: "circle(0% at 50% 43%)" }}, {{ clipPath: "circle(120% at 50% 43%)", duration: 0.32, ease: "power3.in" }}, {round(t - 0.32, 3)});')
an.append(f'tl.to("#liquido", {{ clipPath: "circle(0% at 50% 100%)", duration: 0.36, ease: "power3.out" }}, {t});')
sfx("swish", t)
sfx("burbuja", t + 0.05, 0.35)
t = FIN_TOMAS
cel = "".join(f'<div class="px" style="left:{c * 180}px;top:{r * 192}px"></div>' for r in range(10) for c in range(6))
el.append(f'<div id="pixeles" class="capa clip" data-start="{round(t - 0.4, 3)}" data-duration="1.0" data-track-index="62">{cel}</div>')
an.append(f'tl.fromTo("#pixeles .px", {{ scale: 0 }}, {{ scale: 1.02, duration: 0.25, ease: "power2.out", stagger: {{ each: 0.006, from: "center", grid: [10, 6] }} }}, {round(t - 0.4, 3)});')
an.append(f'tl.fromTo("#pixeles .px", {{ scale: 1.02 }}, {{ scale: 0, duration: 0.28, ease: "power2.in", immediateRender: false, stagger: {{ each: 0.006, from: "edges", grid: [10, 6] }} }}, {round(t + 0.05, 3)});')
sfx("riser", t)
sfx("whoomp", t + 0.05)


# ---------------- Cierre ----------------
def c(x): return round(FIN_TOMAS + x, 3)


an += [
    f'tl.fromTo("#k-fondo", {{ scale: 1.15 }}, {{ scale: 1.0, duration: {CIERRE}, ease: "none" }}, {c(0)});',
    f'tl.fromTo("#k-carrito", {{ x: -700, rotation: -10 }}, {{ x: 0, rotation: 0, duration: 0.5, ease: "back.out(1.6)" }}, {c(0.1)});',
    f'tl.fromTo("#k-nombre", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.45, ease: "power3.out" }}, {c(0.35)});',
    f'tl.fromTo("#k-sub", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {c(0.6)});',
    f'tl.fromTo(".k-item", {{ x: -80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, stagger: 0.16, ease: "back.out(2)" }}, {c(0.8)});',
    f'tl.fromTo("#k-wa", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.2)" }}, {c(1.4)});',
    f'tl.to("#k-wa", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {c(2.0)});',
    f'tl.fromTo("#k-lugar", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {c(1.5)});',
    f'tl.fromTo("#k-brillo", {{ x: -900 }}, {{ x: 900, duration: 0.9, ease: "power2.inOut" }}, {c(0.8)});',
]
sfx("whoomp", c(0.12))
for i in range(3):
    sfx("pop", c(0.9 + i * 0.16), 0.3)
sfx("burbuja", c(1.5), 0.4)
sfx("pop", c(1.9), 0.3)
CIERRE_HTML = f'''<video id="k-fondo" src="assets/clips/2_preguntas.mp4" muted playsinline data-start="{FIN_TOMAS}" data-duration="{CIERRE}" data-media-start="1" data-track-index="58"></video>
      <div id="cierre" class="capa clip" data-start="{FIN_TOMAS}" data-duration="{CIERRE}" data-track-index="60">
        <div id="k-velo" class="capa"></div>
        <div id="k-carrito">{CARRO}</div>
        <div id="k-nombre">COMUNICACELL</div>
        <div id="k-sub">APPLE HOUSE · BOGOTÁ</div>
        <div id="k-lista">
          <div class="k-item">{ic(CHECK, 44)}+18 años en el mercado</div>
          <div class="k-item">{ic(CHECK, 44)}Plan Retoma: tu celular como pago</div>
          <div class="k-item">{ic(CHECK, 44)}Efectivo, tarjeta y transferencia</div>
        </div>
        <div id="k-wa">{ic(CHAT, 70)}<span>300 448 5258</span></div>
        <div id="k-lugar">C.C. CARIBE · BOGOTÁ</div>
        <div id="k-brillo"></div>
      </div>'''

for cid_, rel_, *_ in PUNCH:
    tp = A(cid_, rel_)
    if all(abs(t0_ + SFX[n_]["pico"] - tp) > 0.35 for n_, t0_, _ in sonidos):
        sfx("tela", tp)
audios = [f'<audio id="sfx{k}" class="clip" src="assets/sonidos/pack/{n}.wav" data-start="{t0}" data-duration="{SFX[n]['duracion']}" '
          f'data-track-index="{100 + k}" data-volume="{v}"></audio>' for k, (n, t0, v) in enumerate(sorted(sonidos, key=lambda x: x[1]))]

CSS = f'''
      @font-face {{ font-family: "Anton"; src: url(assets/fuentes/Anton-Regular.ttf); }}
      @font-face {{ font-family: "Poppins"; font-weight: 600; src: url(assets/fuentes/Poppins-SemiBold.ttf); }}
      @font-face {{ font-family: "Poppins"; font-weight: 800; src: url(assets/fuentes/Poppins-ExtraBold.ttf); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: {FONDO}; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; color: #fff; font-family: "Poppins"; }}
      .capa {{ position: absolute; inset: 0; }}
      .marco {{ position: absolute; inset: 0; overflow: hidden; transform-origin: {FACE_X}px {FACE_Y}px; }}
      .seg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; }}
      .toma {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .broll {{ z-index: 1; transform-origin: 50% 50%; }}
      #velo {{ z-index: 10; background: linear-gradient(180deg, rgba(6,16,46,0.55) 0%, rgba(6,16,46,0) 22%, rgba(6,16,46,0) 50%, rgba(6,16,46,0.6) 76%, rgba(6,16,46,0.75) 100%); }}
      .sub {{ position: absolute; left: 100px; right: 190px; top: 1010px; z-index: 25; text-align: center; line-height: 1.12;
        font-weight: 800; font-size: 62px; text-shadow: 0 4px 0 rgba(6,16,46,0.9), 0 6px 22px rgba(0,0,0,0.6); }}
      .w {{ display: inline-block; }}
      .w.clave {{ font-family: "Anton"; font-weight: 400; font-size: 76px; color: {NAVY}; background: {AMARILLO}; padding: 2px 16px 4px;
        border-radius: 14px; text-shadow: none; box-shadow: 0 8px 0 {AZUL}, 0 14px 28px rgba(0,0,0,0.45); margin: 6px 0; }}
      .mg {{ position: absolute; left: 90px; right: 190px; z-index: 30; display: flex; justify-content: center; }}
      .ic {{ display: inline-block; flex: none; }} .ic svg {{ display: block; width: 100%; height: auto; overflow: visible; }}
      .pildora {{ display: inline-flex; align-items: center; gap: 14px; background: #fff; color: {NAVY}; border-radius: 80px;
        padding: 12px 34px 12px 18px; font-family: "Anton"; font-size: 54px; box-shadow: 0 8px 0 {AZUL}, 0 16px 34px rgba(0,0,0,0.45); white-space: nowrap; }}
      .pildora i {{ font-style: normal; color: {AZUL}; }}
      .pildora.azul {{ background: {AZUL}; color: #fff; box-shadow: 0 8px 0 {NAVY}, 0 16px 34px rgba(0,0,0,0.45); padding: 14px 36px; font-size: 50px; }}
      .marca {{ display: inline-flex; align-items: center; gap: 20px; padding: 18px 38px; border-radius: 26px; font-family: "Anton"; font-size: 88px;
        background: {AZUL}; box-shadow: 0 10px 0 {NAVY}, 0 20px 40px rgba(0,0,0,0.5); }}
      .ano {{ display: flex; flex-direction: column; align-items: center; font-family: "Anton"; line-height: 0.9; text-shadow: 0 8px 0 {AZUL}, 0 14px 30px rgba(0,0,0,0.6); }}
      .ano span {{ font-size: 70px; }} .ano b {{ font-weight: 400; font-size: 190px; color: {AMARILLO}; }}
      .preg {{ display: flex; flex-direction: column; align-items: center; gap: 14px; }}
      .pn {{ font-family: "Anton"; font-size: 66px; background: {AMARILLO}; color: {NAVY}; padding: 4px 30px 8px; border-radius: 16px;
        box-shadow: 0 8px 0 {AZUL}, 0 16px 30px rgba(0,0,0,0.45); }}
      .pn b {{ font-weight: 400; color: {ROJO}; }}
      .pt {{ font-family: "Anton"; font-size: 70px; line-height: 1.02; text-align: center; background: rgba(6,16,46,0.85); border: 4px solid {AZUL};
        border-radius: 24px; padding: 14px 28px; box-shadow: 0 16px 34px rgba(0,0,0,0.45); }}
      .anos {{ display: flex; flex-direction: column; align-items: center; font-family: "Anton"; text-shadow: 0 8px 0 {AZUL}, 0 14px 30px rgba(0,0,0,0.6); }}
      .anos .num {{ font-size: 230px; line-height: 0.85; color: {AMARILLO}; }}
      .anos .lbl {{ font-size: 60px; line-height: 0.95; text-align: center; }}
      .chiste {{ margin-top: 18px; font-family: "Poppins"; font-weight: 800; font-size: 34px; color: {NAVY}; background: #fff; padding: 8px 22px;
        border-radius: 12px; text-shadow: none; box-shadow: 0 6px 0 {LILA}; white-space: nowrap; }}
      .pagos {{ display: flex; flex-direction: column; gap: 16px; align-items: flex-start; }}
      .pago {{ display: flex; align-items: center; gap: 18px; background: rgba(6,16,46,0.88); border: 3px solid {AZUL}; border-radius: 20px;
        padding: 10px 26px 10px 14px; font-family: "Anton"; font-size: 54px; box-shadow: 0 12px 26px rgba(0,0,0,0.45); opacity: 0; }}
      .seis {{ display: flex; flex-direction: column; align-items: center; }}
      .sc {{ display: flex; align-items: center; gap: 20px; }}
      .sc b {{ font-family: "Anton"; font-weight: 400; font-size: 170px; color: {AMARILLO}; text-shadow: 0 8px 0 {ROJO}, 0 14px 30px rgba(0,0,0,0.6); }}
      .retoma {{ display: flex; align-items: center; gap: 22px; background: {AZUL}; border-radius: 30px; padding: 16px 40px 16px 24px;
        font-family: "Anton"; font-size: 70px; line-height: 0.92; box-shadow: 0 10px 0 {NAVY}, 0 20px 40px rgba(0,0,0,0.5); }}
      .retoma b {{ font-weight: 400; font-size: 104px; color: {AMARILLO}; }}
      .cambio {{ display: flex; flex-direction: column; align-items: center; gap: 16px; background: rgba(6,16,46,0.85); border: 4px solid {AZUL};
        border-radius: 28px; padding: 20px 34px; box-shadow: 0 16px 34px rgba(0,0,0,0.45); }}
      .tels {{ display: flex; align-items: center; gap: 26px; }} .tels > span {{ display: block; }}
      .flecha {{ font-family: "Poppins"; font-weight: 800; font-size: 80px; color: {AMARILLO}; }}
      .cl {{ font-family: "Anton"; font-size: 48px; line-height: 1; text-align: center; }} .cl b {{ font-weight: 400; color: {AMARILLO}; font-size: 60px; }}
      .chips {{ display: flex; align-items: center; gap: 22px; font-family: "Anton"; }}
      .chips span {{ font-size: 76px; background: #fff; color: {NAVY}; padding: 4px 30px 8px; border-radius: 18px; box-shadow: 0 8px 0 {AZUL}; }}
      .chips span + i + span {{ background: {AMARILLO}; }}
      .chips i {{ font-style: normal; font-size: 56px; text-shadow: 0 4px 12px rgba(0,0,0,0.6); }}
      .lista {{ width: 100%; background: rgba(6,16,46,0.85); border: 3px solid {AZUL}; border-radius: 28px; padding: 18px 24px 12px; box-shadow: 0 20px 40px rgba(0,0,0,0.45); }}
      .fila {{ display: flex; align-items: center; gap: 14px; font-weight: 800; font-size: 42px; padding: 6px 0; opacity: 0; }}
      .nombre {{ display: flex; flex-direction: column; background: {AZUL}; border-left: 12px solid {AMARILLO}; padding: 10px 26px 12px; border-radius: 6px 18px 18px 6px;
        box-shadow: 0 14px 30px rgba(0,0,0,0.45); }}
      .nombre b {{ font-family: "Anton"; font-weight: 400; font-size: 66px; line-height: 1; }}
      .nombre span {{ font-weight: 600; font-size: 28px; color: {LILA}; }}
      .final {{ display: flex; flex-direction: column; align-items: center; font-family: "Anton"; line-height: 0.92; text-shadow: 0 8px 0 {AZUL}, 0 14px 30px rgba(0,0,0,0.6); }}
      .final span {{ font-size: 96px; }} .final b {{ font-weight: 400; font-size: 120px; color: {AMARILLO}; white-space: nowrap; }}
      .conf {{ z-index: 31; pointer-events: none; }}
      .cf {{ position: absolute; left: 520px; top: 560px; width: 18px; height: 30px; border-radius: 4px; }}
      .cf:nth-child(3n) {{ width: 24px; height: 24px; border-radius: 50%; }}
      #glitch {{ z-index: 50; overflow: hidden; }}
      .barra {{ position: absolute; left: -200px; width: 1480px; mix-blend-mode: difference; background: {LILA}; }}
      .barra:nth-child(3n) {{ background: {AZUL}; }} .barra:nth-child(3n+1) {{ background: #fff; }}
      #liquido {{ z-index: 50; background: radial-gradient(circle at 50% 43%, #4f7dff 0%, {AZUL} 45%, {NAVY} 100%); clip-path: circle(0% at 50% 43%); }}
      #pixeles {{ z-index: 70; }} .px {{ position: absolute; width: 180px; height: 192px; background: {AZUL}; }}
      .px:nth-child(4n) {{ background: {NAVY}; }} .px:nth-child(7n) {{ background: #4f7dff; }}
      #k-fondo {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 58; filter: blur(10px) saturate(1.2); }}
      #cierre {{ z-index: 60; overflow: hidden; }}
      #k-velo {{ background: radial-gradient(ellipse at 50% 38%, rgba(31,91,255,0.82) 0%, rgba(10,26,79,0.93) 60%, rgba(6,16,46,0.97) 100%); }}
      #k-carrito {{ position: absolute; left: 370px; top: 330px; width: 260px; }} #k-carrito svg {{ width: 100%; display: block; }}
      #k-nombre {{ position: absolute; left: 60px; right: 140px; top: 560px; text-align: center; font-family: "Anton"; font-size: 132px; line-height: 1;
        text-shadow: 0 8px 0 {AZUL}, 0 16px 36px rgba(0,0,0,0.5); }}
      #k-sub {{ position: absolute; left: 60px; right: 140px; top: 715px; text-align: center; font-weight: 800; font-size: 36px; letter-spacing: 0.3em; color: {LILA}; }}
      #k-lista {{ position: absolute; left: 110px; top: 820px; display: flex; flex-direction: column; gap: 18px; }}
      .k-item {{ display: flex; align-items: center; gap: 16px; font-weight: 800; font-size: 38px; }}
      #k-wa {{ position: absolute; left: 235px; top: 1050px; display: flex; align-items: center; gap: 16px; background: #fff; color: {NAVY};
        border-radius: 70px; padding: 12px 40px 12px 16px; font-family: "Anton"; font-size: 70px; box-shadow: 0 8px 0 #1a9a52, 0 18px 36px rgba(0,0,0,0.45); }}
      #k-lugar {{ position: absolute; left: 60px; right: 140px; top: 1215px; text-align: center; font-weight: 800; font-size: 34px; letter-spacing: 0.22em; color: {AMARILLO}; }}
      #k-brillo {{ position: absolute; top: 0; bottom: 0; left: 300px; width: 260px; transform: skewX(-20deg);
        background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.35) 50%, rgba(255,255,255,0) 100%); }}
'''

NL = "\n      "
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
      {NL.join(el)}
      <div id="velo" class="capa clip" data-start="0" data-duration="{FIN_TOMAS}" data-track-index="10"></div>
      {CIERRE_HTML}
      {NL.join(audios)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {NL.join(an)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
(AQUI / "index.html").write_text(HTML)
print("ok · tomas", FIN_TOMAS, "· total", TOTAL, "·", len(sonidos), "sonidos ·", gi, "subtítulos")
