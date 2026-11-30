"""PROTOTYPE (logo round L1, 2026-11-27): each logo concept as built-up letters on a white factory front in sun.

The concepts come from tools/brand/marks.py (tools/render/out/logo/<key>.json). Each sign is fitted into the same
6.4 x 2.6 m box on the same wall, under the same sun and camera, so the concepts compare fairly.
Letters: 50 mm deep, 30 mm off the wall, painted aluminium in the palette's colours, 2 mm eased edges.
The wall: smooth white composite panels (3.0 x 1.2 m, recessed joints), a metal coping, pale sky above.
Camera: eye height, level, lens shifted up (architectural photography: verticals stay vertical).

  blender -b --factory-startup --python tools/render/hero/logo_wall.py -- --out public/dev/logo/wall \\
      --size 1920x1080 --samples 64 [--keys A,B] [--palettes 1,2] [--test]
Writes <out>/<key>-<palette>.webp. tools/render/run.py logo-wall runs it with these settings.
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import bpy  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--keys", default="A,B,C,D,E,F,G")
ap.add_argument("--palettes", default="1,2,3,4")
ap.add_argument("--src", default=os.path.join("tools", "render", "out", "logo"))
a, _ = ap.parse_known_args(argv)

# palette: (word colour, mark colour). Kept in step with PALETTES in src/components/proto/logo/palettes.ts
PALETTES = {
    "1": ("#0B3A9E", "#0B3A9E"),   # deep blue
    "2": ("#0F2742", "#0F2742"),   # night blue (the pale steel lives on paper and screens)
    "3": ("#141414", "#141414"),   # black and white
    "4": ("#141414", "#C8211B"),   # black, signal red mark
}
BOX_W, BOX_H = 6.4, 2.6          # the sign's box on the wall, metres
SIGN_Z = 5.9                     # centre height of the sign
DEPTH, STANDOFF = 0.05, 0.03

scene = C.scene
C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=0.0)
scene.cycles.max_bounces = 6

# ---- sky: a pale gradient to the camera, an even soft blue for lighting ----
w = bpy.data.worlds.new("sky")
scene.world = w
w.use_nodes = True
nt = w.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld")
mix = nt.nodes.new("ShaderNodeMixShader")
lp = nt.nodes.new("ShaderNodeLightPath")
light_bg = nt.nodes.new("ShaderNodeBackground")
light_bg.inputs["Color"].default_value = (*C.srgb("#D5E1EC"), 1)
light_bg.inputs["Strength"].default_value = 0.85
cam_bg = nt.nodes.new("ShaderNodeBackground")
cam_bg.inputs["Strength"].default_value = 1.0
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.35
ramp.color_ramp.elements[0].color = (*C.srgb("#EDF2F6"), 1)
ramp.color_ramp.elements[1].position = 1.0
ramp.color_ramp.elements[1].color = (*C.srgb("#B9CEE2"), 1)
nt.links.new(tc.outputs["Window"], sep.inputs[0])
nt.links.new(sep.outputs["Y"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], cam_bg.inputs["Color"])
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
nt.links.new(light_bg.outputs["Background"], mix.inputs[1])
nt.links.new(cam_bg.outputs["Background"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

# ---- sun: low, raking along the wall from the left, so the letters throw long, crisp shadows ----
sun = C.sun("sun", 5.0, "#FFF4E6", angle_deg=0.6)
C.aim_sun(sun, 30, 36)

# ---- the wall: white composite panels with recessed joints ----
def panel_material():
    m = bpy.data.materials.new("panels")
    m.use_nodes = True
    n = m.node_tree.nodes
    l = m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.42
    b.inputs["Specular IOR Level"].default_value = 0.45
    tc_ = n.new("ShaderNodeTexCoord")
    mp = n.new("ShaderNodeMapping")
    mp.inputs["Location"].default_value = (0.4, 0.3, 0)  # the plane's own x, y: brick u = across, v = up
    br = n.new("ShaderNodeTexBrick")
    br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.012
    br.inputs["Mortar Smooth"].default_value = 0.2
    br.inputs["Brick Width"].default_value = 3.0
    br.inputs["Row Height"].default_value = 1.2
    br.inputs["Color1"].default_value = (*C.srgb("#F1F1EE"), 1)
    br.inputs["Color2"].default_value = (*C.srgb("#ECECE8"), 1)
    br.inputs["Mortar"].default_value = (*C.srgb("#B9BAB6"), 1)
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.6
    bump.inputs["Distance"].default_value = 0.01
    inv = n.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    l.new(tc_.outputs["Object"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], br.inputs["Vector"])
    l.new(br.outputs["Color"], b.inputs["Base Color"])
    l.new(br.outputs["Fac"], inv.inputs[1])
    l.new(inv.outputs["Value"], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


WALL_TOP = 8.05
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, WALL_TOP / 2 - 1.0), rotation=(math.radians(90), 0, 0))
wall = bpy.context.active_object
wall.name = "wall"
wall.scale = (40, WALL_TOP + 2.0, 1)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
wall.data.materials.append(panel_material())
# coping on top of the wall
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.04, WALL_TOP + 0.06))
cope = bpy.context.active_object
cope.scale = (40, 0.18, 0.12)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
cope.data.materials.append(C.mat("coping", "#C9CCCC", rough=0.35, spec=0.6))
# the ground (out of frame; it bounces warm light up onto the wall)
C.plane("ground", 80, 60, loc=(0, -30, 0), material=C.mat("ground", "#B7B2A8", rough=0.9))

# ---- camera: level at eye height, lens shifted up to the sign ----
LENS, DIST, CAM_X, CAM_Z = 62.0, 15.5, -2.9, 1.65
cam = C.camera(lens=LENS, sensor=36.0)
cam.location = (CAM_X, -DIST, CAM_Z)
cam.rotation_euler = (math.radians(90), 0, math.radians(-math.degrees(math.atan2(-CAM_X, DIST))))
cam.data.shift_y = LENS * (SIGN_Z + 0.25 - CAM_Z) / math.hypot(DIST, CAM_X) / 36.0  # centre a little above the sign


def material_for(hexcol, name):
    """Painted aluminium. Paint in direct sun renders brighter and more saturated than its swatch under AgX, so the
    base colour is darkened (linear x 0.55) to make the sign read as the palette colour on screen."""
    m = C.mat(name, hexcol, rough=0.34, spec=0.5)
    b = m.node_tree.nodes["Principled BSDF"]
    r, g, bl, _ = b.inputs["Base Color"].default_value
    b.inputs["Base Color"].default_value = (r * 0.55, g * 0.55, bl * 0.55, 1)
    return m


def build_sign(key, word_hex, mark_hex):
    with open(os.path.join(a.src, f"{key}.json")) as f:
        d = json.load(f)
    s = min(BOX_W / d["w"], BOX_H / d["h"])
    ox = -d["w"] * s / 2
    oz = SIGN_Z - d["h"] * s / 2
    mats = {"word": material_for(word_hex, f"word-{key}"), "mark": material_for(mark_hex, f"mark-{key}"),
            "sub": material_for(word_hex, f"sub-{key}")}
    obs = []
    for part in d["parts"]:
        cu = bpy.data.curves.new(f"{key}-{part['id']}", "CURVE")
        cu.dimensions = "2D"
        cu.fill_mode = "BOTH"
        cu.extrude = DEPTH / 2 - 0.002
        cu.bevel_depth = 0.002
        cu.bevel_resolution = 2
        for con in part["contours"]:
            sp = cu.splines.new("POLY")
            sp.points.add(len(con) - 1)
            for i, (x, y) in enumerate(con):
                sp.points[i].co = (ox + x * s, oz + y * s, 0, 1)
            sp.use_cyclic_u = True
        ob = bpy.data.objects.new(cu.name, cu)
        scene.collection.objects.link(ob)
        ob.rotation_euler = (math.radians(90), 0, 0)
        ob.location = (0, -(STANDOFF + DEPTH / 2), 0)
        ob.data.materials.append(mats[part["role"]])
        obs.append(ob)
    return obs


keys = [k for k in a.keys.split(",") if k]
pals = [p for p in a.palettes.split(",") if p]
for key in keys:
    for pal in pals:
        word_hex, mark_hex = PALETTES[pal]
        obs = build_sign(key, word_hex, mark_hex)
        C.render_to(os.path.join(C.args.out, f"{key}-{pal}.webp"))
        for ob in obs:
            cu = ob.data
            bpy.data.objects.remove(ob)
            bpy.data.curves.remove(cu)
