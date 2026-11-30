"""PROTOTYPE (logo round L3, 2026-11-28): photoreal settings for "The Bridge" (tools/brand/bridge.py).

  --job wall   the symbol as painted steel bars (40 mm deep, 30 mm off the wall) on a board-formed concrete wall
               (the timber formwork leaves its boards in the concrete), low sun, clear sky. Writes wall-<key>.webp.
  --job block  an unmarked EPAL 1, close up on the middle block of its long side, the symbol burnt into the wood
               the way every pallet will carry it. Writes block-<key>.webp. Needs the stamp PNG (see below).

  blender -b --factory-startup --python tools/render/hero/logo_r3.py -- --recipe epal1 \\
      --recipes src/data/pallet-geometry.json --out public/dev/logo/r3 --size 2400x1600 --samples 96 \\
      --job wall --key A [--test]
Run tools/brand/bridge.py first (writes tools/render/out/logo/bridge-<key>.json); the block job also needs
tools/render/out/logo/bridge-<key>.png (node tools/shot/svg2png.mjs, see tools/brand/README in the handoff).
tools/render/run.py logo-r3-wall / logo-r3-block run it with these settings.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import palletkit as pk  # noqa: E402
import bmesh  # noqa: E402
import bpy  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
JOB = argv[argv.index("--job") + 1] if "--job" in argv else "wall"
KEY = argv[argv.index("--key") + 1] if "--key" in argv else "A"
SRC = os.path.join("tools", "render", "out", "logo")
MARK = json.load(open(os.path.join(SRC, f"bridge-{KEY}.json")))
scene = C.scene


def sky(top="#2F6FA3", bottom="#A9C9DD", light="#B4CCE0", strength=0.6):
    """A clear sky gradient for the camera; a soft even blue for the lighting."""
    w = bpy.data.worlds.new("sky")
    scene.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    mix = nt.nodes.new("ShaderNodeMixShader")
    lp = nt.nodes.new("ShaderNodeLightPath")
    lb = nt.nodes.new("ShaderNodeBackground")
    lb.inputs["Color"].default_value = (*C.srgb(light), 1)
    lb.inputs["Strength"].default_value = strength
    cb = nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.15
    ramp.color_ramp.elements[0].color = (*C.srgb(bottom), 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (*C.srgb(top), 1)
    nt.links.new(tc.outputs["Window"], sep.inputs[0])
    nt.links.new(sep.outputs["Y"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], cb.inputs["Color"])
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(lb.outputs["Background"], mix.inputs[1])
    nt.links.new(cb.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])


def board_formed_concrete():
    """Concrete cast in timber formwork: 150 mm boards, staggered joints, a little grain, pores, tone per board."""
    m = bpy.data.materials.new("concrete")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.88
    tc0 = n.new("ShaderNodeTexCoord")
    # the wall's face is the x-z plane: feed (x along the wall, z up) to the 2D textures
    sx = n.new("ShaderNodeSeparateXYZ")
    cx = n.new("ShaderNodeCombineXYZ")
    l.new(tc0.outputs["Object"], sx.inputs[0])
    l.new(sx.outputs["X"], cx.inputs["X"])
    l.new(sx.outputs["Z"], cx.inputs["Y"])
    l.new(sx.outputs["Y"], cx.inputs["Z"])

    class _TC:  # stand-in with the same output name the code below uses
        outputs = {"Object": cx.outputs["Vector"]}
    tc = _TC()
    # boards: long bricks, 2.4 m x 0.15 m, joints 3 mm, a different tone per board
    br = n.new("ShaderNodeTexBrick")
    br.offset = 0.37
    br.squash = 1.0
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.0022
    br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Bias"].default_value = 0.0
    br.inputs["Brick Width"].default_value = 2.4
    br.inputs["Row Height"].default_value = 0.15
    br.inputs["Color1"].default_value = (*C.srgb("#BCB7AF"), 1)
    br.inputs["Color2"].default_value = (*C.srgb("#C5C0B7"), 1)
    br.inputs["Mortar"].default_value = (*C.srgb("#ADA8A0"), 1)
    mp = n.new("ShaderNodeMapping")
    l.new(tc.outputs["Object"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], br.inputs["Vector"])
    # timber grain printed by the boards: noise stretched along the boards
    gm = n.new("ShaderNodeMapping")
    gm.inputs["Scale"].default_value = (1.2, 55.0, 1.0)
    l.new(tc.outputs["Object"], gm.inputs["Vector"])
    grain = n.new("ShaderNodeTexNoise")
    grain.inputs["Scale"].default_value = 6.0
    grain.inputs["Detail"].default_value = 8.0
    grain.inputs["Roughness"].default_value = 0.62
    l.new(gm.outputs["Vector"], grain.inputs["Vector"])
    # large soft patches (the pour, the weather)
    patch = n.new("ShaderNodeTexNoise")
    patch.inputs["Scale"].default_value = 0.6
    patch.inputs["Detail"].default_value = 3.0
    l.new(tc.outputs["Object"], patch.inputs["Vector"])
    # pores (small air holes)
    vor = n.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = 140.0
    l.new(tc.outputs["Object"], vor.inputs["Vector"])
    pr = n.new("ShaderNodeValToRGB")
    pr.color_ramp.elements[0].position = 0.0
    pr.color_ramp.elements[0].color = (0, 0, 0, 1)
    pr.color_ramp.elements[1].position = 0.045
    pr.color_ramp.elements[1].color = (1, 1, 1, 1)
    l.new(vor.outputs["Distance"], pr.inputs["Fac"])
    # colour: board tone x (grain, patches) x pores
    mul1 = n.new("ShaderNodeMix"); mul1.data_type = "RGBA"; mul1.blend_type = "MULTIPLY"
    mul1.inputs["Factor"].default_value = 0.16
    l.new(br.outputs["Color"], mul1.inputs["A"])
    l.new(grain.outputs["Color"], mul1.inputs["B"])
    mul2 = n.new("ShaderNodeMix"); mul2.data_type = "RGBA"; mul2.blend_type = "OVERLAY"
    mul2.inputs["Factor"].default_value = 0.22
    l.new(mul1.outputs["Result"], mul2.inputs["A"])
    l.new(patch.outputs["Color"], mul2.inputs["B"])
    mul3 = n.new("ShaderNodeMix"); mul3.data_type = "RGBA"; mul3.blend_type = "MULTIPLY"
    mul3.inputs["Factor"].default_value = 0.45
    l.new(mul2.outputs["Result"], mul3.inputs["A"])
    l.new(pr.outputs["Color"], mul3.inputs["B"])
    l.new(mul3.outputs["Result"], b.inputs["Base Color"])
    # relief: joints recessed, grain raised a little, pores sunk
    h = n.new("ShaderNodeMath"); h.operation = "MULTIPLY_ADD"
    h.inputs[1].default_value = 0.35
    l.new(grain.outputs["Fac"], h.inputs[0])
    l.new(br.outputs["Fac"], h.inputs[2])           # Fac is 1 in a joint
    inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    l.new(h.outputs[0], inv.inputs[1])
    h2 = n.new("ShaderNodeMath"); h2.operation = "MULTIPLY"
    l.new(inv.outputs[0], h2.inputs[0])
    l.new(pr.outputs["Color"], h2.inputs[1])
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.42
    bump.inputs["Distance"].default_value = 0.004
    l.new(h2.outputs[0], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def paint(hexcol, name):
    """Painted steel. Paint in sun renders brighter under AgX, so the colour is darkened to read as the swatch."""
    lin = [v * 0.55 for v in C.srgb(hexcol)]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin, 1)
    b.inputs["Roughness"].default_value = 0.42
    b.inputs["Specular IOR Level"].default_value = 0.5
    return m


def extruded_bars(polys, scale, depth, mat, origin, name="mark"):
    """Each polygon (mm, y up) as a prism `depth` deep, standing out of the plane x-z at y = origin[1]."""
    obs = []
    for i, poly in enumerate(polys):
        bm = bmesh.new()
        front = [bm.verts.new((origin[0] + x * scale, origin[1], origin[2] + y * scale)) for x, y in poly]
        back = [bm.verts.new((origin[0] + x * scale, origin[1] + depth, origin[2] + y * scale)) for x, y in poly]
        bm.faces.new(front[::-1])
        bm.faces.new(back)
        k = len(poly)
        for j in range(k):
            a, b2 = j, (j + 1) % k
            bm.faces.new((front[a], front[b2], back[b2], back[a]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(f"{name}{i}")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        ob = bpy.data.objects.new(f"{name}{i}", me)
        scene.collection.objects.link(ob)
        bev = ob.modifiers.new("ease", "BEVEL")
        bev.width = 0.0015
        bev.segments = 2
        obs.append(ob)
    return obs


if JOB == "wall":
    C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=-0.1)
    scene.cycles.max_bounces = 6
    sky()
    sun = C.sun("sun", 4.4, "#FFE9CF", angle_deg=0.5)
    C.aim_sun(sun, 24, 14)                       # low, raking along the wall from the left
    WALL_H, WALL_T = 5.4, 0.35
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, WALL_T / 2, WALL_H / 2))
    wall = bpy.context.active_object
    wall.name = "wall"
    wall.scale = (30, WALL_T, WALL_H)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    wall.data.materials.append(board_formed_concrete())
    C.plane("ground", 80, 60, loc=(0, -25, 0), material=C.mat("ground", "#9C978E", rough=0.95))
    # the symbol: 2.4 m wide, centred at 3.0 m, bars 40 mm deep and 30 mm off the wall
    W_M = 2.4
    s = W_M / MARK["w"]
    z0 = 3.0 - MARK["h"] * s / 2
    extruded_bars(MARK["polys"], s, 0.04, paint("#0B3A9E", "blue"), (-W_M / 2, -0.03 - 0.04, z0))
    # camera: eye height, level, lens shifted up (verticals stay vertical)
    LENS, DIST, CAM_X = 50.0, 11.5, -1.2
    cam = C.camera(lens=LENS, sensor=36.0)
    cam.location = (CAM_X, -DIST, 1.6)
    cam.rotation_euler = (math.radians(90), 0, math.radians(-math.degrees(math.atan2(-CAM_X, DIST))))
    cam.data.shift_y = LENS * (4.0 - 1.6) / math.hypot(DIST, CAM_X) / 36.0
    C.render_to(os.path.join(C.args.out, f"wall-{KEY}.webp"))

elif JOB == "block":
    C.setup_cycles(view="AgX", look="AgX - Medium High Contrast", exposure=0.0)
    scene.cycles.max_bounces = 8
    C.world("#E9E6E0", 0.55)
    png = os.path.abspath(os.path.join(SRC, f"bridge-{KEY}.png"))
    pk._stamp_mats["pe_bridge"] = pk.stamp_material("stamp_pe_bridge", png)
    pk.build_recipe(pk.R, marks={})
    # the middle block of the long side (y = -400), its outer face 145 wide x 78 high (z 22-100)
    pk.decal("pe_bridge", (0.0, -400.0, 61.0), (0, -1, 0), 145.0, 78.0)
    C.plane("floor", 12, 12, loc=(0, 0, 0), material=C.mat("floor", "#CFCAC2", rough=0.8))
    C.plane("backdrop", 12, 6, loc=(0, 3.5, 3), rot=(math.radians(90), 0, 0), material=C.mat("back", "#E4E0D9", rough=0.9))
    key = C.area("key", (-1.4, -1.6, 1.1), 1.6, 260, "#FFF2E2", look=(0, -0.4, 0.06))
    fill = C.area("fill", (1.8, -1.2, 0.6), 2.4, 60, "#E6EEF6", look=(0, -0.4, 0.06))
    cam = C.camera(lens=100.0, sensor=36.0)
    cam.location = (0.42, -1.35, 0.16)
    C.look_at(cam, (0.0, -0.40, 0.058))
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = math.dist(tuple(cam.location), (0.0, -0.40, 0.061))
    cam.data.dof.aperture_fstop = 4.0
    C.render_to(os.path.join(C.args.out, f"block-{KEY}.webp"))
