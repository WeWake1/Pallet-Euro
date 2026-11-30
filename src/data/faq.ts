// Questions buyers ask, with answers built only from checked facts (docs/decisions.md: EPAL's EPAL 1 page, 7 Nov 2026;
// ISPM 15's text; src/lib/containers.ts) or the owner's own answers. Anything only the owner can answer is a visible
// {{placeholder}} (CLAUDE.md, hard rule 4). Used by the home page and, filtered by `on`, the category pages; the same
// text feeds the FAQPage schema.
import { CONTAINERS, floorFit } from '../lib/containers';

const fits = (id: string) => floorFit(CONTAINERS.find((c) => c.id === id)!, 1200, 800).count;

export type Faq = { q: string; a: string; on: ('home' | 'epal' | 'used' | 'custom' | 'compressed' | 'collar')[] };

export const FAQ: Faq[] = [
  {
    q: 'What is an EPAL Euro pallet?',
    a: 'A pallet built to the technical regulations of the European Pallet Association (EPAL) by a producer EPAL has licensed. The EPAL 1, the Euro pallet, measures 1200 × 800 × 144 mm and carries “EPAL in oval” branded on its left and right corner blocks.',
    on: ['home', 'epal'],
  },
  {
    q: 'How much can an EPAL 1 Euro pallet carry?',
    a: 'EPAL gives the EPAL 1 a safe working load of 1,500 kg. The pallet itself weighs about 25 kg.',
    on: ['home', 'epal'],
  },
  {
    q: 'Are EPAL pallets heat treated?',
    a: 'Yes. Every new EPAL Euro pallet has been heat treated to ISPM 15 since 1 January 2010, and its middle blocks carry the IPPC mark with HT.',
    on: ['home', 'epal'],
  },
  {
    q: 'How many Euro pallets fit in a container?',
    a: `On one tier, ${fits('20')} EPAL 1 pallets fit on the floor of a 20-foot container and ${fits('40')} in a 40-foot one: the standard layouts, with no allowance for door clearance.`,
    on: ['home', 'epal'],
  },
  {
    q: 'Do you make pallets in other sizes?',
    a: 'Yes. Pinewood pallets are made to your size and load, and the range also has hardwood pallets and the GMA 48 × 40 in. Send the size, the load and the quantity with your enquiry.',
    on: ['home', 'custom'],
  },
  {
    q: 'Do compressed wood pallets need ISPM 15 treatment?',
    a: 'No. They are pressed from wood chips with glue, heat and pressure, and ISPM 15 does not cover processed wood like this, so they need no heat treatment or IPPC mark.',
    on: ['home', 'compressed'],
  },
  {
    q: 'What is the minimum order, and how soon can you deliver?',
    a: '{{minimum order}} · {{lead time}}',
    on: ['home'],
  },
];

export function faqSchema(list: Faq[]) {
  return {
    '@type': 'FAQPage',
    mainEntity: list.filter((f) => !f.a.includes('{{')).map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };
}
