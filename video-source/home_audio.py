import numpy as np, soundfile as sf
from mus import *
TOTAL = 30.0; N = int((TOTAL + 0.5) * SR); t_all = np.arange(N) / SR
BPM = 96; beat = 60 / BPM; bar = beat * 4
SC = dict(A=(0, 5), B=(5, 10), C=(10, 20), D=(20, 25), E=(25, 30))
CH = [[57, 60, 64, 71], [53, 57, 60, 64], [48, 60, 64, 67, 71], [55, 59, 62, 64]]; ROOT = [45, 41, 48, 43]
Z = lambda: np.zeros((N, 2), np.float32)
pad, bass, drums, arp, fx, ui = Z(), Z(), Z(), Z(), Z(), Z()
nb = int(TOTAL / bar) + 1
for b in range(nb):
    st = b * bar; ci = b % 4
    pad_chord(pad, st, CH[ci], bar + 1.1)
    f = NOTE(ROOT[ci]); k = None
    inC = SC["C"][0] <= st < SC["D"][0] or st >= SC["E"][0]
    for k in range(8):
        s = st + k * beat / 2
        if inC:
            n = int(beat * 0.46 * SR); t = np.arange(n) / SR
            put(bass, s, (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.22) * np.minimum(t / 0.004, 1), 0.55)
    n = int((bar + 0.6) * SR); t = np.arange(n) / SR
    put(bass, st, np.sin(2 * np.pi * f * t) * np.minimum(t / 0.8, 1) * np.minimum(((bar + 0.6) - t) / 0.6, 1), 0.34 if not inC else 0.2)
# darker pad early, brighter later
dark, bright = lp(pad, 650), lp(pad, 2600)
wb = ((t_all >= 10) & (t_all < 20)).astype(np.float32) + (t_all >= 25).astype(np.float32); wb = lp(wb[:, None], 2.5)[:, 0]
pad = dark * (1 - wb[:, None]) + bright * wb[:, None] * 0.85
# drums
k = 0
while True:
    s = k * beat; k += 1
    if s > TOTAL: break
    ph = (k - 1) % 4
    inA = s < 5; inB = 5 <= s < 10; inC = 10 <= s < 20; inD = 20 <= s < 25; inE = s >= 25
    if inA: put(drums, s, hat(), 0.05, 0.2)
    if inB:
        pr = (s - 5) / 5; put(drums, s, kick(), 0.18 + 0.35 * pr); put(drums, s + beat / 2, hat(), 0.05 + 0.08 * pr, 0.3)
    if inC or inE:
        put(drums, s, kick(), 0.95); put(drums, s + beat / 2, hat(), 0.13, 0.25); put(drums, s + beat / 4, hat(), 0.045, -0.25); put(drums, s + 3 * beat / 4, hat(), 0.045, 0.25)
        if inE and ph in (1, 3): put(drums, s, clap(), 0.30)
        if inE and ph == 3: put(drums, s + beat / 2, hat(True), 0.10, 0.3)
    if inD and ph == 0: put(drums, s, kick(), 0.7)
# arp
step = beat / 2; kk = 0
while True:
    s = kk * step; kk += 1
    if s > TOTAL: break
    inB = 8.0 <= s < 10; inC = 10 <= s < 20; inE = s >= 25
    if not (inB or inC or inE): continue
    ci = int(s // bar) % 4; tones = CH[ci][:4]; pat = [0, 2, 1, 3, 2, 1, 3, 2]; idx = (kk - 1) % 8
    m = tones[pat[idx]] + (12 if idx % 4 == 3 else 0) + (12 if inE else 0)
    pluck(arp, s, m, 0.2 if inB else (0.30 if inC else 0.36), -0.55 if idx % 2 else 0.55)
# fx at scene boundaries
put(fx, 10 - 2.3, riser(2.3), 0.38); put(fx, 10, boom(), 0.85)
put(fx, 20, boom(1.0), 0.45); put(fx, 25 - 1.4, riser(1.4), 0.2); put(fx, 25, boom(1.2), 0.55); put(fx, 25, crash(1.4), 0.10)
put(fx, 28.1, crash(1.8), 0.07); put(fx, 5, boom(1.0), 0.3)
for t0, up in [(5, True), (10, True), (20, True), (25, True)]: put(fx, t0 - 0.35, whoosh(0.7, True), 0.35)
# ui sfx timed to visuals
for c in (5.3, 6.0, 6.7, 7.4): put(ui, c, tick(1800), 0.5); put(ui, c, whoosh(0.4, True), 0.12)
for i, nt in enumerate((12.0, 13.2, 14.4, 15.6, 16.8)): put(ui, nt + 0.25, ping(NOTE(76 + [0, 2, 4, 7, 9][i]), 0.9), 0.30, [0, 0.5, 0.6, -0.6, -0.5][i])
put(ui, 17.8, sparkle(), 0.20); put(ui, 18.8, boom(1.0), 0.4); put(ui, 18.8, sparkle(), 0.25)
for j in range(16): put(ui, 20.3 + j * 0.06, ping(NOTE(60 + j), 0.3), 0.06, -0.5 + j / 16)
put(ui, 21.2, whoosh(0.5, True), 0.25)
put(ui, 27.0, boom(1.0), 0.5); put(ui, 27.1, sparkle(1.4), 0.3); put(ui, 27.0, ping(NOTE(84), 1.2), 0.18)
ir = reverb_make(); wet = reverb(pad * 0.7 + arp * 0.9 + ui * 0.5, ir)
music = pad * 0.85 + wet * 0.55 + bass + drums + arp * 0.9 + fx + ui
out = master(music, TOTAL, t_all)
sf.write("home_audio.wav", out.astype(np.float32), SR); print("ok", N / SR)
