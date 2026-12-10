import { createRequire } from "module"; const require = createRequire(import.meta.url);
const { chromium } = require("/opt/npm-tools/node_modules/playwright");
import { spawn } from "child_process"; import fs from "fs";
const [,, html, w, h, total, out] = process.argv; const FPS = 30, N = Math.ceil(+total * FPS);
const b = await chromium.launch({ args: ["--allow-file-access-from-files"] });
const pg = await b.newPage({ viewport: { width: +w, height: +h } });
pg.on("pageerror", e => console.log("pageerror:", e.message));
await pg.goto("file://" + process.cwd() + "/" + html); await pg.evaluate(() => window.ready);
const tmp = out + ".tmp.mp4";
const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", tmp], { stdio: ["pipe", "inherit", "inherit"] });
for (let i = 0; i < N; i++) {
  await pg.evaluate((t) => render(t), i / FPS);
  const buf = await pg.screenshot({ type: "jpeg", quality: 92 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
}
ff.stdin.end(); const code = await new Promise(r => ff.on("close", r)); await b.close();
if (code === 0) { fs.renameSync(tmp, out); console.log("done", N); } else console.log("fail", code);
