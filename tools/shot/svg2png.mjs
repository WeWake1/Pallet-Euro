// PROTOTYPE tooling: one symbol from src/data/logo-r3.json as a transparent PNG (for Blender stamps/decals).
//   node tools/shot/svg2png.mjs <key> <out.png> [width=1200] [colour=#2A1A10]
// Uses headless Chrome (tools/shot/browser.mjs), so it runs on the Mac and the PC alike.
import fs from 'node:fs';
import { launch } from './browser.mjs';

const [, , key = 'A', out, width = '1200', colour = '#2A1A10'] = process.argv;
if (!out) { console.log('usage: node tools/shot/svg2png.mjs <key> <out.png> [width] [colour]'); process.exit(1); }
const data = JSON.parse(fs.readFileSync(new URL('../../src/data/logo-r3.json', import.meta.url)));
const v = data.variants.find((x) => x.key === key);
if (!v) { console.log('no variant', key); process.exit(1); }
const w = +width;
const h = Math.round((w * v.h) / v.w);
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${v.w} ${v.h}" width="${w}" height="${h}">${v.bars
  .map((b) => `<path fill="${colour}" d="${b.d}"/>`)
  .join('')}</svg>`;
const b = await launch();
const p = await b.newPage();
await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
await p.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
await p.screenshot({ path: out, omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
await b.close();
console.log('wrote', out, w + 'x' + h);
