#!/usr/bin/env python3
"""Prepara el pack de efectos de sonido que entregó el usuario para DH.

Uso:  python3 -I preparar_pack.py <carpeta_con_los_mp3>
Recorta cada archivo a su golpe principal, lo normaliza a -1 dB (48 kHz estéreo)
y lo guarda en marca/sonidos/pack/<nombre>.wav, con pico y duración en pack/sonidos.json.
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent / "pack"

# nombre: (parte del archivo original, segundos máx. antes del pico, segundos máx. después)
PACK = {
    "swish":         ("sword-movement-single-2", 0.35, 0.4),
    "swish-2":       ("sword-movement-single-1", 0.35, 0.4),
    "whoomp":        ("whoomp", 0.5, 0.9),
    "tela":          ("sword-swishes-with-cloth", 0.35, 0.5),
    "whoosh-suave":  ("whoosh-blow-flutter", 0.5, 0.5),
    "zoom":          ("zoom-in", 0.9, 0.5),
    "riser":         ("riser-7", 2.2, 0.35),
    "texto-1":       ("sfx-15", 0.3, 0.45),
    "texto-2":       ("sfx-27", 0.3, 0.45),
    "burbuja":       ("bubble-pop", 0.15, 0.5),
    "pop":           ("dragon-studio-pop", 0.1, 0.45),
    "whoosh-fuerte": ("whoosh-strong", 0.3, 0.3),
}


def leer(ruta):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(ruta), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def recortar(x, pre, post):
    w = int(0.01 * SR)
    m = len(x) // w
    env = np.sqrt((x[: m * w].mean(1).reshape(m, w) ** 2).mean(1)) + 1e-9
    k = int(env.argmax())
    tope = env[k] * 10 ** (-32 / 20)
    a = k
    while a > 0 and env[a - 1] > tope and (k - a) * w < pre * SR:
        a -= 1
    b = k
    while b < m - 1 and env[b + 1] > tope and (b - k) * w < post * SR:
        b += 1
    y = x[a * w:(b + 1) * w].copy()
    fi, fo = min(int(0.004 * SR), len(y) // 4), min(int(0.04 * SR), len(y) // 3)
    y[:fi] *= np.linspace(0, 1, fi)[:, None]
    y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / (np.abs(y).max() + 1e-9) * 10 ** (-1 / 20)


def main(carpeta):
    OUT.mkdir(exist_ok=True)
    archivos = sorted(Path(carpeta).glob("*.mp3"))
    info = {}
    for nombre, (clave, pre, post) in PACK.items():
        ruta = next(f for f in archivos if clave in f.name)
        y = recortar(leer(ruta), pre, post)
        with wave.open(str(OUT / f"{nombre}.wav"), "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((y * 32767).astype(np.int16).tobytes())
        info[nombre] = {"pico": round(float(np.abs(y).max(1).argmax()) / SR, 3),
                        "duracion": round(len(y) / SR, 3),
                        "origen": ruta.name.split("-", 1)[1]}
    (OUT / "sonidos.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")
    for k, v in info.items():
        print(f"{k:14s} pico {v['pico']:.3f}  dur {v['duracion']:.3f}")


main(sys.argv[1])
