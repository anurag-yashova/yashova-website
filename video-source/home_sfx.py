import numpy as np, soundfile as sf
from mus import *
TOTAL = 30.0; N = int((TOTAL + 0.5) * SR)
S = np.zeros((N, 2), np.float32)
A = lambda o: o * 0.8
B = lambda o: 4.0 + (o - 5) * 0.88
Cc = lambda o: 8.4 + (o - 10) * 0.51
D = lambda o: 22.5 + (o - 20) * 0.5
def sw(t, g=0.2, up=True, d=0.5): put(S, t, whoosh(d, up), g)
# A: the leak
for t in (0.3, 0.6, 0.95): put(S, t, tick(1900), 0.25); 
sw(0.15, 0.16, True, 0.5); sw(2.3, 0.2, True, 0.5)
for hx in (A(3.1), A(3.4), A(3.7)): put(S, hx, pop(300), 0.5, -0.3 + 0.3 * (hx > 2.6)); put(S, hx + 0.02, thud(), 0.25)
put(S, 2.7, boom(1.0), 0.28)
# A to B
sw(3.55, 0.25, True, 0.5); put(S, 4.0, boom(0.9), 0.35); put(S, 4.0, crash(1.0), 0.05)
# B: four problems
for i, o in enumerate((5.3, 6.0, 6.7, 7.4)):
    t = B(o); put(S, t - 0.05, whoosh(0.3, True), 0.12); put(S, t + 0.1, pop(480 + 60 * i), 0.7, -0.3 + 0.2 * i); put(S, t + 0.1, click(), 0.4)
for j in range(10): put(S, B(5.45) + j * 0.045, tick(2100 + 90 * j), 0.12)           # loading bar
put(S, B(8.4), riser(0.9), 0.22)
put(S, B(8.7), boom(1.2), 0.42); put(S, B(8.7), whoosh(0.5, False), 0.15)
for j in range(8): put(S, B(8.8) + j * 0.13, ping(NOTE(55 - (j % 4) * 2), 0.3), 0.09, -0.4 + 0.12 * j)  # coins falling
# B to C
put(S, 7.55, riser(0.85), 0.28); sw(7.9, 0.22, True, 0.55); put(S, 8.4, boom(1.0), 0.32)
# C: the system
put(S, Cc(10.3), whoosh(0.4, True), 0.14); put(S, Cc(10.6), whoosh(0.4, True), 0.14)
put(S, Cc(11.6), boom(1.2), 0.4); put(S, Cc(11.6), sparkle(0.9), 0.12)
for i, o in enumerate((12.0, 13.2, 14.4, 15.6, 16.8)):
    t = Cc(o); put(S, t, pop(600), 0.3, -0.5 + 0.25 * i); put(S, t + 0.05, ping(NOTE(72 + [0, 2, 4, 7, 9][i]), 0.7), 0.22, -0.5 + 0.25 * i)
for j in range(8): put(S, Cc(17.8) + j * 0.06, tick(2300 + 140 * j), 0.15, -0.3 + 0.08 * j)
put(S, Cc(18.8), sparkle(1.4), 0.26); put(S, Cc(18.8), ping(NOTE(84), 1.0), 0.2)
# C to D (site)
put(S, 13.0, riser(0.55), 0.18); put(S, 13.5, whoosh(0.7, True), 0.22); put(S, 13.62, thud(), 0.35)
# D: site demo, scrolling and clicking
for t0, d in ((14.0, 1.2), (17.9, 1.3), (20.9, 1.0)): put(S, t0, scroll(d), 0.55, 0.1)
for t in (14.3, 14.55): put(S, t, tick(2500), 0.12)
put(S, 15.9, tick(1800), 0.1)
for t in (16.45, 19.95): put(S, t, click(), 0.85); put(S, t + 0.03, tick(3200), 0.3)
put(S, 16.55, ping(NOTE(84), 0.7), 0.22); put(S, 20.05, ping(NOTE(88), 0.7), 0.22)
put(S, 19.1, tick(1700), 0.1)
# D to E
put(S, 22.0, riser(0.5), 0.2); put(S, 22.5, boom(1.1), 0.42); put(S, 22.5, crash(1.2), 0.07)
# E: no hype just revenue
put(S, D(20.3), whoosh(0.45, True), 0.2)
for i in range(16): put(S, D(20.3 + i * 0.06) + 0.05, ping(NOTE(60 + i), 0.25), 0.07, -0.6 + 0.08 * i)
put(S, D(21.2), whoosh(0.45, True), 0.22); put(S, D(21.2) + 0.1, thud(), 0.3)
put(S, D(22.0), whoosh(0.9, True), 0.18); put(S, D(22.9), sparkle(1.0), 0.16)
# F: CTA
put(S, 24.55, riser(0.5), 0.16); put(S, 25.0, boom(0.9), 0.3); put(S, 25.2, whoosh(0.4, True), 0.14); put(S, 25.5, whoosh(0.4, True), 0.14)
put(S, 25.95, ping(NOTE(52), 1.2), 0.2)
put(S, 26.2, whoosh(0.5, True), 0.2); put(S, 26.45, pop(560), 0.8); put(S, 26.9, sparkle(0.9), 0.16)
put(S, 27.3, tick(2600), 0.18); put(S, 27.6, tick(2300), 0.15); put(S, 27.95, ping(NOTE(79), 0.9), 0.16)
put(S, 28.3, click(), 0.7); put(S, 28.3, thud(), 0.3)
put(S, 28.35, sparkle(1.6), 0.28)
for k, m in enumerate((72, 76, 79, 84)): put(S, 28.42 + k * 0.05, ping(NOTE(m), 1.4), 0.17, -0.3 + 0.2 * k)
S = np.tanh(S * 1.1); S /= (np.max(np.abs(S)) + 1e-6)
sf.write("home_sfx.wav", (S * 0.6).astype(np.float32), SR); print("ok", N / SR)
