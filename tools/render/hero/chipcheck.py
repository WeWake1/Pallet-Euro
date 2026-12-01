"""Check render (2026-12-01): EPAL-family blocks in pressed wood chips (palletkit.chip_material), shown to the owner
before every scene, film and catalogue picture is re-rendered with them.

  --view whole    the EPAL 1 from the catalogue's angle, white studio
  --view corner   the left corner block and its branded EPAL mark (the Mark film's framing)
  --view centre   the middle block close up: the IPPC mark and the chip texture

  Blender -b --factory-startup --python tools/render/hero/chipcheck.py -- --recipe epal1 \
      --recipes src/data/pallet-geometry.json --out <dir> --size 1600x1000 --view whole [--test]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

pk = C.pk
scene = C.scene
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
VIEW = arg("--view", "whole")

C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=-0.2)
C.build_pallet()


def centroid(ob):
    vs = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return sum(vs, Vector()) / len(vs)


decals = [ob for ob, kind in pk.OBJECTS if kind == "decal"]
front = sorted((d for d in decals if centroid(d).y < 0), key=lambda d: centroid(d).x)
LC, CC = centroid(front[0]), centroid(front[1])

# branded marks are pressed into the block a little and are burnt brown, not grey (as in mark.py)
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

# white seamless studio with the catalogue's softboxes
C.seamless_studio(bg="#F3F2EF", floor="#EFEDE9", fade=(5.0, 14.0), bg_strength=2.6)
C.area("top", (0.0, -0.3, 3.0), 4.0, 420, look=(0, 0, 0.07))
C.area("key", (-2.2, -2.6, 3.4), 3.5, 150, look=(0, 0, 0.07))
C.area("fill", (3.0, -1.6, 1.8), 3.0, 35, look=(0, 0, 0.07))
C.area("rim", (0.8, 3.2, 2.4), 2.5, 80, look=(0, 0, 0.07))

cam = C.camera(lens=75)
if VIEW == "whole":
    az, el = math.radians(-38.0), math.radians(24.0)
    d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    target = Vector((0, 0, 0.07))
    cam.location = target + d * 3.4
    C.look_at(cam, target)
else:
    c = LC if VIEW == "corner" else CC
    off = Vector((-0.30, -0.61, 0.14)) if VIEW == "corner" else Vector((-0.10, -0.42, 0.07))
    cam.data.lens = 55 if VIEW == "corner" else 85
    cam.location = c + off
    look = c + Vector((0.05 if VIEW == "corner" else 0.0, 0, 0))
    C.look_at(cam, look)
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = (look - cam.location).length
    cam.data.dof.aperture_fstop = 5.0 if VIEW == "corner" else 8.0

C.render_to(os.path.join(C.args.out, f"{VIEW}.webp"))
