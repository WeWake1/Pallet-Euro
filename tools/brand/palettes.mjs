// The colour palettes the owner sent on 2026-12-17 (private/owner-files/palettes/: "Blue Palettes" 01-06, "Colour
// Palettes" 01-07, "Shortlist" 01-06), turned into the site's colour roles, plus the current deep blue.
//   node tools/brand/palettes.mjs        writes src/styles/palettes.css and prints a contrast check
// Each palette keeps the designer's named colours; the site's roles are mapped from them (see ROLES below). Where a role
// needs a lighter or darker step than the palette gives (a box behind a render, muted text, a hairline), it is mixed
// from the palette's own colours, never a new hue. The Shortlist repeats five of the others: S2 = Colour 05, S3 = Colour
// 06, S4 = Blue 01, S5 = Blue 03, S6 = Blue 05 (each appears once, under its shortlist number); S1 ("your current brand
// board, using the exact values") and Colour 02 ("refined from your navy board") differ slightly, so both are here.
import fs from 'node:fs';

const hex = (h) => h.replace('#', '').match(/../g).map((x) => parseInt(x, 16));
const toHex = (c) => '#' + c.map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('');
/** a weighted mix in sRGB, like CSS color-mix(in srgb, a w%, b) */
const mix = (a, b, w) => toHex(hex(a).map((v, i) => v * w + hex(b)[i] * (1 - w)));
const lum = (h) => {
  const [r, g, b] = hex(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const contrast = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };
/** the lightest mix of `ink` into `paper` that still reads as small text (4.6:1) */
const muted = (ink, paper, from = 0.5) => { for (let w = from; w <= 1; w += 0.01) { const c = mix(ink, paper, w); if (contrast(c, paper) >= 4.6) return c; } return ink; };

// The palettes, as the PDFs name them. name: as on the PDF page; src: where it is in the PDFs; roles keep the
// designer's role names (primary, accent, secondary, neutral, surface, dark = "text / dark panels", warm = the small
// timber or signal accent, bg = background).
const P = [
  { key: 'S1', name: 'Navy and Sky (brand board, exact)', src: 'Shortlist 01', sl: true,
    c: { primary: '#0A2333', secondary: '#C0D9E5', bg: '#F2F2F2', neutral: '#D3D3D3' },
    note: 'Navy leads. Sky Blue for large surfaces. Light Grey and Silver for backgrounds and secondary panels.' },
  { key: 'S2', name: 'Deep Teal', src: 'Shortlist 02 = Colour 05', sl: true,
    c: { primary: '#0E3B43', secondary: '#9FD0D0', warmNeutral: '#E6DFD3', dark: '#0F1416', bg: '#F4F6F5' },
    note: 'Teal leads. Aqua Mist as the light accent. Ink for text and dark panels.' },
  { key: 'S3', name: 'Oxblood and Stone', src: 'Shortlist 03 = Colour 06', sl: true,
    c: { primary: '#4A1620', accent: '#B5654A', secondary: '#D8D2C8', dark: '#1B1B1D', bg: '#F6F3EF' },
    note: 'Oxblood leads. Clay as a small accent.' },
  { key: 'S4', name: 'Midnight and Ocean', src: 'Shortlist 04 = Blue 01', sl: true,
    c: { primary: '#081B2E', accent: '#1E5A8A', secondary: '#8DB8D8', surface: '#E3EDF4', bg: '#F5F8FA' },
    note: 'Midnight Navy leads. Ocean Blue for accents, rules and icons. Harbour Blue and Mist for light surfaces.' },
  { key: 'S5', name: 'Navy and Teal Blue', src: 'Shortlist 05 = Blue 03', sl: true,
    c: { primary: '#0A2540', accent: '#0E7C86', secondary: '#9AD1D4', neutral: '#DCE3E8', bg: '#F4F7F8' },
    note: 'Deep Navy leads. Teal Blue for accents and highlights. Aqua Mist for light panels.' },
  { key: 'S6', name: 'Slate Blue and Sky', src: 'Shortlist 06 = Blue 05', sl: true,
    c: { primary: '#1F2F46', accent: '#4A6FA5', secondary: '#A7C4E5', surface: '#E2E8EF', bg: '#F6F8FA' },
    note: 'Dark Slate leads. Slate Blue as accent.' },
  { key: 'B2', name: 'Cobalt Industrial', src: 'Blue 02',
    c: { primary: '#0C2340', accent: '#1D4ED8', secondary: '#93B4F0', neutral: '#D9DEE5', bg: '#F4F6F9' },
    note: 'Stronger, more energetic blue.' },
  { key: 'B4', name: 'Navy and Amber', src: 'Blue 04',
    c: { primary: '#0B2545', secondaryDark: '#13315C', warm: '#E8A33D', neutral: '#C9D3DD', bg: '#F5F6F8' },
    note: 'Blue base with a safety-signal accent (amber under 10%).' },
  { key: 'B6', name: 'Navy and Oak', src: 'Blue 06',
    c: { primary: '#0A2233', accent: '#3E6F8E', warm: '#C49A62', neutral: '#D3D4D4', bg: '#F3F4F5' },
    note: 'Your navy with a timber-tone accent (oak about 5%).' },
  { key: 'C1', name: 'Forest Green', src: 'Colour 01',
    c: { primary: '#0B2A1F', accent: '#2A7358', dark: '#111315', neutral: '#D3D4D4', bg: '#F4F5F4' },
    note: 'Refined from your green board.' },
  { key: 'C2', name: 'Navy and Sky (refined)', src: 'Colour 02',
    c: { primary: '#0A2233', secondary: '#BFD9E5', accent: '#3E6F8E', neutral: '#D3D4D4', bg: '#F3F4F5' },
    note: 'Refined from your navy board.' },
  { key: 'C3', name: 'Forest and Timber', src: 'Colour 03',
    c: { primary: '#0B2A1F', accent: '#2A7358', warm: '#C49A62', dark: '#111315', bg: '#F4F2EE' },
    note: 'Green with a wood-tone accent (oak about 5%).' },
  { key: 'C4', name: 'Graphite and Signal Orange', src: 'Colour 04',
    c: { primary: '#16181A', warm: '#F26A1B', neutral: '#C9CBCC', bg: '#F5F4F2' },
    note: 'High-visibility logistics look (orange under 10%).' },
  { key: 'C7', name: 'Slate and Ochre', src: 'Colour 07',
    c: { primary: '#2E3A44', warm: '#D1A23A', neutral: '#DADDDF', dark: '#101315', bg: '#F5F5F3' },
    note: 'Muted industrial with timber gold.' },
];

// How each palette fills the site's roles.
//   --paper  page               --card  white cards on the page      --box, --box-2  the light boxes behind renders
//   --ink    text (the palette's "text / dark panels" colour, else its primary), --ink-2 / --ink-3 muted, --line hairlines
//   --blue   the lead colour: bands, the EPAL tile, the quote card (kept under its old name so nothing else changes)
//   --btn    main buttons (the lead colour; Cobalt Industrial uses its cobalt, the point of that palette)
//   --accent links, icons, kickers, rules, drawings (must read as small text: 4.5:1 on the page, else the lead colour)
//   --signal small highlights: the reading line, markers, numbers (the palette's warm accent when it has one)
//   --tint   the light secondary: big numbers and second lines on the lead colour
//   --band   the pale bands between white sections (APC ideas), --mist a lighter step of it (the questions section)
//   --logo   the logo on the page
//   --shade  the darkest step, for the shadow over a picture
function roles(p) {
  const c = p.c; const paper = c.bg;
  const ink = c.dark ?? c.primary;
  const lead = c.primary;
  const acc = c.accent && contrast(c.accent, paper) >= 4.5 ? c.accent : (c.secondaryDark ?? lead);
  const btn = p.key === 'B2' ? c.accent : lead;
  // hover: from a near-black lead to its accent (or a lighter step); from a lighter button to a darker step
  const hover = lum(btn) < 0.04 ? (c.accent && contrast(c.accent, '#ffffff') >= 4.5 ? c.accent : mix(btn, '#ffffff', 0.82)) : mix(btn, '#000000', 0.78);
  const band = {
    S1: () => c.secondary, C2: () => c.secondary,             // "Sky Blue for large surfaces"
    S2: () => c.warmNeutral,                            // the Sand
    S3: () => mix(c.secondary, paper, 0.6),
    S4: () => c.surface, S6: () => c.surface,                 // Mist, Fog: the designer's light surfaces
    S5: () => mix(c.secondary, paper, 0.38),            // Aqua Mist, lightened for a whole band
    B2: () => mix(c.secondary, paper, 0.3),
    B4: () => mix(c.neutral, paper, 0.5), B6: () => mix(c.neutral, paper, 0.55),
    C1: () => mix(c.accent, paper, 0.12),               // a pale green (as apc-pallets.nl's pale bands)
    C3: () => mix(c.warm, paper, 0.22),                 // a pale oak
    C4: () => mix(c.neutral, paper, 0.5), C7: () => mix(c.neutral, paper, 0.6),
  }[p.key]();
  const box = {
    S1: () => mix(c.neutral, paper, 0.42), S2: () => mix(c.warmNeutral, paper, 0.62), S3: () => mix(c.secondary, paper, 0.5),
    S4: () => mix(c.surface, paper, 0.72), S5: () => mix(c.neutral, paper, 0.62), S6: () => mix(c.surface, paper, 0.8),
    B2: () => mix(c.neutral, paper, 0.55), B4: () => mix(c.neutral, paper, 0.42), B6: () => mix(c.neutral, paper, 0.5),
    C1: () => mix(c.neutral, paper, 0.5), C2: () => mix(c.neutral, paper, 0.5), C3: () => mix(c.warm, paper, 0.14),
    C4: () => mix(c.neutral, paper, 0.45), C7: () => mix(c.neutral, paper, 0.6),
  }[p.key]();
  const tint = { S1: () => c.secondary, S2: () => c.secondary, S3: () => c.secondary, S4: () => c.secondary, S5: () => c.secondary, S6: () => c.secondary,
    B2: () => c.secondary, B4: () => c.warm, B6: () => c.warm, C1: () => mix(c.accent, '#ffffff', 0.5), C2: () => c.secondary, C3: () => c.warm, C4: () => c.warm, C7: () => c.warm }[p.key]();
  return {
    '--paper': paper, '--card': '#ffffff', '--box': box, '--box-2': mix(box, ink, 0.94),
    '--ink': ink, '--ink-2': mix(ink, paper, 0.8), '--ink-3': muted(ink, paper), '--line': mix(ink, paper, 0.13),
    '--blue': lead, '--blue-deep': hover, '--blue-soft': band, '--band': band,
    '--btn': btn, '--btn-hover': hover, '--accent': acc, '--accent-deep': lum(acc) < 0.04 ? mix(acc, '#ffffff', 0.8) : mix(acc, '#000000', 0.75),
    '--signal': c.warm ?? c.accent ?? lead, '--tint': tint, '--on-blue': '#ffffff', '--on-blue-2': mix('#ffffff', lead, 0.8),
    '--logo': lead, '--shade': mix(lead, '#000000', 0.55), '--mist': mix(band, paper, 0.45),
  };
}

// The current site (unchanged): the values the components used before palettes existed.
const CURRENT = {
  '--paper': '#ffffff', '--card': '#ffffff', '--box': '#f1f0ed', '--box-2': '#e9e8e5',
  '--ink': '#0b1324', '--ink-2': '#3c4658', '--ink-3': '#7a8396', '--line': '#e3e8ef',
  '--blue': '#0b3a9e', '--blue-deep': '#072a75', '--blue-soft': '#edf2fc', '--band': '#edf2fc',
  '--btn': '#0b3a9e', '--btn-hover': '#072a75', '--accent': '#0b3a9e', '--accent-deep': '#072a75',
  '--signal': '#0b3a9e', '--tint': '#9fb6ec', '--on-blue': '#ffffff', '--on-blue-2': 'rgba(255, 255, 255, 0.82)',
  '--logo': '#000000', '--shade': '#041030', '--mist': '#f4f6fa',
};

const block = (sel, vars) => `${sel} {\n${Object.entries(vars).map(([k, v]) => `  ${k}: ${v};`).join('\n')}\n}\n`;
let css = `/* GENERATED by tools/brand/palettes.mjs from the owner's palette PDFs (2026-12-17). Do not edit by hand: edit the
   script and run it again. html[data-pal] is the prototype's global switch "Colours" (Proto.astro, Picker.astro).
   0 is the current deep blue. Every colour a component uses comes from these roles (see the script for what each does). */
${block(':root, html[data-pal="0"]', CURRENT)}
html, body { background: var(--paper); }
`;
const report = [];
for (const p of P) {
  const r = roles(p);
  css += `\n/* ${p.key} · ${p.name} (${p.src}). ${p.note} */\n` + block(`html[data-pal="${p.key}"]`, r);
  report.push([p.key.padEnd(3), p.name.padEnd(36), 'text', contrast(r['--ink'], r['--paper']).toFixed(1), 'muted', contrast(r['--ink-3'], r['--paper']).toFixed(1),
    'link', contrast(r['--accent'], r['--paper']).toFixed(1), 'button', contrast('#ffffff', r['--btn']).toFixed(1), 'band text', contrast(r['--ink'], r['--band']).toFixed(1),
    'on lead', contrast(r['--on-blue-2'], r['--blue']).toFixed(1)].join(' '));
}
fs.writeFileSync(new URL('../../src/styles/palettes.css', import.meta.url), css);
// the list the switch shows (Picker.astro imports it)
const list = [{ key: '0', name: 'Deep blue (current)' }, ...P.map((p) => ({ key: p.key, name: p.name + (p.sl ? ' ★' : '') }))];
fs.writeFileSync(new URL('../../src/data/palettes.json', import.meta.url), JSON.stringify(list, null, 1) + '\n');
console.log('contrast (WCAG; 4.5 needed for small text, 3 for large):');
console.log(report.join('\n'));
