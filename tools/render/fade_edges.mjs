// Fades the floor and shadow of a white-ground studio render to pure white before the frame edge, so a picture never
// shows its own rectangle on a white page or inside a tile (owner, 2026-12-15: "the shadow of the product is also being
// abruptly cut off, exposing the box in which the product image is"). The pallet itself is never touched: pixels with
// colour (wood, pressed chips) or real darkness (gaps, steel) are kept, with a soft margin round them; only the grey
// tones outside it are blended to white, more strongly the nearer they are to an edge. Near-white noise becomes white.
//
//   node tools/render/fade_edges.mjs <image ...>            in place (.webp: cwebp-like q 90; .png stays PNG)
//   node tools/render/fade_edges.mjs --out <dir> <image ...> write copies to <dir> instead
//   options: --zone 0.09 (fade zone, share of the shorter side)  --keep 24 (px kept round the pallet at 1600 px wide)
//
// render_all.py runs it on every catalogue PNG before encoding, so new renders come out clean.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const sharp = createRequire(path.join(root, 'package.json'))('sharp');

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); if (i < 0) return d; const v = args[i + 1]; args.splice(i, 2); return v; };
const outDir = opt('--out', '');
const ZONE = +opt('--zone', '0.09');
const KEEP = +opt('--keep', '24');
if (!args.length) { console.log('usage: node tools/render/fade_edges.mjs [--out dir] [--zone 0.09] [--keep 24] <image ...>'); process.exit(1); }

// running box sum of radius r along rows (horizontal) or columns, on a Float32Array w x h
function boxPass(src, w, h, r, horizontal) {
  const dst = new Float32Array(src.length);
  const n = horizontal ? w : h, lines = horizontal ? h : w;
  for (let l = 0; l < lines; l++) {
    const at = (i) => (horizontal ? l * w + i : i * w + l);
    let s = 0;
    for (let i = -r; i <= r; i++) if (i >= 0 && i < n) s += src[at(i)];
    for (let i = 0; i < n; i++) {
      dst[at(i)] = s;
      const out = i - r, inn = i + r + 1;
      if (out >= 0) s -= src[at(out)];
      if (inn < n) s += src[at(inn)];
    }
  }
  return dst;
}
const boxBlur = (m, w, h, r) => { const k = (2 * r + 1) ** 2; const b = boxPass(boxPass(m, w, h, r, true), w, h, r, false); for (let i = 0; i < b.length; i++) b[i] /= k; return b; };
const smooth = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));

async function fade(file) {
  const { data, info } = await sharp(file).removeAlpha().toColourspace('srgb').raw().toBuffer({ resolveWithObject: true });
  const { width: w, height: h } = info;
  const N = w * h;
  const scale = w / 1600;
  // the pallet: any colour (wood, chips; the studio ground and shadows are neutral) or real darkness
  const obj = new Float32Array(N);
  for (let i = 0, p = 0; i < N; i++, p += 3) {
    const r = data[p], g = data[p + 1], b = data[p + 2];
    const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
    if (mx - mn > 16 || 255 - mn > 80) obj[i] = 1;
  }
  // keep a margin round it (square dilation, then a soft edge)
  const rk = Math.max(2, Math.round(KEEP * scale)), rs = Math.max(2, Math.round(rk * 0.66));
  const grown = boxPass(boxPass(obj, w, h, rk, true), w, h, rk, false);
  for (let i = 0; i < N; i++) grown[i] = grown[i] > 0 ? 1 : 0;
  const keep = boxBlur(grown, w, h, rs);
  const F = Math.max(8, Math.round(Math.min(w, h) * ZONE));
  const out = Buffer.alloc(N * 3);
  let touched = 0;
  for (let y = 0; y < h; y++) {
    const ey = smooth(y / F) * smooth((h - 1 - y) / F);
    for (let x = 0; x < w; x++) {
      const i = y * w + x, p = i * 3;
      const e = ey * smooth(x / F) * smooth((w - 1 - x) / F);
      const k = Math.max(Math.min(keep[i] * 1.6, 1), e);         // 1 = as rendered, 0 = white
      for (let c = 0; c < 3; c++) {
        let d = (255 - data[p + c]) * k;
        if (k < 1 && d < 3) d = d <= 1 ? 0 : (d * (d - 1)) / 2;   // faint noise on the ground becomes white
        out[p + c] = Math.round(255 - d);
        if (out[p + c] !== data[p + c]) touched++;
      }
    }
  }
  const dest = outDir ? path.join(outDir, path.basename(file)) : file;
  if (outDir) fs.mkdirSync(outDir, { recursive: true });
  const img = sharp(out, { raw: { width: w, height: h, channels: 3 } });
  const buf = /\.webp$/i.test(dest) ? await img.webp({ quality: 90, effort: 6 }).toBuffer() : await img.png({ compressionLevel: 9 }).toBuffer();
  fs.writeFileSync(dest, buf);
  return { dest, touched: touched / (N * 3) };
}

for (const f of args) {
  const { dest, touched } = await fade(f);
  console.log(`faded ${path.relative(root, dest) || dest} (${(touched * 100).toFixed(1)}% of values changed)`);
}
