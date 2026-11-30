"""PROTOTYPE: the logo concepts for round L1 (2026-11-27), built from Pallet Euro's own letters (letters.py) and
the EPAL 1's real numbers (1200 x 800 footprint, 17 mm corner chamfers, 145 mm blocks, 22 mm boards, 144 mm high).

  tools/brand/.venv/bin/python tools/brand/marks.py

Writes src/data/logo-concepts.json (SVG paths for the demo page /prototype/logo/) and
tools/render/out/logo/<key>.json (flattened outlines for the Blender facade scene, tools/render/hero/logo_wall.py).
Units: the wordmark's cap height is 1000; y up while building, flipped to SVG's y-down on output.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import letters as L  # noqa: E402
from letters import CAP, D, I, U, moved, poly, rect  # noqa: E402

ST = L.Style()
TRACK, SPACE = 70.0, 330.0


def chamf_rect(x0, y0, x1, y1, c):
    """Rectangle with all four corners cut at 45 degrees by c (EPAL's corner chamfer, to scale)."""
    if c <= 0:
        return rect(x0, y0, x1, y1)
    return poly([(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)])


def bounds(*ps):
    bs = [p.bounds for p in ps if p.verbs]
    return min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)


def word(text, track=TRACK, space=SPACE, st=ST):
    p, _ = L.word(text, st, track=track, space=space)
    b = p.bounds
    return moved(p, -b[0]), b[2] - b[0]


def sub_line(width=None, cap=240.0, track=420.0):
    """The small PACKAGING line: cap height `cap`, widely tracked; if width is given, tracking is set to fill it."""
    p, w = word("PACKAGING", track=track)
    s = cap / CAP
    if width:
        # solve the tracking so the line is exactly `width` wide at this size
        n = len("PACKAGING") - 1
        natural, _ = word("PACKAGING", track=0)
        nat_w = natural.bounds[2] - natural.bounds[0]
        t = (width / s - nat_w) / n
        p, w = word("PACKAGING", track=t)
    return moved(p, 0, 0, s), w * s


# ---------- the concepts ----------
# Each returns {"parts": [(id, role, path)], "icon": [(id, role, path)], "notes": [...]}.
# role: "mark" (the symbol colour), "word" (the name), "sub" (the PACKAGING line).

def four_way():
    """A: four EPAL 1 footprints (1200 x 800) turning round a 400 x 400 square: the pinwheel."""
    g, c = 84.0, 17.0
    rs = [(0, 1200, 1200, 2000), (1200, 800, 2000, 2000), (800, 0, 2000, 800), (0, 0, 800, 1200)]
    feet = [chamf_rect(x0 + g / 2, y0 + g / 2, x1 - g / 2, y1 - g / 2, c) for x0, y0, x1, y1 in rs]
    hs = 1440.0
    s = hs / (2000 - g)
    feet = [moved(f, -g / 2 * s, -g / 2 * s - (hs - CAP) / 2, s) for f in feet]
    w, ww = word("PALLET EURO")
    gap = 560.0
    w = moved(w, hs + gap)
    sub, _ = sub_line()
    sub = moved(sub, hs + gap, -520)
    icon = [moved(f, 0, (hs - CAP) / 2) for f in feet]
    return {"parts": [(f"m{i}", "mark", f) for i, f in enumerate(feet)] + [("w", "word", w)],
            "sub": ("s", "sub", sub), "icon": [(f"m{i}", "mark", f) for i, f in enumerate(icon)]}


def hallmark():
    """B: a struck maker's mark. A solid plate in the EPAL 1 footprint, 1200 x 800 with its real 17 mm corner
    chamfers; PALLET over EURO cut out of it (recessed into the plate in 3D, like a cast nameplate)."""
    pw, ph, c = 1200.0, 800.0, 17.0
    plate_ = chamf_rect(0, 0, pw, ph, c)
    l1, w1 = word("PALLET", track=120)
    l2, w2 = word("EURO", track=120)
    s = (pw - 2 * 150) / w1
    h = CAP * s
    gap = 0.50 * h
    y0 = (ph - (2 * h + gap)) / 2
    l1 = moved(l1, (pw - w1 * s) / 2, y0 + h + gap, s)
    l2 = moved(l2, (pw - w2 * s) / 2, y0, s)
    mark = D(plate_, l1, l2)
    k = 3000.0 / pw
    return {"parts": [("b", "mark", moved(mark, 0, 0, k))], "icon": [("b", "mark", moved(mark, 0, 0, k))],
            "cut": [moved(l1, 0, 0, k), moved(l2, 0, 0, k)], "plate": moved(plate_, 0, 0, k)}


def footprint_type():
    """C: PALLET over EURO, set so the two lines fill exactly a 1200 x 800 block (the footprint, in letters)."""
    l1, w1 = word("PALLET", track=46)
    l2, w2 = word("EURO", track=46)
    B = 4800.0  # block width in units (3:2 -> 3200 high)
    s1, s2 = B / w1, B / w2
    b1, b2 = l1.bounds, l2.bounds
    h1, h2 = (b1[3] - b1[1]) * s1, (b2[3] - b2[1]) * s2
    gap = B * 2 / 3 - h1 - h2
    l2 = moved(l2, 0, -b2[1] * s2, s2)
    l1 = moved(l1, 0, h2 + gap - b1[1] * s1, s1)
    plate = chamf_rect(0, 0, 1200, 800, 17)
    icon = [("p", "mark", moved(plate, 0, 0, 4))]
    return {"parts": [("w1", "word", l1), ("w2", "word", l2)], "icon": icon, "gap": gap / B}


def corner():
    """D: the corner. A heavy corner piece with a 45-degree cut on its outer edge (EPAL's corner chamfer, enlarged),
    arms in the footprint's 3 : 2; PALLET over EURO tucked into its angle."""
    t = 290.0
    Wd, H = 1950.0, 1300.0
    cut = 0.58 * t
    brk = poly([(0, 0), (0, H - cut), (cut, H), (Wd, H), (Wd, H - t), (t, H - t), (t, 0)])
    l1, w1 = word("PALLET")
    l2, w2 = word("EURO")
    x = t + 300.0
    top = H - t - 300.0
    lead = 1360.0
    l1 = moved(l1, x, top - CAP)
    l2 = moved(l2, x, top - CAP - lead)
    sub, _ = sub_line(width=w2)
    sub = moved(sub, x, top - CAP - lead - 520)
    return {"parts": [("c", "mark", brk), ("w1", "word", l1), ("w2", "word", l2)], "sub": ("s", "sub", sub),
            "icon": [("c", "mark", brk)]}


def grain():
    """E: grain to grid. Six bands of wood grain bend round a knot on the left and run out perfectly straight
    and evenly spaced on the right: timber becoming a standard."""
    S = 1440.0
    n, tb = 6, 118.0
    gap = (S - n * tb) / (n - 1)
    xk, yk = 0.27 * S, 0.53 * S
    bands, straight = [], []
    steps = 90
    for i in range(n):
        y0 = tb / 2 + i * (tb + gap)
        side = 1 if y0 > yk else -1
        near = math.exp(-((y0 - yk) / (0.36 * S)) ** 2)
        amp = 1.05 * gap * near + 0.05 * gap
        top, bot, top_s, bot_s = [], [], [], []
        for j in range(steps + 1):
            x = S * j / steps
            fall = math.exp(-((x - xk) / (0.24 * S)) ** 2) if x > xk else math.exp(-((x - xk) / (0.30 * S)) ** 2)
            ripple = 0.10 * gap * math.sin(x / S * 9.0 + i * 1.7) * math.exp(-(x / (0.5 * S)) ** 4)
            yc = y0 + side * amp * fall + ripple * (1 - fall)
            th = tb * (1 - 0.18 * fall)  # the grain thins where it bends
            top.append((x, yc + th / 2)); bot.append((x, yc - th / 2))
            top_s.append((x, y0 + tb / 2)); bot_s.append((x, y0 - tb / 2))
        bands.append(poly(bot + top[::-1]))
        straight.append(bot_s + top_s[::-1])
    hs = S
    off = -(hs - CAP) / 2
    bands = [moved(b, 0, off) for b in bands]
    w, ww = word("PALLET EURO")
    gapx = 560.0
    w = moved(w, hs + gapx)
    sub, _ = sub_line()
    sub = moved(sub, hs + gapx, -520)
    pts_from = [L.contours(b, 1)[0] for b in bands]
    pts_to = [[(x, y + off) for x, y in s] for s in straight]
    return {"parts": [(f"m{i}", "mark", b) for i, b in enumerate(bands)] + [("w", "word", w)], "sub": ("s", "sub", sub),
            "icon": [(f"m{i}", "mark", moved(b, 0, -off)) for i, b in enumerate(bands)],
            "morph": {"from": pts_from, "to": pts_to}}


def plate():
    """F: the footprint itself. A solid 1200 x 800 plate with EPAL's 17 mm corner chamfers, to scale."""
    hp = CAP
    s = hp / 800.0
    p = moved(chamf_rect(0, 0, 1200, 800, 17), 0, 0, s)
    w, ww = word("PALLET EURO")
    gap = 420.0
    w = moved(w, 1200 * s + gap)
    sub, _ = sub_line()
    sub = moved(sub, 1200 * s + gap, -520)
    return {"parts": [("p", "mark", p), ("w", "word", w)], "sub": ("s", "sub", sub),
            "icon": [("p", "mark", p)]}


def profile():
    """G: the long side of an EPAL 1 at true scale (1200 x 144: 22 mm boards, 145 mm blocks under 22 mm
    cross boards), exactly as wide as the name, carrying it. At this size the boards come out as thick as the
    letters' stems."""
    w, ww = word("PALLET EURO")
    k = ww / 1200.0
    def side(x0, y0, k, length=1200.0, blocks=(0.0, 527.5, 1055.0)):
        parts = [rect(0, 0, length, 22), rect(0, 122, length, 144)]
        parts += [rect(b, 21, b + 145, 123) for b in blocks]  # 1 mm overlap: no hairline seam between parts
        return [moved(p, x0, y0, k) for p in parts]
    gap = 300.0
    pal = side(0, 0, k)
    hp = 144 * k
    w = moved(w, 0, hp + gap)
    ids = ["bottom", "b0", "b1", "b2", "top"]
    order = [pal[0], pal[2], pal[3], pal[4], pal[1]]
    # icon: three short sides (800 long, blocks at 0, 327.5, 655) stacked
    ik = 4.0
    icon = []
    for j in range(3):
        for i, p in enumerate(side(0, j * (144 + 36) * ik, ik, 800.0, (0.0, 327.5, 655.0))):
            icon.append((f"i{j}{i}", "mark", p))
    return {"parts": [(ids[i], "mark", p) for i, p in enumerate(order)] + [("w", "word", w)], "icon": icon}


CONCEPTS = [
    ("A", "Four-way", four_way,
     "Four EPAL 1 footprints, 1200 × 800 each, turning round a 400 × 400 square. The EPAL 1 takes forks from all four sides, and pallets interlock in a stack this way: structure in motion.",
     ["Four footprints, 1200 × 800 mm each, to scale", "Centre square 400 × 400 mm", "Corner chamfers 17 mm, to scale", "Letters: stems 145 (an EPAL block), corners cut at 17"]),
    ("B", "Hallmark", hallmark,
     "A struck maker's mark, the way European silversmiths and watchmakers sign their work. A solid plate in the EPAL 1 footprint with its real corner chamfers, the name cut out of it: made to be pressed into paper, cast in brass, burnt into wood.",
     ["Plate 1200 × 800, chamfers 17 mm, to scale", "The name cut out of the plate", "Made for blind embossing, brass and branding irons"]),
    ("C", "Footprint type", footprint_type,
     "PALLET over EURO, set so the two lines fill exactly a 1200 × 800 block. The name takes the pallet's own proportions, like the strict book covers on the moodboard.",
     ["Block exactly 3 : 2 (1200 × 800)", "Both lines justified to the same width", "Small sizes: the solid footprint"]),
    ("D", "The Corner", corner,
     "The corner of an EPAL pallet, enlarged into a heavy corner piece with a 45° cut on its outer edge. Its arms are in the footprint's 3 : 2, and the name tucks into its angle.",
     ["Arms in 3 : 2", "45° outer cut, from EPAL's corner chamfer", "The name inside the corner"]),
    ("E", "Grain to grid", grain,
     "Six bands of wood grain bend round a knot, then run out perfectly straight and evenly spaced: raw timber becoming a standard.",
     ["Six bands, equal spacing on the right", "The knot is only implied by the space round it"]),
    ("F", "The Plate", plate,
     "The footprint itself and nothing else: a solid 1200 × 800 plate with EPAL's 17 mm corner chamfers, to scale, exactly as tall as the capitals, so it reads as the name's first letter.",
     ["1200 × 800, chamfers 17 mm, to scale", "As tall as the capitals", "The most minimal of the set"]),
    ("G", "The Profile", profile,
     "The long side of an EPAL 1 at true scale, exactly as wide as the name and carrying it. At this size the boards come out as thick as the letters' stems.",
     ["1200 × 144 mm side: 22 mm boards, 145 mm blocks", "As wide as the name", "Boards ≈ letter stems"]),
]


def svg_parts(items, top):
    return [{"id": i, "role": r, "d": L.svg_d(p, flip_h=top)} for i, r, p in items]


def main():
    out, blender = [], {}
    os.makedirs(os.path.join(ROOT, "tools", "render", "out", "logo"), exist_ok=True)
    for key, name, fn, story, facts in CONCEPTS:
        c = fn()
        items = c["parts"]
        allp = [p for _, _, p in items]
        x0, y0, x1, y1 = bounds(*allp)
        # move so the ink starts at (0, 0)
        items = [(i, r, moved(p, -x0, -y0)) for i, r, p in items]
        W, H = x1 - x0, y1 - y0
        sub = c.get("sub")
        subd = None
        if sub:
            sp = moved(sub[2], -x0, -y0)
            sb = sp.bounds
            subd = {"d": L.svg_d(sp, flip_h=H), "extra": max(0.0, -sb[1])}
        ic = c["icon"]
        ix0, iy0, ix1, iy1 = bounds(*[p for _, _, p in ic])
        ic = [(i, r, moved(p, -ix0, -iy0)) for i, r, p in ic]
        IW, IH = ix1 - ix0, iy1 - iy0
        entry = {"key": key, "name": name, "story": story, "facts": facts,
                 "w": round(W, 1), "h": round(H, 1), "parts": svg_parts(items, H), "sub": subd,
                 "icon": {"w": round(IW, 1), "h": round(IH, 1), "parts": svg_parts(ic, IH)}}
        if "morph" in c:
            m = c["morph"]
            fl = lambda pts: [[round(x - x0, 1), round(H - (y - y0), 1)] for x, y in pts]
            entry["morph"] = {"from": [fl(p) for p in m["from"]], "to": [fl(p) for p in m["to"]]}
        out.append(entry)
        # Blender: outlines in units, y up, ink from (0, 0)
        # one solid per colour (the web demo keeps the parts apart for its motion; in 3D they would show seams)
        by_role = {}
        for i, r, p in items:
            by_role[r] = U(by_role[r], p) if r in by_role else p
        blender[key] = {"w": W, "h": H, "parts": [{"id": r, "role": r, "contours": L.contours(p, 18)} for r, p in by_role.items()]}
        with open(os.path.join(ROOT, "tools", "render", "out", "logo", f"{key}.json"), "w") as f:
            json.dump(blender[key], f)
        print(f"{key} {name}: {W:.0f} x {H:.0f}  icon {IW:.0f} x {IH:.0f}")
    # the letters close up, for the construction panel: "PE" at cap height 1000, with the numbers behind them
    pe, pw = word("PE")
    letters = {"w": round(pw, 1), "h": CAP, "d": L.svg_d(pe, flip_h=CAP), "stem": ST.V, "bar": ST.HB,
               "chamfer": ST.chamfer, "sharp": L.svg_d(word("PE", st=L.Style(chamfer=0))[0], flip_h=CAP)}
    with open(os.path.join(ROOT, "src", "data", "logo-concepts.json"), "w") as f:
        json.dump({"note": "PROTOTYPE, generated by tools/brand/marks.py; do not edit by hand", "concepts": out,
                   "letters": letters}, f)
    print("wrote src/data/logo-concepts.json")


if __name__ == "__main__":
    main()
