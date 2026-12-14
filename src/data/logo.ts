// The logo used on the site: the final symbol (owner's file, 2026-12-14, rebuilt without the box) beside the name.
// Geometry and the name's outlines come from src/data/logo-final.json (tools/brand/final.py). The typeface is not
// chosen yet: until the owner picks one on /prototype/logo/, the name is set in face 1 (Switzer), title case.
// To change it, set LOGO_FACE ('1'..'6') and LOGO_CASE here; every header and footer follows.
import data from './logo-final.json';

export const LOGO_FACE = '1';
export const LOGO_CASE: 'title' | 'upper' = 'title';

const face = data.samples.find((s) => s.key === LOGO_FACE) ?? data.samples[0];
const lk = face[LOGO_CASE];
const pad = 2; // room for the anti-aliased edge

/** Symbol and name together; one path, coloured with currentColor (black on light, white on dark). */
export const LOGO = {
  viewBox: `${-pad} ${lk.y0 - pad} ${lk.w + 2 * pad} ${lk.y1 - lk.y0 + 2 * pad}`,
  /** width / height, to size the svg from its height */
  ar: (lk.w + 2 * pad) / (lk.y1 - lk.y0 + 2 * pad),
  d: data.symbol.d + lk.text + lk.tm,
};

/** The symbol alone (five bars, 255 x 148). */
export const SYMBOL = { viewBox: `0 0 ${data.symbol.w} ${data.symbol.h}`, d: data.symbol.d };
