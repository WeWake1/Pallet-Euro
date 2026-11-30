"""Pallet Euro's own capitals, drawn from geometry (no font file involved).

Setup once:  python3 -m venv tools/brand/.venv && tools/brand/.venv/bin/pip install skia-pathops fonttools
Used by tools/brand/marks.py. Units: cap height CAP = 1000, baseline 0, y up.

The letters are a Swiss-style grotesk built for this one name (P A L E T U R O, plus C G I K N for the small
PACKAGING line): verticals heavier than horizontals, round letters overshoot the cap line and baseline, outer
curves a little squarer than a circle and inner counters squarer still, flat apex on the A, straight leg on the R.
Every glyph is a union/difference of simple shapes, computed with skia-pathops (Chrome's path engine).
"""
import math

import pathops
from fontTools.pens.basePen import BasePen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

CAP = 1000.0
UNION, DIFF, INTER = pathops.PathOp.UNION, pathops.PathOp.DIFFERENCE, pathops.PathOp.INTERSECTION


# ---------- shape helpers ----------

def rect(x0, y0, x1, y1):
    p = pathops.Path()
    p.moveTo(x0, y0); p.lineTo(x1, y0); p.lineTo(x1, y1); p.lineTo(x0, y1); p.close()
    return p


def poly(pts):
    p = pathops.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    return p


def rrect(x0, y0, x1, y1, bl=None, br=None, tr=None, tl=None, k=0.6):
    """Rectangle with optional rounded corners. Each corner is (rx, ry) or None. k = handle length as a share
    of the radius: 0.552 draws a circle quadrant, more is squarer (a superellipse-like corner)."""
    c = 1.0 - k
    p = pathops.Path()
    rbl = bl or (0, 0); rbr = br or (0, 0); rtr = tr or (0, 0); rtl = tl or (0, 0)
    p.moveTo(x0 + rbl[0], y0)
    p.lineTo(x1 - rbr[0], y0)
    if br:
        p.cubicTo(x1 - rbr[0] * c, y0, x1, y0 + rbr[1] * c, x1, y0 + rbr[1])
    p.lineTo(x1, y1 - rtr[1])
    if tr:
        p.cubicTo(x1, y1 - rtr[1] * c, x1 - rtr[0] * c, y1, x1 - rtr[0], y1)
    p.lineTo(x0 + rtl[0], y1)
    if tl:
        p.cubicTo(x0 + rtl[0] * c, y1, x0, y1 - rtl[1] * c, x0, y1 - rtl[1])
    p.lineTo(x0, y0 + rbl[1])
    if bl:
        p.cubicTo(x0, y0 + rbl[1] * c, x0 + rbl[0] * c, y0, x0 + rbl[0], y0)
    p.close()
    return p


def stroke_line(a, b, t, ext=400.0, ext_a=None):
    """A straight stroke of perpendicular thickness t along a->b, extended by ext past b and by ext_a (default ext)
    before a, to be clipped."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    nx, ny = -uy * t / 2, ux * t / 2
    ea = ext if ext_a is None else ext_a
    a2 = (a[0] - ux * ea, a[1] - uy * ea)
    b2 = (b[0] + ux * ext, b[1] + uy * ext)
    return poly([(a2[0] + nx, a2[1] + ny), (b2[0] + nx, b2[1] + ny), (b2[0] - nx, b2[1] - ny), (a2[0] - nx, a2[1] - ny)])


def U(*ps):
    out = ps[0]
    for p in ps[1:]:
        out = pathops.op(out, p, UNION)
    return out


def D(a, *bs):
    for b in bs:
        a = pathops.op(a, b, DIFF)
    return a


def I(a, b):
    return pathops.op(a, b, INTER)


def moved(p, dx=0.0, dy=0.0, s=1.0, sy=None):
    """A copy of path p scaled by s (sy) about the origin, then moved by (dx, dy)."""
    out = pathops.Path()
    p.draw(TransformPen(out.getPen(), (s, 0, 0, s if sy is None else sy, dx, dy)))
    return out


# ---------- the letters ----------

class Style:
    """Weight and proportions, in the pallet's own millimetres (cap height 1000):
    V: vertical stem, 145 = the width of an EPAL block; HB: horizontal bar; OS: overshoot of round letters;
    chamfer: 45-degree cut on every square outer corner, 17 = EPAL's corner chamfer (0 = sharp corners)."""

    def __init__(self, V=145.0, HB=124.0, OS=14.0, k_out=0.60, k_in=0.68, width=1.18, chamfer=17.0):
        self.V, self.HB, self.OS, self.k_out, self.k_in, self.w = V, HB, OS, k_out, k_in, width
        self.chamfer = chamfer


def bowl(st, x0, yb, x1, y1=CAP, r=None):
    """The closed bowl of P and R: from the stem side x0 to x1, between yb and y1, square on the stem side."""
    V, HB = st.V, st.HB
    ry = (y1 - yb) / 2
    rx = min(r or ry, (x1 - x0))
    outer = rrect(x0, yb, x1, y1, br=(rx, ry), tr=(rx, ry), k=st.k_out)
    inner = rrect(V, yb + HB, x1 - V * 0.97, y1 - HB, br=(rx - V * 0.97, ry - HB), tr=(rx - V * 0.97, ry - HB), k=st.k_in)
    return D(outer, inner)


def _glyph(ch, st):
    """Returns (path, advance width, left side bearing, right side bearing). Ink starts at x = 0."""
    V, HB, OS, w = st.V, st.HB, st.OS, st.w
    if ch == "P":
        W = 610 * w
        return U(rect(0, 0, V, CAP), bowl(st, V * 0.5, 430, W)), W, 62, 26
    if ch == "R":
        W = 628 * w
        yb = 430
        leg_t = V * 1.04
        top = (W * 0.40, yb + HB * 0.5)
        foot = (W - leg_t * 0.52, 0)
        leg = I(stroke_line(top, foot, leg_t), rect(V * 0.6, 0, W + 80, yb + HB))
        return U(rect(0, 0, V, CAP), bowl(st, V * 0.5, yb, W * 0.985), leg), W, 62, 14
    if ch == "A":
        W = 748 * w
        a = 96.0  # flat apex
        th = math.atan2(CAP, W / 2 - a / 2)
        tl, tr_ = V * 0.88 / math.sin(th), V * 0.98 / math.sin(th)
        left = poly([(0, 0), (tl, 0), (W / 2 - a / 2 + tl, CAP), (W / 2 - a / 2, CAP)])
        right = poly([(W, 0), (W / 2 + a / 2, CAP), (W / 2 + a / 2 - tr_, CAP), (W - tr_, 0)])
        hull = poly([(0, 0), (W, 0), (W / 2 + a / 2, CAP), (W / 2 - a / 2, CAP)])
        bar = I(rect(0, 236, W, 236 + HB * 0.94), hull)
        return I(U(left, right, bar), hull), W, 10, 10
    if ch == "L":
        W = 520 * w
        return U(rect(0, 0, V, CAP), rect(0, 0, W, HB)), W, 62, 12
    if ch == "E":
        W = 556 * w
        return U(rect(0, 0, V, CAP), rect(0, CAP - HB, W * 0.975, CAP), rect(0, 444, W * 0.915, 444 + HB * 0.96),
                 rect(0, 0, W, HB)), W, 62, 24
    if ch == "T":
        W = 600 * w
        return U(rect(0, CAP - HB, W, CAP), rect(W / 2 - V / 2, 0, W / 2 + V / 2, CAP)), W, 14, 14
    if ch == "U":
        W = 676 * w
        rx, ry = W / 2, 372.0
        outer = rrect(0, -OS, W, CAP, bl=(rx, ry), br=(rx, ry), k=st.k_out)
        inner = rrect(V, -OS + HB, W - V, CAP + 20, bl=(rx - V, ry - HB), br=(rx - V, ry - HB), k=st.k_in)
        return D(outer, inner), W, 56, 56
    if ch in "OCG":
        W = {"O": 776, "C": 716, "G": 748}[ch] * w
        rx, ry = W / 2, (CAP + 2 * OS) / 2
        outer = rrect(0, -OS, W, CAP + OS, bl=(rx, ry), br=(rx, ry), tr=(rx, ry), tl=(rx, ry), k=st.k_out)
        irx, iry = rx - V, ry - HB
        inner = rrect(V, -OS + HB, W - V, CAP + OS - HB, bl=(irx, iry), br=(irx, iry), tr=(irx, iry), tl=(irx, iry), k=st.k_in)
        ring = D(outer, inner)
        if ch == "O":
            return ring, W, 34, 34
        if ch == "C":
            return D(ring, rect(W * 0.5, 336, W + 50, 664)), W, 34, 22
        g = D(ring, rect(W * 0.5, 452, W + 50, 690))
        bar = I(rect(W * 0.52, 452 - HB * 0.94, W + 50, 452), outer)
        return U(g, bar), W, 34, 34
    if ch == "K":
        W = 640 * w
        arm = I(stroke_line((V * 0.3, 262), (W - V * 0.5, CAP), V * 0.96, ext_a=0), rect(0, 0, W, CAP))
        a0, a1 = (V * 0.3, 262), (W - V * 0.5, CAP)
        j = (a0[0] + (a1[0] - a0[0]) * 0.36, a0[1] + (a1[1] - a0[1]) * 0.36)  # the leg starts on the arm's centre line
        leg = I(stroke_line(j, (W - V * 0.55, 0), V * 1.02, ext_a=V * 0.3), rect(V * 0.5, 0, W, CAP))
        return U(rect(0, 0, V, CAP), arm, leg), W, 62, 8
    if ch == "I":
        return rect(0, 0, V, CAP), V, 62, 62
    if ch == "N":
        W = 676 * w
        th = math.atan2(CAP, W - V)
        t = V * 0.94 / math.sin(th)
        diag = I(poly([(0, CAP), (t, CAP), (W, 0), (W - t, 0)]), rect(0, 0, W, CAP))
        return U(rect(0, 0, V * 0.9, CAP), rect(W - V * 0.9, 0, W, CAP), diag), W, 62, 62
    raise KeyError(ch)


def glyph(ch, st):
    p, W, lsb, rsb = _glyph(ch, st)
    return (chamfer(p, st.chamfer) if st.chamfer else p), W, lsb, rsb


def chamfer(path, c):
    """Cuts every convex square corner of the ink (two axis-aligned straight edges) at 45 degrees, c units back."""
    rec = RecordingPen()
    path.draw(rec)
    # split into contours of segments: each item (kind, points)
    cons, cur = [], None
    for op, pts in rec.value:
        if op == "moveTo":
            cur = {"start": pts[0], "segs": []}
        elif op in ("lineTo", "curveTo", "qCurveTo"):
            cur["segs"].append((op, list(pts)))
        elif op in ("closePath", "endPath"):
            cons.append(cur)
    def area(con):
        pts = [con["start"]] + [sg[1][-1] for sg in con["segs"]]
        return sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) / 2
    areas = [area(cn) for cn in cons]
    outer_sign = 1 if areas[max(range(len(areas)), key=lambda i: abs(areas[i]))] > 0 else -1
    out = pathops.Path()
    for cn, ar in zip(cons, areas):
        segs = cn["segs"]
        # make the closing edge explicit, so segment n-1 ends where segment 0 starts
        if not segs or segs[-1][1][-1] != cn["start"]:
            segs = segs + [("lineTo", [cn["start"]])]
        n = len(segs)
        starts = [cn["start"]] + [sg[1][-1] for sg in segs[:-1]]
        def is_axis_line(i):
            if segs[i][0] != "lineTo":
                return False
            a, b = starts[i], segs[i][1][-1]
            return (abs(a[0] - b[0]) < 1e-6) != (abs(a[1] - b[1]) < 1e-6)
        # corner i sits at the end of segment i-1 / start of segment i
        cut = {}
        for i in range(n):
            j = (i - 1) % n
            if not (is_axis_line(i) and is_axis_line(j)):
                continue
            p = starts[i]
            a = starts[j]
            b = segs[i][1][-1]
            d1 = (p[0] - a[0], p[1] - a[1]); d2 = (b[0] - p[0], b[1] - p[1])
            cross = d1[0] * d2[1] - d1[1] * d2[0]
            sign = 1 if ar > 0 else -1
            if abs(cross) < 1e-9 or (cross > 0) != (sign > 0) or sign != outer_sign:
                continue
            l1, l2 = math.hypot(*d1), math.hypot(*d2)
            cc = min(c, l1 / 2.2, l2 / 2.2)
            cut[i] = ((p[0] - d1[0] / l1 * cc, p[1] - d1[1] / l1 * cc), (p[0] + d2[0] / l2 * cc, p[1] + d2[1] / l2 * cc))
        first = cut[0][1] if 0 in cut else starts[0]
        out.moveTo(*first)
        for i in range(n):
            k = (i + 1) % n
            op, ps = segs[i]
            end = cut[k][0] if k in cut else ps[-1]
            if op == "lineTo":
                out.lineTo(*end)
            elif op == "curveTo":
                out.cubicTo(*ps[0], *ps[1], *ps[2])
            else:
                raise ValueError(op)
            if k in cut:
                out.lineTo(*cut[k][1])
        out.close()
    return pathops.simplify(out) if hasattr(pathops, "simplify") else out


KERN = {("P", "A"): -52, ("A", "L"): 0, ("L", "L"): 0, ("L", "E"): 0, ("E", "T"): -6, ("E", "U"): 0,
        ("U", "R"): 0, ("R", "O"): -8, ("T", " "): 0, ("A", "C"): -10, ("C", "K"): 0, ("K", "A"): -14,
        ("A", "G"): -10, ("G", "I"): 0, ("I", "N"): 0, ("N", "G"): 0}


def word(text, st, track=40.0, space=300.0):
    """Lays a word out on the baseline from x = 0. Returns (path, ink width).
    track: extra space between letters (CAP units); space: word space."""
    out = pathops.Path()
    x = 0.0
    prev = None
    first = True
    for ch in text:
        if ch == " ":
            x += space
            prev = " "
            continue
        p, W, lsb, rsb = glyph(ch, st)
        if not first:
            x += lsb + KERN.get((prev, ch), 0) + track
        else:
            x = 0.0
        out = U(out, moved(p, x)) if out.verbs else moved(p, x)
        x += W + rsb
        prev = ch
        first = False
    b = out.bounds
    return out, b[2] - b[0]


# ---------- output ----------

def svg_d(path, flip_h=None):
    """SVG path data. flip_h: if given, y is flipped about it (SVG's y runs down)."""
    pen = SVGPathPen(None, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    tp = TransformPen(pen, (1, 0, 0, -1, 0, flip_h)) if flip_h is not None else pen
    path.draw(tp)
    return pen.getCommands()


class FlatPen(BasePen):
    """Collects contours as point lists, curves flattened into short straight pieces (for Blender)."""

    def __init__(self, steps=16):
        super().__init__(None)
        self.steps, self.contours, self.cur = steps, [], []

    def _moveTo(self, p):
        self.cur = [p]

    def _lineTo(self, p):
        self.cur.append(p)

    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps
            mt = 1 - t
            self.cur.append((mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
                             mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1]))

    def _closePath(self):
        if len(self.cur) > 1 and self.cur[0] == self.cur[-1]:
            self.cur.pop()
        self.contours.append(self.cur)
        self.cur = []

    _endPath = _closePath


def contours(path, steps=16):
    pen = FlatPen(steps)
    path.draw(pen)
    return pen.contours
