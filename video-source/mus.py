import numpy as np
from scipy import signal
SR = 48000
rng = np.random.default_rng(11)
def lp(x, fc, order=2): b, a = signal.butter(order, fc / (SR / 2), "low"); return signal.lfilter(b, a, x, axis=0)
def hp(x, fc, order=2): b, a = signal.butter(order, fc / (SR / 2), "high"); return signal.lfilter(b, a, x, axis=0)
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(buf, st, x, g=1.0, pan=0.0):
    i = int(st * SR)
    if i < 0 or i >= len(buf): return
    x = x[: len(buf) - i] * g
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(x), 0] += x * l * 1.414; buf[i:i + len(x), 1] += x * r * 1.414
def saw(f, t, maxf=5000, det=0.0):
    n = int(maxf // f); y = np.zeros_like(t)
    for h in range(1, max(2, n)): y += np.sin(2 * np.pi * h * f * (1 + det) * t) / h
    return y
def kick(g=1.0):
    n = int(0.42 * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * (46 * t + 80 * (1 - np.exp(-t * 28)) / 28)
    return np.sin(ph) * np.exp(-t / 0.13) * np.minimum(t / 0.002, 1) * g + hp(rng.standard_normal(n) * np.exp(-t / 0.004), 1500) * 0.15
def hat(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7000) * np.exp(-t / (0.09 if open_ else 0.014))
def clap():
    n = int(0.28 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for o in (0, 0.012, 0.024):
        k = int(o * SR); m = int(0.02 * SR); x[k:k + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (0.006 * SR))
    x += rng.standard_normal(n) * np.exp(-t / 0.07) * 0.6
    return signal.lfilter(*signal.butter(2, [900 / (SR / 2), 4500 / (SR / 2)], "band"), x)
def riser(dur):
    n = int(dur * SR); x = rng.standard_normal(n).astype(np.float32); out = np.zeros(n, np.float32); y = 0.0
    for i in range(n):
        p = i / n; f = 0.01 + 0.45 * p * p; y += f * (x[i] - y); out[i] = y
    out = hp(out, 300) * (np.arange(n) / n) ** 2.2
    return out / (np.max(np.abs(out)) + 1e-6)
def boom(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (38 + 60 * np.exp(-t / 0.12)) * t) * np.exp(-t / 0.55) + lp(rng.standard_normal(n), 3000) * np.exp(-t / 0.35) * 0.35
def crash(dur=2.2):
    n = int(dur * SR); t = np.arange(n) / SR
    return lp(hp(rng.standard_normal(n), 3500), 11000) * np.exp(-t / 0.7)
def whoosh(dur=0.7, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = np.arange(n) / n
    c = (400 + 5000 * (t if up else 1 - t) ** 1.5)
    out = np.zeros(n); y = 0.0
    for i in range(n):
        f = min(0.9, 2 * np.pi * c[i] / SR); y += f * (x[i] - y); out[i] = y
    env = np.sin(np.pi * t) ** 1.5
    return hp(out, 200) * env * 1.6
def ping(f, dur=0.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t) + 0.15 * np.sin(2 * np.pi * 3.01 * f * t)) * np.exp(-t / (dur / 4)) * np.minimum(t / 0.002, 1)
def tick(f=2600):
    n = int(0.03 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * 0.6 + hp(rng.standard_normal(n), 2000) * 0.5) * np.exp(-t / 0.006)
def click():
    n = int(0.09 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.02) + hp(rng.standard_normal(n), 3000) * np.exp(-t / 0.004) * 0.7)
def sparkle(dur=1.2):
    out = np.zeros(int(dur * SR))
    for k in range(9):
        s = k * 0.07; f = NOTE(88 + [0, 4, 7, 12, 16, 19, 24, 28, 31][k] - 12)
        p = ping(f, 0.5); out[int(s * SR):int(s * SR) + len(p)] += p[: len(out) - int(s * SR)] * (0.9 - k * 0.07)
    return out
def pad_chord(buf, st, notes, dur, g=0.05):
    n = int(dur * SR); t = np.arange(n) / SR
    env = np.minimum(t / 0.7, 1) * np.minimum((dur - t) / 1.0, 1)
    for ni, m in enumerate(notes):
        f = NOTE(m)
        for d, pan in ((-0.004, -0.6), (0.0, 0.0), (0.004, 0.6)):
            put(buf, st, saw(f, t, 3500, d) * env * g, 1.0, pan + (ni - 2) * 0.05)
def pluck(buf, st, m, g=0.3, pan=0.0, dur=0.34, bright=2400):
    n = int(dur * SR); t = np.arange(n) / SR; f = NOTE(m)
    y = lp(saw(f, t, 4200) * np.exp(-t / 0.15) * np.minimum(t / 0.003, 1), bright)
    put(buf, st, y, g, pan)
def reverb_make(sec=2.4, decay=0.85):
    n = int(sec * SR); ti = np.arange(n) / SR
    ir = np.stack([rng.standard_normal(n), rng.standard_normal(n)], 1) * np.exp(-ti / decay)[:, None]
    ir = hp(ir, 250); ir /= np.sqrt((ir ** 2).sum()); return ir
def reverb(x, ir): return np.stack([signal.fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], 1)
def master(music, total, t_all, gain=0.9):
    music = music * np.clip(t_all / 0.4, 0, 1)[:, None] * np.clip((total + 0.3 - t_all) / 0.6, 0, 1)[:, None]
    music = lp(music, 13000, 1); music = np.tanh(music * gain); music /= (np.max(np.abs(music)) + 1e-6); return music * 0.9

def scroll(dur=0.9):
    """soft wheel scroll: filtered noise swell with fine notches"""
    n = int(dur * SR); t = np.arange(n) / n
    x = rng.standard_normal(n)
    b, a = signal.butter(2, [700 / (SR / 2), 3800 / (SR / 2)], "band"); y = signal.lfilter(b, a, x)
    env = np.sin(np.pi * t) ** 1.6
    notch = 0.55 + 0.45 * np.abs(np.sin(np.pi * np.arange(n) / SR * 14))
    return y * env * notch * 0.9
def pop(f=520):
    n = int(0.16 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f + 260 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.045) * np.minimum(t / 0.002, 1)
def thud():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (70 + 90 * np.exp(-t / 0.05)) * t) * np.exp(-t / 0.12)
