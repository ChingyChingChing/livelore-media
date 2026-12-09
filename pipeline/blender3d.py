"""Original 3D graphics for Live Lore, rendered with Blender's Python module (pip install --break-system-packages bpy).
CPU-only Cycles, so keep 3D to short hero clips and stills; render.py composites them like any other layer.

  python3 blender3d.py hook OUTDIR "LINE 1" ["LINE 2"] [--prop trophy|star|disc|coin|none] [--color gold|red|blue|green|white] [--frames 72]
      -> OUTDIR/0001.png ... transparent 720x1280 frames: gold/white 3D text flying in and turning, optional prop (tinted by --color) below.
  python3 blender3d.py prop OUT.png trophy|star|disc|coin [--color gold]
      -> one transparent 900x900 still of the prop, slightly turned.

In renderNNN.py: frames = r.load_seq("in/hook3d"); then in a scene: r.paste_seq(c, frames, t, W / 2, 900).
Only generic shapes and text: no logos, characters or real products.
"""
import math, os, sys
import bpy

FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
COLORS = {"gold": (0.95, 0.66, 0.2), "red": (0.85, 0.08, 0.08), "blue": (0.15, 0.4, 0.95),
          "green": (0.2, 0.75, 0.35), "white": (0.9, 0.9, 0.92)}

def reset(res, frames=1):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = 12
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 4
    s.render.use_persistent_data = True  # reuse the BVH between frames: big speed-up on animations
    s.render.film_transparent = True
    s.render.resolution_x, s.render.resolution_y = res
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.frame_start, s.frame_end = 1, frames
    s.render.fps = 30
    w = bpy.data.worlds.new("w"); s.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.025, 0.05, 1)
    w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
    return s

def metal(color, rough=0.22):
    m = bpy.data.materials.new("metal"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*COLORS[color], 1)
    b.inputs["Metallic"].default_value = 1.0
    b.inputs["Roughness"].default_value = rough
    return m

def lights():
    for loc, e, size in (((3, -4, 5), 1500, 3), ((-4, -2, 2), 600, 4), ((0, 4, 3), 900, 2)):  # key, fill, rim
        bpy.ops.object.light_add(type="AREA", location=loc)
        L = bpy.context.object; L.data.energy = e; L.data.size = size
        L.rotation_euler = (L.location - bpy.context.scene.cursor.location).to_track_quat("Z", "Y").to_euler()

def camera(loc=(0, -9, 0.4), lens=50):
    bpy.ops.object.camera_add(location=loc, rotation=(math.radians(88), 0, 0))
    cam = bpy.context.object; cam.data.lens = lens
    bpy.context.scene.camera = cam
    return cam

def text3d(body, size, z, mat):
    bpy.ops.object.text_add(location=(0, 0, z), rotation=(math.radians(90), 0, 0))
    t = bpy.context.object
    t.data.body = body
    t.data.font = bpy.data.fonts.load(FONT)
    t.data.align_x, t.data.align_y = "CENTER", "CENTER"
    t.data.size = size
    t.data.extrude = 0.12 * size
    t.data.bevel_depth = 0.02 * size
    t.data.bevel_resolution = 2
    t.data.materials.append(mat)
    bpy.context.view_layer.update()
    fit = 3.1 / max(t.dimensions.x, 1e-6)  # visible width at the camera distance is ~3.6 units: keep text inside it
    if fit < 1:
        t.scale = (fit,) * 3
    return t

def prop(kind, mat, loc=(0, 1.5, 0), scale=1.0):
    """Generic shapes built from primitives, parented to one empty so they move together."""
    bpy.ops.object.empty_add(location=loc); root = bpy.context.object
    parts = []
    if kind == "trophy":
        bpy.ops.mesh.primitive_cylinder_add(radius=0.9, depth=0.3, location=(0, 0, -1.6)); parts.append(bpy.context.object)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=1.0, location=(0, 0, -1.0)); parts.append(bpy.context.object)
        bpy.ops.mesh.primitive_cone_add(radius1=0.35, radius2=1.1, depth=1.6, location=(0, 0, 0.3)); parts.append(bpy.context.object)
        for x in (-1.15, 1.15):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.35, minor_radius=0.08, location=(x, 0, 0.4),
                                             rotation=(math.radians(90), 0, 0)); parts.append(bpy.context.object)
    elif kind == "star":
        verts = []
        for i in range(10):
            r = 1.4 if i % 2 == 0 else 0.6
            a = math.pi / 2 + i * math.pi / 5
            verts.append((r * math.cos(a), 0, r * math.sin(a)))
        me = bpy.data.meshes.new("star"); me.from_pydata(verts, [], [list(range(10))])
        ob = bpy.data.objects.new("star", me); bpy.context.collection.objects.link(ob)
        bpy.context.view_layer.objects.active = ob; ob.select_set(True)
        mod = ob.modifiers.new("solid", "SOLIDIFY"); mod.thickness = 0.35
        bev = ob.modifiers.new("bevel", "BEVEL"); bev.width = 0.05; bev.segments = 3
        parts.append(ob)
    elif kind == "disc":
        bpy.ops.mesh.primitive_cylinder_add(radius=1.4, depth=0.06, vertices=96, rotation=(math.radians(90), 0, 0)); parts.append(bpy.context.object)
    elif kind == "coin":
        bpy.ops.mesh.primitive_cylinder_add(radius=1.2, depth=0.22, vertices=96, rotation=(math.radians(90), 0, 0)); parts.append(bpy.context.object)
        bev = parts[-1].modifiers.new("bevel", "BEVEL"); bev.width = 0.04; bev.segments = 3
    for p in parts:
        p.data.materials.append(mat)
        if p.type == "MESH":
            for poly in p.data.polygons:
                poly.use_smooth = True
        p.parent = root
    root.scale = (scale,) * 3
    return root

def key(ob, frame, **props):
    for k, v in props.items():
        setattr(ob, k, v)
        ob.keyframe_insert(k, frame=frame)

def hook(outdir, lines, kind="trophy", color="gold", frames=72):
    s = reset((720, 1280), frames)
    lights(); camera()
    m = metal("gold"); m_white = metal("white", 0.3)  # text is always house gold + white; --color tints the prop
    texts = [text3d(lines[0], 0.9, 0.9, m)]
    if len(lines) > 1:
        texts.append(text3d(lines[1], 0.55, 0.05, m_white))
    for i, t in enumerate(texts):  # fly in from behind the camera's view, settle by ~0.6 s, then slow turn
        d = 4 + i * 3
        key(t, 1 + d, location=(0, -3, t.location.z), rotation_euler=(math.radians(90), 0, math.radians(-60)))
        key(t, 18 + d, location=(0, 0, t.location.z), rotation_euler=(math.radians(90), 0, math.radians(8)))
        key(t, frames, location=(0, 0, t.location.z), rotation_euler=(math.radians(90), 0, math.radians(-8)))
    if kind != "none":
        p = prop(kind, metal(color, 0.3), loc=(0, 2.5, -1.45), scale=0.55)
        key(p, 1, rotation_euler=(0, 0, 0)); key(p, frames, rotation_euler=(0, 0, math.radians(120)))
    os.makedirs(outdir, exist_ok=True)
    s.render.filepath = os.path.join(os.path.abspath(outdir), "")
    bpy.ops.render.render(animation=True)

def still(out, kind, color="gold"):
    s = reset((900, 900))
    s.cycles.samples = 24
    lights(); camera(loc=(0, -7, 0.3), lens=55)
    p = prop(kind, metal(color), loc=(0, 0, 0))
    p.rotation_euler = (0, 0, math.radians(25))
    s.render.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)

def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default

if __name__ == "__main__":
    cmd = sys.argv[1]
    pos = [a for i, a in enumerate(sys.argv[2:], 2) if not a.startswith("--") and not sys.argv[i - 1].startswith("--")]
    if cmd == "hook":
        hook(pos[0], pos[1:3], opt("--prop", "trophy"), opt("--color", "gold"), int(opt("--frames", 72)))
        n = len([f for f in os.listdir(pos[0]) if f.endswith(".png")])
        assert n >= int(opt("--frames", 72)), f"only {n} frames rendered"
    elif cmd == "prop":
        still(pos[0], pos[1], opt("--color", "gold"))
        assert os.path.exists(pos[0])
    else:
        sys.exit(__doc__)
