import numpy as np, soundfile as sf
from mus import *
TOTAL = 40.0; N = int((TOTAL + 0.5) * SR)
Z = lambda: np.zeros((N, 2), np.float32)
fx, ui = Z(), Z()
# transitions
for t0 in (3.5, 9, 15, 21, 27, 34):
    put(fx, t0 - 0.4, whoosh(0.6, True), 0.28)
put(fx, 3.5, boom(1.2), 0.45); put(fx, 21 - 1.4, riser(1.4), 0.2); put(fx, 27, boom(1.0), 0.45); put(fx, 27, crash(1.6), 0.08); put(fx, 34, boom(1.0), 0.4); put(fx, 38.9, crash(1.5), 0.06)
# ui sfx timed to the visuals
for i in range(24): put(ui, 5.0 + i * 0.083, tick(2300 + 150 * (i % 3)), 0.22, 0.1)
for c in (4.9, 11.3, 20.5): put(ui, c, click(), 0.5)
put(ui, 11.35, ping(NOTE(84), 0.6), 0.25)
for i in range(6): put(ui, 9.4 + i * 0.1, tick(1900), 0.16)
for ti, n in zip((15.6, 16.3, 17.0, 17.8, 18.4, 19.0), range(6)):
    for j in range(8): put(ui, ti + j * 0.085, tick(2300 + 150 * (j % 3)), 0.15, -0.1)
put(ui, 19.5, whoosh(0.5, True), 0.15)
for i in range(8): put(ui, 21.9 + i * 0.62 + 0.5, ping(NOTE(72 + [0, 2, 4, 5, 7, 9, 11, 12][i]), 0.7), 0.26, -0.2 + i * 0.05)
put(ui, 26.9, sparkle(), 0.2)
for i in range(6): put(ui, 27.5 + i * 0.35 + 0.1, whoosh(0.35, True), 0.10); put(ui, 27.5 + i * 0.35 + 0.3, ping(NOTE(79 + i * 2), 0.5), 0.12)
for k2 in range(3): put(ui, 30.9 + k2 * 0.25 + 0.2, tick(3000), 0.2)
put(ui, 35.9, ping(NOTE(84), 1.2), 0.25); put(ui, 35.9, sparkle(1.4), 0.2); put(ui, 37.2, ping(NOTE(79), 1.0), 0.2)

for t0 in (9, 15, 21, 27): put(ui, t0 + 0.12, pop(500), 0.55)
put(ui, 3.6, thud(), 0.3)
put(ui, 30.4, scroll(1.1), 0.5, 0.1)
put(ui, 36.1, click(), 0.0)
S = fx + ui
S = np.tanh(S * 1.1); S /= (np.max(np.abs(S)) + 1e-6)
sf.write("audit_sfx.wav", (S * 0.6).astype(np.float32), SR); print("ok", N / SR)
