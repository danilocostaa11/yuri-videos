"""Trilha inspiradora original 34.3s para o reel Cali v6 (sem locução, curta só-chegadas).
Epic build-up -> drop no 14.79 -> celebração -> outro.
100 BPM, Am-F-C-G. 100% sintetizada (numpy) = royalty-free.
Uso: python3 make_music.py  ->  musica_cali_v6.wav (44.1k stereo)
"""
import numpy as np

SR = 44100
DUR = 18.5
BPM = 100.0
BEAT = 60.0 / BPM          # 0.6s
BAR = BEAT * 4             # 2.4s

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
    elif kind == "stack":  # pad: fundamental + oitava + quinta, ataque lento
        w = (np.sin(2 * np.pi * freq * tt) * 0.5
             + np.sin(2 * np.pi * freq * 2 * tt) * 0.25
             + np.sin(2 * np.pi * freq * 1.5 * tt) * 0.25)
    elif kind == "saw":
        w = 2 * ((freq * tt) % 1.0) - 1.0
        w = np.tanh(w * 2.0) * 0.6
    if env is not None:
        w = w * env(len(w))
    stereo[:, i0:i1] += vol * w

def kick(start, vol=0.9):
    n = int(0.35 * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    f = 55 + 120 * np.exp(-tt * 30)
    ph = np.cumsum(2 * np.pi * f / SR)
    w = np.sin(ph) * np.exp(-tt * 9)
    stereo[:, i0:i1] += vol * w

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
    # highpass aproximado: noise - versão suavizada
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
    w = (noise - smooth) * np.exp(-tt * 1.8)
    stereo[:, i0:i1] += vol * w

def riser(start, dur, vol=0.4):
    n = int(dur * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    rng = np.random.default_rng(5)
    noise = rng.standard_normal(i1 - i0)
    swell = np.linspace(0.02, 1.0, i1 - i0) ** 2
    stereo[:, i0:i1] += vol * noise * swell * 0.5

def boom(start, vol=0.8):
    n = int(1.2 * SR); i0 = int(start * SR); i1 = min(i0 + n, len(t))
    tt = np.arange(i1 - i0) / SR
    w = np.sin(2 * np.pi * 48 * tt) * np.exp(-tt * 4)
    stereo[:, i0:i1] += vol * w

# Progressão: Am F C G (raízes) + tons do pad
ROOTS = [110.0, 87.31, 130.81, 98.0]          # A2 F2 C3 G2
CHORDS = [[220.0, 261.63, 329.63],            # Am
          [174.61, 220.0, 261.63],            # F
          [261.63, 329.63, 392.0],            # C
          [196.0, 246.94, 293.66]]            # G

DROP = 7.5   # cruzamento do Yuri na timeline v6
bar0_drop = int(DROP // BAR)  # ~7

nbars = int(np.ceil(DUR / BAR))
for b in range(nbars):
    bs = b * BAR
    if bs >= DUR:
        break
    ch = b % 4
    energy = 0.5 if bs < 2.4 else (0.75 if bs < DROP else 1.0)
    # pad do acorde (dura o compasso inteiro)
    for f in CHORDS[ch]:
        tone(f, bs, min(BAR, DUR - bs), vol=0.10 * energy, kind="stack",
             env=lambda n: adsr(n, 0.3, 0.1, 0.7, 0.3))
    # baixo pulsante em colcheias
    nb = 8
    for k in range(nb):
        s = bs + k * BEAT / 2
        if s < DUR:
            tone(ROOTS[ch] / 2, s, min(BEAT / 2 * 0.9, DUR - s), vol=0.22 * energy, kind="sine",
                 env=lambda n: adsr(n, 0.02, 0.05, 0.8, 0.1))
    # kick 4/4 (entra depois do hook)
    if bs >= 2.4:
        for k in range(4):
            s = bs + k * BEAT
            if s < DUR:
                kick(s, vol=0.75 * energy)
    # hats em colcheias
    if bs >= 2.4:
        for k in range(8):
            s = bs + k * BEAT / 2
            if s < DUR:
                hat(s, vol=0.12 * energy)
    # snare no 2 e 4 (só pós-drop)
    if bs >= DROP:
        for k in (1, 3):
            s = bs + k * BEAT
            if s < DUR:
                snare(s, vol=0.45)

# riser pro drop + impacto no 14.79
riser(DROP - 4.8, 4.8, vol=0.5)
boom(DROP, vol=0.85)
crash(DROP, vol=0.35)
# hit final + cauda
boom(DUR - 1.6, vol=0.5)
crash(DUR - 5.0, vol=0.2, dur=4.0)

# master: tanh + normaliza pico -1.5dB
stereo = np.tanh(stereo * 1.1)
peak = np.abs(stereo).max()
stereo = stereo / peak * 10 ** (-1.5 / 20)

import wave
with wave.open("/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/v2/musica_cali_v6.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(stereo, -1, 1).T * 32767).astype(np.int16).tobytes())
print(f"OK pico={peak:.2f} dur={DUR}s")
