/* shared mini motion engine: deterministic, time-driven canvas */
const cv = document.getElementById("c"), ctx = cv.getContext("2d");
const W = cv.width, H = cv.height;
const C = { void: "#0b0b0c", s1: "#131315", s2: "#1a1a1d", line: "rgba(250,250,248,.10)", ink: "#fafaf8", muted: "#9a9aa2", gold: "#d7af37", goldB: "#e9c960", red: "#ff6a55", green: "#41d98d" };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const prog = (t, a, b) => clamp((t - a) / (b - a));
const eOut = (t) => 1 - Math.pow(1 - t, 3);
const eOut5 = (t) => 1 - Math.pow(1 - t, 5);
const eIO = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const eBack = (t) => { const c1 = 1.5, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const lerp = (a, b, t) => a + (b - a) * t;
const hash = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
const rgba = (hex, a) => { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };
let T = 0, FRAME = 0;

const wm = new Image(); wm.src = "wordmark.png";
const fontsReady = Promise.all([
  new FontFace("SG", "url(node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-700-normal.woff2)", { weight: "700" }),
  new FontFace("SG", "url(node_modules/@fontsource/space-grotesk/files/space-grotesk-latin-500-normal.woff2)", { weight: "500" }),
  new FontFace("PM", "url(node_modules/@fontsource/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2)", { weight: "500" }),
].map((f) => f.load().then((x) => document.fonts.add(x))));
window.ready = Promise.all([fontsReady, new Promise((r) => (wm.complete ? r() : (wm.onload = r)))]);

/* grain tile */
const grain = document.createElement("canvas"); grain.width = grain.height = 256;
{ const g = grain.getContext("2d"), d = g.createImageData(256, 256);
  for (let i = 0; i < d.data.length; i += 4) { const v = Math.floor(hash(i, 3) * 255); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
  g.putImageData(d, 0, 0); }

function rr(x, y, w, h, r) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); }
function font(sz, w = 700) { ctx.font = `${w} ${sz}px SG`; ctx.letterSpacing = (-0.03 * sz) + "px"; }
function measure(s, sz, w = 700, ls) { ctx.save(); ctx.font = `${w} ${sz}px SG`; ctx.letterSpacing = (ls === undefined ? -0.03 * sz : ls) + "px"; const m = ctx.measureText(s).width; ctx.restore(); return m; }

/* masked slide-up with soft blur-in; returns width */
function rev(s, x, y, sz, color, st, o = {}) {
  const dur = o.dur || 0.6; const w = measure(s, sz, o.weight || 700, o.ls);
  const p = eOut5(prog(T, st, st + dur));
  if (p > 0) {
    ctx.save();
    const ax = o.align === "center" ? x - w / 2 : o.align === "right" ? x - w : x;
    ctx.beginPath(); ctx.rect(ax - 14, y - sz * 1.02, w + 28, sz * 1.36); ctx.clip();
    ctx.globalAlpha *= (o.alpha === undefined ? 1 : o.alpha) * clamp(p * 1.8);
    ctx.font = `${o.weight || 700} ${sz}px SG`; ctx.letterSpacing = (o.ls === undefined ? -0.03 * sz : o.ls) + "px";
    if (p < 0.98) ctx.filter = `blur(${((1 - p) * 8).toFixed(1)}px)`;
    ctx.fillStyle = color; ctx.fillText(s, ax, y + (1 - p) * sz * 0.9);
    ctx.restore();
  }
  return w;
}
function mono(s, x, y, sz, color, o = {}) {
  ctx.save(); ctx.font = `500 ${sz}px PM`; ctx.letterSpacing = (o.ls || 0) + "px";
  ctx.textAlign = o.align || "left"; ctx.globalAlpha *= o.alpha === undefined ? 1 : o.alpha;
  ctx.fillStyle = color; ctx.fillText(s, x, y); ctx.restore();
}
function label(s, x, y, sz, color, o = {}) { // plain SG text
  ctx.save(); ctx.font = `${o.weight || 500} ${sz}px SG`; ctx.letterSpacing = (o.ls === undefined ? 0 : o.ls) + "px";
  ctx.textAlign = o.align || "left"; ctx.globalAlpha *= o.alpha === undefined ? 1 : o.alpha;
  ctx.fillStyle = color; ctx.fillText(s, x, y); ctx.restore();
}
const win = (a, b, fi = 0.3, fo = 0.3) => prog(T, a, a + fi) * (1 - prog(T, b - fo, b));

/* soft light blobs, bokeh, vignette, grain */
function glow(x, y, r, color, a) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, rgba(color, a)); g.addColorStop(1, rgba(color, 0)); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2); }
function bokeh(n, seed, a = 0.5) {
  for (let i = 0; i < n; i++) {
    const d = hash(i, seed), sp = 6 + d * 18, r = 3 + d * 16;
    const x = (hash(i, seed + 1) * (W + 200) + T * sp * (hash(i, seed + 2) > 0.5 ? 1 : -1) + 2000 * W) % (W + 200) - 100;
    const y = (hash(i, seed + 3) * (H + 200) - T * sp * 0.6 + 2000 * H) % (H + 200) - 100;
    const al = a * (0.15 + 0.5 * d) * (0.6 + 0.4 * Math.sin(T * 0.8 + i));
    const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, rgba(C.goldB, al)); g.addColorStop(1, rgba(C.goldB, 0));
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2);
  }
}
function finish(o = {}) {
  const v = ctx.createRadialGradient(W / 2, H / 2, Math.min(W, H) * 0.45, W / 2, H / 2, Math.max(W, H) * 0.78);
  v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(0,0,0,.55)"); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.globalAlpha = 0.07; ctx.globalCompositeOperation = "overlay";
  const ox = Math.floor(hash(FRAME, 1) * 256), oy = Math.floor(hash(FRAME, 2) * 256);
  for (let x = -ox; x < W; x += 256) for (let y = -oy; y < H; y += 256) ctx.drawImage(grain, x, y);
  ctx.restore();
}
function ring(cx, cy, st, maxR, color = C.gold, dur = 1.1) {
  const p = prog(T, st, st + dur); if (p <= 0 || p >= 1) return;
  ctx.save(); ctx.globalAlpha = (1 - p) * 0.8; ctx.strokeStyle = color; ctx.lineWidth = 4 * (1 - p) + 1;
  ctx.beginPath(); ctx.arc(cx, cy, maxR * eOut(p), 0, 7); ctx.stroke(); ctx.restore();
}
function flash(st, a = 0.18, dur = 0.35) { const p = prog(T, st, st + dur); if (p > 0 && p < 1) { ctx.fillStyle = rgba(C.goldB, a * (1 - p)); ctx.fillRect(0, 0, W, H); } }
/* camera: wrap a draw fn */
function camera(zoom, rot, px, py, fn) { ctx.save(); ctx.translate(W / 2 + px, H / 2 + py); ctx.rotate(rot); ctx.scale(zoom, zoom); ctx.translate(-W / 2, -H / 2); fn(); ctx.restore(); }
function mouse(x, y, press = 0) { // cursor, tip at x,y
  ctx.save(); ctx.translate(x, y); ctx.scale(1 + 0.0 * press, 1 + 0.0 * press);
  ctx.shadowColor = "rgba(0,0,0,.5)"; ctx.shadowBlur = 8; ctx.shadowOffsetY = 3;
  ctx.fillStyle = "#fff"; ctx.strokeStyle = "#111"; ctx.lineWidth = 2; ctx.beginPath();
  ctx.moveTo(0, 0); ctx.lineTo(0, 26); ctx.lineTo(6.5, 20); ctx.lineTo(11, 31); ctx.lineTo(15, 29); ctx.lineTo(10.5, 19); ctx.lineTo(19, 19); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
}
