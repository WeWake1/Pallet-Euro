"""PROTOTYPE (logo round L2, 2026-11-27): the backdrop for the round-2 symbols, after the owner's reference
(a white mark laid over a photograph of a sunlit fortress wall against the sky).

Ours: a long wall of EPAL 1 pallets stacked eighteen high, short ends to the camera, in a low warm sun under a
clear sky. The symbols are stacks of EPAL short ends, so the photograph is what the mark abstracts.
No markings on the pallets (palletkit's stamps are off), so no IPPC code shows.

  blender -b --factory-startup --python tools/render/hero/logo_stack.py -- --recipe epal1 \\
      --recipes src/data/pallet-geometry.json --out public/dev/logo/r2 --size 1600x1200 --samples 64 [--test]
Writes <out>/stack.webp. tools/render/run.py logo-stack runs it with these settings.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import palletkit as pk  # noqa: E402
import bpy  # noqa: E402

scene = C.scene
C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=-0.15)
scene.cycles.max_bounces = 6

# ---- sky: a clear blue gradient to the camera, a soft blue for lighting ----
w = bpy.data.worlds.new("sky")
scene.world = w
w.use_nodes = True
nt = w.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld")
mix = nt.nodes.new("ShaderNodeMixShader")
lp = nt.nodes.new("ShaderNodeLightPath")
light_bg = nt.nodes.new("ShaderNodeBackground")
light_bg.inputs["Color"].default_value = (*C.srgb("#9DBBD6"), 1)
light_bg.inputs["Strength"].default_value = 0.55
cam_bg = nt.nodes.new("ShaderNodeBackground")
cam_bg.inputs["Strength"].default_value = 1.0
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].position = 0.25
ramp.color_ramp.elements[0].color = (*C.srgb("#9CC0D2"), 1)
ramp.color_ramp.elements[1].position = 1.0
ramp.color_ramp.elements[1].color = (*C.srgb("#3D7FA6"), 1)
nt.links.new(tc.outputs["Window"], sep.inputs[0])
nt.links.new(sep.outputs["Y"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], cam_bg.inputs["Color"])
nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
nt.links.new(light_bg.outputs["Background"], mix.inputs[1])
nt.links.new(cam_bg.outputs["Background"], mix.inputs[2])
nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

# ---- low warm sun raking along the face of the stack from the left ----
sun = C.sun("sun", 4.6, "#FFD2A0", angle_deg=0.5)
C.aim_sun(sun, 24, 42)

# ---- one EPAL 1, unmarked, kept in its own collection and placed as instances ----
pk.build_recipe(pk.R, marks={})
coll = bpy.data.collections.new("pallet_coll")
for ob in [pk.ROOT] + [o for o, _ in pk.OBJECTS]:
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)

COLS, HIGH, PITCH_X, PITCH_Z = 16, 18, 0.83, 0.144
rng = random.Random(7)
for k in range(COLS):
    for j in range(HIGH):
        e = bpy.data.objects.new(f"p{k}_{j}", None)
        e.instance_type = "COLLECTION"
        e.instance_collection = coll
        scene.collection.objects.link(e)
        # short end (800) to the camera; every other pallet turned round; a few millimetres of honest misalignment
        e.rotation_euler = (0, 0, math.radians(90 + 180 * rng.randint(0, 1) + rng.uniform(-0.35, 0.35)))
        e.location = (k * PITCH_X + rng.uniform(-0.006, 0.006), rng.uniform(-0.008, 0.008), j * PITCH_Z)

C.plane("ground", 80, 60, loc=(6, -10, 0), material=C.mat("ground", "#A39A8C", rough=0.95))

# ---- camera: low, near the right end, looking up along the stack to the left ----
cam = C.camera(lens=30.0, sensor=36.0)
cam.location = (COLS * PITCH_X - 1.2, -2.7, 0.55)
C.look_at(cam, (6.2, 0.0, 3.0))

C.render_to(os.path.join(C.args.out, "stack.webp"))
