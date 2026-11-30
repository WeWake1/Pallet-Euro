// The five product categories on the home page and the Products hub (owner, 2026-11-30, decision #123), plus the
// "Others" link. Each category gets its own page under /products/<slug>/ (one page per search intent).
// Wording rules: CLAUDE.md hard rules 4 and 5. The used/repaired category makes no repair claims until the owner
// confirms what the EPAL application covers (#125). Text in {{braces}} is a visible placeholder.
import { RANGE28, type Pallet28 } from './range28';

export type Category = {
  slug: string;
  key: 'epal' | 'used' | 'custom' | 'compressed' | 'collar';
  name: string;          // card title and H1
  short: string;         // nav and small labels
  kicker: string;        // what is inside, one line
  line: string;          // one or two sentences for the card
  title: string;         // <title> of the category page (draft until the keyword research)
  description: string;   // meta description (draft)
  products: Pallet28[];  // products in the catalogue today
  img: string;           // studio render, transparent, same camera and scale for all five (tools/render/hero/categories.py)
  alt: string;
};

const by = (f: (p: Pallet28) => boolean) => RANGE28.filter(f);

export const CATEGORIES: Category[] = [
  {
    slug: 'epal-pallets',
    key: 'epal',
    name: 'EPAL pallets',
    short: 'EPAL pallets',
    kicker: 'New · EPAL 1, 2 and 3 · CP1 to CP9',
    line: 'The Euro pallet and its family, built to EPAL’s drawings: every board, block and nail where the standard puts it, heat treated to ISPM 15.',
    title: 'EPAL Euro Pallets: EPAL 1, 2, 3 and CP Pallets | Pallet Euro Packaging',
    description: 'New EPAL Euro pallets (EPAL 1, 2 and 3) and CP1 to CP9 chemical pallets, built to EPAL’s technical drawings in India and heat treated to ISPM 15.',
    products: by((p) => p.epal),
    img: '/dev/home/cats/epal',
    alt: 'A new EPAL 1 Euro pallet, 1200 × 800 mm, with the EPAL mark branded on its corner blocks',
  },
  {
    slug: 'used-epal-pallets',
    key: 'used',
    name: 'Used & repaired EPAL pallets',
    short: 'Used EPAL pallets',
    kicker: 'Second-hand · EPAL 1 and more',
    line: 'Second-hand EPAL pallets for loads that do not need new ones. How we sort and grade them: {{to confirm}}.',
    title: 'Used EPAL Pallets in India | Pallet Euro Packaging',
    description: 'Second-hand EPAL Euro pallets from Pallet Euro Packaging. {{sorting and grading to confirm}}.',
    products: [],
    img: '/dev/home/cats/used',
    alt: 'A used EPAL 1 Euro pallet with greyed, weathered boards and one fresh replacement deck board',
  },
  {
    slug: 'custom-wooden-pallets',
    key: 'custom',
    name: 'Custom wooden pallets',
    short: 'Custom pallets',
    kicker: 'Pinewood to your size · hardwood · GMA 48 × 40 in',
    line: 'Pinewood pallets made to your size and load, plus hardwood pallets and the American GMA 48 × 40 in.',
    title: 'Custom Wooden Pallets: Pinewood, Hardwood and GMA | Pallet Euro Packaging',
    description: 'Pinewood pallets made to your size and load, hardwood pallets and GMA 48 × 40 in pallets from Pallet Euro Packaging, India.',
    products: by((p) => !p.epal && p.family !== 'other').concat(by((p) => p.code === 'GMA')),
    img: '/dev/home/cats/custom',
    alt: 'A square pinewood pallet, 1120 × 1120 mm, with seven deck boards',
  },
  {
    slug: 'compressed-wood-pallets',
    key: 'compressed',
    name: 'Compressed wood pallets',
    short: 'Compressed wood',
    kicker: 'Moulded in one piece · nine hollow feet',
    line: 'Pressed in one piece from wood chips and glue. Processed wood is outside ISPM 15, so they need no heat treatment or IPPC mark.',
    title: 'Compressed Wood Pallets (Presswood) | Pallet Euro Packaging',
    description: 'Compressed wood pallets moulded from wood chips: outside ISPM 15, so no heat treatment or IPPC mark is needed. From Pallet Euro Packaging, India.',
    products: [],
    img: '/dev/home/cats/compressed',
    alt: 'A compressed wood pallet moulded in one piece, with nine hollow feet that open on the top',
  },
  {
    slug: 'pallet-collars',
    key: 'collar',
    name: 'Pallet collars',
    short: 'Pallet collars',
    kicker: 'Hinged · 1200 × 800 · stackable',
    line: 'Hinged wooden collars that turn a 1200 × 800 pallet into a box, one collar or several high, and fold flat when empty.',
    title: 'Wooden Pallet Collars 1200 × 800 | Pallet Euro Packaging',
    description: 'Hinged wooden pallet collars for 1200 × 800 pallets: stack them as high as the load needs and fold them flat when empty.',
    products: by((p) => p.code === 'PC-1208'),
    img: '/dev/home/cats/collar',
    alt: 'Two hinged wooden pallet collars stacked on an EPAL 1 pallet, making an open wooden box',
  },
];

// "Others" (owner, 2026-11-30): plastic pallets and other packaging products, a link under the five cards. Which
// items Pallet Euro will sell is open (#130): until then each line is a visible placeholder.
export const OTHERS = {
  slug: 'packaging',
  name: 'Plastic pallets and packaging materials',
  short: 'Plastic pallets & packaging',
  line: 'Plastic pallets, and the materials that hold a load together on its way: {{which items, to confirm}}.',
  candidates: ['Plastic pallets', 'Stretch film', 'PP and PET strapping', 'Strapping seals and buckles', 'Corrugated edge protectors',
    'Dunnage bags', 'Lashing belts', 'Pallet covers', 'Strapping tools', 'Plywood'],
};

export const categoryPath = (c: { slug: string }) => `/products/${c.slug}/`;
