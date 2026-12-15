# Genera index.html de la prueba de motion de La Plena (9:16, 7 s) con las siluetas de marca/graficos.
import re, pathlib
G = pathlib.Path(__file__).resolve().parents[3] / "marca" / "graficos"
def interior(n):
    s = (G / n).read_text()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    body = s[s.index('>') + 1:s.rindex('</svg>')]
    return vb, body
SON = [  # (id, archivo, inicio, duración, volumen)
    ("s1", "golpe", 0.20, 0.5, 1.0), ("s2", "golpe", 0.55, 0.5, 1.0), ("s3", "campana", 0.90, 1.2, 0.8),
    ("s4", "riser", 0.55, 1.4, 0.5), ("s5", "galope", 1.75, 1.8, 1.0), ("s6", "whoosh", 2.15, 0.7, 0.9),
    ("s7", "golpe", 3.00, 0.5, 1.0), ("s8", "clang", 3.68, 1.6, 0.8), ("s9", "click", 3.95, 0.06, 1.0),
    ("s10", "whoosh", 4.45, 0.7, 0.8), ("s11", "golpe", 4.80, 0.5, 1.0), ("s12", "click", 5.25, 0.06, 1.0),
    ("s13", "click", 5.45, 0.06, 1.0), ("s14", "click", 5.70, 0.06, 1.0), ("s15", "whoosh", 5.95, 0.7, 0.9),
    ("s16", "campana", 6.25, 0.75, 0.7),
]
audios = "\n".join(
    f'      <audio id="{i}" class="clip" src="assets/sonidos/{f}.wav" data-start="{a}" data-duration="{d}" data-track-index="{10+k}" data-volume="{v}"></audio>'
    for k, (i, f, a, d, v) in enumerate(SON))
tpl = pathlib.Path(__file__).with_name("plantilla.tpl").read_text()
for n, k in [("jinete.svg", "JINETE"), ("sombrero.svg", "SOMBRERO"), ("herradura.svg", "HERRADURA")]:
    vb, body = interior(n)
    if k == "HERRADURA": body = body.replace("#FFF2D0", "#F8BD66")  # herradura dorada
    tpl = tpl.replace("{{%s_VB}}" % k, vb).replace("{{%s}}" % k, body)
pathlib.Path(__file__).with_name("index.html").write_text(tpl.replace("{{AUDIOS}}", audios))
