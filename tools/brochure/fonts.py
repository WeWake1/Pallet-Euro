"""PROTOTYPE tooling (2026-12-17): static instances of IBM Plex Sans for the brochure PDF.

Chrome's PDF writer cannot subset a variable font: it draws every glyph of one as a Type 3 outline (heavier files,
soft text in some viewers). The brochure is printed with static instances of the same variable font the site uses
(@fontsource-variable/ibm-plex-sans, latin), at the weights and widths the brochure sets, so the PDF embeds ordinary
TrueType subsets. tools/brochure/pdf.mjs serves these files to the page while it prints; the on-screen page keeps the
variable font.

The instances go to private/brochure/fonts/ (git-ignored) and are never published: IBM Plex is under the SIL Open Font
Licence with the Reserved Font Name "Plex", so a modified copy (an instance is one) may not be distributed under that
name. Embedding subsets in a document is allowed.

    python3 -I tools/brochure/fonts.py
"""
import pathlib
import sys

from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / 'node_modules/@fontsource-variable/ibm-plex-sans/files/ibm-plex-sans-latin-wdth-normal.woff2'
OUT = ROOT / 'private/brochure/fonts'

# file name, axis location, PostScript-style style name
FACES = [
    ('sans-400', {'wght': 400, 'wdth': 100}, 'Regular'),
    ('sans-500', {'wght': 500, 'wdth': 100}, 'Medium'),
    ('sans-600', {'wght': 600, 'wdth': 100}, 'SemiBold'),
    ('sans-700', {'wght': 700, 'wdth': 100}, 'Bold'),
    ('cond-700', {'wght': 700, 'wdth': 80}, 'CondBold'),   # the site's 'PE Plex Cond': font-stretch 80 %
]


def main() -> int:
    if not SRC.exists():
        print(f'missing {SRC}: run npm install', file=sys.stderr)
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    for name, loc, style in FACES:
        font = instancer.instantiateVariableFont(TTFont(SRC), loc, inplace=False)
        # name the instance after what it is, so the PDF lists the face it embeds
        names = font['name']
        for rec in list(names.names):
            if rec.nameID in (2, 4, 6, 17):
                names.removeNames(nameID=rec.nameID)
        family = names.getDebugName(16) or names.getDebugName(1) or 'IBM Plex Sans'
        names.setName(style, 2, 3, 1, 0x409)
        names.setName(f'{family} {style}', 4, 3, 1, 0x409)
        names.setName(f'{family.replace(" ", "")}-{style}', 6, 3, 1, 0x409)
        font.flavor = None
        dest = OUT / f'{name}.ttf'
        font.save(dest)
        print(f'{dest.relative_to(ROOT)}  {dest.stat().st_size // 1024} KB')
    return 0


if __name__ == '__main__':
    sys.exit(main())
