// PROTOTYPE tooling (2026-12-17): print the brochure (src/pages/prototype/brochure/[o].astro) to PDF, in portrait and
// landscape, for WhatsApp and email (#203). Needs the dev server (npm run dev) or PE_BASE pointing at a preview build.
//   node tools/brochure/pdf.mjs            -> private/brochure/pallet-euro-brochure-portrait.pdf and -landscape.pdf
//   node tools/brochure/pdf.mjs landscape  -> one orientation only
// The PDFs go to private/ (git-ignored): they carry the dev EPAL marks and must not reach the public repo (hard rule 2).
// Pictures: run tools/brochure/images.py first if public/dev/brochure/jpg/ is missing.
// Fonts: static instances of IBM Plex Sans from tools/brochure/fonts.py (private/brochure/fonts/), served to the page
// only while it prints, so the PDF embeds TrueType subsets instead of Type 3 outlines. The page's font stacks start
// with 'PE Print Sans' / 'PE Print Cond', which exist only here; on screen it uses the site's variable font.
import fs from 'node:fs';
import path from 'node:path';
import { launch, BASE } from '../shot/browser.mjs';

const out = path.resolve('private/brochure');
fs.mkdirSync(out, { recursive: true });
const which = process.argv.slice(2).filter((a) => ['portrait', 'landscape'].includes(a));
const runs = which.length ? which : ['portrait', 'landscape'];

const fontDir = path.resolve('private/brochure/fonts');
const faces = [['PE Print Sans', 'sans-400', '400 449'], ['PE Print Sans', 'sans-500', '450 549'], ['PE Print Sans', 'sans-600', '550 659'],
  ['PE Print Sans', 'sans-700', '660 900'], ['PE Print Cond', 'cond-700', '100 900']];
for (const [, f] of faces) if (!fs.existsSync(path.join(fontDir, f + '.ttf'))) throw new Error(`missing ${f}.ttf: run python3 -I tools/brochure/fonts.py`);
const fontCss = faces.map(([fam, f, w]) => `@font-face{font-family:'${fam}';font-style:normal;font-weight:${w};font-display:block;src:url(/__print-fonts/${f}.ttf) format('truetype')}`).join('');

const browser = await launch();
try {
  for (const o of runs) {
    const page = await browser.newPage();
    const errors = [];
    page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
    page.on('requestfailed', (r) => errors.push('failed: ' + r.url()));
    page.on('response', (r) => r.status() >= 400 && errors.push(`${r.status()}: ${r.url()}`));
    await page.setRequestInterception(true);
    page.on('request', (req) => {
      const u = new URL(req.url());
      if (u.pathname.startsWith('/__print-fonts/')) {
        const f = path.join(fontDir, path.basename(u.pathname));
        return fs.existsSync(f) ? req.respond({ status: 200, contentType: 'font/ttf', body: fs.readFileSync(f) }) : req.respond({ status: 404, body: '' });
      }
      return req.continue();
    });
    await page.emulateMediaType('print');
    await page.goto(`${BASE}/prototype/brochure/${o}/`, { waitUntil: 'networkidle0', timeout: 120000 });
    await page.addStyleTag({ content: fontCss });
    await page.evaluate(async (fams) => {
      await Promise.all(fams.map((f) => document.fonts.load(f)));
      await document.fonts.ready;
      await Promise.all([...document.images].map((i) => (i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; }))));
    }, ['400 10pt "PE Print Sans"', '500 10pt "PE Print Sans"', '600 10pt "PE Print Sans"', '700 10pt "PE Print Sans"', '700 10pt "PE Print Cond"']);
    const missing = await page.evaluate(() => [...document.fonts].filter((f) => f.family.includes('PE Print') && f.status !== 'loaded').map((f) => f.family + ' ' + f.weight));
    if (missing.length) errors.push('print fonts not loaded: ' + missing.join(', '));
    // every page must hold its content: report anything that runs past a page's bottom edge or its sides
    const spill = await page.evaluate(() => {
      const res = [];
      document.querySelectorAll('.pg').forEach((pg, n) => {
        const b = pg.getBoundingClientRect();
        pg.querySelectorAll('*').forEach((el) => {
          if (el.closest('[data-bleed]')) return;   // meant to run off the page
          const r = el.getBoundingClientRect();
          if (!r.width || !r.height) return;
          if (r.bottom > b.bottom + 0.5 || r.right > b.right + 0.5 || r.left < b.left - 0.5) res.push(`page ${n + 1}: <${el.tagName.toLowerCase()} class="${el.className.baseVal ?? el.className}">`);
        });
      });
      return [...new Set(res)].slice(0, 30);
    });
    const file = path.join(out, `pallet-euro-brochure-${o}.pdf`);
    await page.pdf({ path: file, preferCSSPageSize: true, printBackground: true, tagged: true, outline: false });
    const kb = Math.round(fs.statSync(file).size / 1024);
    console.log(`${o}: ${path.relative(process.cwd(), file)} (${kb} KB)`);
    if (spill.length) console.log('  outside the page:\n   ' + spill.join('\n   '));
    if (errors.length) console.log('  errors:\n   ' + errors.join('\n   '));
    await page.close();
  }
} finally {
  await browser.close();
}
