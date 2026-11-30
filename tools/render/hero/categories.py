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
    nz.inputs["Scale"].default_value = 5.0
    nz.inputs["Detail"].default_value = 9.0
    nz.inputs["Roughness"].default_value = 0.65
    l.new(geo.outputs["Position"], nz.inputs["Vector"])
    rp = n.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.40
    rp.color_ramp.elements[0].color = (1, 1, 1, 1)
    rp.color_ramp.elements[1].position = 0.78
    rp.color_ramp.elements[1].color = (*C.srgb("#4F4538"), 1)
    l.new(nz.outputs["Fac"], rp.inputs["Fac"])
    dirt = n.new("ShaderNodeMix")
    dirt.data_type = "RGBA"
    dirt.blend_type = "MULTIPLY"
    dirt.inputs["Factor"].default_value = grime
    l.new(fade.outputs["Result"], dirt.inputs["A"])
    l.new(rp.outputs["Color"], dirt.inputs["B"])
    l.new(dirt.outputs["Result"], bsdf.inputs["Base Color"])
    rough = bsdf.inputs["Roughness"]
    for lk in list(rough.links):
        l.remove(lk)
    rough.default_value = 0.9
    return m


def presswood():
    """Moulded wood chips: fine flakes of two or three browns, slightly smooth from the press."""
    m = bpy.data.materials.new("presswood")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.58
    b.inputs["Specular IOR Level"].default_value = 0.35
    geo = n.new("ShaderNodeNewGeometry")
    vor = n.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 420.0
    l.new(geo.outputs["Position"], vor.inputs["Vector"])
    sep = n.new("ShaderNodeSeparateColor")
    l.new(vor.outputs["Color"], sep.inputs["Color"])
    ramp = n.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    els[0].position, els[0].color = 0.0, (*C.srgb("#5E3F24"), 1)
    els[1].position, els[1].color = 1.0, (*C.srgb("#A98257"), 1)
    mid = els.new(0.5)
    mid.color = (*C.srgb("#84603C"), 1)
    l.new(sep.outputs["Red"], ramp.inputs["Fac"])
    big = n.new("ShaderNodeTexNoise")              # broad tone drift across the moulding
    big.inputs["Scale"].default_value = 2.5
    big.inputs["Detail"].default_value = 4.0
    l.new(geo.outputs["Position"], big.inputs["Vector"])
    drift = n.new("ShaderNodeMix")
    drift.data_type = "RGBA"
    drift.blend_type = "MULTIPLY"
    drift.inputs["Factor"].default_value = 0.25
    l.new(ramp.outputs["Color"], drift.inputs["A"])
    l.new(big.outputs["Color"], drift.inputs["B"])
    l.new(drift.outputs["Result"], b.inputs["Base Color"])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    bump.inputs["Distance"].default_value = 0.0005
    l.new(vor.outputs["Distance"], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


# ------------------------------------------------------------------ the compressed wood pallet (no recipe: built here)
def rounded_rect(bm, lx, ly, r, z0, z1, seg=10):
    pts = []
    for cx, cy, a0 in ((lx / 2 - r, ly / 2 - r, 0), (-lx / 2 + r, ly / 2 - r, 90), (-lx / 2 + r, -ly / 2 + r, 180),
                       (lx / 2 - r, -ly / 2 + r, 270)):
        for k in range(seg + 1):
            a = math.radians(a0 + 90 * k / seg)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    bot = [bm.verts.new((x, y, z0)) for x, y in pts]
    top = [bm.verts.new((x, y, z1)) for x, y in pts]
    bm.faces.new(list(reversed(bot)))
    bm.faces.new(top)
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new((bot[i], bot[j], top[j], top[i]))


def obj_from(bm, name, material):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    scene.collection.objects.link(ob)
    ob.data.materials.append(material)
    return ob


def smooth(ob, width, angle=40):
    bv = ob.modifiers.new("bevel", "BEVEL")
    bv.width = width
    bv.segments = 4
    bv.limit_method = "ANGLE"
    bv.angle_limit = math.radians(angle)
    bv.use_clamp_overlap = True
    bv.harden_normals = True
    for p in ob.data.polygons:
        p.use_smooth = True


def build_compressed():
    """1200 x 800, 130 mm high: a 24 mm moulded deck with a 20 mm turned-down rim, nine hollow conical feet whose cups
    open on top (so empty pallets nest). Proportions from common presswood designs; dimensions are illustrative."""
    m = presswood()
    L, Wd, Z1, T = 1.2, 0.8, 0.130, 0.024
    Z0 = Z1 - T
    xs, ys = (-0.49, 0.0, 0.49), (-0.30, 0.0, 0.30)
    R_TOP, R_BOT, WALL = 0.082, 0.060, 0.009
    bm = bmesh.new()
    rounded_rect(bm, L, Wd, 0.05, Z0, Z1)
    deck = obj_from(bm, "deck", m)
    for x in xs:                                   # the cups open through the deck
        for y in ys:
            bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=R_TOP - WALL, depth=0.1, location=(x, y, Z1))
            cutter = bpy.context.active_object
            bo = deck.modifiers.new("hole", "BOOLEAN")
            bo.operation = "DIFFERENCE"
            bo.solver = "EXACT"
            bo.object = cutter
            bpy.context.view_layer.objects.active = deck
            bpy.ops.object.modifier_apply(modifier=bo.name)
            bpy.data.objects.remove(cutter, do_unlink=True)
    smooth(deck, 0.006)
    bm = bmesh.new()                               # the turned-down rim: a ring under the deck edge
    rounded_rect(bm, L, Wd, 0.05, Z0 - 0.020, Z0 + 0.001)
    rim = obj_from(bm, "rim", m)
    inner = bmesh.new()
    rounded_rect(inner, L - 0.036, Wd - 0.036, 0.032, Z0 - 0.03, Z0 + 0.01)
    cut_ob = obj_from(inner, "rim_cut", m)
    bo = rim.modifiers.new("ring", "BOOLEAN")
    bo.operation = "DIFFERENCE"
    bo.solver = "EXACT"
    bo.object = cut_ob
    bpy.context.view_layer.objects.active = rim
    bpy.ops.object.modifier_apply(modifier=bo.name)
    bpy.data.objects.remove(cut_ob, do_unlink=True)
    smooth(rim, 0.004)
    for x in xs:                                   # nine hollow feet, closed at the bottom
        for y in ys:
            bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=R_BOT, radius2=R_TOP, depth=Z0 + 0.004,
                                            location=(x, y, (Z0 + 0.004) / 2), end_fill_type="NGON")
            foot = bpy.context.active_object
            bmf = bmesh.new()
            bmf.from_mesh(foot.data)
            top_face = max(bmf.faces, key=lambda f: f.calc_center_median().z)
            bmesh.ops.delete(bmf, geom=[top_face], context="FACES_ONLY")
            bmf.to_mesh(foot.data)
            bmf.free()
            so = foot.modifiers.new("wall", "SOLIDIFY")
            so.thickness = WALL
            so.offset = -1
            foot.data.materials.append(m)
            smooth(foot, 0.005, angle=50)


# ------------------------------------------------------------------ the item
if ITEM == "compressed":
    build_compressed()
elif ITEM == "collar":
    pk.build_collar(stack=2, on_pallet=True)
else:
    C.build_pallet()
    if ITEM == "used":
        old = weathered("used", grey=0.62, grime=1.0, tint=0.9)
        old_block = weathered("used_block", grey=0.68, grime=1.0, tint=0.86)
        woods = [ob for ob, kind in pk.OBJECTS if kind == "wood"]
        tops = sorted((ob for ob in woods if ob.matrix_world.translation.z > 0.12), key=lambda o: o.matrix_world.translation.y)
        fresh = tops[1] if len(tops) > 2 else None    # one replaced deck board, left in the fresh spruce
        for ob in woods:
            if ob is fresh:
                continue
            is_block = ob.data.materials[0].name.startswith("block")
            ob.data.materials[0] = old_block if is_block else old

# ------------------------------------------------------------------ studio: the catalogue's softboxes, a shadow-catcher floor
C.world("#F4F4F4", 0.45)
floor = C.plane("floor", 30, 30)
floor.is_shadow_catcher = True
C.area("top", (0.0, -0.3, 3.0), 4.0, 420, look=(0, 0, 0.07))
C.area("key", (-2.2, -2.6, 3.4), 3.5, 150, look=(0, 0, 0.07))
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
