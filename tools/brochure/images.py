"""PROTOTYPE (2026-12-17) · the brochure's pictures: JPEG copies of the dev renders, sized for an A4 screen PDF.
Chrome puts JPEG data into a PDF as it is, while a WebP or PNG goes in uncompressed-ish, so JPEG keeps the PDF small
enough for WhatsApp and email. Transparent renders are laid on the brochure's box colour (#f1f0ed, the site's --box)
first, so they sit seamlessly in their boxes. Only renders made in this repo (dev marks: EPAL oval, IN-XXX), never the
product renders copied from the old repo (hard rule 1: they carry IN-083).

    python tools/brochure/images.py            writes public/dev/brochure/jpg/
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEV = os.path.join(ROOT, "public", "dev")
OUT = os.path.join(DEV, "brochure", "jpg")
BOX = (241, 240, 237)

# name, source under public/dev, width in px, background for transparent renders
JOBS = [
    ("cover", "inner-w/photo.webp", 2000, None),        # EPAL 1, rough-sawn, the marks in view
    ("generic", "inner-w/generic.webp", 1400, None),    # the unmarked pallet, same camera
    ("epal-photo", "inner-w/photo.webp", 1400, None),
    ("room", "r5/worlds/india.webp", 2000, None),       # the jaali room (About's opening)
    ("epal1", "home/cats-w/epal.webp", 1600, BOX),
    ("epal2", "brochure/epal2.webp", 1600, BOX),
    ("epal3", "brochure/epal3.webp", 1600, BOX),
    ("cp1", "brochure/cp1.webp", 1600, BOX),
    ("used", "home/cats-w/used.webp", 1100, BOX),
    ("custom", "home/cats-w/custom.webp", 1100, BOX),
    ("compressed", "home/cats-w/compressed.webp", 1100, BOX),
    ("collar", "home/cats-w/collar.webp", 1100, BOX),
    # "Read the pallet": two held frames of the home page's Mark film (rough-sawn look, dev marks)
    ("mark-oval", "home/mark-w/186.webp", 1200, None),  # EPAL in oval on a corner block
    ("mark-ippc", "home/mark-w/279.webp", 1200, None),  # IPPC mark, HT and IN-XXX on the middle block
]
# the eleven industries: one held frame of each load from the industries film (34 frames a load, held from frame 18)
KEYS = ["fmcg", "automotive", "pharma", "chemicals", "engineering", "food", "manufacturing", "logistics", "textiles",
        "exports", "building"]
JOBS += [(f"ind-{k}", f"r10/industries/{i * 34 + 24:03d}.webp", 1000, None) for i, k in enumerate(KEYS)]


def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for name, src, width, bg in JOBS:
        im = Image.open(os.path.join(DEV, src))
        if im.mode in ("RGBA", "LA") or "transparency" in im.info:
            im = im.convert("RGBA")
            base = Image.new("RGB", im.size, bg or (255, 255, 255))
            base.paste(im, mask=im.split()[3])
            im = base
        im = im.convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        path = os.path.join(OUT, f"{name}.jpg")
        im.save(path, "JPEG", quality=82, optimize=True, progressive=False)
        total += os.path.getsize(path)
        print(f"{name:16} {im.width}x{im.height}  {os.path.getsize(path) // 1024} KB")
    print(f"{len(JOBS)} pictures, {total // 1024} KB")


if __name__ == "__main__":
    main()
