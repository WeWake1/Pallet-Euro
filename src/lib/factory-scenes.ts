// The five factory stations as isometric line drawings (timber, cutting, nailing, heat treatment, marks and loading),
// built from the EPAL 1's production geometry (src/data/pallet-geometry.json): the real board, block and stack sizes, in
// mm. Used by FactorySteps.astro (About, "Our factory") and the brochure (src/pages/prototype/brochure/). Moved here
// unchanged from FactorySteps on 2026-12-17 so both draw the same pictures.
import geometry from '../data/pallet-geometry.json';

type B = [number, number, number, number, number, number]; // x0 x1 y0 y1 z0 z1 (mm)
type Part = { role: string; x: [number, number]; y: [number, number]; z: [number, number] };
const parts = (geometry as unknown as Record<string, { parts: Part[] }>).epal1.parts;
const H = 144;
const pallet = (dx = 0, dy = 0, dz = 0): (B & { m?: string })[] => parts.map((p) => {
  const b = [p.x[0] + dx, p.x[1] + dx, p.y[0] + dy, p.y[1] + dy, p.z[0] + dz, p.z[1] + dz] as B & { m?: string };
  return b;
});
const r1 = (n: number) => Math.round(n * 10) / 10;
const iso = (x: number, y: number, z: number) => [(x - y) / Math.SQRT2, -(x + y + 2 * z) / Math.sqrt(6)];

// one drawing: boxes far to near (lower first, then by x + y descending: the viewer is at -x, -y, above), each with its
// three visible faces; optional extra line work (in mm) drawn over or under
interface Scene { boxes: (B & { m?: string })[]; under?: number[][][]; over?: number[][][]; marks?: B[] }
function draw({ boxes, under = [], over = [], marks = [] }: Scene) {
  const order = [...boxes].sort((a, b) => a[4] - b[4] || (b[0] + b[1] + b[2] + b[3]) - (a[0] + a[1] + a[2] + a[3]));
  const faces: { k: string; q: number[][] }[] = [];
  for (const [x0, x1, y0, y1, z0, z1] of order) {
    faces.push({ k: 's', q: [iso(x0, y0, z0), iso(x0, y1, z0), iso(x0, y1, z1), iso(x0, y0, z1)] });
    faces.push({ k: 'f', q: [iso(x0, y0, z0), iso(x1, y0, z0), iso(x1, y0, z1), iso(x0, y0, z1)] });
    faces.push({ k: 't', q: [iso(x0, y0, z1), iso(x1, y0, z1), iso(x1, y1, z1), iso(x0, y1, z1)] });
  }
  const lines = (ls: number[][][]) => ls.map((l) => l.map(([x, y, z]) => iso(x, y, z)));
  const U = lines(under), O = lines(over);
  // brand marks: a small plate on the front face of a block
  const M = marks.map(([x0, x1, , , z0, z1]) => [iso(x0, -400, z0), iso(x1, -400, z0), iso(x1, -400, z1), iso(x0, -400, z1)]);
  const all = [...faces.flatMap((f) => f.q), ...U.flat(), ...O.flat()];
  const minX = Math.min(...all.map((p) => p[0])), maxX = Math.max(...all.map((p) => p[0]));
  const minY = Math.min(...all.map((p) => p[1])), maxY = Math.max(...all.map((p) => p[1]));
  const W = 560, Hh = 380, m = 18;
  const k = Math.min((W - 2 * m) / (maxX - minX), (Hh - 2 * m) / (maxY - minY));
  const ox = (W - (maxX - minX) * k) / 2 - minX * k, oy = (Hh - (maxY - minY) * k) / 2 - minY * k;
  const P = (p: number[]) => `${r1(ox + p[0] * k)},${r1(oy + p[1] * k)}`;
  const path = (q: number[][], close = true) => 'M' + q.map(P).join('L') + (close ? 'Z' : '');
  return {
    vb: `0 0 ${W} ${Hh}`,
    faces: faces.map((f) => ({ k: f.k, d: path(f.q) })),
    under: U.map((l) => path(l, false)), over: O.map((l) => path(l, false)), marks: M.map((q) => path(q)),
  };
}

// 1 timber: sawn boards, stacked in layers on stickers to dry
const timber: B[] = [];
for (let L = 0; L < 4; L++) {
  const z = L * 47;
  for (let i = 0; i < 6; i++) timber.push([-600, 600, -330 + i * 115, -330 + i * 115 + 100, z, z + 22]);
  if (L < 3) for (const x of [-520, -20, 480]) timber.push([x, x + 40, -350, 370, z + 22, z + 47]);
}
// 2 cutting: every part of one EPAL 1, cut to size and laid out in rows (bottom boards, cross boards, blocks, deck)
const kit: B[] = [];
let ky = -560;
const row = (list: Part[], turn: boolean, gap: number) => {
  let x = -620, deep = 0;
  for (const p of list) {
    const l = turn ? p.y[1] - p.y[0] : p.x[1] - p.x[0], w = turn ? p.x[1] - p.x[0] : p.y[1] - p.y[0], h = p.z[1] - p.z[0];
    if (x + l > 640) { x = -620; ky += deep + 30; deep = 0; }
    kit.push([x, x + l, ky, ky + w, 0, h]);
    x += l + gap; deep = Math.max(deep, w);
  }
  ky += deep + 46;
};
row(parts.filter((p) => p.role === 'bottom'), false, 1300);
row(parts.filter((p) => p.role === 'cross'), true, 40);
row(parts.filter((p) => p.role === 'block'), false, 26);
row(parts.filter((p) => p.role === 'top'), false, 1300);
// 3 nailing: the four layers coming together
const lift: Record<string, number> = { bottom: 0, block: 150, cross: 300, top: 450 };
const nailing = parts.map((p) => [p.x[0], p.x[1], p.y[0], p.y[1], p.z[0] + lift[p.role], p.z[1] + lift[p.role]] as B);
// 4 heat treatment: a stack of three in the chamber (its floor, back walls and the front edges, dashed)
const heat = [...pallet(0, 0, 0), ...pallet(0, 0, H), ...pallet(0, 0, 2 * H)];
const C = { x0: -760, x1: 760, y0: -560, y1: 560, z1: 620 };
const chamberUnder = [
  [[C.x0, C.y1, 0], [C.x1, C.y1, 0], [C.x1, C.y1, C.z1], [C.x0, C.y1, C.z1], [C.x0, C.y1, 0]],
  [[C.x1, C.y0, 0], [C.x1, C.y1, 0]], [[C.x1, C.y0, 0], [C.x1, C.y0, C.z1], [C.x1, C.y1, C.z1]],
  [[C.x0, C.y0, 0], [C.x1, C.y0, 0]], [[C.x0, C.y0, 0], [C.x0, C.y1, 0]],
];
const heatOver = [[[C.x0, C.y0, 0], [C.x0, C.y0, C.z1], [C.x1, C.y0, C.z1]], [[C.x0, C.y0, C.z1], [C.x0, C.y1, C.z1]]];
// 5 marks and loading: a finished stack, the marks on the front blocks
const loaded = [...pallet(0, 0, 0), ...pallet(0, 0, H), ...pallet(0, 0, 2 * H), ...pallet(0, 0, 3 * H)];
const top = 3 * H;
const markBlocks: B[] = parts.filter((p) => p.role === 'block' && p.y[0] === -400).map((p) => [p.x[0] + 24, p.x[1] - 24, -400, -400, p.z[0] + top + 22, p.z[1] + top - 18]);
export const FACTORY_SCENES = [
  draw({ boxes: timber }),
  draw({ boxes: kit }),
  draw({ boxes: nailing }),
  draw({ boxes: heat, under: chamberUnder, over: heatOver }),
  draw({ boxes: loaded, marks: markBlocks }),
];
