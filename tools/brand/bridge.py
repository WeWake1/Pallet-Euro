"""PROTOTYPE (logo round L3, 2026-11-28): "The Bridge", an abstract symbol with a hidden pallet.

The owner's brief after rounds 1-2 (decisions #114-#117): pure abstract, a hidden picture like the reference's,
a pallet hidden and only seen second, monumental, calm, precise, technical, bars/squares/blocks, no letters, no
circles.

The symbol: stacked bars, each one an EPAL 1 seen from its long side. The fork openings are cut up from below and
grow row by row, so they rise into two stepped arches: a bridge (two arches because an EPAL pallet has two fork
openings). The top bar stays whole, like a bridge deck. Only the bottom bar is a pallet at true proportions, so the
pallet is what you notice second.

Every number is EPAL 1's (mm, src/data/pallet-geometry.json):
  bar length 1200 (the pallet's length) and depth 145 (a deck board's width), bars 42 apart (the deck-board gap),
  openings cut 78 high (a block's height); the bottom bar's legs are 145 wide (the blocks) and its openings 382.5,
  centred at 336.25 and 863.75. The openings above grow in equal steps to that size.

  tools/brand/.venv/bin/python tools/brand/bridge.py       (setup: see tools/brand/letters.py)
Writes src/data/logo-r3.json (bars as separate paths for the motion; a small-size cut; the name as outlines in a
stand-in face, Helvetica Neue Medium from macOS, until the licensed typeface is chosen) and
tools/render/out/logo/bridge-<key>.json (one polygon per bar, mm, y up) for the Blender scenes.
"""
import json
import os

import pathops

from letters import U, svg_d

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LENGTH, BOARD, GAP, CUT = 1200.0, 145.0, 42.0, 78.0
CENTRES = (336.25, 863.75)
OPENING = 382.5


def bar_outline(y0, w, t=BOARD, cut=CUT):
    """One bar as a polygon (x right, y down), with the two openings cut up from its underside."""
    y1 = y0 + t
    if w <= 0:
        return [(0, y0), (LENGTH, y0), (LENGTH, y1), (0, y1)]
    pts = [(0, y0), (LENGTH, y0), (LENGTH, y1)]
    for c in reversed(CENTRES):     # walk the underside from right to left
        a, b = c - w / 2, c + w / 2
        pts += [(b, y1), (b, y1 - cut), (a, y1 - cut), (a, y1)]
    pts.append((0, y1))
    return pts


def bridge(n, whole=1, gap=GAP):
    """n bars; the first `whole` stay whole; the openings grow in equal steps to the EPAL opening."""
    bars = []
    steps = n - whole
    for i in range(n):
        k = i - whole + 1
        w = OPENING * k / steps if k > 0 else 0.0
        bars.append(bar_outline(i * (BOARD + gap), w))
    return bars


def poly_path(pts):
    p = pathops.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    return p


def pack(bars):
    paths = [poly_path(b) for b in bars]
    allp = U(*paths)
    x0, y0, x1, y1 = allp.bounds
    return {"w": round(x1 - x0, 2), "h": round(y1 - y0, 2),
            "bars": [{"d": svg_d(p), "row": i} for i, p in enumerate(paths)]}


VARIANTS = [
    # key, name, bars, whole, small-size cut (bars, whole, gap)
    ("A", "The Bridge, five bars", 5, 1, (3, 1, 70.0)),
    ("B", "The Bridge, six bars", 6, 1, (3, 1, 70.0)),
]


def wordmark(text="Pallet Euro", face="Helvetica Neue Medium", track=-6.0):
    """The name as outlines, for the lock-ups. A stand-in face (Helvetica Neue, from macOS) until the licensed
    typeface is chosen. Units: cap height 1000, y down, cap line at 0, baseline at 1000."""
    from fontTools.ttLib import TTCollection
    from fontTools.pens.transformPen import TransformPen
    ttc = TTCollection("/System/Library/Fonts/HelveticaNeue.ttc")
    f = next(x for x in ttc.fonts if x["name"].getDebugName(4) == face)
    gs, cmap, caph = f.getGlyphSet(), f.getBestCmap(), f["OS/2"].sCapHeight
    k = 1000.0 / caph
    x, out = 0.0, None
    for ch in text:
        g = gs[cmap[ord(ch)]]
        p = pathops.Path()
        g.draw(TransformPen(p.getPen(), (k, 0, 0, -k, x, 1000.0)))
        out = p if out is None else U(out, p)
        x += g.width * k + track
    b = out.bounds
    return {"d": svg_d(out), "x0": round(b[0], 1), "y0": round(b[1], 1), "x1": round(b[2], 1), "y1": round(b[3], 1),
            "face": face}


def main():
    out = []
    os.makedirs(os.path.join(ROOT, "tools", "render", "out", "logo"), exist_ok=True)
    for key, name, n, whole, small in VARIANTS:
        bars = bridge(n, whole)
        c = pack(bars)
        s = pack(bridge(small[0], small[1], small[2]))
        c.update({"key": key, "name": name, "small": s})
        out.append(c)
        # Blender: polygons in mm with y up, origin bottom-left
        H = c["h"]
        polys = [[(x, H - y) for x, y in b] for b in bars]
        with open(os.path.join(ROOT, "tools", "render", "out", "logo", f"bridge-{key}.json"), "w") as f:
            json.dump({"w": c["w"], "h": H, "polys": polys}, f)
        print(key, name, c["w"], "x", c["h"])
    path = os.path.join(ROOT, "src", "data", "logo-r3.json")
    word = None
    if os.path.exists("/System/Library/Fonts/HelveticaNeue.ttc"):      # the Mac; elsewhere keep the last one
        word = wordmark()
    elif os.path.exists(path):
        word = json.load(open(path)).get("word")
    with open(path, "w") as f:
        json.dump({"variants": out, "word": word}, f, indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
