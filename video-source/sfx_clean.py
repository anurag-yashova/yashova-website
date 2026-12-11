import numpy as np, soundfile as sf, sys
from scipy import signal
SR = 48000
rng = np.random.default_rng(5)
def mouse_click():
    """dry mouse click: a down tick and a softer up tick, tiny low body"""
    n = int(0.16 * SR); y = np.zeros(n); t = np.arange(n) / SR
    for off, g in ((0.0, 1.0), (0.075, 0.55)):
        k = int(off * SR); m = int(0.03 * SR); tt = np.arange(m) / SR
        b, a = signal.butter(2, [1800 / (SR / 2), 6500 / (SR / 2)], "band")
        nz = signal.lfilter(b, a, rng.standard_normal(m)) * np.exp(-tt / 0.0035)
        body = np.sin(2 * np.pi * 210 * tt) * np.exp(-tt / 0.006) * 0.5
        y[k:k + m] += (nz * 0.9 + body) * g
    return y / (np.max(np.abs(y)) + 1e-9)
def soft_scroll(dur=0.9):
    n = int(dur * SR); t = np.arange(n) / n
    b, a = signal.butter(2, [500 / (SR / 2), 2600 / (SR / 2)], "band")
    y = signal.lfilter(b, a, rng.standard_normal(n)) * (np.sin(np.pi * t) ** 2.2)
    return y / (np.max(np.abs(y)) + 1e-9)
def build(total, clicks, scrolls, out, cg=0.8, sg=0.30):
    N = int((total + 0.5) * SR); S = np.zeros((N, 2), np.float32)
    for t in clicks:
        c = mouse_click(); i = int(t * SR); S[i:i + len(c), :] += (c * cg)[:, None]
    for t, d in scrolls:
        s = soft_scroll(d); i = int(t * SR); S[i:i + len(s), :] += (s * sg)[:, None]
    sf.write(out, S.astype(np.float32), SR)
build(30.0, [16.45, 19.95, 28.3], [(14.0, 1.2), (17.9, 1.3), (20.9, 1.0)], "home_sfx.wav")
build(40.0, [4.9, 11.3, 20.5], [], "audit_sfx.wav")
print("ok")
