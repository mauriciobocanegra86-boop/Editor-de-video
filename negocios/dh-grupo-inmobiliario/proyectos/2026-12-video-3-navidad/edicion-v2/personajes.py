# Personajes navideños animados (Papá Noel y muñeco de nieve) para el video 3 de DH, versión 2.
# Lo ejecuta generar.py con exec(): usa el, an, A, INI, TOTAL, ROJO, ROJO_OSC, F_TIT de ese archivo.
# Dibujo vectorial propio (SVG con degradados para dar volumen) y animación GSAP:
# entrada desde un montículo de nieve con desenfoque de movimiento, respiración, balanceo 3D, parpadeo y gestos.

PJ_CSS = f'''
      /* Personajes */
      .pj {{ position: absolute; z-index: 34; width: 430px; height: 520px; perspective: 900px; }}
      .pj.der {{ left: 650px; top: 1400px; }}
      .pj.izq {{ left: 0px; top: 1400px; }}
      .pj-in {{ position: absolute; left: 0; top: 0; width: 430px; height: 520px; transform-style: preserve-3d; transform-origin: 50% 100%; }}
      .pj-in > svg {{ position: absolute; left: 15px; top: 0; width: 400px; height: 520px; overflow: visible;
        filter: drop-shadow(0 0 2px rgba(255,236,214,0.7)) drop-shadow(0 22px 26px rgba(0,0,0,0.5)); }}
      .monticulo {{ position: absolute; left: -70px; bottom: -40px; width: 570px; height: 170px; z-index: 2; }}
      .monticulo svg {{ width: 100%; height: 100%; display: block; filter: drop-shadow(0 -6px 14px rgba(0,0,0,0.25)); }}
      .pj-brillo {{ position: absolute; display: block; z-index: 3; filter: drop-shadow(0 0 8px rgba(255,255,255,0.95)); }}
      .pj-brillo svg {{ width: 100%; height: 100%; display: block; }}
'''

ESTRELLITA = ('<svg viewBox="0 0 40 40"><path d="M20 0 C22 14 26 18 40 20 C26 22 22 26 20 40 C18 26 14 22 0 20 '
              'C14 18 18 14 20 0 Z" fill="#fff"/></svg>')


def monticulo(p):
    return (f'<div class="monticulo"><svg viewBox="0 0 570 170"><defs><linearGradient id="{p}-gm" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#e8eef4"/><stop offset="1" stop-color="#b9c7d4"/></linearGradient></defs>'
            f'<path d="M0 170 L0 96 C40 60 90 58 140 70 C190 36 260 30 320 56 C370 34 450 38 500 66 C530 74 556 84 570 96 L570 170 Z" fill="url(#{p}-gm)"/>'
            f'<path d="M30 88 C80 66 120 70 150 80 M330 66 C380 50 440 52 490 74" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.9"/>'
            f'</svg></div>')


def santa(p, prop=""):
    """Papá Noel de medio cuerpo. Grupos animables: -cuerpo, -cabeza, -gesto, -ojoI, -ojoD, -brazoI, -brazoD, -pompon."""
    piel = f"url(#{p}-gp)"
    return f'''<svg viewBox="0 0 400 520"><defs>
<radialGradient id="{p}-gc" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ef5157"/><stop offset="0.45" stop-color="{ROJO}"/><stop offset="1" stop-color="#5e0c0f"/></radialGradient>
<radialGradient id="{p}-gp" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="#ffe2cf"/><stop offset="0.7" stop-color="#f4b896"/><stop offset="1" stop-color="#d98d6b"/></radialGradient>
<radialGradient id="{p}-gb" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#eef1f4"/><stop offset="1" stop-color="#bfc8d1"/></radialGradient>
<radialGradient id="{p}-gn" cx="0.35" cy="0.3" r="0.7"><stop offset="0" stop-color="#ffc9b4"/><stop offset="1" stop-color="#e0806a"/></radialGradient>
<linearGradient id="{p}-gg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a4a4a"/><stop offset="1" stop-color="#111"/></linearGradient>
</defs>
<g id="{p}-cuerpo">
 <ellipse cx="200" cy="560" rx="178" ry="190" fill="url(#{p}-gc)"/>
 <rect x="178" y="380" width="44" height="160" rx="22" fill="url(#{p}-gb)"/>
 <circle cx="200" cy="452" r="7" fill="#1d1d1d"/><circle cx="200" cy="500" r="7" fill="#1d1d1d"/>
 <g id="{p}-brazoI"><rect x="44" y="300" width="58" height="140" rx="29" fill="url(#{p}-gc)"/>
  <ellipse cx="73" cy="304" rx="36" ry="18" fill="url(#{p}-gb)"/><circle cx="73" cy="276" r="27" fill="url(#{p}-gg)"/></g>
 <g id="{p}-brazoD"><rect x="298" y="300" width="58" height="140" rx="29" fill="url(#{p}-gc)"/>
  <ellipse cx="327" cy="304" rx="36" ry="18" fill="url(#{p}-gb)"/><circle cx="327" cy="276" r="27" fill="url(#{p}-gg)"/></g>
 <g id="{p}-cabeza"><g id="{p}-gesto">
  <path d="M96 268 C86 330 120 410 200 424 C280 410 314 330 304 268 C290 300 250 312 200 312 C150 312 110 300 96 268 Z" fill="url(#{p}-gb)"/>
  <circle cx="120" cy="330" r="30" fill="url(#{p}-gb)"/><circle cx="280" cy="330" r="30" fill="url(#{p}-gb)"/>
  <circle cx="160" cy="388" r="34" fill="url(#{p}-gb)"/><circle cx="240" cy="388" r="34" fill="url(#{p}-gb)"/>
  <ellipse cx="200" cy="250" rx="80" ry="74" fill="{piel}"/>
  <circle cx="148" cy="272" r="17" fill="#ff7b7b" opacity="0.45"/><circle cx="252" cy="272" r="17" fill="#ff7b7b" opacity="0.45"/>
  <g id="{p}-ojoI"><ellipse cx="172" cy="242" rx="9" ry="12" fill="#2a1712"/><circle cx="175" cy="238" r="3.2" fill="#fff"/></g>
  <g id="{p}-ojoD"><ellipse cx="228" cy="242" rx="9" ry="12" fill="#2a1712"/><circle cx="231" cy="238" r="3.2" fill="#fff"/></g>
  <path d="M152 222 C162 210 182 210 190 220" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M210 220 C218 210 238 210 248 222" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M182 312 C190 328 210 328 218 312 Z" fill="#7a2418"/>
  <path d="M200 296 C186 280 150 284 136 306 C160 300 176 312 200 304 C224 312 240 300 264 306 C250 284 214 280 200 296 Z" fill="url(#{p}-gb)"/>
  <circle cx="200" cy="272" r="16" fill="url(#{p}-gn)"/>
  <path d="M128 200 C134 110 200 70 262 88 C318 104 344 160 352 222 C330 214 304 206 282 202 Z" fill="url(#{p}-gc)"/>
  <rect x="110" y="186" width="180" height="44" rx="22" fill="url(#{p}-gb)"/>
  <g id="{p}-pompon"><circle cx="352" cy="226" r="26" fill="url(#{p}-gb)"/></g>
 </g></g>
 {prop}
</g></svg>'''


def muneco(p):
    """Muñeco de nieve. Grupos animables: -cuerpo, -cabeza, -pupilas, -ojos, -brazoI, -brazoD, -bufanda."""
    nieve = f"url(#{p}-gn)"
    return f'''<svg viewBox="0 0 400 520"><defs>
<radialGradient id="{p}-gn" cx="0.38" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.6" stop-color="#eef3f8"/><stop offset="1" stop-color="#a9bccd"/></radialGradient>
<linearGradient id="{p}-gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0383e"/><stop offset="1" stop-color="{ROJO_OSC}"/></linearGradient>
<linearGradient id="{p}-gz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffa64d"/><stop offset="1" stop-color="#e86a12"/></linearGradient>
<linearGradient id="{p}-gh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3a3a"/><stop offset="0.4" stop-color="#1b1b1b"/><stop offset="1" stop-color="#050505"/></linearGradient>
</defs>
<g id="{p}-cuerpo">
 <g id="{p}-brazoI"><path d="M110 350 L30 280 M58 304 L34 316 M46 293 L40 262" stroke="#6b4426" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
 <g id="{p}-brazoD"><path d="M290 350 L370 280 M342 304 L366 316 M354 293 L360 262" stroke="#6b4426" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
 <circle cx="200" cy="600" r="175" fill="{nieve}"/>
 <circle cx="200" cy="370" r="112" fill="{nieve}"/>
 <circle cx="200" cy="350" r="9" fill="#1c1c1c"/><circle cx="200" cy="392" r="9" fill="#1c1c1c"/><circle cx="200" cy="436" r="9" fill="#1c1c1c"/>
 <g id="{p}-cabeza">
  <circle cx="200" cy="196" r="86" fill="{nieve}"/>
  <circle cx="150" cy="222" r="15" fill="#ff8a8a" opacity="0.4"/><circle cx="250" cy="222" r="15" fill="#ff8a8a" opacity="0.4"/>
  <g id="{p}-ojos"><circle cx="172" cy="180" r="11" fill="#1c1c1c"/><circle cx="228" cy="180" r="11" fill="#1c1c1c"/>
   <g id="{p}-pupilas"><circle cx="175" cy="176" r="3.5" fill="#fff"/><circle cx="231" cy="176" r="3.5" fill="#fff"/></g></g>
  <path d="M198 196 C216 192 262 204 286 214 C262 220 218 218 198 212 Z" fill="url(#{p}-gz)"/>
  <circle cx="166" cy="236" r="5" fill="#1c1c1c"/><circle cx="182" cy="246" r="5" fill="#1c1c1c"/><circle cx="200" cy="249" r="5" fill="#1c1c1c"/>
  <circle cx="218" cy="246" r="5" fill="#1c1c1c"/><circle cx="234" cy="236" r="5" fill="#1c1c1c"/>
  <rect x="112" y="112" width="176" height="20" rx="10" fill="url(#{p}-gh)"/>
  <rect x="144" y="28" width="112" height="92" rx="10" fill="url(#{p}-gh)"/>
  <rect x="144" y="92" width="112" height="18" fill="{ROJO}"/>
  <circle cx="236" cy="96" r="8" fill="#2f7d3a"/><circle cx="246" cy="104" r="6" fill="#e0383e"/>
 </g>
 <g id="{p}-bufanda"><path d="M232 280 C244 320 246 360 236 404 L272 410 C282 364 276 316 262 278 Z" fill="url(#{p}-gs)"/>
  <path d="M238 380 L272 384 M240 350 L270 352" stroke="#fff" stroke-width="6"/></g>
 <path d="M112 270 C150 296 250 296 288 270 L290 300 C250 324 150 324 110 300 Z" fill="url(#{p}-gs)"/>
 <path d="M140 296 L146 284 M200 306 L200 292 M260 296 L254 284" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
</g></svg>'''


def pj_destellos(p, n, ancho, alto, dx=0, dy=0):
    out = []
    for i in range(n):
        x, y, s = dx + azar() * ancho, dy + azar() * alto, 16 + azar() * 20
        out.append(f'<span class="pj-brillo {p}-b" style="left:{x:.0f}px;top:{y:.0f}px;width:{s:.0f}px;height:{s:.0f}px">{ESTRELLITA}</span>')
    return "".join(out)


def personaje(p, tipo, lado, t0, t1, prop="", extra="", encima=""):
    """Agrega el personaje como clip y le da entrada, vida (respira, se balancea, parpadea) y salida."""
    svg = santa(p, prop) if tipo == "santa" else muneco(p)
    el.append(f'<div id="{p}" class="pj {lado} clip" data-start="{t0}" data-duration="{round(t1 - t0, 3)}" data-track-index="34">'
              f'<div class="pj-in" id="{p}-in">{svg}{encima}</div>{monticulo(p)}{extra}</div>')
    dur = t1 - t0
    sx = 1 if lado == "der" else -1
    # entrada: sube desde detrás del montículo con desenfoque de movimiento y un leve aplastamiento al llegar
    an.append(f'tl.fromTo("#{p}-in", {{ y: 430, rotationY: {-35 * sx}, rotation: {8 * sx}, filter: "blur(10px)" }}, '
              f'{{ y: 0, rotationY: 0, rotation: 0, filter: "blur(0px)", duration: 0.75, ease: "back.out(1.3)" }}, {t0});')
    an.append(f'tl.fromTo("#{p}-in", {{ scaleY: 0.86, scaleX: 1.1 }}, {{ scaleY: 1, scaleX: 1, duration: 0.6, ease: "elastic.out(1,0.45)", immediateRender: false }}, {round(t0 + 0.45, 3)});')
    an.append(f'tl.fromTo("#{p} .monticulo", {{ y: 160 }}, {{ y: 0, duration: 0.5, ease: "power3.out" }}, {t0});')
    # vida: respiración, balanceo en profundidad, cabeza que acompaña
    r = max(1, int((dur - 0.8) / 1.3))
    an.append(f'tl.fromTo("#{p}-cuerpo", {{ scaleY: 1, scaleX: 1 }}, {{ scaleY: 1.025, scaleX: 0.99, duration: 1.3, yoyo: true, repeat: {r}, '
              f'ease: "sine.inOut", svgOrigin: "200 520" }}, {round(t0 + 0.7, 3)});')
    r = max(1, int((dur - 0.8) / 1.9))
    an.append(f'tl.fromTo("#{p}-in", {{ rotationY: 0 }}, {{ rotationY: {12 * sx}, duration: 1.9, yoyo: true, repeat: {r}, ease: "sine.inOut", immediateRender: false }}, {round(t0 + 0.75, 3)});')
    r = max(1, int((dur - 0.8) / 1.6))
    an.append(f'tl.fromTo("#{p}-cabeza", {{ rotation: -3 }}, {{ rotation: 3, duration: 1.6, yoyo: true, repeat: {r}, ease: "sine.inOut", svgOrigin: "200 300" }}, {round(t0 + 0.5, 3)});')
    # parpadeos
    ojos = f"#{p}-ojoI, #{p}-ojoD" if tipo == "santa" else f"#{p}-ojos"
    tb = t0 + 1.1
    while tb < t1 - 0.5:
        an.append(f'tl.to("{ojos}", {{ scaleY: 0.1, duration: 0.07, yoyo: true, repeat: 1, ease: "power1.inOut", transformOrigin: "50% 50%" }}, {round(tb, 3)});')
        tb += 2.3
    if tipo == "santa":
        r = max(1, int((dur - 0.6) / 0.55))
        an.append(f'tl.fromTo("#{p}-pompon", {{ y: -4 }}, {{ y: 5, duration: 0.55, yoyo: true, repeat: {r}, ease: "sine.inOut" }}, {round(t0 + 0.6, 3)});')
    else:
        r = max(1, int((dur - 0.6) / 0.45))
        an.append(f'tl.fromTo("#{p}-bufanda", {{ rotation: -6 }}, {{ rotation: 8, duration: 0.45, yoyo: true, repeat: {r}, ease: "sine.inOut", svgOrigin: "250 280" }}, {round(t0 + 0.4, 3)});')
    # brazos en reposo (bajados, fuera de cuadro)
    if tipo == "santa":
        an.append(f'tl.set("#{p}-brazoI", {{ rotation: -150, svgOrigin: "73 430" }}, {t0});')
        an.append(f'tl.set("#{p}-brazoD", {{ rotation: 150, svgOrigin: "327 430" }}, {t0});')
    else:
        an.append(f'tl.set("#{p}-brazoI", {{ rotation: 0, svgOrigin: "110 350" }}, {t0});')
        an.append(f'tl.set("#{p}-brazoD", {{ rotation: 0, svgOrigin: "290 350" }}, {t0});')
    # salida
    if t1 < TOTAL - 0.01:
        an.append(f'tl.to("#{p}-in", {{ y: 460, rotation: {6 * sx}, filter: "blur(8px)", duration: 0.45, ease: "power3.in" }}, {round(t1 - 0.45, 3)});')
        an.append(f'tl.to("#{p} .monticulo", {{ y: 170, duration: 0.4, ease: "power3.in" }}, {round(t1 - 0.4, 3)});')


def saludo(p, brazo, origen, t0, t1, arriba, lado_a, lado_b):
    """Levanta el brazo y saluda moviendo la mano hasta t1; luego lo baja."""
    an.append(f'tl.to("#{p}-{brazo}", {{ rotation: {arriba}, duration: 0.35, ease: "back.out(1.6)", svgOrigin: "{origen}" }}, {round(t0, 3)});')
    n = max(1, int((t1 - t0 - 0.35) / 0.32))
    an.append(f'tl.fromTo("#{p}-{brazo}", {{ rotation: {lado_a} }}, {{ rotation: {lado_b}, duration: 0.32, yoyo: true, repeat: {n}, '
              f'ease: "sine.inOut", svgOrigin: "{origen}", immediateRender: false }}, {round(t0 + 0.35, 3)});')


def brazo_a(p, brazo, origen, t, rot, dur=0.35, ease="back.out(1.6)"):
    an.append(f'tl.to("#{p}-{brazo}", {{ rotation: {rot}, duration: {dur}, ease: "{ease}", svgOrigin: "{origen}" }}, {round(t, 3)});')


SD, SI = "327 430", "73 430"    # hombros de Papá Noel (derecho, izquierdo)
MD, MI = "290 350", "110 350"   # hombros del muñeco

# ---------- 1 · c1 "Hoy queremos decirte algo muy importante… ¡Gracias!": Papá Noel saluda y guiña ----------
p = "pj1"
t0, t1 = A("c1", 0.35), INI["c2"] + 0.05
personaje(p, "santa", "der", t0, t1)
saludo(p, "brazoD", SD, A("c1", 0.75), A("c1", 2.3), 15, 25, -5)
brazo_a(p, "brazoD", SD, A("c1", 2.6), 10)
brazo_a(p, "brazoI", SI, A("c1", 2.6), -18)
an.append(f'tl.to("#{p}-ojoD", {{ scaleY: 0.12, duration: 0.12, yoyo: true, repeat: 1, repeatDelay: 0.25, transformOrigin: "50% 50%" }}, {A("c1", 2.75)});')
an.append(f'tl.to("#{p}-gesto", {{ rotation: 8, y: 10, duration: 0.3, yoyo: true, repeat: 1, ease: "sine.inOut", svgOrigin: "200 300" }}, {A("c1", 2.65)});')

# ---------- 2 · c2 "acompañarte… invertir en tu futuro": el muñeco llega, saluda y mira la casa ----------
p = "pj2"
t0, t1 = A("c2", 2.55), A("c2", 6.18) + 0.05
personaje(p, "muneco", "izq", t0, t1)
saludo(p, "brazoI", MI, A("c2", 2.95), A("c2", 4.3), 20, 34, 4)
brazo_a(p, "brazoI", MI, A("c2", 4.35), 0, 0.3, "power2.out")
# al aparecer la casa arriba: levanta la mirada y la señala
an.append(f'tl.to("#{p}-pupilas", {{ y: -5, x: 4, duration: 0.3 }}, {A("c2", 4.55)});')
an.append(f'tl.to("#{p}-cabeza", {{ y: -6, duration: 0.35, ease: "power2.out" }}, {A("c2", 4.55)});')
brazo_a(p, "brazoD", MD, A("c2", 4.65), -55, 0.45)

# ---------- 3 · c3 "trabajamos cada día con compromiso, dedicación y responsabilidad": lista con chulos ----------
p = "pj3"
t0, t1 = A("c3", 4.85), A("c3", 9.7)
CHK = [6.8, 7.52, 8.48]
lineas = "".join(f'<rect x="20" y="{44 + i * 46}" width="26" height="26" rx="5" fill="none" stroke="#8a8a8a" stroke-width="4"/>'
                 f'<rect x="58" y="{52 + i * 46}" width="{86 - i * 12}" height="9" rx="4" fill="#c9c9c9"/>'
                 f'<path id="{p}-chk{i}" d="M22 {58 + i * 46} L32 {68 + i * 46} L52 {38 + i * 46}" stroke="{ROJO}" stroke-width="7" fill="none" '
                 f'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="60" stroke-dashoffset="60"/>' for i in range(3))
tabla = (f'<g id="{p}-tabla" transform="translate(70 330) rotate(-8)">'
         f'<rect x="0" y="0" width="170" height="190" rx="12" fill="#8b5a33"/><rect x="10" y="20" width="150" height="164" rx="6" fill="#fdfcf8"/>'
         f'<rect x="55" y="-8" width="60" height="22" rx="6" fill="#9a9a9a"/>{lineas}</g>'
         f'<circle cx="62" cy="420" r="27" fill="url(#{p}-gg)"/>')
personaje(p, "santa", "der", t0, t1, prop=tabla)
an.append(f'tl.set("#{p}-brazoI", {{ rotation: -150, svgOrigin: "{SI}" }}, {t0});')
for i, rel in enumerate(CHK):
    tc = A("c3", rel)
    an.append(f'tl.to("#{p}-chk{i}", {{ strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }}, {tc});')
    an.append(f'tl.fromTo("#{p}-tabla", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.12, yoyo: true, repeat: 1, svgOrigin: "155 425", immediateRender: false }}, {tc});')
    an.append(f'tl.to("#{p}-gesto", {{ rotation: -5, duration: 0.15, yoyo: true, repeat: 1, svgOrigin: "200 300" }}, {tc});')
# al terminar la lista: puño arriba
brazo_a(p, "brazoD", SD, A("c3", 8.85), 12, 0.35)
an.append(f'tl.fromTo("#{p}-brazoD", {{ rotation: 12 }}, {{ rotation: 0, duration: 0.18, yoyo: true, repeat: 3, svgOrigin: "{SD}", immediateRender: false }}, {A("c3", 9.2)});')

# ---------- 4 · c3 "todo lo que está a nuestro alcance… de la mejor manera": el muñeco se estira hacia la estrella ----------
p = "pj4"
t0, t1 = A("c3", 9.95), A("c3", 14.77) + 0.05
personaje(p, "muneco", "izq", t0, t1, extra=pj_destellos(p, 7, 380, 260, 20, 0))
brazo_a(p, "brazoD", MD, A("c3", 11.2), -62, 0.5, "power2.out")
an.append(f'tl.to("#{p}-pupilas", {{ y: -5, x: 4, duration: 0.3 }}, {A("c3", 11.2)});')
an.append(f'tl.to("#{p}-in", {{ y: -40, duration: 0.45, ease: "power2.out" }}, {A("c3", 11.5)});')
an.append(f'tl.to("#{p}-in", {{ y: 0, duration: 0.35, ease: "bounce.out" }}, {A("c3", 12.3)});')
# "de la mejor manera": celebra con los dos brazos arriba y destellos
brazo_a(p, "brazoI", MI, A("c3", 13.95), 40, 0.35)
brazo_a(p, "brazoD", MD, A("c3", 13.95), -40, 0.35)
an.append(f'tl.fromTo("#{p}-in", {{ y: 0 }}, {{ y: -30, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {A("c3", 14.0)});')
an.append(f'tl.fromTo(".{p}-b", {{ scale: 0, opacity: 0, rotation: -40 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.3, '
          f'stagger: {{ each: 0.05, yoyo: true, repeat: 1 }}, ease: "sine.inOut" }}, {A("c3", 14.0)});')

# ---------- 5 · c4 "tu confianza… compromiso que asumimos contigo": Papá Noel ofrece un corazón; luego despide ----------
p = "pj5"
t0, t1 = A("c4", 0.45), TOTAL
corazon = (f'<div id="{p}-corazon" style="position:absolute;left:135px;top:316px;width:160px;height:160px;'
           f'filter:drop-shadow(0 0 16px rgba(255,90,90,0.55)) drop-shadow(0 12px 14px rgba(0,0,0,0.35))">'
           f'<svg viewBox="115 316 170 160" style="width:100%;height:100%;overflow:visible"><defs><radialGradient id="{p}-gk" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ff8d90"/>'
           f'<stop offset="0.35" stop-color="#e0383e"/><stop offset="1" stop-color="#6e0d11"/></radialGradient></defs>'
           f'<path d="M200 470 C150 430 120 400 120 366 C120 340 140 322 164 322 C182 322 194 332 200 346 '
           f'C206 332 218 322 236 322 C260 322 280 340 280 366 C280 400 250 430 200 470 Z" fill="url(#{p}-gk)" stroke="#fff" stroke-width="5"/>'
           f'<ellipse cx="160" cy="350" rx="16" ry="10" fill="#fff" opacity="0.7" transform="rotate(-30 160 350)"/></svg></div>')
personaje(p, "santa", "der", t0, t1, encima=corazon, extra=pj_destellos(p, 6, 300, 220, 60, 120))
brazo_a(p, "brazoI", SI, t0 + 0.3, 42, 0.45, "power2.out")
brazo_a(p, "brazoD", SD, t0 + 0.3, -42, 0.45, "power2.out")
an.append(f'tl.fromTo("#{p}-corazon", {{ scale: 0.01, rotation: -20 }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2)", transformOrigin: "50% 50%" }}, {round(t0 + 0.45, 3)});')
for rel in (0.72, 3.04):  # latidos en "confianza" y "compromiso"
    an.append(f'tl.to("#{p}-corazon", {{ scale: 1.18, duration: 0.14, yoyo: true, repeat: 3, ease: "power1.inOut", transformOrigin: "50% 50%" }}, {A("c4", rel)});')
# "contigo": lo acerca a cámara
an.append(f'tl.to("#{p}-corazon", {{ scale: 1.35, y: -30, duration: 0.4, ease: "power2.out", transformOrigin: "50% 50%" }}, {A("c4", 4.35)});')
an.append(f'tl.fromTo(".{p}-b", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, stagger: {{ each: 0.05, yoyo: true, repeat: 1 }} }}, {A("c4", 4.4)});')
# "¡Feliz Navidad!": el corazón sube y se va, y Papá Noel saluda hasta el final
an.append(f'tl.to("#{p}-corazon", {{ y: -260, scale: 0.4, opacity: 0, duration: 0.5, ease: "power2.in", transformOrigin: "50% 50%" }}, {A("c4", 5.0)});')
brazo_a(p, "brazoI", SI, A("c4", 5.05), -150, 0.4, "power2.inOut")
saludo(p, "brazoD", SD, A("c4", 5.15), TOTAL, 15, 25, -5)

# muñeco de nieve se suma a la despedida
p = "pj6"
t0, t1 = A("c4", 5.4), TOTAL
personaje(p, "muneco", "izq", t0, t1)
saludo(p, "brazoI", MI, A("c4", 5.9), TOTAL, 20, 34, 4)
