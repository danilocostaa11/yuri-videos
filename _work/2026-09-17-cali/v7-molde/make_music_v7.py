"""Trilha 10.1s estilo reel aprovado: dia leve -> bloco (riser) -> LARGOU (drop)
-> corrida -> boom no 14.79 -> outro. 100% sintetizada (numpy) = royalty-free.
Uso: python3 make_music_v7.py -> musica_cali_v7.wav
"""
import numpy as np

SR = 44100
DUR = 10.1
BPM = 110.0
BEAT = 60.0 / BPM
BAR = BEAT * 4

t = np.arange(int(SR * DUR)) / SR
stereo = np.zeros((2, len(t)))

def adsr(n, a, d, s, r, peak=1.0):
    n = int(n)
    a = min(int(a * n), n); d = min(int(d * n), n - a); r = min(int(r * n), n - a - d)
    sus = n - a - d - r
    env = np.concatenate([
        np.linspace(0, peak, max(a, 1)),
        np.linspace(peak, peak * s, max(d, 1)),
        np.full(max(sus, 1), peak * s),
        np.linspace(peak * s, 0, max(r, 1))])
    return env[:n]

def tone(freq, start, dur, vol=0.3, kind="sine", env=None):
    n = int(dur * SR)
    i0 = int(start * SR)
    i1 = min(i0 + n, len(t))
    if i0 >= len(t):
        return
    tt = np.arange(i1 - i0) / SR
    if kind == "sine":
        w = np.sin(2 * np.pi * freq * tt)
    elif kind == "stack":
        w = (np.sin(2 * np.pi * freq * tt) * 0.5
             + np.sin(2 * np.pi * freq * 2 * tt) * 0.25
             + np.sin(2 * np.pi * freq * 1.5 * tt) * 0.25)
    elif kind == "saw":
        w = (freq * tt % 1.0) * 2 - 1
        w = np.tanh(w * 2.0) * 0.6
    if env is not None:
        w = w * env(len(w))
    stereo[:, i0:i1] += vol * w

def kick(start, vol=0.9):
    n = int(0.35 * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    f = 55 + 120 * np.exp(-tt * 30)
    ph = np.cumsum(2 * np.pi * f / SR)
    stereo[:, i0:i1] += vol * np.sin(ph) * np.exp(-tt * 9)

def snare(start, vol=0.5):
    n = int(0.25 * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    rng = np.random.default_rng(int(start * 1000) + 7)
    w = (rng.standard_normal(i1 - i0) * 0.6 + np.sin(2 * np.pi * 190 * tt) * 0.4) * np.exp(-tt * 18)
    stereo[:, i0:i1] += vol * w

def hat(start, vol=0.18, open_=False):
    n = int((0.3 if open_ else 0.06) * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    rng = np.random.default_rng(int(start * 1000) + 13)
    noise = rng.standard_normal(i1 - i0)
    k = 24
    smooth = np.convolve(noise, np.ones(k) / k, mode="same")
    w = (noise - smooth) * np.exp(-tt * (8 if open_ else 60))
    stereo[:, i0:i1] += vol * w

def crash(start, vol=0.35, dur=2.5):
    n = int(dur * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    rng = np.random.default_rng(99)
    noise = rng.standard_normal(i1 - i0)
    k = 24
    smooth = np.convolve(noise, np.ones(k) / k, mode="same")
    stereo[:, i0:i1] += vol * (noise - smooth) * np.exp(-tt * 1.8)

def riser(start, dur, vol=0.4):
    n = int(dur * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    rng = np.random.default_rng(5)
    noise = rng.standard_normal(i1 - i0)
    swell = np.linspace(0.02, 1.0, i1 - i0) ** 2
    stereo[:, i0:i1] += vol * noise * swell * 0.5

def boom(start, vol=0.8):
    n = int(1.2 * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    stereo[:, i0:i1] += vol * np.sin(2 * np.pi * 48 * tt) * np.exp(-tt * 4)

ROOTS = [110.0, 87.31, 130.81, 98.0]
CHORDS = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63],
          [261.63, 329.63, 392.0], [196.0, 246.94, 293.66]]

DROP_LARGOU = 3.22   # cartela LARGOU!
HIT_1479 = 5.90      # freeze 14.79 / OURO
OUTRO = 8.60         # end card

nbars = int(np.ceil(DUR / BAR))
for b in range(nbars):
    bs = b * BAR
    if bs >= DUR:
        break
    ch = b % 4
    energy = 0.45 if bs < DROP_LARGOU else (1.0 if bs < OUTRO else 0.7)
    for f in CHORDS[ch]:
        tone(f, bs, min(BAR, DUR - bs), vol=0.10 * energy, kind="stack",
             env=lambda n: adsr(n, 0.3, 0.1, 0.7, 0.3))
    nb = 8
    for k in range(nb):
        s = bs + k * BEAT / 2
        if s < DUR:
            tone(ROOTS[ch] / 2, s, min(BEAT / 2 * 0.9, DUR - s), vol=0.22 * energy, kind="sine",
                 env=lambda n: adsr(n, 0.02, 0.05, 0.8, 0.1))
    if bs >= 1.8:
        for k in range(4):
            s = bs + k * BEAT
            if s < DUR:
                kick(s, vol=0.75 * energy)
        for k in range(8):
            s = bs + k * BEAT / 2
            if s < DUR:
                hat(s, vol=0.12 * energy)
    if bs >= DROP_LARGOU and bs < OUTRO:
        for k in (1, 3):
            s = bs + k * BEAT
            if s < DUR:
                snare(s, vol=0.45)

# marcações da narrativa
riser(1.6, 1.1, vol=0.5)        # bloco de saída -> largada
boom(DROP_LARGOU, vol=0.85)
crash(DROP_LARGOU, vol=0.35)
boom(HIT_1479, vol=0.8)         # 14.79 / OURO
crash(HIT_1479, vol=0.3, dur=2.2)
boom(OUTRO, vol=0.45)           # end card
crash(OUTRO, vol=0.18, dur=1.5)

stereo = np.tanh(stereo * 1.1)
peak = np.abs(stereo).max()
stereo = stereo / peak * 10 ** (-1.5 / 20)
# fade out final
fade = np.ones(stereo.shape[1])
n_f = int(0.35 * SR)
fade[-n_f:] = np.linspace(1, 0, n_f)
stereo *= fade

import wave
with wave.open("/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/v7-molde/musica_cali_v7.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(stereo, -1, 1).T * 32767).astype(np.int16).tobytes())
print(f"OK pico={peak:.2f} dur={DUR}s")
