import numpy as np, soundfile as sf
from mus import *
TOTAL = 40.0; N = int((TOTAL + 0.5) * SR); t_all = np.arange(N) / SR
BPM = 100; beat = 60 / BPM; bar = beat * 4
CH = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 60, 64], [55, 59, 62, 66]]; ROOT = [45, 41, 48, 43]
Z = lambda: np.zeros((N, 2), np.float32)
pad, bass, drums, arp, fx, ui = Z(), Z(), Z(), Z(), Z(), Z()
for b in range(int(TOTAL / bar) + 1):
    st = b * bar; ci = b % 4; pad_chord(pad, st, CH[ci], bar + 1.2, 0.045)
    f = NOTE(ROOT[ci]); n = int((bar + 0.5) * SR); t = np.arange(n) / SR
    put(bass, st, np.sin(2 * np.pi * f * t) * np.minimum(t / 0.6, 1) * np.minimum(((bar + 0.5) - t) / 0.5, 1), 0.25)
    if 3.5 <= st < 34:
        for k in range(4):
            s = st + k * beat; n2 = int(beat * 0.9 * SR); t2 = np.arange(n2) / SR
            put(bass, s, (np.sin(2 * np.pi * f * t2) + 0.3 * np.sin(4 * np.pi * f * t2)) * np.exp(-t2 / 0.3) * np.minimum(t2 / 0.004, 1), 0.28)
# light beat during steps, fuller in report
k = 0
while True:
    s = k * beat / 2; k += 1
    if s > TOTAL: break
    on8 = (k - 1) % 2 == 0; beatno = ((k - 1) // 2) % 4
    if 3.5 <= s < 34:
        if on8 and beatno in (0, 2): put(drums, s, kick(), 0.55 if s < 27 else 0.8)
        if on8 and beatno in (1, 3) and s >= 15: put(drums, s, clap(), 0.14)
        put(drums, s, hat(), 0.06 if on8 else 0.04, 0.25 if on8 else -0.25)
    if 34 <= s < 38 and on8 and beatno == 0: put(drums, s, kick(), 0.5)
# plucks
kk = 0
while True:
    s = kk * beat / 2; kk += 1
    if s > TOTAL: break
    if not (3.5 <= s < 36): continue
    ci = int(s // bar) % 4; tones = CH[ci]; pat = [0, 1, 2, 3, 2, 1, 3, 2]; idx = (kk - 1) % 8
    g = 0.14 if s < 15 else 0.2 if s < 21 else 0.26 if s < 27 else 0.28
    if 21 <= s < 27 and False: pass
    pluck(arp, s, tones[pat[idx]] + 12 + (12 if s >= 27 and idx % 4 == 3 else 0), g, -0.5 if idx % 2 else 0.5, 0.3, 2200)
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
ir = reverb_make(); wet = reverb(pad * 0.7 + arp * 0.9 + ui * 0.4, ir)
music = pad * 0.9 + wet * 0.6 + bass + drums + arp * 0.9 + fx + ui
out = master(music, TOTAL, t_all)
sf.write("audit_audio.wav", out.astype(np.float32), SR); print("ok", N / SR)
