"""Pictures of the eight houses' homes, rendered from the board's own models: python scenes.py <house>  ->  ../../art/house-<house>.webp
Q=1 makes a small quick one in /tmp. The land is sculpted here; everything standing on it is a finished model."""
import os, sys, io, json, math, random, tempfile
import bpy, numpy as np
from mathutils import Vector, noise
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K
BARE = os.environ.get('BARE', '/tmp/bare')   # sharper buildings without plants, from bare.py
FREE = os.environ.get('MESHY', '/tmp/meshyin'); NEAR = dict(camel='caravan-camel-near', camel2='camel-near', goat='goat-near', donkey='donkey-near')   # the detailed free models, see ../../SOURCES.md
from look import read
QUICK = os.environ.get('Q') == '1'; ART = os.path.normpath(os.path.join(K.HERE, '../../art')); PI = math.pi; R = random.Random(3)
MESH = {}; H = lambda x, y: 0

def near(name):
    was = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(FREE, NEAR[name] + '.glb')); new = [o for o in bpy.data.objects if o not in was]; o = next(o for o in new if o.type == 'MESH'); me = o.data; me.transform(o.matrix_world)
    me.transform(K.Matrix.Rotation(PI / 2, 4, 'Z')); xs = [v.co.x for v in me.vertices]; k = 1 / (max(xs) - min(xs)); me.transform(K.Matrix.Scale(k, 4))
    for q in new: bpy.data.objects.remove(q)
    return me

# ---------- plants with real leaves, for pictures only ----------
def leafmat(name, a, b): s = K.Net(name); m = s.end(s.mix(s.ramp(s.noise(7, 3), (.3, 0), (.7, 1)), a, b), rough=.55); return m
class Leaf:
    def __init__(s): s.v = []; s.f = []; s.m = []
    def quad(s, p, d, side, l, w, mat=0):   # a pointed leaf from p along d
        i = len(s.v); s.v += [p, p + d * l * .45 + side * w, p + d * l, p + d * l * .45 - side * w]; s.f.append((i, i + 1, i + 2, i + 3)); s.m.append(mat)
    def limb(s, pts, rad, n=8, mat=1):
        base = len(s.v)
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); u = d.cross(Vector((.3, 1, .2))).normalized(); w = d.cross(u)
            for k in range(n): a = k / n * 2 * PI; s.v.append(p + (u * math.cos(a) + w * math.sin(a)) * rad[i])
        for i in range(len(pts) - 1):
            for k in range(n): a = base + i * n + k; b = base + i * n + (k + 1) % n; s.f.append((a, b, b + n, a + n)); s.m.append(mat)
    def cloud(s, c, r, n, l, w, q, mats=(0, 2)):   # a mass of small leaves round a lumpy ball
        for _ in range(n):
            d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(); p = c + Vector((d.x * r[0], d.y * r[1], d.z * r[2])) * (.72 + .3 * noise.noise((c + d * 1.7) * 3) + q.uniform(-.18, .1))
            t = (d + Vector((q.gauss(0, .6), q.gauss(0, .6), q.gauss(0, .6)))).normalized(); s.quad(p, t, t.cross(Vector((q.random(), q.random(), 1))).normalized(), l * q.uniform(.6, 1.2), w, q.choice(mats))
    def mesh(s, name, mats):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in s.v], [], s.f); me.polygons.foreach_set('material_index', s.m)
        for m in mats: me.materials.append(m)
        for p in me.polygons: p.use_smooth = p.material_index == 1
        return me
def bark(c='#7d5a38'): s = K.Net('bark' + c); w = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 9, 'Distortion': 3, 'Detail': 3}, bands_direction='Z').outputs[1]; return s.end(s.mix(w, '#4f3722', c), w, .8, .03)
def palm_():
    q = random.Random(5); L = Leaf(); h = 1.18; top = Vector((.05, 0, h)); L.limb([Vector((.05 * (i / 24) ** 2, 0, h * i / 24)) for i in range(25)], [(.05 if i % 2 else .041) * (1.35 - .35 * min(1, i / 5)) for i in range(25)], 10)
    for i in range(46):
        a = i * 2.39996; t = i / 45; up = 1.35 - 1.75 * t; ln = .62 * (.85 + .2 * q.random()); p = top.copy(); e = up; pts = [p]
        for k in range(16): e -= .105 + .02 * k * (.4 + .3 * t); p = p + Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * ln / 16; pts.append(p)
        L.limb(pts, [.007 * (1 - k / 19) for k in range(17)], 4, 3); side = Vector((-math.sin(a), math.cos(a), 0))
        for k in range(3, 17):
            d = (pts[k] - pts[k - 1]).normalized(); u = side.cross(d)
            for j in (0, .5):
                for g in (-1, 1): dr = (side * g * .85 + d * .75 + u * (.18 - .3 * q.random())).normalized(); L.quad(pts[k] - d * j * ln / 16, dr, d.cross(dr).cross(dr).normalized(), .17 * math.sin(PI * min(1, .2 + k / 21)) , .0065, 0 if t < .75 else 2)
    for i in range(4): a = i * 1.7; L.cloud(top + Vector((math.cos(a) * .1, math.sin(a) * .1, -.13)), (.045, .045, .09), 160, .022, .008, q, (4,))
    return L.mesh('palm', [leafmat('pl', '#4d6630', '#7f9048'), bark('#8a6643'), leafmat('pd', '#8a7c42', '#a6935a'), leafmat('pr', '#8f8f4c', '#a89f5c'), leafmat('dt', '#8a4a1c', '#b56a26')])
def juniper_():
    q = random.Random(2); L = Leaf(); L.limb([Vector((.02 * math.sin(i), 0, .16 * i)) for i in range(7)], [.05 * (1 - i / 8) for i in range(7)])
    for i in range(26): t = i / 25; a = i * 2.4; r = .36 * (1 - t) ** .8 + .04; L.cloud(Vector((math.cos(a) * r * .62, math.sin(a) * r * .62, .24 + 1.2 * t)), (.17 - .07 * t,) * 2 + (.17,), 480, .05, .009, q)
    return L.mesh('juniper', [leafmat('jl', '#34482a', '#566b3a'), bark('#6b4c34'), leafmat('jd', '#2a3b24', '#465a30')])
def acacia_():
    q = random.Random(4); L = Leaf(); 
    for i in range(6):
        a = i * 1.05 + .3; r = .3 + .08 * (i % 2); e = Vector((math.cos(a) * r, math.sin(a) * r, .55 + .05 * (i % 3))); L.limb([Vector((0, 0, 0)), Vector((.02, 0, .2)), e * .45 + Vector((0, 0, .12)), e], [.035, .026, .015, .005], 7)
        for j in range(3): L.cloud(e + Vector((q.uniform(-.1, .1), q.uniform(-.1, .1), q.uniform(-.01, .05))), (.17, .17, .042), 420, .026, .006, q)
    L.cloud(Vector((0, 0, .64)), (.24, .24, .05), 900, .026, .006, q); return L.mesh('acacia', [leafmat('al', '#5d6f35', '#8a9450'), bark('#6a4a30'), leafmat('ad', '#4c5c2c', '#6f7c40')])
def shrub_():
    q = random.Random(6); L = Leaf()
    for i in range(150):
        a = q.random() * 6.28; e = q.uniform(.45, 1.45); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))); L.quad(Vector((q.gauss(0, .06), q.gauss(0, .06), 0)), d, d.cross(Vector((0, 0, 1))).normalized(), q.uniform(.25, .55), .009, q.choice((0, 2)))
    return L.mesh('shrub', [leafmat('sl', '#7a7a44', '#a59c60'), bark(), leafmat('sd', '#8f8250', '#b8a873')])
def bush_():
    q = random.Random(8); L = Leaf()
    for i in range(7): a = i * .9; L.cloud(Vector((math.cos(a) * .24, math.sin(a) * .24, .22 + .1 * (i % 3))), (.25, .25, .22), 520, .06, .013, q)
    return L.mesh('bush', [leafmat('bl', '#4c6130', '#7a8646'), bark(), leafmat('bd', '#3c4f28', '#63723c')])
ROBES = (('#ece4d2', '#d8ccb2', '#b03a2a', '#f1e8d6'), ('#6a4630', '#8a6244', '#efe6d4', '#d9cdb6'), ('#37455c', '#50607a', '#e9dfca', '#cdbf a4'.replace(' ', '')), ('#8c3f2b', '#ad5a3e', '#2f2a28', '#4a413c'))
def person_(i):   # robes that fall in folds, a cloak and a headcloth; far enough off that no face is needed
    def f():
        a, b, h1, h2 = ROBES[i]; bm = K.bmesh.new(); rows = []
        def ring(prof, folds, deep, cy=0, open_=0, sx=1, sy=.74):
            rows = []
            for r, z, fo in prof:
                row = []
                for k in range(48):
                    t = k / 48 * 2 * PI; w = 1 + deep * fo * math.sin(t * folds + 1.5 * math.sin(t * 2 + i) + z * 2.2); row.append(bm.verts.new((math.cos(t) * r * w * sx, math.sin(t) * r * w * sy + cy, z)))
                rows.append(row)
            fs = []
            for A, B in zip(rows, rows[1:]):
                for k in range(48): fs.append(bm.faces.new((A[k], A[(k + 1) % 48], B[(k + 1) % 48], B[k])))
            return fs
        P = [ring([(.33, 0, 1), (.30, .3, .9), (.27, .8, .7), (.26, 1.15, .4), (.30, 1.55, .25), (.33, 1.9, .15), (.26, 2.04, 0), (.1, 2.1, 0)], 9, .11), ring([(.38, .3, 1), (.35, .8, .8), (.345, 1.4, .5), (.36, 1.84, .2), (.24, 2.08, 0)], 7, .09, .07), ring([(.30, 1.86, 1), (.23, 2.05, .7), (.19, 2.22, .3), (.185, 2.36, 0), (.11, 2.49, 0), (.001, 2.52, 0)], 8, .1, .05), ring([(.001, 2.12, 0), (.1, 2.16, 0), (.125, 2.28, 0), (.1, 2.4, 0), (.001, 2.44, 0)], 1, 0, -.06, sy=.9), ring([(.001, 2.06, 0), (.07, 2.1, 0), (.1, 2.2, 0), (.06, 2.25, 0)], 5, .1, -.085, sy=.8), ring([(.195, 2.33, 0), (.205, 2.355, 0), (.195, 2.38, 0)], 1, 0, .05)]
        for g in (-1, 1):   # sleeves, one hand forward
            f = -.17 if g == (1 if i % 2 else -1) else -.03; J = [Vector((g * .25, .0, 1.93)), Vector((g * .37, .0, 1.68)), Vector((g * .43, f * .5, 1.36)), Vector((g * .37, f * 1.6, 1.12)), Vector((g * .33, f * 2.1, 1.03))]; prev = None; fs = []
            for p, w in zip(J, (.1, .115, .105, .115, .085)):
                row = [bm.verts.new((p.x + math.cos(a / 14 * 2 * PI) * w, p.y + math.sin(a / 14 * 2 * PI) * w, p.z + math.cos(a / 14 * 2 * PI) * w * g * .5)) for a in range(14)]
                if prev: fs += [bm.faces.new((prev[k], prev[(k + 1) % 14], row[(k + 1) % 14], row[k])) for k in range(14)]
                prev = row
            P.append(fs); b0 = K.bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=.065); [setattr(v, 'co', v.co + J[-1] + Vector((0, -.01, -.05))) for v in b0['verts']]; P.append(list({f for v in b0['verts'] for f in v.link_faces}))
        for m, fs in zip((0, 1, 2, 3, 4, 5, 0, 3, 0, 3), P):
            for q in fs: q.material_index = m
        me = bpy.data.meshes.new('person%d' % i); bm.to_mesh(me)
        for q in me.polygons: q.use_smooth = True
        me.transform(K.Matrix.Scale(.44, 4)); cl = lambda c, d: (lambda s: s.end(s.mix(s.ramp(s.noise(5), (.3, 0), (.7, 1)), c, d), s.noise(60), .25, .01))(K.Net(c + str(i)))
        for m in (cl(a, b), cl(('#5a3d28', '#e3d6bd', '#7a5a3a', '#3c2a22')[i], ('#7a563a', '#f1e8d6', '#9a7850', '#58402f')[i]), cl(h1, h2), cl('#8a5638', '#9c6644'), cl('#2a1d16', '#3a2a20') if i < 3 else cl('#2f2a28', '#4a413c'), cl('#1d1816', '#2a2320')): me.materials.append(m)
        return me
    return f
PLANT = dict(person=person_(0), person1=person_(1), person2=person_(2), person3=person_(3), palm=palm_, juniper=juniper_, acacia=acacia_, shrub=shrub_, bush=bush_)

def weather(me):   # the board's rocks have few faces. Seen this near they need soft edges, ledges and grit; cut stone and walls stay sharp
    bm = K.bmesh.new(); bm.from_mesh(me); K.bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.faces.ensure_lookup_table(); seen = set(); rock = set()
    for f0 in bm.faces:
        if f0.index in seen: continue
        part = [f0]; seen.add(f0.index)
        for f in part:
            for e in f.edges:
                for g in e.link_faces:
                    if g.index not in seen: seen.add(g.index); part.append(g)
        way = {}
        for f in part: k = tuple(round(v, 1) for v in f.normal); way[k] = way.get(k, 0) + f.calc_area()
        if len(part) > 60 and sum(sorted(way.values())[-8:]) < .5 * sum(way.values()): rock |= {f.index for f in part}   # worked stone keeps to a few directions, rock does not
    def half(keep):
        b = bm.copy(); b.faces.ensure_lookup_table(); K.bmesh.ops.delete(b, geom=[f for f in b.faces if (f.index in rock) != keep], context='FACES'); m = bpy.data.meshes.new('h'); b.to_mesh(m); b.free(); o = bpy.data.objects.new('h', m); bpy.context.collection.objects.link(o)
        for q in me.materials: m.materials.append(q)
        for p in m.polygons: p.use_smooth = keep
        return o
    A, B = half(True), half(False) if len(rock) < len(bm.faces) else None; size = max(A.dimensions) or 1; bm.free(); lv = 1 if len(A.data.vertices) > 6000 else 3 if not QUICK else 2
    q = A.modifiers.new('s', 'SUBSURF'); q.levels = lv
    for k, (sc, st) in enumerate(((.2, .035), (.06, .008), (.016, .005))): t = bpy.data.textures.new('n%d' % k, 'MUSGRAVE' if k == 1 else 'CLOUDS'); t.noise_scale = sc * size; d = A.modifiers.new('d%d' % k, 'DISPLACE'); d.texture = t; d.strength = st * size; d.mid_level = .5
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); out = bpy.data.meshes.new_from_object(A.evaluated_get(dg)); bpy.data.objects.remove(A)
    if B:   # back into one mesh
        b2 = K.bmesh.new(); b2.from_mesh(out); b2.from_mesh(B.data); b2.to_mesh(out); b2.free(); bpy.data.objects.remove(B)
    return out

def seat(me):   # the little three-cornered openings stand a finger proud on the board so that they show. Here they go flush with the wall
    bm = K.bmesh.new(); bm.from_mesh(me); K.bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); seen = set(); small = []; rest = []
    for v0 in bm.verts:
        if v0 in seen: continue
        part = [v0]; seen.add(v0)
        for v in part:
            for e in v.link_edges:
                w = e.other_vert(v)
                if w not in seen: seen.add(w); part.append(w)
        fs = {f for v in part for f in v.link_faces}; ends = [f for f in fs if len(f.verts) == 3 and sum(f.normal.dot(g.normal) < -.98 for g in fs) == 1 and sum(f.normal.dot(g.normal) > .98 for g in fs) == 1]
        (small if len(part) == 6 and len(ends) == 2 else rest).append((part, fs, ends))
    from mathutils.bvhtree import BVHTree
    P = []; T = []
    for part, fs, _ in rest:
        for f in fs: T.append(tuple(range(len(P), len(P) + len(f.verts)))); P += [v.co.copy() for v in f.verts]
    tree = BVHTree.FromPolygons(P, T); moved = 0
    for part, _, ends in small:
        for f in ends:
            p, n, _, t = tree.ray_cast(f.calc_center_median() + f.normal * .001, -f.normal, .08)
            if p and n.dot(f.normal) > .3:
                d = f.normal * -(t - .0025); moved += 1
                for v in part: v.co += d
                break
    print('openings set flush:', moved, 'of', len(small)); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=.6); return me

def model(name):
    if name in MESH: return MESH[name]
    if name in NEAR: MESH[name] = near(name); return MESH[name]
    if name in PLANT: MESH[name] = PLANT[name](); return MESH[name]
    P, N, U, I, pic = read(next(f for f in (os.path.join(d, 'sau-%s.glb' % name) for d in (BARE, K.OUT)) if os.path.exists(f)))
    I = I[(I[:, 0] != I[:, 1]) & (I[:, 1] != I[:, 2]) & (I[:, 0] != I[:, 2])]; _, keep = np.unique(np.sort(I, 1), axis=0, return_index=True); I = I[np.sort(keep)]   # Blender will not take a face twice
    me = bpy.data.meshes.new(name); me.from_pydata([(p[0], -p[2], p[1]) for p in P.tolist()], [], I.tolist())
    me.uv_layers.new().data.foreach_set('uv', np.stack([U[I.ravel(), 0], 1 - U[I.ravel(), 1]], 1).astype(np.float32).ravel())
    for p in me.polygons: p.use_smooth = True
    me.normals_split_custom_set([(n[0], -n[2], n[1]) for n in N[I.ravel()].tolist()])
    t = tempfile.mktemp('.png'); pic.save(t); im = bpy.data.images.load(t); im.pack(); os.remove(t)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .78 if name == 'almaa' else 1; nt.links.new(tx.outputs[0], hs.inputs['Color']); nt.links.new(hs.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .2
    # a little grain, so a surface seen near keeps its tooth
    ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 90; g = nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(g.outputs['Position'], ns.inputs['Vector']); bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .02; nt.links.new(ns.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    me.materials.append(m); MESH[name] = weather(me) if name in ('farid', 'jebel0', 'jebel1', 'jebel2', 'stone', 'hill0', 'almaa') else seat(me) if name in ('castle', 'town') else me; return MESH[name]

FOLK = [0]
def put(name, x, y, s, rz=0, dz=0, sz=None):
    if name == 'person': FOLK[0] += 1; name = ('person', 'person1', 'person2', 'person1', 'person', 'person3')[FOLK[0] % 6]; s = R.uniform(.55, .62); rz = rz if 'qedar' in sys.argv else PI + R.uniform(-1.0, 1.0)   # looking into the picture, as we are
    o = bpy.data.objects.new(name, model(name)); o.location = (x, y, H(x, y) + dz); o.scale = (s, s, sz or s); o.rotation_euler = (0, 0, rz); bpy.context.collection.objects.link(o)
    f = os.path.join(BARE, 'sau-%s.json' % name)
    if os.path.exists(f):   # the building's own trees, with real leaves
        for i, (kind, px, py, pz, k) in enumerate(json.load(open(f))):
            c, d = math.cos(rz), math.sin(rz)
            if name == 'haddaj' and px * d + py * c < -.1 and abs(px * c - py * d) < .42 or name == 'najran' and abs(px * c - py * d) < .12 and px * d + py * c < 0: continue   # keep the view of the building open
            q = bpy.data.objects.new(kind, model(kind)); q.location = (x + (px * c - py * d) * s, y + (px * d + py * c) * s, H(x, y) + dz + pz * (sz or s)); t = k * s * .95 if kind == 'palm' else min(k * s * 1.15, 1.25 + .1 * (i % 3)); q.scale = (t, t, t); q.rotation_euler = (0, 0, i * 2.1); bpy.context.collection.objects.link(q)
    return o

def ground(col, light, x0=-60, x1=60, y0=-14, y1=120, stones='#8a5a38', ripples=.65):
    nx, ny = (180, 220) if QUICK else (420, 520); vs = []
    for j in range(ny + 1):
        v = (j / ny) ** 2.2; y = y0 + (y1 - y0) * v
        for i in range(nx + 1): x = (i / nx - .5) * 2; x = (abs(x) ** 1.5 * math.copysign(1, x)) * (8 + (x1) * min(1, .12 + v * 1.4)); vs.append((x, y, H(x, y)))
    f = [(a, a + 1, a + nx + 2, a + nx + 1) for j in range(ny) for i in range(nx) for a in [j * (nx + 1) + i]]
    me = bpy.data.meshes.new('g'); me.from_pydata(vs, [], f)
    for p in me.polygons: p.use_smooth = True
    s = K.Net('g'); n1 = s.noise(.22, 6); n2 = s.noise(5, 8, .65); rip = s.n('ShaderNodeTexWave', {'Vector': s.map((1, 1, 1), (0, 0, .5)), 'Scale': 2.2, 'Distortion': 7, 'Detail': 3, 'Detail Scale': .5}, bands_direction='Y').outputs[1]
    a = s.mix(s.ramp(n1, (.3, 0), (.7, 1)), col, light); a = s.mix(s.ramp(n2, (.35, .35), (.6, 0)), a, stones); peb = s.n('ShaderNodeTexVoronoi', {'Vector': s.co, 'Scale': 9}).outputs[0]; a = s.mix(s.ramp(peb, (.08, .55), (.17, 0)), a, stones)
    me.materials.append(s.end(a, s.mix(1 - ripples, rip, n2), .5, .05)); o = bpy.data.objects.new('g', me); bpy.context.collection.objects.link(o)

def water(z, y0, y1, col='#0d5a66'):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, (y0 + y1) / 2, z)); o = bpy.context.object; o.scale = (400, y1 - y0, 1)
    m = bpy.data.materials.new('w'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = K.rgb(col); b.inputs['Roughness'].default_value = .12; b.inputs['IOR'].default_value = 1.33
    g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.5, 1.6, 1); nt.links.new(g.outputs['Position'], mp.inputs['Vector']); ns = nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 1.4; ns.inputs['Detail'].default_value = 7; nt.links.new(mp.outputs[0], ns.inputs['Vector']); bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .12; nt.links.new(ns.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal']); o.data.materials.append(m)

def sky(horizon, mid, top, strength=1.0, clouds=.25, cloud='#ffe6c4', stars=False):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']; L = t.links.new
    def n(k, **kw):
        x = t.nodes.new(k)
        for a, b in kw.items(): setattr(x, a, b)
        return x
    co = n('ShaderNodeTexCoord'); sp = n('ShaderNodeSeparateXYZ'); L(co.outputs['Generated'], sp.inputs[0]); r = n('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = 0; e[0].color = K.rgb(horizon); e[1].position = .55; e[1].color = K.rgb(top); q = e.new(.16); q.color = K.rgb(mid); L(sp.outputs[2], r.inputs[0])
    mp = n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 7); mp.inputs['Rotation'].default_value = (.05, .12, 0); L(co.outputs['Generated'], mp.inputs[0]); ns = n('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 2.2; ns.inputs['Detail'].default_value = 8; ns.inputs['Roughness'].default_value = .6; L(mp.outputs[0], ns.inputs['Vector']); cr = n('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .5; cr.color_ramp.elements[1].position = .78; L(ns.outputs[0], cr.inputs[0]); mu = n('ShaderNodeMath', operation='MULTIPLY'); mu.inputs[1].default_value = clouds; L(cr.outputs[0], mu.inputs[0])
    mx = n('ShaderNodeMix', data_type='RGBA'); L(mu.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = K.rgb(cloud); out = mx.outputs[2]
    if stars:
        v = n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 170; L(co.outputs['Generated'], v.inputs['Vector']); c2 = n('ShaderNodeValToRGB'); c2.color_ramp.elements[0].color = (3, 2.9, 2.6, 1); c2.color_ramp.elements[1].position = .05; c2.color_ramp.elements[1].color = (0, 0, 0, 1); L(v.outputs[0], c2.inputs[0]); ad = n('ShaderNodeMix', data_type='RGBA', blend_type='ADD'); ad.inputs[0].default_value = 1; L(out, ad.inputs[6]); L(c2.outputs[0], ad.inputs[7]); out = ad.outputs[2]
    L(out, bg.inputs[0]); bg.inputs[1].default_value = strength

def sun(el, az, power, col, soft=.012):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = power; l.color = K.rgb(col)[:3]; l.angle = soft; o = bpy.data.objects.new('s', l); o.rotation_euler = (math.radians(90 - el), 0, math.radians(az)); bpy.context.collection.objects.link(o)
def fire(x, y, power=60, s=.12):
    l = bpy.data.lights.new('f', 'POINT'); l.energy = power; l.color = (1, .42, .12); l.shadow_soft_size = .12; o = bpy.data.objects.new('f', l); o.location = (x, y, H(x, y) + .28); bpy.context.collection.objects.link(o)
    bm = K.bmesh.new()
    for k in range(9):   # tongues of flame, twisted as they rise
        a = k * 2.4; r = s * (.0 if k == 0 else .32); h = s * (2.6 if k == 0 else 1.1 + (k * 7 % 5) * .22); rows = []
        for i in range(9):
            t = i / 8; w = s * .26 * math.sin(PI * (t * .86 + .14)) * (1 - t * .45); cx = math.cos(a) * r * (1 - t * .6) + s * .13 * math.sin(t * 5 + k); cy = math.sin(a) * r * (1 - t * .6) + s * .1 * math.cos(t * 4 + k * 2)
            rows.append([bm.verts.new((x + cx + math.cos(u) * w, y + cy + math.sin(u) * w, H(x, y) + .04 + h * t)) for u in [q * PI / 4 for q in range(8)]])
        for A, B in zip(rows, rows[1:]):
            for q in range(8): bm.faces.new((A[q], A[(q + 1) % 8], B[(q + 1) % 8], B[q])).smooth = True
    me = bpy.data.meshes.new('fire'); bm.to_mesh(me); m = bpy.data.materials.new('fire'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    g = nt.nodes.new('ShaderNodeNewGeometry'); z = nt.nodes.new('ShaderNodeSeparateXYZ'); L(g.outputs['Position'], z.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = H(x, y); mr.inputs[2].default_value = H(x, y) + s * 2.6; L(z.outputs[2], mr.inputs[0]); cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = K.rgb('#ffcf5a'); e[1].color = K.rgb('#c22a06'); q = e.new(.4); q.color = K.rgb('#ff7a1a'); L(mr.outputs[0], cr.inputs[0]); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[1].default_value = 5; L(cr.outputs[0], em.inputs[0])
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); L(lw.outputs['Facing'], mx.inputs[0]); L(em.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); o2 = nt.nodes.new('ShaderNodeOutputMaterial'); L(mx.outputs[0], o2.inputs[0]); me.materials.append(m); o = bpy.data.objects.new('fire', me); o.visible_shadow = False; bpy.context.collection.objects.link(o)
    for k in range(7): a = k / 7 * 2 * PI; put('stone', x + math.cos(a) * s * .95, y + math.sin(a) * s * .95, s * .42, k, -s * .22)
def camera(x, y, z, tx, ty, tz, lens=35, focus=None, f=5.6):
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = lens; c.location = (x, y, H(x, y) + z); c.rotation_euler = (Vector((tx, ty, tz)) - c.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(c); bpy.context.scene.camera = c; c.data.clip_end = 900
    if focus: c.data.dof.use_dof = True; c.data.dof.focus_distance = focus; c.data.dof.aperture_fstop = f

def fbm(x, y, o=4):
    a = 1; t = 0
    for _ in range(o): t += a * noise.noise(Vector((x, y, 3.7))); x *= 2.03; y *= 2.03; a *= .5
    return t
def peaks(rows):
    for x, y, s, k, h in rows: put('jebel%d' % k, x, y, s, R.random() * 6.28, -.03 * s, s * h)
def caravan(x, y, dx, dy, n, s=.62, ry=None):
    a = math.atan2(dy, dx) if ry is None else ry
    for i in range(n): put('camel' if i % 2 else 'camel2', x + dx * i + R.uniform(-.05, .05), y + dy * i + R.uniform(-.06, .06), s, a + R.uniform(-.08, .08))
def grove(cx, cy, w, d, n, s=1.0):
    for i in range(n): put('palm', cx + R.uniform(-w, w), cy + R.uniform(-d, d), s * R.uniform(.55, .85), R.random() * 6.28)

# ---------- the scenes: metres are loose, a person is about 0.42 high, a camel about 0.55 ----------
def nabataeans():
    global H; H = lambda x, y: .22 * fbm(x * .12, y * .12) + .02 * fbm(x * .9, y * .9) - .15
    ground('#b8693c', '#dd9a5f'); put('farid', 1.2, 9.5, 8.6, .16, -.1)
    peaks([(-9.5, 26, 11, 1, 1.0), (-19, 34, 14, 0, 1.0), (12, 30, 12, 2, .95), (21, 38, 17, 1, 1.0), (-2, 52, 18, 0, .8), (34, 52, 20, 2, .9), (-38, 56, 22, 1, .9)])
    caravan(-4.7, 3.6, .92, .24, 5, .78); put('person', -5.5, 3.3, .17, 1.2); put('person', -.2, 4.6, .17, .4); put('camel2', 3.7, 4.6, .8, 2.4); put('person', 4.5, 4.7, .17, 2)
    for x, y, s in ((-6.2, 6.8, 1.1), (6.7, 6.4, 1.2), (-8.4, 10.5, 1.3), (8.6, 12, 1.2)): put('acacia', x, y, s * 1.5, R.random() * 6)
    for i in range(26): put('shrub', R.uniform(-9, 9), R.uniform(1.6, 12), R.uniform(.2, .45), R.random() * 6)
    for i in range(40): put('stone', R.uniform(-10, 10), R.uniform(.4, 14), R.uniform(.05, .2), R.random() * 6, -.05)
    sky('#ffd9a0', '#e9b98c', '#5f86a8', 1.0, .5); sun(17, -58, 6.2, '#ffc27a'); camera(-1.4, -4.2, 1.35, .3, 9, 2.35, 32); return dict(haze=('#efbf8e', 12, 90, .7))

def kinda():
    """Qaryat al-Faw at first light: houses of packed mud, a well, and the broken wall of the Tuwaiq escarpment behind"""
    global H; H = lambda x, y: .16 * fbm(x * .13 + 4, y * .13) + .02 * fbm(x, y) - .1 + max(0, y - 30) * .02
    ground('#c08a50', '#e2b87c', ripples=.25); put('town', -3.4, 11.5, 6.6, .25, -.05); put('town', 3.6, 12.8, 6.8, -.5, -.05); put('village', 8.8, 13.5, 4.6, .4); put('town', .2, 18.5, 6.6, 1.2, -.05); put('pool', 2.7, 4.9, 2.7, .3, .01)
    for i in range(11): put('jebel%d' % (i % 3), -56 + i * 11.5 + R.uniform(-2, 2), 58 + R.uniform(-4, 4), 11, R.random() * 6, -.4, 8.5)
    grove(-6.6, 7.2, 1.5, 1.3, 11, 1.6); grove(7.4, 8.4, 1.6, 1.6, 12, 1.7); caravan(-4.3, 3.0, .95, .2, 5, .8); put('camel2', 1.0, 4.3, .8, .5); put('camel2', 4.6, 4.5, .8, 2.5)
    for x, y in ((1.9, 3.6), (-1.6, 6.4), (-.9, 6.5), (6.3, 6.0)): put('person', x, y, .17)
    for i in range(30): put('shrub', R.uniform(-9, 9), R.uniform(.8, 9), R.uniform(.2, .42), R.random() * 6)
    sky('#ffcf9a', '#f0b9a0', '#6d86ac', 1.0, .55, '#ffd9c0'); sun(14, 62, 5.6, '#ffbe80'); camera(.4, -4.6, 3.1, .2, 9, .9, 32); return dict(haze=('#efc3a0', 12, 80, .72))

def gerrhaeans():
    """a trading shore on the Gulf: dhows at anchor, palms and a market on the sand"""
    global H; H = lambda x, y: (.25 + .1 * fbm(x * .2, y * .2) + .012 * fbm(x * 1.4, y * 1.4)) - .62 * max(0, min(1, (y - 3.4 - .5 * math.sin(x * .32) - x * .12) / 3.4)) - (0 if y < 9 else .3)
    ground('#d9b27a', '#f0d6a4', y1=26, stones='#c49a62'); water(0, 2.4, 400, '#0f6c74')
    for x, y, s, a in ((-3.6, 10.5, 4.6, .5), (3.2, 13.5, 5.0, -.35), (8.8, 24, 5.0, .3), (-10, 27, 5.2, -.5), (-1.2, 38, 5.2, .2)): o = put('dhow', x, y, s, a); o.location.z = -.05 * s
    put('market', -4.0, 2.7, 2.3, .5); [put('palm', x, y, k, x * 3) for x, y, k in ((-5.3, 3.6, 1.7), (-4.75, 4.3, 1.4), (-6.0, 3.0, 1.6), (4.7, 3.0, 1.75), (5.4, 3.7, 1.5), (4.15, 3.7, 1.3))]
    put('camel2', 1.6, .4, .85, 2.7); put('camel2', 2.9, .9, .8, .7); caravan(-2.4, 1.5, -.95, .02, 2, .8, PI)
    put('person', -3.1, 2.2, .17)
    sky('#ffe3b4', '#f3c9a0', '#4f8fb0', 1.0, .5); sun(20, -72, 5.6, '#ffcf92'); camera(0, -4.4, 1.75, .3, 9, .75, 30); return dict(haze=('#f3d3ac', 16, 110, .7))

def rashid():
    """Hail: a mud-brick palace under the red granite of the Aja mountains"""
    global H; H = lambda x, y: .2 * fbm(x * .11 + 9, y * .11) + .02 * fbm(x * .9, y * .9) - .1
    ground('#b98455', '#dfb27c'); put('castle', 1.2, 10.5, 8.4, .32, -.05); put('town', -8.2, 14, 5.2, .1); put('village', 8.6, 15, 4.2, 1.0)
    for i, (x, y, s, h) in enumerate(((-16, 34, 13, .85), (-3, 42, 16, .8), (12, 38, 15, .9), (27, 44, 19, .9), (-33, 46, 19, .9), (44, 58, 24, .9), (-52, 60, 26, .8))): put('jebel%d' % (i % 3), x, y, s, i * 1.9, -.3, s * h)
    grove(-4.6, 9.5, 1.4, 1.2, 9, 1.6); grove(7.6, 10, 1.2, 1.2, 8, 1.6); put('tent', -5.4, 4.6, 3.0, .35); put('camel2', -3.0, 3.4, .82, .4); caravan(2.9, 3.0, .95, .22, 3, .8)
    for x, y, a in ((-4.8, 3.3, .2), (-5.3, 3.3, 1), (2.2, 3.0, 1.5), (1.0, 5.9, 0), (1.5, 5.9, .4)): put('person', x, y, .17, a)
    for x, y in ((-7.6, 5.6), (7.4, 5.8), (9.6, 8.2)): put('acacia', x, y, 1.9, x)
    for i in range(22): put('shrub', R.uniform(-9, 9), R.uniform(.6, 8), R.uniform(.2, .42), R.random() * 6)
    sky('#f7e0bd', '#cfd2cc', '#4b84ad', 1.05, .45, '#fff3e2'); sun(34, -52, 5.6, '#ffe0b4'); camera(-.6, -4.6, 1.8, .4, 9, 2.0, 32); return dict(haze=('#dccab0', 14, 95, .7))

def qedar():
    """a camp of black tents at nightfall"""
    global H; H = lambda x, y: .3 * fbm(x * .1 + 2, y * .1) + .02 * fbm(x * .9, y * .9) - .15 + min(1, max(0, (y - 24) / 16)) * 4.2 * max(0, 1 - 1.5 * abs(noise.noise(Vector((x * .035, y * .06, 1.3))))) ** 2   # long dunes on the skyline
    ground('#a8713f', '#c9935a'); put('tent', -2.6, 5.4, 4.6, .16); put('tent', 3.9, 7.4, 4.6, -.2); put('tent', -7.6, 11, 4.4, .1); put('tent', 9.8, 13, 4.4, -.1); put('tent', 1.0, 14.5, 4.4, .05)
    for x, y, a in ((2.2, 3.2, 2.5), (3.4, 3.9, 1.7), (-5.6, 4.2, .6), (5.9, 4.8, 3.4), (-6.6, 6.6, 1)): put('camel2', x, y, .85, a)
    caravan(-9.4, 8.8, .95, -.05, 3, .85); fire(-.3, 3.5, 60, .2); fire(5.4, 9.6, 40, .22); fire(-6, 9.2, 34, .2)
    for x, y, a in ((-.95, 3.6, 1.6), (.35, 3.85, 4.4), (-.55, 4.15, .4), (.15, 4.2, 5.6), (4.9, 9.9, 1.8)): put('person', x, y, .175, a)
    for x, y, a in ((1.3, 1.7, .4), (1.7, 1.9, 2), (.9, 2.1, 5), (-3.8, 2.0, 1), (-4.2, 2.4, 3)): put('goat', x, y, .34, a)
    peaks([(-26, 52, 16, 1, .7), (30, 58, 20, 0, .7)])
    for i in range(20): put('shrub', R.uniform(-8, 8), R.uniform(.5, 7), R.uniform(.2, .42), R.random() * 6)
    sky('#e0885a', '#6a5a86', '#1a2750', .95, .35, '#c98a86', True); sun(38, -40, 1.5, '#a9bcf0', .05); camera(.2, -3.6, 1.5, .3, 8, 1.35, 32); return dict(haze=('#8a5a62', 18, 90, .7), exposure=.55)

def najranites():
    """tower houses of packed mud in the green valley of Najran"""
    global H; H = lambda x, y: .16 * fbm(x * .13 + 7, y * .13) + .015 * fbm(x, y) - .08
    ground('#b9824d', '#d9aa6e', ripples=.15); put('najran', .6, 9.0, 8.8, .1, -.04); put('najran', -10.5, 19, 7.4, -.3); put('najran', 12.5, 20, 7.8, .5); put('house3', 5.9, 7.2, 1.8, -.2); put('house3', -5.4, 8.4, 1.9, .5)
    put('grove', -5.0, 4.5, 3.4, .2); put('grove', 5.0, 3.6, 3.2, 1.6); grove(-9, 9, 1.8, 2.5, 14, 1.7); grove(9.6, 9.5, 1.8, 2.5, 14, 1.7)
    peaks([(-15, 40, 15, 0, .95), (2, 46, 17, 2, .85), (18, 42, 16, 1, 1.0), (36, 54, 22, 0, .95), (-36, 54, 22, 2, .95)])
    for x, y, a in ((-.6, 3.0, 1), (-.2, 3.1, 2), (1.6, 4.3, 0)): put('person', x, y, .17, a)
    put('camel', .6, 2.4, .82, .3); put('camel2', -1.9, 3.7, .8, 1.2)
    for x, y, a in ((2.4, 2.0, .4), (2.8, 2.3, 2)): put('goat', x, y, .32, a)
    for i in range(24): put('shrub', R.uniform(-8, 8), R.uniform(.4, 7), R.uniform(.2, .42), R.random() * 6)
    sky('#ffe2b6', '#e3cdb4', '#4d86ab', 1.05, .4); sun(26, 58, 5.8, '#ffd29a'); camera(.2, -4.4, 1.6, .3, 9, 2.0, 32); return dict(haze=('#ecd0ac', 14, 90, .7))

def taymanites():
    """the great well of Haddaj at Tayma, with its wheels and palms"""
    global H; H = lambda x, y: .1 * fbm(x * .13 + 1, y * .13) + .012 * fbm(x, y) - .05 if math.hypot(x, y - 7.4) > 5.6 else 0
    ground('#bd7c48', '#dfa66a', ripples=.2); put('haddaj', 0, 7.4, 9.6, .1, .015); put('farm', -9.8, 13, 4.2, .4); put('town', 9.6, 17, 5.0, -.3); put('castle', -2.8, 23, 6.4, .2)
    grove(-8.2, 7.4, 1.5, 2.6, 16, 1.8); grove(8.2, 7.6, 1.5, 2.6, 16, 1.8); grove(0, 16, 7, 1.8, 22, 1.7)
    put('camel2', -3.3, 2.9, .85, .8); put('camel', 2.9, 2.6, .85, 2.7); put('camel2', 4.2, 3.3, .85, 2.9); put('person', -5.6, 6.2, .17); put('person', 5.9, 7.0, .17)
    peaks([(-20, 44, 14, 2, .8), (18, 46, 16, 1, .8), (40, 60, 22, 0, .8), (-42, 60, 22, 1, .8)])
    sky('#ffdca8', '#efc09a', '#5b8bb0', 1.0, .5); sun(21, -60, 6.0, '#ffca88'); camera(-.2, -3.9, 3.5, 0, 8, .55, 31); return dict(haze=('#efc596', 14, 90, .7))

def asir():
    """Rijal Almaa: stone towers with white quartz and painted shutters, among terraces and juniper"""
    global H; H = lambda x, y: .3 * fbm(x * .12 + 5, y * .12) + .03 * fbm(x * .8, y * .8) - .2 + max(0, abs(x) - 4) * .09
    ground('#6b7040', '#a09a5e', stones='#77654a', ripples=0); put('almaa', .9, 10.4, 8.4, .1, -.12); put('terraces', -9.0, 14.5, 9.0, .3, -.2); put('terraces', 11.0, 17, 9.6, -.4, -.2)
    for i, (x, y, s) in enumerate(((-17, 34, 14), (-2, 40, 17), (14, 36, 15), (30, 46, 20), (-36, 48, 22), (2, 62, 30), (-20, 66, 30), (30, 70, 34))): put('jebel%d' % (i % 3), x, y, s, i * 2.3, -.4, s * .85)
    for i in range(46): x, y = R.uniform(-13, 13), R.uniform(3.4, 22); (put('juniper', x, y, R.uniform(.8, 1.4), i) if math.hypot(x - .9, y - 10.4) > 5 and abs(x) > 2.2 else None)
    for i in range(34): put('shrub', R.uniform(-8, 8), R.uniform(.4, 6), R.uniform(.22, .5), R.random() * 6)
    for x, y, a in ((-1.4, 2.6, .4), (-1.0, 2.9, 2), (-1.8, 3.1, 4), (-2.2, 2.5, 1)): put('goat', x, y, .34, a)
    for x, y, z in ((-5.0, 6.2, 1.3), (-3.9, 6.9, 1.0), (5.8, 6.0, 1.2), (4.6, 4.9, .9), (-1.6, 5.2, .9), (2.6, 5.0, .8)): put('bush', x, y, z, x)
    put('person', -.4, 2.7, .17, 3); put('person', 2.3, 3.6, .17, 1)
    bpy.context.view_layer.update(); g = bpy.context.evaluated_depsgraph_get(); n = 0   # scrub and small trees rooted all over the crag the village stands on
    for _ in range(4000):
        x, y = R.uniform(-4, 5.6), R.uniform(6, 12.4); ok, p, nrm, _, o, _ = bpy.context.scene.ray_cast(g, Vector((x, y, 12)), Vector((0, 0, -1)))
        if ok and o.name.startswith('almaa') and .35 < nrm.z < .97 and p.z < 2.75 and n < 60:
            n += 1; k = R.choice(('bush', 'bush', 'shrub', 'juniper')); q = put(k, x, y, dict(bush=.55, shrub=.5, juniper=.6, stone=.3)[k] * R.uniform(.6, 1.1), n); q.location.z = p.z - .04
    sky('#f4e6cf', '#cfd8d8', '#5d8fb0', 1.1, .75, '#ffffff'); sun(30, -56, 5.0, '#ffe2b8'); camera(-.4, -4.4, 1.9, .3, 9, 1.75, 32); return dict(haze=('#d5dad4', 12, 64, .86))

SCENES = {k: v for k, v in globals().items() if callable(v) and k in ('nabataeans', 'kinda', 'gerrhaeans', 'rashid', 'qedar', 'najranites', 'taymanites', 'asir')}
def finish(name, haze=None, exposure=0, w=1920, h=1080, samples=96, dst=None):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 16 if QUICK else samples; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.use_adaptive_sampling = True; sc.cycles.adaptive_threshold = .03
    sc.render.resolution_x, sc.render.resolution_y = (w // 2, h // 2) if QUICK else (w, h); sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = exposure
    if haze:   # air between us and the far hills, put into every surface by its distance from the camera
        col, near, far, most = haze
        for m in bpy.data.materials:
            nt = m.node_tree
            if not nt: continue
            out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None)
            if not out or not out.inputs[0].links: continue
            src = out.inputs[0].links[0].from_socket; cd = nt.nodes.new('ShaderNodeCameraData'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = near; mr.inputs[2].default_value = far; mr.inputs[4].default_value = most; nt.links.new(cd.outputs['View Distance'], mr.inputs[0]); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = K.rgb(col); mx = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(mr.outputs[0], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    t = tempfile.mktemp('.png'); sc.render.filepath = t; bpy.ops.render.render(write_still=True); im = Image.open(t).convert('RGB'); os.remove(t); dst = dst or ('/tmp/q-%s.png' % name if QUICK else os.path.join(ART, 'house-%s.webp' % name)); im.save(dst, **({} if QUICK else dict(quality=84, method=6))); print(dst, os.path.getsize(dst) // 1024, 'KB')

if __name__ == '__main__':
    n = sys.argv[1]; K.reset(1); R.seed(sum(map(ord, n)))
    import faulthandler; faulthandler.enable()
    finish(n, **(SCENES[n]() or {}))
