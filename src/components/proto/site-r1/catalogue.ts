// PROTOTYPE (2026-11-30) · the catalogue for the prototype site pages: each of the 28 products with its catalogue renders
// (src/assets/products/<slug>/1-5.webp, dev marks), its geometry recipe (for drawings), its category and its page path.
import type { ImageMetadata } from 'astro';
import { RANGE28, productPath, type Pallet28 } from '../../../data/range28';
import { CATEGORIES } from '../../../data/categories';
import source from '../../../data/products-ambica-source.json';

const files = import.meta.glob<{ default: ImageMetadata }>('/src/assets/products/*/*.webp', { eager: true });
const views = (slug: string) =>
  [1, 2, 3, 4, 5].map((n) => files[`/src/assets/products/${slug}/${n}.webp`]?.default).filter(Boolean) as ImageMetadata[];
const recipeOf = Object.fromEntries((source as { slug: string; pallet: string }[]).map((s) => [s.slug, s.pallet]));

export type Item = Pallet28 & { path: string; views: ImageMetadata[]; recipe: string; category: string };

export const ITEMS: Item[] = RANGE28.map((p) => ({
  ...p,
  path: '/prototype/site-r1' + productPath(p),
  views: views(p.slug),
  recipe: recipeOf[p.slug] ?? '',
  category: CATEGORIES.find((c) => c.products.some((q) => q.slug === p.slug))?.key ?? '',
}));

export const itemBySlug = (slug: string) => ITEMS.find((i) => i.slug === slug)!;
export const size = (p: { L: number; W: number; H?: number }) => `${p.L} × ${p.W}${p.H ? ` × ${p.H}` : ''} mm`;
export const footprint = (p: { L: number; W: number }) => {
  const a = Math.max(p.L, p.W), b = Math.min(p.L, p.W);
  if (a === 1200 && b === 800) return '1200 × 800';
  if (a === 1200 && b === 1000) return '1200 × 1000';
  if (a - b <= 40) return 'square';
  return 'other';
};
