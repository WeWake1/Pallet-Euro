"""Wood look test (2026-12-14, #172 and #176): the EPAL 1 with pressed-chip blocks in one of palletkit's looks, from
the Mark film's corner framing and from the catalogue's angle, in the Mark's white studio. Shown to the owner side by
side before anything is re-rendered ("this pallet kinda looks like a toy ... it's too smooth"; "some of the pallets look
really really pale").

  Blender -b --factory-startup --python tools/render/hero/woodlook.py -- --recipe epal1 \
      --recipes src/data/pallet-geometry.json --out <dir> --size 1600x1000 --look approved|sawn|real|warm [--test]
      [--pine-tex Wood096|Wood061|Wood098 --textures DIR]
  writes <out>/<look>-<texture>-corner.webp, -whole.webp and -deck.webp
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
from mathutils import Vector  # noqa: E402

pk = C.pk
LOOK = pk.LOOK

C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=-0.2)
C.build_pallet()


def centroid(ob):
    vs = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return sum(vs, Vector()) / len(vs)


decals = [ob for ob, kind in pk.OBJECTS if kind == "decal"]
front = sorted((d for d in decals if centroid(d).y < 0), key=lambda d: centroid(d).x)
LC = centroid(front[0])

# branded marks are pressed into the block a little and burnt brown (as in mark.py and chipcheck.py)
for m in {d.data.materials[0] for d in decals}:
    nn, ll = m.node_tree.nodes, m.node_tree.links
    tex = next(x for x in nn if x.type == "TEX_IMAGE")
    bump = nn.new("ShaderNodeBump")
    bump.invert = True
    bump.inputs["Strength"].default_value = 0.8
    bump.inputs["Distance"].default_value = 0.0006
    ll.new(tex.outputs["Alpha"], bump.inputs["Height"])
    ll.new(bump.outputs["Normal"], nn["Principled BSDF"].inputs["Normal"])
    char = nn.new("ShaderNodeMix")
    char.data_type = "RGBA"
    char.inputs["Factor"].default_value = 0.75
    ll.new(tex.outputs["Color"], char.inputs[6])
    char.inputs[7].default_value = (*C.srgb("#2B1B12"), 1)
    ll.new(pk.out_of_type(char, "RGBA"), nn["Principled BSDF"].inputs["Base Color"])

# the white studio of the Mark and the catalogue
C.seamless_studio(bg="#F3F2EF", floor="#EFEDE9", fade=(5.0, 14.0), bg_strength=2.6)
C.area("top", (0.0, -0.3, 3.0), 4.0, 420, look=(0, 0, 0.07))
C.area("key", (-2.2, -2.6, 3.4), 3.5, 150, look=(0, 0, 0.07))
C.area("fill", (3.0, -1.6, 1.8), 3.0, 35, look=(0, 0, 0.07))
C.area("rim", (0.8, 3.2, 2.4), 2.5, 80, look=(0, 0, 0.07))

cam = C.camera(lens=75)
for view in ("corner", "whole", "deck"):
    cam.data.dof.use_dof = view != "whole"
    if view == "whole":
        cam.data.lens = 75
        az, el = math.radians(-38.0), math.radians(24.0)
        d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
        target = Vector((0, 0, 0.07))
        cam.location = target + d * 3.4
        C.look_at(cam, target)
    elif view == "corner":   # the Mark's framing: the left corner block with its EPAL mark
        cam.data.lens = 55
        cam.location = LC + Vector((-0.30, -0.61, 0.14))
        look = LC + Vector((0.05, 0, 0))
        C.look_at(cam, look)
        cam.data.dof.focus_distance = (look - cam.location).length
        cam.data.dof.aperture_fstop = 5.0
    else:                    # low along the deck: the boards' surface, nails and edges, where a toy look shows most
        cam.data.lens = 50
        look = Vector((-0.25, -0.30, 0.15))
        cam.location = Vector((-0.75, -0.78, 0.30))
        C.look_at(cam, look)
        cam.data.dof.focus_distance = (look - cam.location).length
        cam.data.dof.aperture_fstop = 4.0
    C.render_to(os.path.join(C.args.out, f"{LOOK}-{pk.args.pine_tex}-{view}.webp"))
