#!/usr/bin/env python3
"""Comunicacell · video 1 (Navidad). Genera index.html (HyperFrames) a partir de los datos de abajo.

Editar acá y volver a correr:  python3 generar.py
Estilo de marca: negocios/comunicacell/marca/estilo.json
"""
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PROY = AQUI.parent
MARCA = json.loads((PROY.parent.parent / "marca" / "estilo.json").read_text())
COL = MARCA["colores"]
AZUL, NAVY, FONDO, BLANCO, AMARILLO, LILA, ROJO = (COL[k] for k in
    ("primario", "secundario", "fondo", "texto", "acento", "lila", "navidad"))

W, H = 1080, 1920
FACE_Y = 820          # altura de pantalla donde se ubica la cara al seguirla
FACE_X = 540

# ---------------- Tomas: (id, archivo, entrada, salida) en segundos del archivo ----------------
CLIPS = [("c1", "1_hook", 0.0, 2.5),
         ("c2", "2_escena", 0.0, 5.0),
         ("c3", "3_escena", 0.05, 7.15),
         ("c4", "4_escena", 0.0, 6.2),
         ("c5", "5_cta", 0.0, 5.0)]
INI, t = {}, 0.0
for cid, arch, a, b in CLIPS:
    INI[cid] = round(t, 3)
    t += b - a
FIN_TOMAS = round(t, 3)
CIERRE = 4.2
TOTAL = round(FIN_TOMAS + CIERRE, 3)
OFF = {cid: a for cid, _, a, _ in CLIPS}
DUR = {cid: round(b - a, 3) for cid, _, a, b in CLIPS}
ARCH = {cid: arch for cid, arch, _, _ in CLIPS}


def A(cid, rel):
    """Tiempo absoluto a partir del tiempo dentro del archivo del clip."""
    return round(INI[cid] + rel - OFF[cid], 3)


# ---------------- Seguimiento de rostro ----------------
# Escala deseada: la cara ocupa ~14 % del alto; con tope por clip y ajustes manuales (tiempo en archivo, escala).
ESCALA = {
    "c1": dict(min=1.05, max=1.5, fija=[]),
    "c2": dict(min=1.1, max=1.55, fija=[(2.0, 1.45), (4.9, 1.3)]),
    "c3": dict(min=1.3, max=1.55, fija=[]),
    # c4: cerca en "últimas referencias", se abre en "todos los colores" para ver la vitrina, vuelve en "mejores precios"
    "c4": dict(min=1.0, max=1.55, fija=[(0.0, 1.5), (1.9, 1.5), (2.5, 1.0), (3.6, 1.0), (4.3, 1.45), (6.2, 1.5)]),
    "c5": dict(min=1.3, max=1.45, fija=[]),
}


def caras(cid):
    d = json.loads((PROY / "trabajo" / "caras" / f"{ARCH[cid]}.json").read_text())
    pts = [(b["t"], b["box"][0] + b["box"][2] / 2, b["box"][1] + b["box"][3] / 2, b["box"][3]) for b in d["boxes"] if b.get("box")]
    # descartar caras ajenas: saltos bruscos respecto de la mediana local
    ok = []
    for i, p in enumerate(pts):
        vec = pts[max(0, i - 2):i + 3]
        mx = sorted(v[1] for v in vec)[len(vec) // 2]
        my = sorted(v[2] for v in vec)[len(vec) // 2]
        if abs(p[1] - mx) < 0.1 and abs(p[2] - my) < 0.1:
            ok.append(p)
    # suavizado (media móvil de 3)
    sm = []
    for i in range(len(ok)):
        vec = ok[max(0, i - 1):i + 2]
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
    cfg = ESCALA[cid]
    a, b = OFF[cid], OFF[cid] + DUR[cid]
    paso = 0.3
    tiempos, x = [], a
    while x < b - 1e-6:
        tiempos.append(round(x, 3))
        x += paso
    tiempos.append(round(b, 3))
    out = []
    for tt in tiempos:
        fx, fy, fh = interp(pts, tt, 1), interp(pts, tt, 2), interp(pts, tt, 3)
        if cfg["fija"]:
            s = interp([(p[0], p[1]) for p in cfg["fija"]], tt, 1)
        else:
            s = 0.14 / max(fh, 0.01)
        s = max(cfg["min"], min(cfg["max"], s))
        tx = FACE_X - s * fx * W
        ty = FACE_Y - s * fy * H
        tx = max(W - s * W, min(0, tx))
        ty = max(H - s * H, min(0, ty))
        out.append((tt, round(tx, 1), round(ty, 1), round(s, 3)))
    # suavizar la trayectoria final para que la cámara no tiemble
    lis = []
    for i in range(len(out)):
        vec = out[max(0, i - 1):i + 2]
        lis.append((out[i][0], round(sum(v[1] for v in vec) / len(vec), 1), round(sum(v[2] for v in vec) / len(vec), 1),
                    round(sum(v[3] for v in vec) / len(vec), 3)))
    return lis


# ---------------- Subtítulos (palabras del transcript, corregidas) ----------------
def palabras(cid):
    return json.loads((PROY / "trabajo" / "transcripciones" / ARCH[cid] / "transcript.json").read_text())


# Correcciones de Parakeet: (clip, índice) -> texto
CORR = {("c1", 0): "¿Todavía", ("c1", 1): "estás", ("c1", 2): "pensando", ("c1", 3): "qué", ("c1", 4): "regalar", ("c1", 5): "en",
        ("c1", 6): "Navidad?", ("c2", 13): "Comunicacell", ("c2", 14): None}
# Grupos de subtítulos: (clip, [índices]) ; palabras clave en MAYÚSCULA con caja: índices en CLAVE
GRUPOS = [
    ("c1", [0, 1, 2]), ("c1", [3, 4, 5, 6]),
    ("c2", [0, 1, 2, 3, 4]), ("c2", [5, 6, 7, 8, 9, 10, 11]), ("c2", [12, 13]), ("c2", [15, 16, 17]),
    ("c3", [0, 1, 2, 3]), ("c3", [4, 5, 6]), ("c3", [7, 8, 9]), ("c3", [10, 11, 12]), ("c3", [13, 14, 15, 16, 17, 18, 19]),
    ("c4", [0, 1, 2, 3, 4]), ("c4", [5, 6, 7, 8, 9]), ("c4", [10, 11, 12]), ("c4", [13, 14, 15, 16]), ("c4", [17, 18, 19, 20]),
    ("c5", [0, 1]), ("c5", [2, 3, 4]), ("c5", [5, 6, 7]), ("c5", [8, 9]),
]
CLAVE = {"c1": {4, 6}, "c2": {3, 11, 13, 17}, "c3": {2, 3, 6, 9, 12, 15, 19}, "c4": {3, 4, 9, 15, 16}, "c5": {1, 4, 7, 9}}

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


# Tomas con seguimiento de rostro: marco (golpes de zoom, centrados en la cara) > seg (seguimiento) > video
for k, (cid, arch, a, b) in enumerate(CLIPS):
    s0, d = INI[cid], DUR[cid]
    el.append(f'<div id="m-{cid}" class="marco"><div id="s-{cid}" class="seg">'
              f'<video id="{cid}" class="toma clip" src="assets/clips/{arch}.mp4" muted playsinline data-start="{s0}" '
              f'data-duration="{d}" data-media-start="{a}" data-track-index="{k % 2}"></video></div></div>')
    el.append(f'<audio id="v-{cid}" class="clip" src="assets/voz/{arch}.wav" data-start="{s0}" data-duration="{d}" '
              f'data-media-start="{a}" data-track-index="{5 + k % 2}" data-volume="1"></audio>')
    tr = seguimiento(cid)
    t0, x0, y0, sc0 = tr[0]
    an.append(f'tl.set("#s-{cid}", {{ x: {x0}, y: {y0}, scale: {sc0} }}, 0);')
    for (ta, *_), (tb, xb, yb, sb) in zip(tr, tr[1:]):
        an.append(f'tl.to("#s-{cid}", {{ x: {xb}, y: {yb}, scale: {sb}, duration: {round(tb - ta, 3)}, ease: "none" }}, {A(cid, ta)});')

# Golpes de zoom (punch) sobre las palabras clave: (clip, tiempo en archivo, fuerza)
PUNCH = [("c2", 0.64, 1.08), ("c2", 3.2, 1.12), ("c3", 0.64, 1.1), ("c3", 1.84, 1.06), ("c3", 3.44, 1.06),
         ("c3", 4.64, 1.06), ("c3", 5.76, 1.06), ("c4", 4.32, 1.12), ("c5", 2.56, 1.1), ("c5", 3.52, 1.08)]
for cid, rel, f in PUNCH:
    t0 = A(cid, rel)
    an.append(f'tl.to("#m-{cid}", {{ scale: {f}, duration: 0.12, ease: "expo.out" }}, {t0});')
    an.append(f'tl.to("#m-{cid}", {{ scale: 1, duration: 0.5, ease: "power2.inOut" }}, {round(t0 + 0.35, 3)});')

# Subtítulos tipo karaoke
for gi, (cid, idx) in enumerate(GRUPOS):
    ws = palabras(cid)
    sig = GRUPOS[gi + 1] if gi + 1 < len(GRUPOS) else None
    t_ini = A(cid, ws[idx[0]]["start"]) - 0.05
    if sig and sig[0] == cid:
        t_fin = A(cid, palabras(cid)[sig[1][0]]["start"]) - 0.05
    else:
        t_fin = INI[cid] + DUR[cid]
    t_ini = max(t_ini, INI[cid])
    spans = []
    for i in idx:
        txt = CORR.get((cid, i), ws[i]["text"])
        if txt is None:
            continue
        clave = i in CLAVE[cid]
        cls = "w clave" if clave else "w"
        spans.append(f'<span id="g{gi}w{i}" class="{cls}">{txt.upper() if clave else txt}</span>')
        ta = max(A(cid, ws[i]["start"]), t_ini)
        if clave:
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ scale: 0.4, rotation: -6, opacity: 0 }}, '
                      f'{{ scale: 1, rotation: -2, opacity: 1, duration: 0.28, ease: "back.out(2.6)" }}, {ta});')
            sfx("texto", ta)
            sfx("burbuja", ta + 0.02, 0.3)
        else:
            an.append(f'tl.fromTo("#g{gi}w{i}", {{ opacity: 0.0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {ta});')
    el.append(f'<div id="g{gi}" class="sub clip" data-start="{round(t_ini, 3)}" data-duration="{round(t_fin - t_ini, 3)}" '
              f'data-track-index="20">{" ".join(spans)}</div>')
    an.append(f'tl.fromTo("#g{gi}", {{ scale: 0.92 }}, {{ scale: 1, duration: 0.18, ease: "power2.out" }}, {round(t_ini, 3)});')

# ---------------- Motion graphics ----------------
ICON = {
    "regalo": f'<svg viewBox="0 0 120 120"><rect x="14" y="46" width="92" height="64" rx="8" fill="{ROJO}"/><rect x="8" y="32" width="104" height="22" rx="6" fill="#ff4a50"/>'
              f'<rect x="53" y="32" width="14" height="78" fill="{AMARILLO}"/><path d="M60 32 C40 6 18 14 30 30 Z M60 32 C80 6 102 14 90 30 Z" fill="{AMARILLO}"/></svg>',
    "pin": f'<svg viewBox="0 0 100 130"><path d="M50 4 C24 4 8 24 8 46 C8 78 50 124 50 124 C50 124 92 78 92 46 C92 24 76 4 50 4 Z" fill="{ROJO}"/><circle cx="50" cy="46" r="17" fill="#fff"/></svg>',
    "carrito": f'<svg viewBox="0 0 140 120"><path d="M6 14 H28 L44 78 H112 L128 30 H36" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<rect x="60" y="2" width="36" height="58" rx="7" fill="#fff"/><rect x="65" y="9" width="26" height="40" rx="3" fill="{AZUL}"/>'
               f'<circle cx="52" cy="102" r="11" fill="#fff"/><circle cx="104" cy="102" r="11" fill="#fff"/></svg>',
    "check": f'<svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{AMARILLO}"/><path d="M16 31 L26 41 L45 20" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "chat": f'<svg viewBox="0 0 120 110"><path d="M60 6 C29 6 6 26 6 51 C6 64 12 75 22 83 L16 104 L40 92 C46 94 53 95 60 95 C91 95 114 76 114 51 C114 26 91 6 60 6 Z" fill="#25C26A"/>'
            f'<path d="M42 34 C40 44 52 62 70 68 L78 60 L70 52 L64 56 C58 52 54 48 52 42 L56 36 L48 28 Z" fill="#fff"/></svg>',
    "etiqueta": f'<svg viewBox="0 0 140 100"><path d="M40 8 H128 A6 6 0 0 1 134 14 V86 A6 6 0 0 1 128 92 H40 L6 50 Z" fill="{AMARILLO}"/><circle cx="34" cy="50" r="8" fill="{NAVY}"/>'
                f'<text x="88" y="70" font-family="Anton" font-size="56" fill="{NAVY}" text-anchor="middle">$</text></svg>',
    "copo": '<svg viewBox="0 0 40 40"><g stroke="#fff" stroke-width="3" stroke-linecap="round"><path d="M20 3V37M5 11L35 29M5 29L35 11"/></g></svg>',
}
TEL = '<svg viewBox="0 0 60 110"><rect x="2" y="2" width="56" height="106" rx="12" fill="{c}"/><rect x="8" y="10" width="44" height="90" rx="7" fill="rgba(255,255,255,0.18)"/>' \
      '<rect x="22" y="6" width="16" height="4" rx="2" fill="#111"/></svg>'


def tarjeta(nid, t0, t1, html, top, entra="abajo", sonido="whoosh-suave", ancho=None, izq=None):
    est = f'top:{top}px;' + (f'width:{ancho}px;' if ancho else '') + (f'left:{izq}px;' if izq is not None else '')
    el.append(f'<div id="{nid}" class="mg clip" style="{est}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="30">{html}</div>')
    desde = {"abajo": "y: 80", "izq": "x: -500", "der": "x: 500", "zoom": "scale: 0.3"}[entra]
    an.append(f'tl.fromTo("#{nid}", {{ {desde}, opacity: 0 }}, {{ x: 0, y: 0, scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.8)" }}, {t0});')
    an.append(f'tl.to("#{nid}", {{ opacity: 0, scale: 0.85, duration: 0.2, ease: "power2.in" }}, {round(t1 - 0.2, 3)});')
    if sonido:
        sfx(sonido, t0 + (0.12 if sonido == "whoosh-suave" else 0.06))


# c1 · gancho: "¿QUÉ REGALAR?" con regalo y nieve
t0, t1 = A("c1", 1.1), A("c1", 2.5)
tarjeta("mg-hook", t0, t1, f'<div class="titulo"><span class="ic" style="width:120px">{ICON["regalo"]}</span>'
        f'<span>¿QUÉ<br/><b>REGALAR?</b></span></div>', 360, entra="zoom", sonido="whoomp")
an.append(f'tl.fromTo("#mg-hook .ic", {{ rotation: -14 }}, {{ rotation: 10, duration: 0.25, yoyo: true, repeat: 4, ease: "sine.inOut" }}, {t0});')
sfx("pop", A("c1", 1.92))
# nieve durante el gancho
copos = []
for i in range(18):
    x = (i * 61 + 17) % 1040
    s = 18 + (i * 7) % 26
    copos.append(f'<div class="copo" id="cp{i}" style="left:{x}px;width:{s}px;height:{s}px">{ICON["copo"]}</div>')
    an.append(f'tl.fromTo("#cp{i}", {{ y: {-100 - (i * 53) % 400}, rotation: 0 }}, {{ y: {1500 + (i * 37) % 300}, rotation: {120 + i * 20}, '
              f'duration: {2.4 + (i % 5) * 0.3}, ease: "none" }}, 0);')
el.append(f'<div id="nieve" class="capa clip" data-start="0" data-duration="{DUR["c1"]}" data-track-index="29">{"".join(copos)}</div>')

# c2 · ubicación y marca
tarjeta("mg-cc", A("c2", 2.08), A("c2", 3.15), f'<div class="pildora"><span class="ic" style="width:56px">{ICON["pin"]}</span>'
        f'<span>C.C. CARIBE <i>· BOGOTÁ</i></span></div>', 360, entra="izq")
tarjeta("mg-marca", A("c2", 3.2), A("c2", 5.0), f'<div class="marca"><span class="ic" style="width:120px">{ICON["carrito"]}</span>'
        f'<span>COMUNICACELL</span></div>', 350, entra="zoom", sonido="whoomp")
an.append(f'tl.fromTo("#mg-marca .marca", {{ backgroundPosition: "0% 50%" }}, {{ backgroundPosition: "100% 50%", duration: 1.6, ease: "none" }}, {A("c2", 3.2)});')

# c3 · lista de regalos que se va tildando
lista = [("Tu suegra", 1.84), ("Tu esposo", 3.44), ("Tu hijo", 4.64), ("El novio", 5.76), ("El mozo", 6.64)]
filas = "".join(f'<div class="fila" id="li{i}"><span class="ic" style="width:40px">{ICON["check"]}</span><span>{n}</span></div>' for i, (n, _) in enumerate(lista))
tarjeta("mg-lista", A("c3", 0.6), A("c3", 7.15), f'<div class="lista"><div class="lt"><span class="ic" style="width:64px">{ICON["regalo"]}</span>'
        f'<span>REGALO<br/><b>PERFECTO</b></span></div>{filas}</div>', 290, entra="izq", ancho=400, izq=90)
for i, (_, rel) in enumerate(lista):
    ta = A("c3", rel)
    an.append(f'tl.fromTo("#li{i}", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "back.out(2)" }}, {ta});')
    an.append(f'tl.fromTo("#li{i} .ic", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {round(ta + 0.08, 3)});')
    sfx("pop", ta + 0.1, 0.3)

# c4 · referencias, colores y precios
tarjeta("mg-ref", A("c4", 0.85), A("c4", 2.0), '<div class="pildora azul"><span>ÚLTIMAS REFERENCIAS</span></div>', 360, entra="der")
colores = ["#1d1d1f", "#f2f2f0", "#3a6ea5", "#e7c9b0", "#7f6a93", ROJO]
tels = "".join(f'<span class="tel" id="tel{i}">{TEL.format(c=c)}</span>' for i, c in enumerate(colores))
t0 = A("c4", 2.16)
tarjeta("mg-colores", t0, A("c4", 3.7), f'<div class="colores"><div class="tels">{tels}</div><span>EN TODOS LOS COLORES</span></div>', 340, entra="abajo", sonido=None)
an.append(f'tl.fromTo(".tel", {{ y: 160, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: 0, opacity: 1, duration: 0.35, stagger: 0.07, ease: "back.out(2)" }}, {t0});')
for i in range(len(colores)):
    sfx("burbuja", t0 + 0.12 + i * 0.07, 0.26)
t0 = A("c4", 4.32)
tarjeta("mg-precio", t0, A("c4", 6.2), f'<div class="precio"><span class="ic" style="width:150px">{ICON["etiqueta"]}</span>'
        f'<span>LOS MEJORES<br/><b>PRECIOS</b></span></div>', 340, entra="zoom", sonido="whoomp")
an.append(f'tl.fromTo("#mg-precio .ic", {{ rotation: -25 }}, {{ rotation: 8, duration: 0.5, ease: "elastic.out(1.2,0.35)" }}, {t0});')
sfx("pop", t0 + 0.35, 0.35)

# c5 · asesoría y contacto
tarjeta("mg-ase", A("c5", 0.24), A("c5", 2.5), '<div class="pildora azul"><span>ASESORÍA CON SINCERIDAD</span></div>', 360, entra="izq")
tarjeta("mg-wa", A("c5", 2.56), A("c5", 5.0), f'<div class="wa"><span class="ic" style="width:96px">{ICON["chat"]}</span>'
        f'<span>ESCRÍBENOS<br/><b>300 448 5258</b></span></div>', 340, entra="der", sonido="whoomp")
t0 = A("c5", 3.52)
tarjeta("mg-vis", t0, A("c5", 5.0), f'<div class="pildora"><span class="ic" style="width:56px">{ICON["pin"]}</span><span>O VISÍTANOS</span></div>', 560, entra="abajo")

# ---------------- Transiciones (sobre el corte) ----------------
T = [INI["c2"], INI["c3"], INI["c4"], INI["c5"], FIN_TOMAS]
# 1 · zoom con desenfoque y destello cromático
t = T[0]
an.append(f'tl.to("#m-c1", {{ scale: 1.6, filter: "blur(18px)", duration: 0.18, ease: "power2.in" }}, {round(t - 0.18, 3)});')
an.append(f'tl.fromTo("#m-c2", {{ scale: 1.6, filter: "blur(18px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out" }}, {t});')
an.append(f'tl.fromTo("#cromo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, yoyo: true, repeat: 1, ease: "power1.inOut" }}, {round(t - 0.1, 3)});')
el.append(f'<div id="cromo" class="capa clip" data-start="{round(t - 0.15, 3)}" data-duration="0.4" data-track-index="40"></div>')
sfx("zoom", t)
# 2 · glitch digital
t = T[1]
barras = "".join(f'<div class="barra" id="ba{i}" style="top:{i * 160 + (i * 37) % 60}px;height:{30 + (i * 23) % 90}px"></div>' for i in range(12))
el.append(f'<div id="glitch" class="capa clip" data-start="{round(t - 0.2, 3)}" data-duration="0.45" data-track-index="40">{barras}</div>')
for i in range(12):
    an.append(f'tl.fromTo("#ba{i}", {{ x: {(-1) ** i * 400}, opacity: 0.9 }}, {{ x: {(-1) ** (i + 1) * 300}, opacity: 0, duration: 0.42, ease: "steps(5)" }}, {round(t - 0.2, 3)});')
an.append(f'tl.fromTo("#m-c3", {{ x: 40, filter: "hue-rotate(90deg) saturate(2)" }}, {{ x: 0, filter: "hue-rotate(0deg) saturate(1)", duration: 0.3, ease: "steps(4)" }}, {t});')
an.append(f'tl.to("#m-c2", {{ x: -40, filter: "hue-rotate(-90deg) saturate(2)", duration: 0.2, ease: "steps(3)" }}, {round(t - 0.2, 3)});')
sfx("whoosh-fuerte", t)
# 3 · mancha líquida azul que tapa y destapa
t = T[2]
el.append(f'<div id="liquido" class="capa clip" data-start="{round(t - 0.32, 3)}" data-duration="0.7" data-track-index="40"></div>')
an.append(f'tl.fromTo("#liquido", {{ clipPath: "circle(0% at 50% 43%)" }}, {{ clipPath: "circle(120% at 50% 43%)", duration: 0.32, ease: "power3.in" }}, {round(t - 0.32, 3)});')
an.append(f'tl.to("#liquido", {{ clipPath: "circle(0% at 50% 100%)", duration: 0.36, ease: "power3.out" }}, {t});')
an.append(f'tl.fromTo("#m-c4", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.6, ease: "expo.out" }}, {t});')
sfx("swish", t)
sfx("burbuja", t + 0.05, 0.35)
# 4 · barrido de luz con paneo rápido
t = T[3]
el.append(f'<div id="barrido" class="capa clip" data-start="{round(t - 0.25, 3)}" data-duration="0.55" data-track-index="40"></div>')
an.append(f'tl.fromTo("#barrido", {{ x: -1400 }}, {{ x: 1400, duration: 0.5, ease: "power2.inOut" }}, {round(t - 0.25, 3)});')
an.append(f'tl.to("#m-c4", {{ x: -380, filter: "blur(16px)", duration: 0.2, ease: "power2.in" }}, {round(t - 0.2, 3)});')
an.append(f'tl.fromTo("#m-c5", {{ x: 380, filter: "blur(16px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.32, ease: "expo.out" }}, {t});')
sfx("swoosh-largo", t)
# 5 · cuadrícula de píxeles hacia el cierre
t = T[4]
cel = []
for r in range(10):
    for c in range(6):
        cel.append(f'<div class="px" style="left:{c * 180}px;top:{r * 192}px"></div>')
el.append(f'<div id="pixeles" class="capa clip" data-start="{round(t - 0.4, 3)}" data-duration="1.0" data-track-index="62">{"".join(cel)}</div>')
an.append(f'tl.fromTo("#pixeles .px", {{ scale: 0 }}, {{ scale: 1.02, duration: 0.25, ease: "power2.out", stagger: {{ each: 0.006, from: "center", grid: [10, 6] }} }}, {round(t - 0.4, 3)});')
an.append(f'tl.to("#pixeles .px", {{ scale: 0, duration: 0.28, ease: "power2.in", stagger: {{ each: 0.006, from: "edges", grid: [10, 6] }} }}, {round(t + 0.05, 3)});')
sfx("riser", t)
sfx("whoomp", t + 0.05)

# ---------------- Cierre ----------------
def c(x): return round(FIN_TOMAS + x, 3)


an += [
    f'tl.fromTo("#k-fondo", {{ scale: 1.15 }}, {{ scale: 1.0, duration: {CIERRE}, ease: "none" }}, {c(0)});',
    f'tl.fromTo("#k-carrito", {{ x: -700, rotation: -10 }}, {{ x: 0, rotation: 0, duration: 0.5, ease: "back.out(1.6)" }}, {c(0.15)});',
    f'tl.fromTo("#k-nombre", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.45, ease: "power3.out" }}, {c(0.45)});',
    f'tl.fromTo("#k-sub", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {c(0.8)});',
    f'tl.fromTo(".k-item", {{ x: -80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, stagger: 0.18, ease: "back.out(2)" }}, {c(1.1)});',
    f'tl.fromTo("#k-wa", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.2)" }}, {c(1.8)});',
    f'tl.to("#k-wa", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {c(2.4)});',
    f'tl.fromTo("#k-lugar", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {c(1.9)});',
    f'tl.fromTo("#k-brillo", {{ x: -900 }}, {{ x: 900, duration: 0.9, ease: "power2.inOut" }}, {c(0.9)});',
]
sfx("swish", c(0.4))
for i in range(3):
    sfx("pop", c(1.18 + i * 0.18), 0.3)
sfx("burbuja", c(1.95), 0.4)
sfx("pop", c(2.4), 0.3)
k_copos = "".join(f'<div class="copo" id="kc{i}" style="left:{(i * 89 + 30) % 1040}px;width:{16 + (i * 5) % 20}px;height:{16 + (i * 5) % 20}px">{ICON["copo"]}</div>' for i in range(14))
for i in range(14):
    an.append(f'tl.fromTo("#kc{i}", {{ y: {-80 - (i * 71) % 500} }}, {{ y: {1500 + (i * 29) % 400}, rotation: {90 + i * 25}, duration: {3.2 + (i % 4) * 0.4}, ease: "none" }}, {c(0)});')

CIERRE_HTML = f'''<video id="k-fondo" src="assets/clips/4_escena.mp4" muted playsinline data-start="{FIN_TOMAS}" data-duration="{CIERRE}" data-media-start="0.5" data-track-index="58"></video>
      <div id="cierre" class="capa clip" data-start="{FIN_TOMAS}" data-duration="{CIERRE}" data-track-index="60">
        <div id="k-velo" class="capa"></div>
        {k_copos}
        <div id="k-carrito">{ICON["carrito"]}</div>
        <div id="k-nombre">COMUNICACELL</div>
        <div id="k-sub">APPLE HOUSE · BOGOTÁ</div>
        <div id="k-lista">
          <div class="k-item"><span class="ic" style="width:44px">{ICON["check"]}</span>Celulares 100% originales</div>
          <div class="k-item"><span class="ic" style="width:44px">{ICON["check"]}</span>Envíos a toda Colombia</div>
          <div class="k-item"><span class="ic" style="width:44px">{ICON["check"]}</span>Asesoría sin compromiso</div>
        </div>
        <div id="k-wa"><span class="ic" style="width:70px">{ICON["chat"]}</span><span>300 448 5258</span></div>
        <div id="k-lugar">C.C. CARIBE · BOGOTÁ</div>
        <div id="k-brillo"></div>
      </div>'''

for cid_, rel_, *_ in PUNCH:
    tp = A(cid_, rel_)
    if all(abs(t0_ + SFX[n_]["pico"] - tp) > 0.35 for n_, t0_, _ in sonidos):
        sfx("tela", tp)
audios = []
for k, (nom, t0, vol) in enumerate(sorted(sonidos, key=lambda x: x[1])):
    audios.append(f'<audio id="sfx{k}" class="clip" src="assets/sonidos/pack/{nom}.wav" data-start="{t0}" '
                  f'data-duration="{SFX[nom]['duracion']}" data-track-index="{100 + k}" data-volume="{vol}"></audio>')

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
      #velo {{ z-index: 10; pointer-events: none;
        background: linear-gradient(180deg, rgba(6,16,46,0.55) 0%, rgba(6,16,46,0) 22%, rgba(6,16,46,0) 52%, rgba(6,16,46,0.6) 78%, rgba(6,16,46,0.75) 100%); }}

      /* Subtítulos */
      .sub {{ position: absolute; left: 100px; right: 190px; top: 1010px; z-index: 25; text-align: center; line-height: 1.12;
        font-weight: 800; font-size: 62px; text-shadow: 0 4px 0 rgba(6,16,46,0.9), 0 6px 22px rgba(0,0,0,0.6); }}
      .w {{ display: inline-block; }}
      .w.clave {{ font-family: "Anton"; font-weight: 400; font-size: 76px; color: {NAVY}; background: {AMARILLO}; padding: 2px 16px 4px;
        border-radius: 14px; text-shadow: none; box-shadow: 0 8px 0 {AZUL}, 0 14px 28px rgba(0,0,0,0.45); margin: 6px 0; }}

      /* Motion graphics */
      .mg {{ position: absolute; left: 90px; right: 190px; z-index: 30; display: flex; justify-content: center; }}
      .ic {{ display: inline-block; flex: none; }} .ic svg {{ display: block; width: 100%; height: auto; overflow: visible; }}
      .titulo {{ display: flex; align-items: center; gap: 22px; font-family: "Anton"; font-size: 96px; line-height: 0.95;
        text-shadow: 0 6px 0 {AZUL}, 0 12px 30px rgba(0,0,0,0.55); }}
      .titulo b {{ font-weight: 400; color: {AMARILLO}; font-size: 128px; }}
      .pildora {{ display: inline-flex; align-items: center; gap: 14px; background: #fff; color: {NAVY}; border-radius: 80px;
        padding: 12px 34px 12px 18px; font-family: "Anton"; font-size: 54px; box-shadow: 0 8px 0 {AZUL}, 0 16px 34px rgba(0,0,0,0.45); }}
      .pildora i {{ font-style: normal; color: {AZUL}; }}
      .pildora.azul {{ background: {AZUL}; color: #fff; box-shadow: 0 8px 0 {NAVY}, 0 16px 34px rgba(0,0,0,0.45); padding: 14px 36px; font-size: 50px; }}
      .marca {{ display: inline-flex; align-items: center; gap: 20px; padding: 18px 38px; border-radius: 26px; font-family: "Anton"; font-size: 92px;
        background: linear-gradient(110deg, {AZUL} 0%, #4f7dff 35%, {AZUL} 60%, #3b2fd6 100%); background-size: 300% 100%;
        box-shadow: 0 10px 0 {NAVY}, 0 20px 40px rgba(0,0,0,0.5); }}
      .lista {{ width: 100%; background: rgba(6,16,46,0.82); border: 3px solid {AZUL}; border-radius: 28px; padding: 16px 22px 10px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.45); }}
      .lt {{ display: flex; align-items: center; gap: 14px; font-family: "Anton"; font-size: 44px; line-height: 0.98; margin-bottom: 10px; }}
      .lt b {{ font-weight: 400; color: {AMARILLO}; }}
      .fila {{ display: flex; align-items: center; gap: 12px; font-weight: 800; font-size: 34px; padding: 3px 0; opacity: 0; }}
      .colores {{ display: flex; flex-direction: column; align-items: center; gap: 18px; font-family: "Anton"; font-size: 64px;
        text-shadow: 0 6px 0 {AZUL}, 0 12px 28px rgba(0,0,0,0.6); }}
      .tels {{ display: flex; gap: 18px; }} .tel {{ display: block; width: 78px; }} .tel svg {{ display: block; width: 100%; filter: drop-shadow(0 10px 14px rgba(0,0,0,0.5)); }}
      .precio {{ display: flex; align-items: center; gap: 20px; font-family: "Anton"; font-size: 72px; line-height: 0.95;
        text-shadow: 0 6px 0 {AZUL}, 0 12px 28px rgba(0,0,0,0.6); }}
      .precio b {{ font-weight: 400; color: {AMARILLO}; font-size: 120px; }}
      .precio .ic {{ transform-origin: 85% 50%; }}
      .wa {{ display: flex; align-items: center; gap: 18px; background: #fff; color: {NAVY}; border-radius: 30px; padding: 16px 30px 16px 18px;
        font-family: "Anton"; font-size: 50px; line-height: 1.02; box-shadow: 0 8px 0 #1a9a52, 0 18px 36px rgba(0,0,0,0.45); }}
      .wa b {{ font-weight: 400; color: #128c4a; font-size: 62px; }}
      .copo {{ position: absolute; top: 0; opacity: 0.85; }} .copo svg {{ width: 100%; height: 100%; display: block; }}

      /* Transiciones */
      #cromo {{ z-index: 50; opacity: 0; mix-blend-mode: screen;
        background: radial-gradient(circle at 50% 43%, rgba(255,255,255,0.95) 0%, rgba(79,125,255,0.8) 30%, rgba(200,40,255,0.45) 55%, rgba(0,0,0,0) 80%); }}
      #glitch {{ z-index: 50; overflow: hidden; }}
      .barra {{ position: absolute; left: -200px; width: 1480px; mix-blend-mode: difference; background: {LILA}; }}
      .barra:nth-child(3n) {{ background: {AZUL}; }} .barra:nth-child(3n+1) {{ background: #fff; }}
      #liquido {{ z-index: 50; background: radial-gradient(circle at 50% 43%, #4f7dff 0%, {AZUL} 45%, {NAVY} 100%); clip-path: circle(0% at 50% 43%); }}
      #barrido {{ z-index: 50; width: 900px; left: 90px; transform: skewX(-18deg);
        background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(200,194,255,0.7) 35%, #fff 50%, rgba(79,125,255,0.7) 65%, rgba(255,255,255,0) 100%); }}
      #pixeles {{ z-index: 70; }} .px {{ position: absolute; width: 180px; height: 192px; background: {AZUL}; transform: scale(0); }}
      .px:nth-child(4n) {{ background: {NAVY}; }} .px:nth-child(7n) {{ background: #4f7dff; }}

      /* Cierre */
      #k-fondo {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 58; filter: blur(10px) saturate(1.2); }}
      #cierre {{ z-index: 60; overflow: hidden; }}
      #k-velo {{ background: radial-gradient(ellipse at 50% 38%, rgba(31,91,255,0.82) 0%, rgba(10,26,79,0.93) 60%, rgba(6,16,46,0.97) 100%); }}
      #k-carrito {{ position: absolute; left: 370px; top: 330px; width: 260px; }} #k-carrito svg {{ width: 100%; display: block; }}
      #k-nombre {{ position: absolute; left: 60px; right: 140px; top: 560px; text-align: center; font-family: "Anton"; font-size: 132px; line-height: 1;
        text-shadow: 0 8px 0 {AZUL}, 0 16px 36px rgba(0,0,0,0.5); }}
      #k-sub {{ position: absolute; left: 60px; right: 140px; top: 715px; text-align: center; font-weight: 800; font-size: 36px; letter-spacing: 0.3em; color: {LILA}; }}
      #k-lista {{ position: absolute; left: 150px; top: 820px; display: flex; flex-direction: column; gap: 18px; }}
      .k-item {{ display: flex; align-items: center; gap: 16px; font-weight: 800; font-size: 42px; }}
      #k-wa {{ position: absolute; left: 235px; top: 1050px; display: flex; align-items: center; gap: 16px; background: #fff; color: {NAVY};
        border-radius: 70px; padding: 12px 40px 12px 16px; font-family: "Anton"; font-size: 70px; box-shadow: 0 8px 0 #1a9a52, 0 18px 36px rgba(0,0,0,0.45); }}
      #k-lugar {{ position: absolute; left: 60px; right: 140px; top: 1215px; text-align: center; font-weight: 800; font-size: 34px; letter-spacing: 0.22em; color: {AMARILLO}; }}
      #k-brillo {{ position: absolute; top: 0; bottom: 0; left: 300px; width: 260px; transform: skewX(-20deg);
        background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,0.35) 50%, rgba(255,255,255,0) 100%); }}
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
      <div id="velo" class="capa clip" data-start="0" data-duration="{FIN_TOMAS}" data-track-index="10"></div>
      {CIERRE_HTML}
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
print("ok · tomas", FIN_TOMAS, "· total", TOTAL, "·", len(sonidos), "sonidos")
