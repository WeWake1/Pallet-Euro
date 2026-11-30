// Planned guide articles: each answers one thing Indian buyers search for, and links to the products it is about.
// Titles are drafts until the keyword research (OpenSEO, docs/handoff.md section 10). Only "What makes an EPAL pallet"
// has its interactive part built (the anatomy viewer, decision #66). Facts used in the summaries are the checked ones in
// docs/decisions.md (EPAL's EPAL 1 page, 7 Nov 2026) or follow from ISPM 15's text and src/lib/containers.ts.
export type Guide = {
  slug: string;
  title: string;
  summary: string;
  diagram: 'anatomy' | 'sizes' | 'ispm' | 'container' | 'marks' | 'presswood';
  topic: 'EPAL' | 'Export' | 'Buying';
};

export const GUIDES: Guide[] = [
  {
    slug: 'what-makes-an-epal-pallet',
    title: 'What makes an EPAL pallet',
    summary: 'The EPAL 1 taken apart, layer by layer: 11 boards, 9 blocks and 78 nails, each with its size and its place.',
    diagram: 'anatomy',
    topic: 'EPAL',
  },
  {
    slug: 'epal-1-2-3-which-euro-pallet',
    title: 'EPAL 1, 2 or 3: which Euro pallet do you need?',
    summary: 'Three footprints, 1200 × 800, 1200 × 1000 and 1000 × 1200 mm: what each is built for and how much it carries.',
    diagram: 'sizes',
    topic: 'EPAL',
  },
  {
    slug: 'ispm-15-heat-treatment',
    title: 'ISPM 15 and the HT mark, explained',
    summary: 'Wood that crosses a border is heated to at least 56 °C at its core for 30 minutes, then marked. What the mark says.',
    diagram: 'ispm',
    topic: 'Export',
  },
  {
    slug: 'euro-pallets-in-a-container',
    title: 'How many Euro pallets fit in a container?',
    summary: 'Floor layouts for a 20-foot, a 40-foot and a 45-foot pallet-wide container, drawn to scale.',
    diagram: 'container',
    topic: 'Export',
  },
  {
    slug: 'reading-the-marks-on-an-epal-pallet',
    title: 'How to read the marks on an EPAL pallet',
    summary: 'The EPAL oval on the corner blocks, the IPPC mark and the producer’s licence number on the middle block, and how to check it.',
    diagram: 'marks',
    topic: 'Buying',
  },
  {
    slug: 'compressed-wood-pallets-and-ispm-15',
    title: 'Compressed wood pallets and ISPM 15',
    summary: 'Why a pallet pressed from wood chips needs no heat treatment or IPPC mark, and when it is the better choice.',
    diagram: 'presswood',
    topic: 'Export',
  },
];

export const guidePath = (g: { slug: string }) => `/guides/${g.slug}/`;
