// The logo used on the site: the final symbol (owner's file, 2026-12-14, rebuilt without the box) beside the name.
// Geometry and the name's outlines come from src/data/logo-final.json (tools/brand/final.py).
// Typeface: 4, Zalando Sans Expanded (owner, 2026-12-14, #154). Case: the owner wants to see capitals and title case in
// the header before choosing (#155), so the prototype header carries both (?lc=C | T, kept while browsing) and
// LOGO_CASE is the one shown where there is no switch (production header, favicon pages).
import data from './logo-final.json';

export const LOGO_FACE = '4';
export const LOGO_CASE: 'title' | 'upper' = 'upper';

const face = data.samples.find((s) => s.key === LOGO_FACE) ?? data.samples[0];
const pad = 2; // room for the anti-aliased edge

function lockup(which: 'title' | 'upper') {
  const lk = face[which];
  return {
    viewBox: `${-pad} ${lk.y0 - pad} ${lk.w + 2 * pad} ${lk.y1 - lk.y0 + 2 * pad}`,
    /** width / height, to size the svg from its height */
    ar: (lk.w + 2 * pad) / (lk.y1 - lk.y0 + 2 * pad),
    d: data.symbol.d + lk.text + lk.tm,
  };
}

/** Symbol and name in both cases; one path each, coloured with currentColor (black on light, white on dark). */
export const LOGOS = { C: lockup('upper'), T: lockup('title') };

/** Symbol and name in LOGO_CASE. */
export const LOGO = LOGO_CASE === 'upper' ? LOGOS.C : LOGOS.T;

/** The lockup in parts, for the entrances (#173): the symbol's five bars one by one (top to bottom) and the name,
 *  in the lockup's own coordinates (the symbol at 0..255 x 0..148, the name to its right). */
function parts(which: 'title' | 'upper') {
  const lk = face[which];
  return { ...lockup(which), bars: data.symbol.d.split('M').filter(Boolean).map((b) => 'M' + b), text: lk.text + lk.tm };
}
export const PARTS = { C: parts('upper'), T: parts('title') };

/** The symbol alone (five bars, 255 x 148). */
export const SYMBOL = { viewBox: `0 0 ${data.symbol.w} ${data.symbol.h}`, d: data.symbol.d };
