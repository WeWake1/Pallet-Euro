// PROTOTYPE (logo round L1): the four palettes being compared. Light backgrounds only (decision #8).
// Kept in step with PALETTES in tools/render/hero/logo_wall.py (the facade renders).
// Print (Pantone) and paint (RAL) matches are made against physical swatch books at the brand-sheet stage,
// once a palette is chosen: none are claimed here.
export interface Palette {
  key: string;
  name: string;
  word: string; // the name
  mark: string; // the symbol
  tint: string; // quiet panels, paper
  paper: string; // page background
  ink: string; // body text
  note: string;
}

export const PALETTES: Palette[] = [
  { key: '1', name: 'Deep blue', word: '#0B3A9E', mark: '#0B3A9E', tint: '#EEF2FA', paper: '#FFFFFF', ink: '#0B1324',
    note: 'Today’s site colour. Deep enough to stay clear of the bright blue of pooled pallets.' },
  { key: '2', name: 'Night blue and steel', word: '#0F2742', mark: '#0F2742', tint: '#DCE6EE', paper: '#F7F9FA', ink: '#0F2742',
    note: 'From the mockups on the Figma board: near-black navy with pale steel for panels and paper.' },
  { key: '3', name: 'Black and white', word: '#111111', mark: '#111111', tint: '#F1F0EC', paper: '#FFFFFF', ink: '#111111',
    note: 'No brand colour at all: the only colour on the site would be the wood in the renders.' },
  { key: '4', name: 'Black, signal red', word: '#111111', mark: '#C8211B', tint: '#F4F1EE', paper: '#FFFFFF', ink: '#111111',
    note: 'Black name, one signal red for the symbol: the European industrial way.' },
];

export const TAGLINES = ['Made to the millimetre.', 'Built to the drawing.', 'Every board in its place.', 'Structure in motion.'];
