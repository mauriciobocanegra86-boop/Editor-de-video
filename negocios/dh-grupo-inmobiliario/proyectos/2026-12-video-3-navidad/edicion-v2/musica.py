#!/usr/bin/env python3
"""Música navideña de fondo, compuesta por código (sin IA, sin costo).
Melodía: "Jingle Bells" (James Lord Pierpont, 1857, dominio público), arreglo propio:
celesta + campanitas de trineo + acordes suaves + bajo pizzicato.
Uso: python3 -I musica.py <duración_segundos> <salida.wav>
"""
import sys, wave
import numpy as np

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 33.0
OUT = sys.argv[2] if len(sys.argv) > 2 else "navidad.wav"
BEATS = 64 + 4  # 16 compases + final
BPM = 60 * BEATS / (DUR - 0.6)
B = 60 / BPM

N = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def hz(n, o):
    return 440 * 2 ** ((N[n] + 12 * (o + 1) - 69) / 12)

# melodía (nota, duración en tiempos); octava 5 = celesta
M1 = [("E",1),("E",1),("E",2), ("E",1),("E",1),("E",2), ("E",1),("G",1),("C",1.5),("D",0.5), ("E",4),
      ("F",1),("F",1),("F",1.5),("F",0.5), ("F",1),("E",1),("E",1),("E",0.5),("E",0.5)]
M2a = [("E",1),("D",1),("D",1),("E",1), ("D",2),("G",2)]
M2b = [("G",1),("G",1),("F",1),("D",1), ("C",4)]
MEL = M1 + M2a + M1 + M2b + [("C", 4)]
OCT = {"C": 5, "D": 5, "E": 5, "F": 5, "G": 5}
ACORDES = ["C", "C", "C", "C", "F", "C", "D7", "G7", "C", "C", "C", "C", "F", "C", "G7", "C", "C"]
AC = {"C": [("C",3),("E",3),("G",3)], "F": [("F",3),("A",3),("C",4)], "G7": [("G",2),("B",2),("D",3),("F",3)], "D7": [("D",3),("F",3),("A",3),("C",4)]}
BAJO = {"C": ("C",2), "F": ("F",2), "G7": ("G",1), "D7": ("D",2)}

total = int(SR * (DUR + 0.2))
mix = np.zeros(total)

def env(n, a=0.005, d=1.2):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    k = int(a * SR)
    e[:k] *= np.linspace(0, 1, k)
    return e

def celesta(f, dur, vol=0.22):
    n = int(SR * min(dur + 1.2, 3))
    t = np.arange(n) / SR
    s = np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*3) + 0.15*np.sin(2*np.pi*4.01*f*t)*np.exp(-t*6)
    return vol * s * env(n, 0.003, 0.55)

def pad(fs, dur, vol=0.05):
    n = int(SR * (dur + 0.4))
    t = np.arange(n) / SR
    s = sum(np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*2*f*t) + 0.12*np.sin(2*np.pi*3*f*t) for f in fs)
    e = np.minimum(1, t / 0.25) * np.clip((dur + 0.4 - t) / 0.4, 0, 1)
    return vol * s * e

def pizz(f, vol=0.28):
    n = int(SR * 0.6)
    t = np.arange(n) / SR
    s = np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*2*f*t)
    return vol * s * env(n, 0.004, 0.16)

rng = np.random.default_rng(7)
def cascabel(vol=0.05):
    n = int(SR * 0.12)
    t = np.arange(n) / SR
    ruido = rng.standard_normal(n)
    ruido = np.diff(np.concatenate([[0], ruido]))  # agudo
    tonos = sum(np.sin(2*np.pi*f*t) for f in (5200, 6900, 8100)) * 0.25
    return vol * (ruido * 0.6 + tonos) * np.exp(-t * 40)

def poner(sig, t0):
    i = int(t0 * SR)
    j = min(total, i + len(sig))
    if i < total:
        mix[i:j] += sig[:j - i]

t = 0.3
for nota, d in MEL:
    poner(celesta(hz(nota, OCT[nota] + 1 if nota != "C" or d < 4 else 6), d * B), t)
    poner(celesta(hz(nota, OCT[nota]), d * B, 0.08), t + 0.01)
    t += d * B
for c, nom in enumerate(ACORDES):
    t0 = 0.3 + c * 4 * B
    dur = 4 * B if c < len(ACORDES) - 1 else 3.0
    poner(pad([hz(*x) for x in AC[nom]], dur), t0)
    if c < len(ACORDES) - 1:
        raiz = hz(*BAJO[nom])
        poner(pizz(raiz), t0)
        poner(pizz(raiz * 1.5), t0 + 2 * B)
        for k in range(8):
            poner(cascabel(0.06 if k % 2 == 0 else 0.035), t0 + k * B / 2)

# reverberación simple (ecos difusos) y normalización
rev = np.zeros_like(mix)
for dly, g in ((0.031, 0.35), (0.047, 0.3), (0.071, 0.25), (0.113, 0.2), (0.167, 0.15), (0.229, 0.1)):
    k = int(dly * SR)
    rev[k:] += g * mix[:-k]
izq = mix + 0.5 * rev
der = mix + 0.5 * np.roll(rev, int(0.013 * SR))
st = np.stack([izq, der], 1)
fade = int(1.2 * SR)
st[-fade:] *= np.linspace(1, 0, fade)[:, None]
st /= np.max(np.abs(st)) / 0.89
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print("ok", OUT, f"{BPM:.1f} bpm", f"{len(st)/SR:.2f} s")
