// PROTOTYPE tooling: full-page screenshots of the logo demo (/prototype/logo/), with console errors and overflow.
//   node tools/shot/logo.mjs <outdir> [variants=ABCDEFG] [palette=1] [width=1440] [extra query, e.g. packaging=1&tagline=2]
// Phones: width <= 500. Server: PE_BASE (default http://127.0.0.1:4322).
import fs from 'node:fs';
import { launch, BASE } from './browser.mjs';

const [, , out, variants = 'ABCDEFG', palette = '1', w = '1440', extra = ''] = process.argv;
if (!out) { console.log('usage: node tools/shot/logo.mjs <outdir> [variants] [palette] [width] [query]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const b = await launch();
const p = await b.newPage();
const mobile = +w <= 500;
await p.setViewport({ width: +w, height: mobile ? 844 : 900, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
const errs = [];
p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
p.on('pageerror', (e) => errs.push('PAGEERROR ' + e.message));
p.on('response', (r) => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url()); });
for (const v of variants) {
  await p.goto(`${BASE}/prototype/logo/?variant=${v}&palette=${palette}${extra ? '&' + extra : ''}`, { waitUntil: 'networkidle0', timeout: 60000 });
  // load the lazy images, then let the motion finish
  await p.evaluate(async () => { document.querySelectorAll('img[loading="lazy"]').forEach((i) => (i.loading = 'eager')); });
  await new Promise((r) => setTimeout(r, 3200));
  const overflow = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  await p.screenshot({ path: `${out}/${v}-${palette}-${mobile ? 'phone' : 'desk'}.png`, fullPage: true });
  console.log(v, 'overflow', overflow);
}
console.log(errs.length ? 'ERRORS\n' + [...new Set(errs)].join('\n') : 'no console errors');
await b.close();
