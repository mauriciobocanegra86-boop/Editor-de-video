#!/usr/bin/env python3
"""Genera index.html del primer video de DH a partir de las transcripciones corregidas.
La composición se edita en plantilla.tpl; index.html es el resultado.

Uso: python3 -I generar.py   (desde esta carpeta)
Las palabras y sus tiempos salen de Parakeet; las correcciones están en PALABRAS.
"""
import html, json

# ---------- Clips (en orden) y cuánto de cada uno se usa ----------
CLIPS = [
    ("c1", "assets/clips/1_inicio_hook.mp4", 6.38),
    ("c2", "assets/clips/2_recorrido.mp4", 17.5),
    ("c3", "assets/clips/3_zonas_comunes.mp4", 8.4),
    ("c4", "assets/clips/4_ubicacion.mp4", 9.98),
    ("c5", "assets/clips/5_cierre_cta.mp4", 5.24),
]
CIERRE = 3.0  # placa final roja
INICIO = {}
t = 0.0
for cid, _, dur in CLIPS:
    INICIO[cid] = round(t, 3)
    t += dur
FIN_CLIPS = round(t, 3)
TOTAL = round(FIN_CLIPS + CIERRE, 3)

# ---------- Subtítulos (texto corregido, tiempos de Parakeet relativos a cada clip) ----------
# Cada grupo es una línea de subtítulo; cada palabra: (texto, inicio, fin).
SUBS = {
    "c1": [
        [("Mira", 4.32, 4.72), ("este.", 4.72, 5.60)],
    ],
    "c2": [
        [("En", 0.00, 0.08), ("Ciudad", 0.08, 0.48), ("La Salle", 0.56, 1.12)],
        [("tenemos", 1.28, 1.60), ("este", 1.60, 1.84), ("hermoso", 1.84, 2.24)],
        [("apartamento", 2.24, 2.88), ("de", 2.88, 3.04), ("41", 3.04, 3.60)],
        [("metros", 3.60, 3.92), ("cuadrados", 3.92, 4.40)],
        [("que", 4.48, 4.64), ("cuenta", 4.64, 5.12), ("con", 5.12, 5.44)],
        [("dos", 5.60, 5.92), ("habitaciones,", 5.92, 7.36)],
        [("baño", 7.36, 7.92), ("completo,", 7.92, 8.80)],
        [("cocina", 8.80, 9.44), ("moderna", 9.44, 9.84)],
        [("y", 10.08, 10.24), ("además", 10.24, 10.72)],
        [("zona", 10.72, 11.12), ("de", 11.12, 11.20), ("lavado", 11.20, 11.52)],
        [("independiente.", 11.68, 12.48)],
        [("Lo", 12.56, 12.72), ("mejor:", 12.72, 12.88)],
        # "se te entrega encortinado" lo muestra la píldora roja, sin subtítulo duplicado.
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

# ---------- Etiquetas de ambiente del recorrido (clip 2) ----------
ICONOS = {
    "cama": '<path d="M8 44V20"/><path d="M8 34h48v10"/><path d="M56 44v-6"/><path d="M14 34v-7a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v7"/><path d="M30 34v-5a3 3 0 0 1 3-3h18a5 5 0 0 1 5 5v3"/>',
    "ducha": '<path d="M14 54V14a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v2"/><path d="M22 20h16"/><path d="M26 26v4M30 26v6M34 26v4M28 34v4M32 34v4"/><path d="M8 54h48"/>',
    "cocina": '<rect x="10" y="14" width="44" height="40" rx="3"/><path d="M10 24h44"/><circle cx="20" cy="19" r="1.5"/><circle cx="28" cy="19" r="1.5"/><circle cx="36" cy="19" r="1.5"/><rect x="18" y="31" width="28" height="16" rx="2"/>',
    "lavadora": '<rect x="12" y="8" width="40" height="48" rx="4"/><path d="M12 18h40"/><circle cx="20" cy="13" r="1.5"/><circle cx="32" cy="37" r="11"/><path d="M25 39c4-3 10 1 14-2"/>',
}
AMBIENTES = [  # (inicio, fin, ícono, texto, subtexto) — relativo al clip 2
    (5.60, 7.36, "cama", "2 habitaciones", ""),
    (7.36, 8.80, "ducha", "Baño completo", ""),
    (8.80, 10.30, "cocina", "Cocina moderna", ""),
    (10.72, 12.90, "lavadora", "Zona de lavado", "independiente"),
]

# ---------- Listas (clips 3 y 4): encabezado + ítems que aparecen cuando se dicen ----------
CHECK = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#C62026"/><path d="M19 33l9 9 17-19" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PIN = '<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#C62026"/><path d="M32 50S20 37 20 28a12 12 0 0 1 24 0c0 9-12 22-12 22z" fill="#fff"/><circle cx="32" cy="28" r="4.5" fill="#C62026"/></svg>'
LISTAS = {
    "c3": ("Zonas comunes", 0.64, CHECK, [
        (1.76, "Zona de juegos"), (2.96, "Gimnasio"), (3.84, "Coworking"), (5.68, "2 ascensores por torre")]),
    "c4": ("Ubicación", 0.32, PIN, [
        (1.92, "Carrera 9ª"), (3.04, "Calle 170"), (5.20, "Colegios y universidades"), (7.76, "PriceSmart y Éxito")]),
}

e = html.escape


def r(x):
    return round(x, 3)


def bloque_subtitulos():
    out, js = [], []
    n = 0
    for cid, grupos in SUBS.items():
        base = INICIO[cid]
        for gi, g in enumerate(grupos):
            n += 1
            ini = base + g[0][1]
            sig = base + grupos[gi + 1][0][1] if gi + 1 < len(grupos) else base + g[-1][2] + 0.5
            fin = min(sig, base + g[-1][2] + 0.6)
            gid = f"sub{n}"
            ws = "".join(f'<div class="w"><i></i><span>{e(w[0])}</span></div>' for w in g)
            out.append(f'      <div id="{gid}" class="clip sub" data-start="{r(ini)}" data-duration="{r(fin - ini)}" data-track-index="5" data-track-kind="captions">{ws}</div>')
            js.append(f'      subtitulo("#{gid}", {json.dumps([[r(base + w[1]), r(base + w[2])] for w in g])});')
    return "\n".join(out), "\n".join(js)


def bloque_ambientes():
    out, js = [], []
    base = INICIO["c2"]
    for k, (a, b, ic, txt, sub) in enumerate(AMBIENTES, 1):
        small = f"<small>{e(sub)}</small>" if sub else ""
        out.append(
            f'      <div id="amb{k}" class="clip amb" data-start="{r(base + a)}" data-duration="{r(b - a)}" data-track-index="6" data-track-kind="graphics">'
            f'<div class="amb-punto"></div><div class="amb-linea"></div>'
            f'<svg viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{ICONOS[ic]}</svg>'
            f'<div class="amb-txt">{e(txt)}{small}</div></div>')
        js.append(f'      ambiente("#amb{k}", {r(base + a + 0.05)});')
    return "\n".join(out), "\n".join(js)


def bloque_listas():
    out, js = [], []
    for cid, (titulo, t_tit, icono, items) in LISTAS.items():
        base, dur = INICIO[cid], dict((c, d) for c, _, d in CLIPS)[cid]
        lid = f"lista-{cid}"
        filas = "".join(f'<div class="item" id="{lid}-{k}">{icono}<span>{e(txt)}</span></div>' for k, (_, txt) in enumerate(items, 1))
        out.append(
            f'      <div id="{lid}" class="clip lista" data-start="{r(base)}" data-duration="{r(dur)}" data-track-index="6" data-track-kind="graphics">'
            f'<div class="l-tit"><span>{e(titulo)}</span></div>{filas}</div>')
        js.append(f'      tl.fromTo("#{lid} .l-tit", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.4, ease: "expo.out" }}, {r(base + t_tit)});')
        js.append(f'      tl.fromTo("#{lid} .l-tit span", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease }}, {r(base + t_tit + 0.15)});')
        for k, (ti, _) in enumerate(items, 1):
            js.append(f'      tl.fromTo("#{lid}-{k}", {{ x: -50, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "back.out(1.6)" }}, {r(base + ti)});')
            js.append(f'      tl.fromTo("#{lid}-{k} svg", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {r(base + ti + 0.05)});')
    return "\n".join(out), "\n".join(js)


def videos():
    out = []
    for k, (cid, src, dur) in enumerate(CLIPS):
        out.append(f'      <video id="{cid}" class="clip toma" src="{src}" data-has-audio="true" playsinline data-start="{INICIO[cid]}" data-duration="{dur}" data-track-index="{k % 2}"></video>')
    return "\n".join(out)


subs_html, subs_js = bloque_subtitulos()
amb_html, amb_js = bloque_ambientes()
lis_html, lis_js = bloque_listas()
c2 = INICIO["c2"]
cortes = json.dumps([[f"#{cid}", INICIO[cid]] for cid, _, _ in CLIPS[1:]])

plantilla = open("plantilla.tpl", encoding="utf-8").read()
salida = (plantilla
          .replace("{{TOTAL}}", str(TOTAL))
          .replace("{{FIN_CLIPS}}", str(FIN_CLIPS))
          .replace("{{CIERRE}}", str(CIERRE))
          .replace("{{VIDEOS}}", videos())
          .replace("{{SUBS}}", subs_html)
          .replace("{{AMBIENTES}}", amb_html)
          .replace("{{LISTAS}}", lis_html)
          .replace("{{SUBS_JS}}", subs_js)
          .replace("{{AMB_JS}}", amb_js)
          .replace("{{LISTAS_JS}}", lis_js)
          .replace("{{CORTES}}", cortes)
          .replace("{{C2_SALLE}}", str(r(c2 + 0.08)))
          .replace("{{C2_SALLE_DUR}}", str(r(2.9)))
          .replace("{{C2_M2}}", str(r(c2 + 3.04)))
          .replace("{{C2_M2_DUR}}", str(r(5.5 - 3.04)))
          .replace("{{C2_CORT}}", str(r(c2 + 13.2)))
          .replace("{{C2_CORT_DUR}}", str(r(17.5 - 13.2))))
assert "{{" not in salida, "quedó un marcador sin reemplazar"
open("index.html", "w", encoding="utf-8").write(salida)
print(f"index.html generado: {TOTAL} s (clips hasta {FIN_CLIPS} s + cierre {CIERRE} s)")
print("inicios:", INICIO)
