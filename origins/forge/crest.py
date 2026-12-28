"""The Headwaters' crest: a basalt peak under snow, and the two rivers that leave it. Modelled and lit in Blender.
    python3 origins/forge/crest.py"""
import bpy, math, os, numpy as np
from mathutils import Vector, noise
HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def mat(name, col, metal=0., rough=.4, bump=0., scale=12, glow=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if glow: b.inputs['Emission Color'].default_value = (*glow, 1); b.inputs['Emission Strength'].default_value = .35
    if bump:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; k = t.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump; k.inputs['Distance'].default_value = .05; t.links.new(n.outputs['Fac'], k.inputs['Height']); t.links.new(k.outputs['Normal'], b.inputs['Normal'])
        r = t.nodes.new('ShaderNodeMix'); r.data_type = 'RGBA'; r.inputs[6].default_value = (*[c * .45 for c in col], 1); r.inputs[7].default_value = (*[min(1, c * 1.5) for c in col], 1); t.links.new(n.outputs['Fac'], r.inputs[0]); t.links.new(r.outputs[2], b.inputs['Base Color'])
    return m
rock, snow, water, foam, gold = mat('rock', (.035, .05, .075), .55, .30, 1., 6), mat('snow', (.62, .74, .86), .15, .25, .7, 9), mat('water', (.006, .16, .19), .55, .16, .5, 9, (.0, .10, .12)), mat('foam', (.05, .40, .44), .5, .14, .6, 12, (.02, .2, .22)), mat('gold', (.86, .52, .16), 1., .24, .25, 30)
def solid(name, verts, faces, mats, pick=None, bevel=.02):
    m = bpy.data.meshes.new(name); m.from_pydata(verts, [], faces); o = bpy.data.objects.new(name, m); sc.collection.objects.link(o); [m.materials.append(x) for x in mats]
    for f in m.polygons: f.material_index = pick(f) if pick else 0
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(12)
    return o
# three faceted peaks: rings of a cone, pushed about, so every face is a cut plane
def peak(cx, cy, base, h, r, seed, rings=5, n=11):
    q = np.random.default_rng(seed); v, f = [], []
    for i in range(rings):
        u = i / rings; z = base + h * u ** .92; rr = r * (1 - u) ** .88
        for j in range(n): a = 2 * math.pi * (j + .5 * (i % 2)) / n; k = 1 + q.uniform(-.20, .20) * (1 - .5 * u); v.append((cx + math.cos(a) * rr * k, cy + math.sin(a) * rr * k * .62, z + q.uniform(-.05, .05) * h * (i > 0)))
    v.append((cx, cy, base + h)); top = len(v) - 1
    for i in range(rings - 1):
        for j in range(n): a, b, c, d = i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j; f += [(a, b, c), (a, c, d)] if i % 2 else [(a, b, d), (b, c, d)]
    f += [((rings - 1) * n + j, (rings - 1) * n + (j + 1) % n, top) for j in range(n)]
    line = base + h * .56
    return solid('peak%d' % seed, v, f, [rock, snow], lambda p: int(p.center.z + .10 * h * math.sin(p.center.x * 19 + seed) > line), .012 * r / .5)
peak(0, 0, -.10, 1.18, .66, 4); peak(-.47, .12, -.10, .74, .42, 9); peak(.47, .12, -.10, .66, .42, 12)
# two rivers out of the foot of it: ribbons that widen, curl away and end in a crest, edged in gold
def river(side):
    P = [Vector(p) for p in ((.045, -.40, .10), (.07, -.52, -.10), (.20, -.51, -.26), (.24, -.52, -.42), (.20, -.52, -.58), (.27, -.52, -.76), (.48, -.51, -.84), (.68, -.50, -.76), (.74, -.49, -.60), (.66, -.49, -.50), (.57, -.49, -.55), (.60, -.49, -.62))]; P = [Vector((side * p.x, p.y, p.z)) for p in P]
    def at(t): t *= len(P) - 1; i = min(int(t), len(P) - 2); u = t - i; g = lambda k: P[max(0, min(len(P) - 1, k))]; a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); return .5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)
    N = 90
    for k, (off, wid, thick, m) in enumerate(((0, 1., .055, water), (.36, .22, .078, foam), (-.30, .16, .074, foam), (1.0, .15, .088, gold), (-1.0, .15, .088, gold))):
        v, f = [], []
        for i in range(N + 1):
            t = i / N; c = at(t); d = (at(min(1, t + .01)) - at(max(0, t - .01))).normalized(); s = Vector((-d.z, 0, d.x)); w = (.035 + .075 * math.sin(min(1, t * 1.7) * math.pi / 2)) * (1 - .80 * max(0, (t - .60) / .40) ** 1.1); mid = c + s * off * w * (.92 if abs(off) == 1 else 1 + .3 * math.sin(t * 16)); h = w * wid
            for a in range(8): b = 2 * math.pi * a / 8; v.append(mid + s * math.cos(b) * h + Vector((0, -1, 0)) * math.sin(b) * thick * (.45 + .55 * min(1, w / .12)))
        for i in range(N): f += [(i * 8 + a, i * 8 + (a + 1) % 8, i * 8 + 8 + (a + 1) % 8, i * 8 + 8 + a) for a in range(8)]
        f += [tuple(range(7, -1, -1)), tuple(N * 8 + a for a in range(8))]; o = solid(f'r{side}{k}', v, f, [m], None, 0); [setattr(p, 'use_smooth', True) for p in o.data.polygons]
river(1); river(-1)
def lamp(p, e, size, col): d = bpy.data.lights.new('l', 'AREA'); d.energy = e; d.size = size; d.color = col; o = bpy.data.objects.new('l', d); o.location = p; o.rotation_euler = (Vector((0, 0, 0)) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
lamp((-2.4, -3.2, 3.0), 260, 1.2, (1, .90, .76)); lamp((3.0, -2.4, .6), 120, 1.6, (.55, .78, 1)); lamp((.6, 2.2, 2.6), 260, 1.0, (.7, .9, 1)); lamp((0, -4, -2.4), 60, 3, (.5, .9, 1))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .12, .15, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .9
c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 2.22; o = bpy.data.objects.new('c', c); o.location = (0, -6, .50); o.rotation_euler = (Vector((0, 0, .03)) - o.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); sc.camera = o
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 96; sc.cycles.use_denoising = False; sc.render.resolution_x = sc.render.resolution_y = 640; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = '/tmp/crest.png'; bpy.ops.render.render(write_still=True)
from PIL import Image
Image.open('/tmp/crest.png').resize((313, 313), Image.LANCZOS).save(os.path.join(HERE, '../art/headwaters.webp'), quality=90)
