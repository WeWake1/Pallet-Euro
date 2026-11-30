"""PROTOTYPE (logo round L2, 2026-11-27): the "stack" symbols, after the owner's reference (stacked white bars, each
cut underneath like a board on legs). Ours are not copies of it: every bar is an EPAL 1 seen from its short end.

The numbers (mm, from src/data/pallet-geometry.json, short end 800 wide):
  legs (block + bottom board) at 0-100, 327.5-472.5 and 700-800, so the two fork openings are 227.5 wide;
  in the symbol a pallet is a bar 124 high with the openings cut 62 up from below, and stacked pallets sit 40 apart
  (the bar : gap : cut proportions of the reference, which also look right at 16 px).

  tools/brand/.venv/bin/python tools/brand/stack.py      (setup: see tools/brand/letters.py)
Writes src/data/logo-r2.json: per concept its pallets as separate paths (for the motion), and a small-size icon.
"""
import json
import os

from letters import rect, U, D, svg_d

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = 800.0                                    # EPAL 1 short end
LEGS = [(0, 100), (327.5, 472.5), (700, 800)]
BAR, GAP, CUT = 124.0, 40.0, 62.0


def union(ps):
    out = ps[0]
    for p in ps[1:]:
        out = U(out, p)
    return out


def pallet(x, y, w=W, bar=BAR, cut=CUT, legs=None):
    """One pallet, short end on: a bar with the fork openings cut up from below. Legs scale with the width
    unless given (a narrower pallet keeps legs at its two ends)."""
    if legs is None:
        legs = [(a * w / W, b * w / W) for a, b in LEGS]
    body = rect(x, y, x + w, y + bar)
    opens = [(legs[i][1], legs[i + 1][0]) for i in range(len(legs) - 1)]
    holes = union([rect(x + a, y + bar - cut, x + b, y + bar + 1) for a, b in opens])
    return D(body, holes)


def two_legs(w, leg=100):
    return [(0, leg), (w - leg, w)]


def pack(pallets):
    """[(path, row, x)] -> concept dict with the bounding box from the paths themselves."""
    xs, ys = [], []
    for p, _, _ in pallets:
        b = p.bounds
        xs += [b[0], b[2]]
        ys += [b[1], b[3]]
    return {
        "w": round(max(xs), 2), "h": round(max(ys), 2),
        "pallets": [{"d": svg_d(p), "row": r, "x": round(x, 2)} for p, r, x in pallets],
    }


def rows_y(n, gap=GAP, lift=None):
    """Top of each row, top row first. lift: extra space under row 0."""
    ys, y = [], 0.0
    for i in range(n):
        ys.append(y)
        y += BAR + gap + (lift if (lift and i == 0) else 0)
    return ys


def five_high():
    return pack([(pallet(0, y), i, 0) for i, y in enumerate(rows_y(5))])


def lifted():
    return pack([(pallet(0, y), i, 0) for i, y in enumerate(rows_y(5, lift=72))])


def steps():
    # each pallet one outer leg (100) further right than the one under it: the stack climbs to the right
    n = 5
    return pack([(pallet((n - 1 - i) * 100, y), i, (n - 1 - i) * 100) for i, y in enumerate(rows_y(n))])


SHORT = 340.0   # the short pallets that make the letters' stems


def letter_e(x0=0.0, w=W, short=SHORT):
    out = []
    for i, y in enumerate(rows_y(5)):
        if i % 2 == 0:
            out.append((pallet(x0, y, w), i, x0))
        else:
            out.append((pallet(x0, y, short, legs=two_legs(short, 100 * w / W)), i, x0))
    return out


def letter_p(x0=0.0, w=W, short=SHORT):
    """Rows 1 and 3 full, row 2 two short pallets with the bowl's hole between them, rows 4-5 the stem."""
    out = []
    legs = two_legs(short, 100 * w / W)
    for i, y in enumerate(rows_y(5)):
        if i in (0, 2):
            out.append((pallet(x0, y, w), i, x0))
        elif i == 1:
            out.append((pallet(x0, y, short, legs=legs), i, x0))
            out.append((pallet(x0 + w - short, y, short, legs=legs), i, x0 + w - short))
        else:
            out.append((pallet(x0, y, short, legs=legs), i, x0))
    return out


def the_e():
    return pack(letter_e())


def pe():
    w, short, gap = 560.0, 240.0, 120.0
    return pack(letter_p(0, w, short) + letter_e(w + gap, w, short))


# small-size icons: fewer, heavier pallets so the openings still read at 16-32 px
def icon_stack(n=3, lift=None, step=None):
    bar, gap, cut = 210.0, 70.0, 105.0
    out, y = [], 0.0
    for i in range(n):
        x = (n - 1 - i) * step if step else 0.0
        out.append(pallet(x, y, W, bar, cut))
        y += bar + gap + (lift if (lift and i == 0) else 0)
    p = union(out)
    b = p.bounds
    return {"w": round(b[2], 2), "h": round(b[3], 2), "d": svg_d(p)}


def icon_letters(kind):
    """The letters without the openings: at 16 px only the silhouette reads. kind "E" or "PE"."""
    bar, gap = 136.0, 46.0
    out = []
    if kind == "E":
        for i in range(5):
            y = i * (bar + gap)
            out.append(rect(0, y, 800 if i % 2 == 0 else 340, y + bar))
    else:
        w, short, x2 = 560.0, 240.0, 680.0
        for i in range(5):
            y = i * (bar + gap)
            if i in (0, 2):
                out.append(rect(0, y, w, y + bar))
            elif i == 1:
                out += [rect(0, y, short, y + bar), rect(w - short, y, w, y + bar)]
            else:
                out.append(rect(0, y, short, y + bar))
            out.append(rect(x2, y, x2 + (w if i % 2 == 0 else short), y + bar))
    p = union(out)
    b = p.bounds
    return {"w": round(b[2], 2), "h": round(b[3], 2), "d": svg_d(p)}


CONCEPTS = [
    ("A", "Five high", five_high, icon_stack(3),
     "Five EPAL 1 pallets seen from the short end, stacked. Every bar is a pallet, every cut a fork opening, "
     "with the legs where EPAL puts them: 100, 145 and 100 mm across 800."),
    ("B", "Lifted", lifted, icon_stack(3, lift=110),
     "The same stack with the top pallet lifted clear, the moment it is placed or picked up. The one gap tells "
     "the story: the pallet is moving."),
    ("C", "Steps", steps, icon_stack(3, step=150),
     "Each pallet sits one leg (100 mm) further right than the one below, so the stack climbs. The outline "
     "comes to 1200 x 780, almost exactly the EPAL 1 footprint."),
    ("D", "The E", the_e, icon_letters("E"),
     "Five pallets, two of them short: the stack reads as an E, for Euro. A letter made of the product, "
     "without drawing a pallet inside a letter."),
    ("E", "PE", pe, icon_letters("PE"),
     "Two stacks side by side spell P and E. The monogram works where the full name does not fit: the "
     "app icon, the block brand, the embroidered chest mark."),
]


def main():
    data = []
    for key, name, fn, icon, idea in CONCEPTS:
        c = fn()
        c.update({"key": key, "name": name, "idea": idea, "icon": icon})
        data.append(c)
        print(key, name, c["w"], "x", c["h"], len(c["pallets"]), "pallets")
    path = os.path.join(ROOT, "src", "data", "logo-r2.json")
    with open(path, "w") as f:
        json.dump({"concepts": data}, f, indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
