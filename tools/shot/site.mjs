// Review shots of the prototype site pages (dev server running; PE_BASE, default http://127.0.0.1:4322).
//   node tools/shot/site.mjs <outdir> <path> [width=1440] [height=900] [target ...]
// Targets, shot in order:
//   top                    the first screen
//   entrance:0,400,900     the entrance frozen at those milliseconds (all CSS animations paused and set to the time)
//   <css selector>         that section, scrolled into view (reveals settled), as an element shot; prefix
//                          "view:" to shoot the viewport with the element's top at the top instead
//   full                   the whole page
// Prints console errors, failed requests and sideways overflow. Phones: width <= 500 (390 x 844 is the usual check).
// e.g. node tools/shot/site.mjs shots "/prototype/?entrance=C&cats=2" 1440 900 entrance:0,500,900,1300,1700 "#range"
import fs from 'node:fs';
import { launch, BASE } from './browser.mjs';

const [, , out, path, w = '1440', h = '900', ...targets] = process.argv;
if (!out || !path) { console.log('usage: node tools/shot/site.mjs <outdir> <path> [w] [h] [targets...]'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const b = await launch();
const p = await b.newPage();
const mobile = +w <= 500;
await p.setViewport({ width: +w, height: +h, deviceScaleFactor: mobile ? 2 : 1, isMobile: mobile, hasTouch: mobile });
const errs = [];
p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
p.on('pageerror', (e) => errs.push('PAGEERROR ' + e.message));
p.on('response', (r) => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url()); });
const wantsEntrance = targets.some((t) => t.startsWith('entrance:'));
if (wantsEntrance) await p.evaluateOnNewDocument(() => { window.__peHold = true; });
await p.goto(BASE + path, { waitUntil: 'networkidle0', timeout: 90000 });
// PE_CLEAN=1: no prototype switcher and no sticky header over the shots (clean pictures for docs/prototypes)
if (process.env.PE_CLEAN) await p.addStyleTag({ content: '#proto-picker { display: none !important; } header.sh { position: relative !important; }' });
const tag =(s) => s.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '').slice(0, 40) || 'shot';
const dev = mobile ? 'phone' : 'desk';
let n = 0;
const name = (t) => `${out}/${String(++n).padStart(2, '0')}-${dev}-${tag(t)}.png`;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

for (const t of targets.length ? targets : ['top']) {
  if (t === 'top') {
    await p.evaluate(() => window.scrollTo(0, 0));
    await wait(1500);
    await p.screenshot({ path: name('top') });
  } else if (t === 'full') {
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 60)); } window.scrollTo(0, 0); });
    // note: headless Chrome leaves pictures with mix-blend-mode (product renders on tinted cards) blank below the first
    // screen in a full-page shot; use "strips" to review pages that have them
    await wait(1200);
    await p.screenshot({ path: name('full'), fullPage: true });
  } else if (t === 'strips' || t.startsWith('strips:')) {
    // the whole page cut into tall strips (default 2400 px), for side-by-side review with sheet.mjs
    const sh = +(t.split(':')[1] || 2400);
    // scroll through slowly so lazy pictures load, then settle every reveal
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) { window.scrollTo(0, y); await new Promise((r) => setTimeout(r, 220)); } window.scrollTo(0, 0); });
    await p.evaluate(() => document.querySelectorAll('[data-reveal]').forEach((x) => x.classList.add('is-in')));
    await wait(1200);
    const total = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0, k = 0; y < total; y += sh, k++) {
      await p.screenshot({ path: name(`strip-${k}`), captureBeyondViewport: true, clip: { x: 0, y, width: +w, height: Math.min(sh, total - y) } });
    }
  } else if (t.startsWith('entrance:')) {
    for (const ms of t.slice(9).split(',').map(Number)) {
      await p.evaluate((ms) => {
        document.documentElement.classList.add('pe-enter');
        for (const a of document.getAnimations()) {
          const el = a.effect && a.effect.target;
          if (el && el.closest && el.closest('[data-entrance-root]')) { a.pause(); a.currentTime = ms; }
        }
      }, ms);
      await wait(250);
      await p.screenshot({ path: name(`entrance-${ms}`) });
    }
    await p.evaluate(() => document.documentElement.classList.remove('pe-enter'));
  } else {
    const view = t.startsWith('view:');
    const sel = view ? t.slice(5) : t;
    const el = await p.$(sel);
    if (!el) { errs.push('NO ELEMENT ' + sel); continue; }
    await p.evaluate((s) => { const e = document.querySelector(s); window.scrollTo(0, e.getBoundingClientRect().top + scrollY - (innerHeight > 700 ? 0 : 0)); }, sel);
    await wait(400);
    await p.evaluate((s) => document.querySelectorAll(s + ' [data-reveal]').forEach((x) => x.classList.add('is-in')), sel);
    await wait(1300);
    if (view) await p.screenshot({ path: name(sel) });
    else await el.screenshot({ path: name(sel) });
  }
}
const overflow = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
// group missing files by folder (frames still rendering), drop the browser's duplicate "Failed to load" lines
const missing = {};
const rest = [];
for (const e of errs) {
  const m = e.match(/^404 (.*)\/[^/]+$/);
  if (m) missing[m[1]] = (missing[m[1]] || 0) + 1;
  else if (!e.startsWith('Failed to load resource')) rest.push(e);
}
console.log(`${path} @${w}: ${n} shots, overflow ${overflow}px, ${rest.length} errors`);
for (const [dir, k] of Object.entries(missing)) console.log(`  404 x${k} in ${dir}/`);
for (const e of rest) console.log('  ' + e);
await b.close();
