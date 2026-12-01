"""PROTOTYPE (2026-11-30) · the five product categories on the home page, one picture each, all from the same camera,
light and scale, on a transparent background with a soft contact shadow (so a page can set them on white, on mist,
or side by side on one floor line):

  --item epal        a new EPAL 1 (EPAL and IPPC marks from brand.json: dev marks until the licence)
  --item used        the same EPAL 1, used: lightly greyed and grimy timber, one fresh deck board (a replacement)
  --item custom      a heat-treated pinewood pallet in another size (recipe pw03, 1120 x 1120, IPPC mark only)
  --item compressed  a compressed (moulded) wood pallet: a one-piece deck with nine hollow feet; built here, no recipe
  --item collar      two pallet collars on an EPAL 1

One Blender process per item (palletkit builds the recipe given by --recipe):
  Blender -b --factory-startup --python tools/render/hero/categories.py -- --recipe epal1 \
      --recipes src/data/pallet-geometry.json --out public/dev/home/cats --size 1600x1200 --item epal [--test]
run.py knows the settings: python tools/render/run.py cats
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import bmesh  # noqa: E402
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

pk = C.pk
scene = C.scene
arg = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
ITEM = arg("--item", "epal")

C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=-0.3, transparent=True)


# ------------------------------------------------------------------ materials
def weathered(name, grey=0.5, grime=0.85, tint=0.92):
    """The approved spruce, aged (copied from inspect.py, where it makes the worn "before" pallet; gentler here)."""
    m = pk.wood_material(name, "pine", tint=tint)
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    src = bsdf.inputs["Base Color"].links[0].from_socket
    geo = n.new("ShaderNodeNewGeometry")
    fade = n.new("ShaderNodeMix")
    fade.data_type = "RGBA"
    fade.inputs["Factor"].default_value = grey
    l.new(src, fade.inputs["A"])
    fade.inputs["B"].default_value = (*C.srgb("#7F7768"), 1)
    nz = n.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 14.0
    nz.inputs["Detail"].default_value = 9.0
    nz.inputs["Roughness"].default_value = 0.65
    l.new(geo.outputs["Position"], nz.inputs["Vector"])
    rp = n.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.40
    rp.color_ramp.elements[0].color = (1, 1, 1, 1)
    rp.color_ramp.elements[1].position = 0.9
    rp.color_ramp.elements[1].color = (*C.srgb("#6E6253"), 1)
    l.new(nz.outputs["Fac"], rp.inputs["Fac"])
    dirt = n.new("ShaderNodeMix")
    dirt.data_type = "RGBA"
    dirt.blend_type = "MULTIPLY"
    dirt.inputs["Factor"].default_value = grime
    l.new(fade.outputs["Result"], dirt.inputs["A"])
    l.new(rp.outputs["Color"], dirt.inputs["B"])
    # use leaves dirt where boards meet and in the corners (ambient occlusion), and faint streaks along the grain
    ao = n.new("ShaderNodeAmbientOcclusion")
    ao.inputs["Distance"].default_value = 0.03
    aor = n.new("ShaderNodeValToRGB")
    aor.color_ramp.elements[0].position = 0.35
    aor.color_ramp.elements[0].color = (*C.srgb("#5A4C3C"), 1)
    aor.color_ramp.elements[1].position = 0.95
    aor.color_ramp.elements[1].color = (1, 1, 1, 1)
    l.new(ao.outputs["AO"], aor.inputs["Fac"])
    crev = n.new("ShaderNodeMix")
    crev.data_type = "RGBA"
    crev.blend_type = "MULTIPLY"
    crev.inputs["Factor"].default_value = 0.75 * grime
    l.new(dirt.outputs["Result"], crev.inputs["A"])
    l.new(aor.outputs["Color"], crev.inputs["B"])
    stretch = n.new("ShaderNodeVectorMath")
    stretch.operation = "MULTIPLY"
    l.new(geo.outputs["Position"], stretch.inputs[0])
    stretch.inputs[1].default_value = (1.5, 40.0, 40.0)
    streak = n.new("ShaderNodeTexNoise")
    streak.inputs["Scale"].default_value = 1.0
    streak.inputs["Detail"].default_value = 6.0
    l.new(stretch.outputs[0], streak.inputs["Vector"])
    sr = n.new("ShaderNodeValToRGB")
    sr.color_ramp.elements[0].position = 0.45
    sr.color_ramp.elements[0].color = (1, 1, 1, 1)
    sr.color_ramp.elements[1].position = 0.75
    sr.color_ramp.elements[1].color = (*C.srgb("#8E8170"), 1)
    l.new(streak.outputs["Fac"], sr.inputs["Fac"])
    st = n.new("ShaderNodeMix")
    st.data_type = "RGBA"
    st.blend_type = "MULTIPLY"
    st.inputs["Factor"].default_value = 0.6 * grime
    l.new(crev.outputs["Result"], st.inputs["A"])
    l.new(sr.outputs["Color"], st.inputs["B"])
    l.new(st.outputs["Result"], bsdf.inputs["Base Color"])
    rough = bsdf.inputs["Roughness"]
    for lk in list(rough.links):
        l.remove(lk)
    rough.default_value = 0.9
    return m


# ------------------------------------------------------------------ the compressed wood pallet (no recipe: built here)
# Rebuilt 2026-12-01 after the owner found the first one "completely wrong". Form and sizes from INKA's F8 LF (product
# page, photos and plan, inka-paletten.com; docs/decisions.md 2026-12-01): a one-piece moulded shell, 1200 x 800 x 135,
# a raised rim, stiffening channels pressed into the deck (the X pattern of INKA's and Litco's photos), nine hollow
# tapered feet with stadium-shaped openings, 100 mm fork clearance; feet about 196-200 mm long and 80-86 mm wide at the
# floor along the 1200 and 800 sides. Built as a height map of the top surface over a 3 mm grid, then thickened.
import numpy as np  # noqa: E402

PW = dict(L=1200.0, W=800.0, H=135.0, plate=114.0, clear=100.0, t=8.0, rim_w=46.0, corner_r=40.0,
          foot_a=58.0, foot_r=66.0, foot_run=26.0, chan_w=40.0, chan_d=26.0)
FEET = [(x, y) for x in (-428.0, 0.0, 428.0) for y in (-288.0, 0.0, 288.0)]


def _bezier(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)


def _channels():
    """Centre lines of the pressed channels (mm): along each long edge, corner foot to middle foot to corner foot,
    bowing inward; along each short edge likewise; and four curves from the corner feet sweeping to the centre foot."""
    paths = []
    for sy in (-1, 1):
        for sx in (-1, 1):
            paths.append(_bezier((sx * 428, sy * 288), (sx * 214, sy * 218), (0, sy * 288)))          # long edge, inner
            paths.append(_bezier((sx * 428, sy * 250), (sx * 220, sy * 330), (0, sy * 252)))          # long edge, outer
            paths.append(_bezier((sx * 428, sy * 288), (sx * 330, sy * 150), (sx * 428, 0)))          # short edge
            paths.append(_bezier((sx * 428, sy * 288), (sx * 150, sy * 230), (0, 0)))                 # corner to centre
    paths.append(_bezier((-428, 0), (0, 40), (428, 0)))                                                  # across the middle
    paths.append(_bezier((-428, 0), (0, -40), (428, 0)))
    return paths


def _seg_dist(px, py, path):
    d = np.full(px.shape, 1e9)
    for (ax, ay), (bx, by) in zip(path[:-1], path[1:]):
        vx, vy = bx - ax, by - ay
        t = np.clip(((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy + 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(px - ax - t * vx, py - ay - t * vy))
    return d


def _smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def build_compressed():
    P = PW
    step = 3.0
    xs = np.arange(-P["L"] / 2, P["L"] / 2 + 0.01, step)
    ys = np.arange(-P["W"] / 2, P["W"] / 2 + 0.01, step)
    gx, gy = np.meshgrid(xs, ys)                                   # shape (ny, nx)
    # rim: distance inside the rounded outline
    R = P["corner_r"]
    qx, qy = np.abs(gx) - (P["L"] / 2 - R), np.abs(gy) - (P["W"] / 2 - R)
    sd = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - R
    e = -sd                                                        # 0 at the edge, growing inward
    skirt = P["clear"] + (P["H"] - P["clear"]) * _smooth(0.0, 5.0, e)              # the edge drops to 100 mm
    lip = P["H"] - (P["H"] - P["plate"]) * _smooth(14.0, P["rim_w"], e)            # rounded lip down to the plate
    z = np.where(e < 5.0, skirt, lip)
    # channels pressed into the plate
    cd = np.full(gx.shape, 1e9)
    for path in _channels():
        cd = np.minimum(cd, _seg_dist(gx, gy, path))
    w = P["chan_w"]
    groove = np.where(cd < w, P["chan_d"] * 0.5 * (1 + np.cos(np.pi * np.minimum(cd, w) / w)), 0.0)
    z = z - groove * _smooth(P["rim_w"] - 6, P["rim_w"] + 14, e)
    # nine hollow tapered feet (capsules along x at the top of the cup)
    for fx, fy in FEET:
        u, v = gx - fx, gy - fy
        d = np.hypot(np.maximum(np.abs(u) - P["foot_a"], 0), v) - P["foot_r"]      # < 0 inside the top outline
        k = _smooth(0.0, 1.0, np.clip(-d / P["foot_run"], 0, 1))                  # 0 at the top edge, 1 at the floor
        cup = P["plate"] - (P["plate"] - P["t"]) * k
        fillet = np.where((d > 0) & (d < 8), P["plate"] - 3.0 * (1 - d / 8.0), 1e9)   # soften the cup's top edge
        z = np.minimum(z, np.where(d <= 0, cup, fillet))
    ny, nx = gx.shape
    verts = np.stack([gx.ravel(), gy.ravel(), z.ravel()], 1) * pk.MM
    idx = np.arange(ny * nx).reshape(ny, nx)
    faces = np.stack([idx[:-1, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel(), idx[1:, :-1].ravel()], 1)
    me = bpy.data.meshes.new("presswood")
    me.from_pydata(verts.tolist(), [], faces.tolist())
    me.update()
    for poly in me.polygons:
        poly.use_smooth = True
    ob = bpy.data.objects.new("presswood", me)
    scene.collection.objects.link(ob)
    so = ob.modifiers.new("shell", "SOLIDIFY")
    so.thickness = P["t"] * pk.MM
    so.offset = -1
    so.use_even_offset = True
    so.use_quality_normals = True
    ob.data.materials.append(pk.chip_tex_material("presswood", tex="Chipboard003", tile=0.42, press=True, hue=0.518, sat=1.05, value=0.74))
    return ob


# ------------------------------------------------------------------ the item
if ITEM == "compressed":
    build_compressed()
elif ITEM == "collar":
    pk.build_collar(stack=2, on_pallet=True)
else:
    C.build_pallet()
    if ITEM == "used":
        old = weathered("used", grey=0.62, grime=1.0, tint=0.9)
        old_block = pk.chip_tex_material("used_chip", age=0.8)       # EPAL blocks are pressed chips (2026-12-01)
        woods = [ob for ob, kind in pk.OBJECTS if kind == "wood"]
        tops = sorted((ob for ob in woods if ob.matrix_world.translation.z > 0.12), key=lambda o: o.matrix_world.translation.y)
        fresh = tops[1] if len(tops) > 2 else None    # one replaced deck board, left in the fresh spruce
        for ob in woods:
            if ob is fresh:
                continue
            is_block = ob.data.materials[0].name.startswith("block")
            ob.data.materials[0] = old_block if is_block else old
        rust = pk.plain_material("rusty_nail", "#6E4B34", metallic=0.35, roughness=0.82)   # old nail heads
        for ob, kind in pk.OBJECTS:
            if kind == "nail":
                ob.data.materials[0] = rust

# ------------------------------------------------------------------ studio: the catalogue's softboxes, a shadow-catcher floor
C.world("#F4F4F4", 0.45)
floor = C.plane("floor", 30, 30)
floor.is_shadow_catcher = True
C.area("top", (0.0, -0.3, 3.0), 4.0, 300, look=(0, 0, 0.07))      # less top light than the catalogue, more key:
C.area("key", (-2.2, -2.6, 3.4), 3.5, 260, look=(0, 0, 0.07))     # pressed shapes and chips read (2026-12-01)
C.area("fill", (3.0, -1.6, 1.8), 3.0, 35, look=(0, 0, 0.07))
C.area("rim", (0.8, 3.2, 2.4), 2.5, 80, look=(0, 0, 0.07))

# one camera for every item, so the five sit at the same scale (framed for the largest: the collar box)
cam = C.camera(lens=75)
az, el = math.radians(-38.0), math.radians(24.0)
direction = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
target = Vector((0, 0, 0.16))
cam.location = target + direction * 4.25
C.look_at(cam, target)

# Render to a PNG first, then fade the soft floor shadow out before it reaches the frame edge (a tall object's shadow
# otherwise stops at the edge in a visible straight line). Only semi-transparent pixels (the shadow) are faded; the
# object itself (alpha ~1) is never touched.
import numpy as np  # noqa: E402

tmp = os.path.join(C.args.out, f"_{ITEM}.png")
s = scene.render.image_settings
s.file_format, s.color_mode, s.color_depth = "PNG", "RGBA", "8"
scene.render.filepath = tmp
bpy.ops.render.render(write_still=True)
img = bpy.data.images.load(tmp)
w, h = img.size
px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
yy, xx = np.mgrid[0:h, 0:w]
r = np.sqrt(((xx + 0.5) / w - 0.5) ** 2 / 0.25 + ((yy + 0.5) / h - 0.5) ** 2 / 0.25)   # 1.0 at the edge midpoints
t = np.clip((r - 0.78) / (1.0 - 0.78), 0.0, 1.0)
fade = 1.0 - t * t * (3 - 2 * t)
a = px[..., 3]
px[..., 3] = np.where(a > 0.985, a, a * fade)
img.pixels.foreach_set(px.ravel())
out = os.path.join(C.args.out, f"{ITEM}.webp")
img.file_format = "WEBP"                       # save the pixels as they are (save_render would apply AgX a second time)
try:
    img.save(filepath=out, quality=C.args.quality)
except TypeError:                              # older Blender: no arguments to Image.save
    img.filepath_raw = out
    img.save()
os.remove(tmp)
print("WROTE", out, flush=True)
