#!/usr/bin/env python3
"""Sonidos navideños propios de DH, sintetizados por código (gratis, sin IA).

Uso:  python3 -I navidad.py   -> crea marca/sonidos/navidad/*.wav (48 kHz estéreo, pico -1 dB)
"""
import wave
from pathlib import Path

import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent / "navidad"
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(SR * d)) / SR


def campana(f0, d=1.4, brillo=1.0):
    """Campanita de esfera: parciales inarmónicos con caída exponencial."""
    x = t(d)
    s = np.zeros_like(x)
    for mult, amp, caida in ((1, 1, 2.2), (2.76, 0.55 * brillo, 3.5), (5.4, 0.3 * brillo, 6), (8.93, 0.15 * brillo, 9)):
        s += amp * np.sin(2 * np.pi * f0 * mult * x) * np.exp(-caida * x)
    ataque = np.minimum(1, x / 0.003)
    return s * ataque


def cascabeles(d=1.0, golpes=3):
    """Cascabeles de trineo: ráfagas de tintineos metálicos agudos."""
    x = t(d)
    s = np.zeros_like(x)
    for g in range(golpes):
        t0 = g * d / (golpes + 0.6)
        for _ in range(26):
            ti = t0 + abs(rng.normal(0, 0.035))
            f = rng.uniform(3800, 7600)
            i0 = int(ti * SR)
            n = int(0.09 * SR)
            if i0 + n > len(s):
                continue
            tt = np.arange(n) / SR
            s[i0:i0 + n] += rng.uniform(0.3, 1) * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 55)
    return s


def brillo(d=0.75):
    """Destello: arpegio ascendente rápido de tonos agudos tipo celesta."""
    x = t(d)
    s = np.zeros_like(x)
    notas = [1568, 1976, 2349, 3136, 3951]
    for k, f in enumerate(notas):
        i0 = int(k * 0.055 * SR)
        tt = x[: len(x) - i0]
        s[i0:] += (0.9 - k * 0.1) * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 7)
    return s


def latido(d=0.6):
    """Latido de corazón (lub-dub) grave y suave."""
    x = t(d)
    s = np.zeros_like(x)
    for t0, amp in ((0.0, 1.0), (0.2, 0.75)):
        tt = x - t0
        m = tt >= 0
        env = np.where(m, np.exp(-np.clip(tt, 0, None) * 22) * np.minimum(1, np.clip(tt, 0, None) / 0.004), 0)
        s += amp * env * np.sin(2 * np.pi * (58 + 40 * np.exp(-np.clip(tt, 0, None) * 30)) * np.clip(tt, 0, None))
    return s


def nieve(d=0.55):
    """Soplo de nieve: ruido suave filtrado que sube y se apaga (personajes que asoman)."""
    x = t(d)
    ruido = rng.normal(0, 1, len(x))
    # filtro pasabanda simple por promedio móvil (suave, sin graves)
    suave = np.convolve(ruido, np.ones(12) / 12, "same") - np.convolve(ruido, np.ones(90) / 90, "same")
    env = np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2
    return suave * env + 0.25 * brillo(d)[: len(x)] * np.exp(-x * 4)


def guardar(nombre, s):
    s = s / (np.abs(s).max() + 1e-9) * 10 ** (-1 / 20)
    fade = int(0.01 * SR)
    s[-fade:] *= np.linspace(1, 0, fade)
    est = np.stack([s, s], axis=1)
    data = (est * 32767).astype(np.int16)
    OUT.mkdir(exist_ok=True)
    with wave.open(str(OUT / f"{nombre}.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


guardar("campanita-1", campana(1318.5))   # mi
guardar("campanita-2", campana(1568.0))   # sol
guardar("campanita-3", campana(2093.0))   # do
guardar("cascabeles", cascabeles())
guardar("brillo", brillo())
guardar("latido", latido())
guardar("nieve", nieve())
print("ok", sorted(p.name for p in OUT.glob("*.wav")))
