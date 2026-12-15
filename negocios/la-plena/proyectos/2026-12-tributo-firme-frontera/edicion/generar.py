# Genera index.html del video del tributo (La Plena · 9:16 · 30 s) desde plantilla.tpl.
# Acá están los datos: tomas, palabras clave (con sus tiempos de la transcripción), sonidos y transiciones.
import re, pathlib

AQUI = pathlib.Path(__file__).resolve().parent
GRAF = AQUI.parents[2] / "marca" / "graficos"

# --- Tomas (archivo, inicio en el archivo, duración) ---
CLIPS = [("c1", "1_intro", 0.0, 4.086), ("c2", "2_desarrollo", 0.0, 8.65),
         ("c3", "3_pregunta", 0.04, 6.92), ("c4", "4_cta", 0.0, 4.62)]
INI = {}
t = 0.0
for cid, _, _, d in CLIPS:
    INI[cid] = t
    t += d
FIN_TOMAS = round(t, 3)          # 24.276
TOTAL = 30.0
CIERRE = round(TOTAL - FIN_TOMAS, 3)

def A(cid, rel):  # tiempo absoluto a partir del tiempo dentro del archivo
    off = dict((c, m) for c, _, m, _ in CLIPS)[cid]
    return round(INI[cid] + rel - off, 3)

# --- Frases de palabras clave ---
# banda: "abajo" (sobre el torso) o "arriba" (sobre el techo); la cara queda libre.
# líneas: (tiempo en el archivo, texto, estilo, sonido)
# estilos: peq (chica espaciada), golpe (grande), golpe-m (grande media), caja (sobre caja roja), serif (dorada cursiva)
FRASES = [
    ("c1", "abajo", [(0.64, "las penas", "serif", "click"), (1.12, "¿se lloran?", "golpe", "golpe")], 1.80),
    ("c1", "abajo", [(1.92, "este sábado", "caja", "clang")], 2.45),
    ("c1", "arriba", [(2.48, "se canta", "golpe", "golpe"), (3.04, "a grito herido", "serif", "campana")], 4.05),
    ("c2", "arriba", [(1.36, "una noche de", "peq", "click"), (1.92, "despecho", "golpe", "golpe")], 2.75),
    ("c2", "arriba", [(2.80, "fiesta", "caja", "golpe"), (3.60, "y mucho", "peq", "click"),
                      (4.08, "sentimiento", "serif", "campana")], 4.75),
    ("c2", "arriba", [(4.80, "tributo a", "peq", "click"), (5.68, "grupo firme", "golpe-m", "golpe"),
                      (6.72, "y", "serif", "click"), (6.96, "grupo frontera", "golpe-m", "golpe")], 8.60),
    ("c3", "abajo", [(0.32, "¿te imaginas", "peq", "click"), (0.88, "cantando", "golpe", "golpe")], 2.10),
    ("c3", "abajo", [(2.16, "las que dedicas", "caja", "golpe"), (4.00, "al corazón", "serif", "campana")], 4.70),
    ("c3", "abajo", [(4.72, "aquí en", "peq", "click"), (5.28, "la plena", "golpe", "golpe")], 6.90),
    ("c4", "arriba", [(0.08, "etiqueta", "golpe", "golpe"), (0.72, "a tu combo", "caja", "click")], 1.10),
    ("c4", "arriba", [(1.12, "alista tu", "peq", "click"), (1.68, "outfit", "golpe", "golpe")], 2.65),
    ("c4", "arriba", [(2.72, "el sábado", "caja", "golpe"), (3.20, "en la plena", "golpe-m", "golpe")], 4.55),
]
# Golpes de zoom sobre la toma (tiempo en el archivo, intensidad)
PUNCH = {"c1": [(1.12, 1.08), (2.48, 1.10)], "c2": [(1.92, 1.10), (5.68, 1.06), (6.96, 1.12)],
         "c3": [(0.88, 1.08), (4.00, 1.12)], "c4": [(1.68, 1.10), (3.20, 1.08)]}
# Figuras: (toma, tiempo en el archivo, figura)
FIGURAS = [("c1", 1.92, "herradura"), ("c3", 4.00, "corazon"), ("c4", 1.68, "sombrero")]

VOL_SFX = {"golpe": 0.45, "click": 0.5, "clang": 0.35, "campana": 0.3, "whoosh": 0.45, "riser": 0.3, "galope": 0.55}
DUR_SFX = {"golpe": 0.5, "click": 0.06, "clang": 1.6, "campana": 1.2, "whoosh": 0.7, "riser": 1.4, "galope": 1.8}

def svg(nombre, color):
    s = (GRAF / f"{nombre}.svg").read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = s[s.index(">") + 1:s.rindex("</svg>")].replace("#FFF2D0", color)
    return vb, body

el, an, sonidos = [], [], []
def sfx(nombre, t, vol=None):
    sonidos.append((nombre, round(t, 3), vol if vol is not None else VOL_SFX[nombre]))

# Tomas
for k, (cid, arch, off, d) in enumerate(CLIPS):
    s = INI[cid]
    el.append(f'<div id="m-{cid}" class="marco">'
              f'<video id="{cid}" class="toma" src="assets/clips/{arch}.mp4" data-start="{s}" data-duration="{d}" '
              f'data-media-start="{off}" data-track-index="0" data-has-audio="true" playsinline></video></div>')
    an.append(f'tl.fromTo("#m-{cid}", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {d}, ease: "none" }}, {s});')
    base = 1.0
    for rel, fuerza in PUNCH[cid]:
        t0 = A(cid, rel)
        an.append(f'tl.to("#{cid}", {{ scale: {fuerza}, duration: 0.14, ease: "expo.out" }}, {t0});')
        an.append(f'tl.to("#{cid}", {{ scale: 1, duration: 0.6, ease: "power2.inOut" }}, {round(t0 + 0.5, 3)});')


# --- Tomas de apoyo (toma, desde, hasta [tiempos en el archivo de la toma], archivo, inicio en el apoyo) ---
BROLL = [("c2", 1.25, 2.75, "b2_polvo", 2.0), ("c2", 3.55, 4.78, "b3_atardecer", 0.5),
         ("c2", 5.55, 8.65, "b3_atardecer", 7.0), ("c3", 2.10, 3.30, "b1_manada", 0.4),
         ("c4", 0.62, 1.12, "b2_polvo", 8.0)]
for k, (cid, d0, d1, arch, ms) in enumerate(BROLL):
    t0, t1 = A(cid, d0), A(cid, d1)
    bid = f"br{k}"
    el.append(f'<video id="{bid}" class="toma broll clip" src="assets/broll/{arch}.mp4" muted playsinline data-start="{t0}" '
              f'data-duration="{round(t1 - t0, 3)}" data-media-start="{ms}" data-track-index="1"></video>')
    an.append(f'tl.fromTo("#{bid}", {{ scale: 1.2 }}, {{ scale: 1.04, duration: {round(t1 - t0, 3)}, ease: "power2.out" }}, {t0});')
    sfx("whoosh", t0 - 0.12, 0.3)
    if arch == "b3_atardecer":  # atardecer muy claro: se oscurece para leer los textos
        el.append(f'<div id="tinte{k}" class="tinte capa clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="3"></div>')
        an.append(f'tl.fromTo("#tinte{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, {t0});')

# Fotos de los grupos como tarjetas (golpean al nombrarlos)
for k, (cid, d0, d1, img, rot) in enumerate([("c2", 5.68, 7.0, "card_firme", -4), ("c2", 6.96, 8.65, "card_frontera", 3)]):
    t0, t1 = A(cid, d0), A(cid, d1)
    el.append(f'<div id="card{k}" class="tarjeta clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="4">'
              f'<img src="assets/broll/{img}.jpg" alt="" /></div>')
    an.append(f'tl.fromTo("#card{k}", {{ scale: 1.7, rotation: {rot * 3}, opacity: 0 }}, {{ scale: 1, rotation: {rot}, opacity: 1, duration: 0.35, ease: "expo.out" }}, {t0});')
    an.append(f'tl.to("#card{k}", {{ scale: 1.05, duration: {round(t1 - t0 - 0.4, 3)}, ease: "none" }}, {round(t0 + 0.35, 3)});')
    if k == 0:
        an.append(f'tl.to("#card0", {{ x: -1100, rotation: -25, duration: 0.3, ease: "power3.in" }}, {round(t1 - 0.3, 3)});')
        sfx("whoosh", round(t1 - 0.35, 3), 0.4)

# Palabras clave
ENTRA = {
    "peq": '{ opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "expo.out" }',
    "golpe": '{ opacity: 0, scale: 2.3 }, { opacity: 1, scale: 1, duration: 0.26, ease: "expo.out" }',
    "golpe-m": '{ opacity: 0, scale: 2.0 }, { opacity: 1, scale: 1, duration: 0.26, ease: "expo.out" }',
    "caja": '{ opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, duration: 0.3, ease: "expo.out" }',
    "serif": '{ opacity: 0, y: 40, rotation: -6 }, { opacity: 1, y: 0, rotation: -3, duration: 0.45, ease: "back.out(2)" }',
}
for i, (cid, banda, lineas, fin) in enumerate(FRASES):
    t0, t1 = A(cid, lineas[0][0]), A(cid, fin)
    hijos = []
    for j, (rel, txt, est, son) in enumerate(lineas):
        lid = f"f{i}-{j}"
        inner = f'<span>{txt}</span>' if est == "caja" else txt
        hijos.append(f'<div id="{lid}" class="kw {est}">{inner}</div>')
        tt = A(cid, rel)
        an.append(f'tl.fromTo("#{lid}", {ENTRA[est]}, {tt});')
        sfx(son, tt)
    el.append(f'<div id="f{i}" class="frase {banda} clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="5">'
              + "".join(hijos) + "</div>")
    an.append(f'tl.to("#f{i}", {{ opacity: 0, scale: 0.9, duration: 0.18, ease: "power2.in" }}, {round(t1 - 0.18, 3)});')

# Figuras
vb_h, herr = svg("herradura", "#F8BD66")
vb_s, somb = svg("sombrero", "#FFF2D0")
for k, (cid, rel, fig) in enumerate(FIGURAS):
    t0 = A(cid, rel)
    fid = f"fig{k}"
    if fig == "herradura":
        el.append(f'<svg id="{fid}" class="figura clip" viewBox="{vb_h}" style="left:770px;top:1060px;width:120px" data-start="{t0}" data-duration="0.53" data-track-index="6">{herr}</svg>')
        an.append(f'tl.fromTo("#{fid}", {{ y: -700, rotation: -50 }}, {{ y: 0, rotation: 12, duration: 0.6, ease: "bounce.out" }}, {t0});')
    elif fig == "corazon":
        el.append(f'<svg id="{fid}" class="figura clip" viewBox="0 0 100 92" style="left:770px;top:1100px;width:110px" data-start="{t0}" data-duration="0.7" data-track-index="6">'
                  '<path fill="#B1150E" d="M50 88 C20 66 2 50 2 28 C2 12 14 2 28 2 C38 2 46 8 50 16 C54 8 62 2 72 2 C86 2 98 12 98 28 C98 50 80 66 50 88 Z"/></svg>')
        an.append(f'tl.fromTo("#{fid}", {{ scale: 0, opacity: 1 }}, {{ scale: 1.15, duration: 0.3, ease: "back.out(3)" }}, {t0});')
        an.append(f'tl.to("#{fid}", {{ scale: 1.0, duration: 0.12, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {round(t0 + 0.32, 3)});')
    elif fig == "sombrero":
        el.append(f'<svg id="{fid}" class="figura clip" viewBox="{vb_s}" fill="#FFF2D0" style="left:0;top:0;width:260px" data-start="{t0}" data-duration="0.95" data-track-index="6">{somb}</svg>')
        an.append(f'tl.fromTo("#{fid}", {{ x: -400, y: -300, rotation: -70 }}, {{ x: 700, y: 300, rotation: 380, duration: 0.95, ease: "power2.out" }}, {t0});')
        sfx("whoosh", t0 - 0.1)

# Transiciones
T1 = INI["c2"]
sfx("whoosh", T1 - 0.35)
an.append(f'tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.06, ease: "none" }}, {round(T1 - 0.06, 3)});')
an.append(f'tl.to("#flash", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {T1});')
an.append(f'tl.fromTo("#c2", {{ scale: 1.3 }}, {{ scale: 1, duration: 0.45, ease: "expo.out" }}, {T1});')

T2 = INI["c3"]
sfx("galope", T2 - 0.6)
sfx("whoosh", T2 - 0.2)
an.append(f'tl.fromTo("#jinete", {{ x: -900 }}, {{ x: 1200, duration: 1.1, ease: "power1.in" }}, {round(T2 - 0.6, 3)});')
an.append(f'tl.fromTo("#jinete", {{ y: 0 }}, {{ y: -26, duration: 0.11, repeat: 9, yoyo: true, ease: "sine.inOut" }}, {round(T2 - 0.6, 3)});')
an.append(f'tl.fromTo("#cortina", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.55, ease: "power1.in" }}, {round(T2 - 0.5, 3)});')
an.append(f'tl.to("#cortina", {{ clipPath: "inset(0% 0% 0% 100%)", duration: 0.5, ease: "power3.inOut" }}, {round(T2 + 0.08, 3)});')

T3 = INI["c4"]
sfx("whoosh", T3 - 0.3)
an.append(f'tl.fromTo("#luz", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1.4, duration: 0.25, ease: "power2.out" }}, {round(T3 - 0.2, 3)});')
an.append(f'tl.to("#luz", {{ opacity: 0, duration: 0.45, ease: "power2.in" }}, {round(T3 + 0.05, 3)});')
an.append(f'tl.fromTo("#c4", {{ scale: 1.25, rotation: -2 }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "expo.out" }}, {T3});')

T4 = FIN_TOMAS
sfx("riser", T4 - 1.3)
sfx("golpe", T4 + 0.05)
an.append(f'tl.fromTo("#cierre", {{ clipPath: "circle(0% at 50% 45%)" }}, {{ clipPath: "circle(80% at 50% 45%)", duration: 0.55, ease: "expo.inOut" }}, {T4});')
an.append(f'tl.fromTo("#k-video", {{ clipPath: "circle(0% at 50% 45%)" }}, {{ clipPath: "circle(80% at 50% 45%)", duration: 0.55, ease: "expo.inOut" }}, {T4});')
an.append(f'tl.fromTo("#k-video", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {CIERRE}, ease: "power1.out" }}, {T4});')

# Cierre
def c(t): return round(T4 + t, 3)
for sel, desde, t, son in [
    ("#k-logo", '{ opacity: 0, scale: 1.6, rotation: -8 }', 0.35, "golpe"),
    ("#k-trib", '{ opacity: 0, y: 20 }', 0.75, "click"),
    ("#k-firme", '{ opacity: 0, scale: 1.8 }', 0.95, "golpe"),
    ("#k-y", '{ opacity: 0 }', 1.15, None),
    ("#k-front", '{ opacity: 0, scale: 1.8 }', 1.30, "golpe"),
    ("#k-fecha", '{ opacity: 0, scale: 2 }', 1.85, "golpe"),
    ("#k-dic", '{ opacity: 0, y: 30, rotation: -6 }', 2.15, "campana"),
    ("#k-lugar", '{ opacity: 0, y: 20 }', 2.55, "click"),
    ("#k-res", '{ opacity: 0, scale: 0.3 }', 2.95, "golpe"),
]:
    hasta = desde.replace("opacity: 0", "opacity: 1").replace("scale: 1.6", "scale: 1").replace("scale: 1.8", "scale: 1") \
        .replace("scale: 2", "scale: 1").replace("scale: 0.3", "scale: 1").replace("y: 20", "y: 0").replace("y: 30", "y: 0") \
        .replace("rotation: -8", "rotation: 0").replace("rotation: -6", "rotation: -3")
    ease = "back.out(2)" if sel in ("#k-logo", "#k-res", "#k-dic") else "expo.out"
    an.append(f'tl.fromTo("{sel}", {desde}, {hasta[:-1]}, duration: 0.4, ease: "{ease}" }}, {c(t)});')
    if son: sfx(son, c(t))
an.append(f'tl.fromTo(".k-linea", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "expo.out" }}, {c(1.15)});')
an.append(f'tl.fromTo("#k-herr", {{ y: -1100, rotation: -40 }}, {{ y: 0, rotation: 10, duration: 0.65, ease: "bounce.out" }}, {c(1.85)});')
sfx("clang", c(2.4))
an.append(f'tl.fromTo("#k-somb", {{ x: -500, y: 1500, rotation: -60 }}, {{ x: 720, y: 250, rotation: 14, duration: 0.7, ease: "power3.out" }}, {c(3.4)});')
sfx("whoosh", c(3.3))
an.append(f'tl.to("#k-res", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {c(3.6)});')
an.append(f'tl.fromTo(".k-haz", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, {c(0.1)});')
an.append(f'tl.fromTo("#k-haz1", {{ rotation: -18 }}, {{ rotation: -8, duration: {CIERRE}, ease: "sine.inOut" }}, {T4});')
an.append(f'tl.fromTo("#k-haz2", {{ rotation: 18 }}, {{ rotation: 8, duration: {CIERRE}, ease: "sine.inOut" }}, {T4});')

vb_j, jin = svg("jinete", "#FFF2D0")
audios = []
for k, (nom, t0, vol) in enumerate(sorted(sonidos, key=lambda x: x[1])):
    audios.append(f'<audio id="sfx{k}" class="clip" src="assets/sonidos/{nom}.wav" data-start="{t0}" '
                  f'data-duration="{DUR_SFX[nom]}" data-track-index="{20 + k}" data-volume="{vol}"></audio>')

tpl = (AQUI / "plantilla.tpl").read_text()
out = (tpl.replace("{{TOTAL}}", str(TOTAL)).replace("{{FIN_TOMAS}}", str(FIN_TOMAS)).replace("{{CIERRE}}", str(CIERRE))
       .replace("{{T2A}}", str(round(T2 - 0.6, 3))).replace("{{JINETE_VB}}", vb_j).replace("{{JINETE}}", jin)
       .replace("{{HERR_VB}}", vb_h).replace("{{HERR}}", herr).replace("{{SOMB_VB}}", vb_s).replace("{{SOMB}}", somb)
       .replace("{{ELEMENTOS}}", "\n      ".join(el)).replace("{{AUDIOS}}", "\n      ".join(audios))
       .replace("{{ANIMACIONES}}", "\n      ".join(an)))
(AQUI / "index.html").write_text(out)
print("ok", FIN_TOMAS, CIERRE, len(sonidos), "sonidos")
