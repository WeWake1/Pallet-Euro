"""PROTOTYPE (logo, 2026-12-14): the final symbol, rebuilt as exact geometry, and the type study for the name.

The owner sent the final logo (a screenshot of the designer's file: a white box holding five black bars) and asked for
it to be made properly, without the box: the bars themselves become the mark, black on white and white on dark. The
typeface of "Pallet Euro" is not decided; this tool sets the name in the candidate faces, each one aligned to the bars.

THE SYMBOL (measured from the screenshot, then made exact; unit f, x right, y down; 255 x 148):
  five bars, each 255 long and 20 high, 32 apart (so the gaps are 12): bar tops at 0, 32, 64, 96, 128.
  Each bar has an opening cut up from below, 12 deep, leaving an 8 strip on top, so the bars read as boards on two
  legs. The legs are 105, 90, 75, 60, 45 wide from the top bar down (7, 6, 5, 4, 3 steps of 15); the openings are
  45, 75, 105, 135, 165 wide, centred. Together the openings and gaps draw a stepped shape that widens downwards.
  The middle three bars have their top corners cut at 45 degrees, 8 by 8 (the depth of the top strip).
  Checked against the screenshot at 1.8588 px per f: every edge within 1-2 px.

THE NAME, beside the symbol, in two lines ("Pallet" / "Euro", the designer's layout):
  cap height 64 (two bar pitches): "Pallet" stands on the top of the third bar (cap top = top of the first bar,
  baseline y 64), "Euro" stands on the bottom of the fifth bar (cap top y 84 = bottom of the third bar, baseline
  y 148). So the third bar sits exactly between the two lines. Both lines start on one vertical, at the stems of P
  and E. Kerning from each font (HarfBuzz), plus a small tracking per face for display size. "TM" after "Pallet",
  not "(R)": the mark is not registered yet (CLAUDE.md hard rule 3, decision #92).

  tools/brand/.venv/bin/python tools/brand/final.py            writes src/data/logo-final.json
  tools/brand/.venv/bin/python tools/brand/final.py --explore  writes tools/render/out/logo/explore.svg (wide sheet)
Setup once per machine: python3 -m venv tools/brand/.venv && tools/brand/.venv/bin/pip install fonttools
skia-pathops uharfbuzz, then bash tools/brand/fetch_fonts.sh (the fonts are not in git).
"""
import json
import os
import sys

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(ROOT, 'tools', 'brand', 'fonts')

# ---------------------------------------------------------------- the symbol
L, H, PITCH, STRIP, CHAMFER = 255, 20, 32, 8, 8
LEGS = (105, 90, 75, 60, 45)
CHAMFERED = (False, True, True, True, False)
SYM_W, SYM_H = L, PITCH * 4 + H  # 255 x 148


def bar(k):
    """Bar k (0 = top) as a polygon, clockwise from the top left."""
    y0, y1, leg, c = PITCH * k, PITCH * k + H, LEGS[k], CHAMFER if CHAMFERED[k] else 0
    top = [(c, y0), (L - c, y0), (L, y0 + c)] if c else [(0, y0), (L, y0)]
    return top + [(L, y1), (L - leg, y1), (L - leg, y0 + STRIP), (leg, y0 + STRIP), (leg, y1), (0, y1)] + ([(0, y0 + c)] if c else [])


def num(v):
    s = f'{v:.2f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def poly_d(pts, dx=0.0, dy=0.0, k=1.0):
    return 'M' + 'L'.join(f'{num(x * k + dx)} {num(y * k + dy)}' for x, y in pts) + 'Z'


SYMBOL_D = ''.join(poly_d(bar(k)) for k in range(5))

# ---------------------------------------------------------------- the name
CAP, BASE1, BASE2 = 64.0, 64.0, 148.0


class Face:
    def __init__(self, file, axes=None):
        self.path = os.path.join(FONTS, file)
        blob = hb.Blob.from_file_path(self.path)
        self.face = hb.Face(blob)
        self.font = hb.Font(self.face)
        self.upem = self.face.upem
        if axes:
            self.font.set_variations(axes)
        self.cap = self.extents('H')[1]  # flat cap height in font units

    def gid(self, ch):
        return self.font.get_nominal_glyph(ord(ch))

    def extents(self, ch):
        e = self.font.get_glyph_extents(self.gid(ch))
        return e.x_bearing, e.y_bearing, e.width, e.height

    def shape(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.font, buf, {'kern': True, 'liga': False, 'calt': False})
        return list(zip(buf.glyph_infos, buf.glyph_positions))

    def line(self, text, scale, x, base, track=0.0):
        """Outlines of one line as SVG path data. x is where the first glyph's ink starts; base the baseline (y down).
        track: extra space between letters in em. Returns (d, ink right edge)."""
        glyphs = self.shape(text)
        first = self.font.get_glyph_extents(glyphs[0][0].codepoint).x_bearing
        pen_x = -first
        svg = SVGPathPen(None, ntos=num)
        bounds = BoundsPen(None)
        for i, (info, pos) in enumerate(glyphs):
            gx = pen_x + pos.x_offset
            t = (scale, 0, 0, -scale, x + gx * scale, base - pos.y_offset * scale)
            self.font.draw_glyph_with_pen(info.codepoint, TransformPen(svg, t))
            self.font.draw_glyph_with_pen(info.codepoint, TransformPen(bounds, t))
            pen_x += pos.x_advance + (track * self.upem if i < len(glyphs) - 1 else 0)
        return svg.getCommands(), bounds.bounds


def lockup(spec, caps=None):
    """The horizontal lockup: symbol, then the two-line name with TM. Returns the drawing in f units.
    caps: None = the sample's own default case."""
    caps = spec.get('caps', False) if caps is None else caps
    f = Face(spec['file'], spec.get('axes'))
    s = CAP / f.cap
    x = SYM_W + spec.get('gap', 40)
    w1, w2 = ('PALLET', 'EURO') if caps else ('Pallet', 'Euro')
    tr = spec.get('trackCaps', 0.03) if caps else spec.get('track', -0.01)
    d1, b1 = f.line(w1, s, x, BASE1, tr)
    d2, b2 = f.line(w2, s, x, BASE2, tr)
    right = max(b1[2], b2[2])
    # TM: the same family, lighter and at about half its own size; its top on the cap top of the first line
    t = Face(spec.get('tmFile', spec['file']), spec.get('tmAxes', spec.get('axes')))
    ts = (CAP / t.cap) * spec.get('tm', 0.5)
    _, ty, _, _ = t.extents('\u2122')
    tm_d, tm_b = t.line('\u2122', ts, b1[2] + CAP * 0.06, ty * ts, 0)
    right = max(right, tm_b[2])
    top = min(0.0, b1[1], tm_b[1])               # ascenders of "Pallet" rise a little above the bars
    bottom = max(float(SYM_H), b2[3])            # round letters overshoot the baseline a little
    return {'w': round(right, 2), 'h': SYM_H, 'y0': round(top, 2), 'y1': round(bottom, 2), 'text': d1 + d2, 'tm': tm_d}


def svg_file(w, y0, y1, paths, fill, pad=0.0):
    vb = f'{num(-pad)} {num(y0 - pad)} {num(w + 2 * pad)} {num(y1 - y0 + 2 * pad)}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><g fill="{fill}">'
            + ''.join(f'<path d="{d}"/>' for d in paths if d) + '</g></svg>\n')


def write_masters(samples, small_d, small4_d):
    """SVG master files (public/dev/logo/final/): the symbol and the small-size cuts in black and white, and every
    lockup in both cases. The favicon (public/favicon.svg): the four-bar cut, black, white in dark browser tabs."""
    out = os.path.join(ROOT, 'public', 'dev', 'logo', 'final')
    os.makedirs(out, exist_ok=True)
    for name, fill in (('black', '#000000'), ('white', '#ffffff')):
        open(os.path.join(out, f'symbol-{name}.svg'), 'w').write(svg_file(SYM_W, 0, SYM_H, [SYMBOL_D], fill))
        open(os.path.join(out, f'symbol-small-{name}.svg'), 'w').write(svg_file(SYM_W, 0, SYM_H, [small_d], fill))
        open(os.path.join(out, f'symbol-small4-{name}.svg'), 'w').write(svg_file(SYM_W, 0, SYM_H, [small4_d], fill))
        for sm in samples:
            for case in ('title', 'upper'):
                lk = sm[case]
                open(os.path.join(out, f'lockup-{sm["key"]}-{case}-{name}.svg'), 'w').write(
                    svg_file(lk['w'], lk['y0'], lk['y1'], [SYMBOL_D, lk['text'], lk['tm']], fill))
    pad = (SYM_W - SYM_H) / 2
    fav = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {num(-pad)} {SYM_W} {SYM_W}">'
           '<style>path{fill:#000}@media (prefers-color-scheme:dark){path{fill:#fff}}</style>'
           f'<path d="{small4_d}"/></svg>\n')
    open(os.path.join(ROOT, 'public', 'favicon.svg'), 'w').write(fav)


# The six faces shown to the owner, each at a matched weight: the stem is about 0.20 of the cap height (measured on
# the H below its crossbar), so the comparison is between faces, not weights, and the name holds its own beside the
# heavy bars. The designer's file is IBM Plex Sans Medium (stem 0.165): the Plex sample is a little heavier, to
# balance the bars now that the box has gone. Default case per face (`caps`); the page shows the other case too.
SAMPLES = [
    {'key': '1', 'face': 'Switzer', 'style': 'Semibold', 'file': 'Switzer-Semibold.otf', 'tmFile': 'Switzer-Regular.otf',
     'track': -0.012, 'trackCaps': 0.03, 'tag': 'Calm',
     'foundry': 'Indian Type Foundry, Ahmedabad', 'licence': 'Free (ITF Free Font Licence). Logos and trademark registration allowed.',
     'note': 'A Swiss neo-grotesk drawn in India: calm, exact, nothing in it that will date.'},
    {'key': '2', 'face': 'IBM Plex Sans', 'style': 'SemiBold', 'file': 'IBMPlexSans[wdth,wght].ttf', 'axes': {'wght': 600, 'wdth': 100}, 'tmAxes': {'wght': 420, 'wdth': 100},
     'track': -0.01, 'trackCaps': 0.03, 'tag': 'Engineered',
     'foundry': 'Bold Monday for IBM', 'licence': 'Free (SIL Open Font Licence). Logos allowed.',
     'note': 'Your designer\'s face, set properly. Its angled cuts echo the cut corners of the bars.'},
    {'key': '3', 'face': 'Schibsted Grotesk', 'style': 'Bold', 'file': 'SchibstedGrotesk[wght].ttf', 'axes': {'wght': 650}, 'tmAxes': {'wght': 480},
     'track': -0.012, 'trackCaps': 0.03, 'tag': 'Sturdy',
     'foundry': 'Bakken & B\u00e6ck, Oslo', 'licence': 'Free (SIL Open Font Licence). Logos allowed.',
     'note': 'A Nordic newspaper grotesk: compact, warm, confident.'},
    {'key': '4', 'face': 'Zalando Sans Expanded', 'style': 'SemiBold', 'caps': True, 'file': 'ZalandoSansExpanded[wght].ttf', 'axes': {'wght': 560}, 'tmAxes': {'wght': 420},
     'track': -0.01, 'trackCaps': 0.012, 'tag': 'Monumental',
     'foundry': 'Zalando, Berlin', 'licence': 'Free (SIL Open Font Licence). Logos allowed.',
     'note': 'Wide capitals that run as long as the bars: the monumental option.'},
    {'key': '5', 'face': 'Barlow', 'style': 'Bold', 'caps': True, 'file': 'Barlow-Bold.ttf', 'tmFile': 'Barlow-Medium.ttf',
     'track': -0.005, 'trackCaps': 0.025, 'tag': 'Industrial',
     'foundry': 'Jeremy Tribby', 'licence': 'Free (SIL Open Font Licence). Logos allowed.',
     'note': 'From the DIN family of road signs and engineering drawings: the industrial standard.'},
    {'key': '6', 'face': 'Hubot Sans', 'style': 'SemiBold', 'file': 'HubotSans[wdth,wght].ttf', 'axes': {'wght': 600, 'wdth': 100}, 'tmAxes': {'wght': 430, 'wdth': 100},
     'track': -0.006, 'trackCaps': 0.03, 'tag': 'Mechanical',
     'foundry': 'Degarism Studio for GitHub', 'licence': 'Free (SIL Open Font Licence). Logos allowed.',
     'note': 'Squared curves and flat cuts: the most technical, closest to the geometry of the bars.'},
]

# Small-size cut (32 px and below): three bars instead of five, so the openings survive. The top, middle and bottom
# bars of the symbol, thicker (36) with wider gaps (20), same 255 x 148; the middle one keeps the cut corners.
SMALL = [(0, 36, 105, 14, 0), (56, 36, 75, 14, 14), (112, 36, 45, 14, 0)]  # (top, height, leg, strip, chamfer)
# Four-bar cut (owner, 2026-12-14, #158: "three bars is too less, what about 4 bars?"): bars 26 high on a pitch of
# 122/3 (gaps 14.7), openings 16 deep, legs 105 / 85 / 65 / 45 (the openings widen by equal steps, as in the symbol),
# the two middle bars with cut corners. Same 255 x 148. Now the favicon; the board shows 3, 4 and 5 bars side by side.
SMALL4 = [(0, 26, 105, 10, 0), (122 / 3, 26, 85, 10, 10), (244 / 3, 26, 65, 10, 10), (122, 26, 45, 10, 0)]


def small_bar(top, h, leg, strip, c):
    y0, y1 = top, top + h
    t = [(c, y0), (L - c, y0), (L, y0 + c)] if c else [(0, y0), (L, y0)]
    return t + [(L, y1), (L - leg, y1), (L - leg, y0 + strip), (leg, y0 + strip), (leg, y1), (0, y1)] + ([(0, y0 + c)] if c else [])


# The long list for the explore sheet: (label, file, axes, caps)
EXPLORE = [
    ('Switzer Medium', 'Switzer-Medium.otf', None), ('Switzer Semibold', 'Switzer-Semibold.otf', None), ('Switzer Bold', 'Switzer-Bold.otf', None),
    ('Plex Sans 500', 'IBMPlexSans[wdth,wght].ttf', {'wght': 500}), ('Plex Sans 600', 'IBMPlexSans[wdth,wght].ttf', {'wght': 600}),
    ('Schibsted 600', 'SchibstedGrotesk[wght].ttf', {'wght': 600}), ('Schibsted 700', 'SchibstedGrotesk[wght].ttf', {'wght': 700}),
    ('Zalando Exp 500', 'ZalandoSansExpanded[wght].ttf', {'wght': 500}), ('Zalando Exp 650', 'ZalandoSansExpanded[wght].ttf', {'wght': 650}),
    ('Zalando 600', 'ZalandoSans[wdth,wght].ttf', {'wght': 600, 'wdth': 100}),
    ('Mona 560', 'MonaSans[wdth,wght].ttf', {'wght': 560, 'wdth': 100}), ('Mona Wide 600', 'MonaSans[wdth,wght].ttf', {'wght': 600, 'wdth': 125}),
    ('Hubot 600', 'HubotSans[wdth,wght].ttf', {'wght': 600, 'wdth': 100}), ('Hubot Wide 600', 'HubotSans[wdth,wght].ttf', {'wght': 600, 'wdth': 125}),
    ('Hanken 600', 'HankenGrotesk[wght].ttf', {'wght': 600}), ('Instrument 600', 'InstrumentSans[wdth,wght].ttf', {'wght': 600, 'wdth': 100}),
    ('Funnel Display 600', 'FunnelDisplay[wght].ttf', {'wght': 600}), ('Familjen 600', 'FamiljenGrotesk[wght].ttf', {'wght': 600}),
    ('Chivo 600', 'Chivo[wght].ttf', {'wght': 600}), ('Public Sans 600', 'PublicSans[wght].ttf', {'wght': 600}),
    ('Sofia Sans 650', 'SofiaSans[wght].ttf', {'wght': 650}), ('Rethink 600', 'RethinkSans[wght].ttf', {'wght': 600}),
    ('Barlow SemiBold', 'Barlow-SemiBold.ttf', None), ('Barlow Bold', 'Barlow-Bold.ttf', None),
]


def explore():
    """A wide sheet: every face in title case and in capitals, beside the symbol, for picking by eye."""
    cells, cw, ch, cols = [], 820, 230, 4
    n = 0
    for label, file, axes in EXPLORE:
        for caps in (False, True):
            lk = lockup({'file': file, 'axes': axes}, caps)
            x, y = (n % cols) * cw + 40, (n // cols) * ch + 40
            k = 0.95
            cells.append(f'<g transform="translate({x} {y}) scale({k})"><path d="{SYMBOL_D}"/><path d="{lk["text"]}{lk["tm"]}"/></g>'
                         f'<text x="{x}" y="{y + 176}" font-family="Helvetica" font-size="15" fill="#888">{label}{" CAPS" if caps else ""}</text>')
            n += 1
    rows = (n + cols - 1) // cols
    W, Hh = cols * cw + 40, rows * ch + 60
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}"><rect width="100%" height="100%" fill="#fff"/>' + ''.join(cells) + '</svg>'
    out = os.path.join(ROOT, 'tools', 'render', 'out', 'logo')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'explore.svg'), 'w') as fh:
        fh.write(svg)
    print('wrote tools/render/out/logo/explore.svg', W, 'x', Hh)


def main():
    if '--explore' in sys.argv:
        return explore()
    samples = []
    for spec in SAMPLES:
        meta = {k: v for k, v in spec.items() if k not in ('file', 'axes', 'tmFile', 'tmAxes', 'track', 'trackCaps', 'tm', 'gap')}
        samples.append(meta | {'caps': spec.get('caps', False), 'title': lockup(spec, False), 'upper': lockup(spec, True)})
    data = {
        'note': 'Generated by tools/brand/final.py. Symbol in f units (255 x 148); the name as outlines.',
        'symbol': {'w': SYM_W, 'h': SYM_H, 'd': SYMBOL_D, 'bars': [poly_d(bar(k)) for k in range(5)]},
        'small': {'w': SYM_W, 'h': SYM_H, 'd': ''.join(poly_d(small_bar(*b)) for b in SMALL)},
        'small4': {'w': SYM_W, 'h': SYM_H, 'd': ''.join(poly_d(small_bar(*b)) for b in SMALL4)},
        'samples': samples,
    }
    write_masters(samples, data['small']['d'], data['small4']['d'])
    path = os.path.join(ROOT, 'src', 'data', 'logo-final.json')
    with open(path, 'w') as fh:
        json.dump(data, fh, indent=1)
    print('wrote src/data/logo-final.json:', ', '.join(f"{s['key']} {s['face']} ({s['title']['w']} / {s['upper']['w']})" for s in samples))


if __name__ == '__main__':
    main()
