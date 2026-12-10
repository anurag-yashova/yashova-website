import { createRequire } from "module"; const require = createRequire(import.meta.url);
const { chromium } = require("/opt/npm-tools/node_modules/playwright");
const [,, html, w, h, ...times] = process.argv;
const b = await chromium.launch({ args: ["--allow-file-access-from-files"] });
const pg = await b.newPage({ viewport: { width: +w, height: +h } });
pg.on("pageerror", e => console.log("pageerror:", e.message)); pg.on("console", m => m.type()==="error" && console.log("console:", m.text()));
await pg.goto("file://" + process.cwd() + "/" + html); await pg.evaluate(() => window.ready);
for (const t of times) { await pg.evaluate((t) => render(t), +t); await pg.screenshot({ path: `${html.replace(".html","")}_${t}.png` }); }
await b.close();
