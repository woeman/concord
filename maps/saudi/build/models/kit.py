"""A small workshop on top of Blender's Python module (pip install bpy) for the Saudi map's models.

Shapes are made in metres-of-model, z up, front facing -y. bake() joins them, lays them out flat, paints one picture
(the colour of every surface, shaded by an even sky, so each model carries its own soft shade) and writes the small
glTF binary that Vassalia's js/models3d.js reads: 16-bit positions, 8-bit normals, one WebP picture.
Everything here is drawn by us, from nothing. No outside model, texture or scan is used.
"""
import bpy, bmesh, io, json, math, os, random, struct, sys, tempfile
import numpy as np
from mathutils import Matrix, Vector, noise
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.normpath(os.path.join(HERE, '../../models'))
PI = math.pi
R = random.Random(1)

def reset(seed=1):
    bpy.ops.wm.read_factory_settings(use_empty=True); R.seed(seed); MATS.clear()

# ---------- colours and materials ----------
MATS = {}
def rgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]

class Net:
    """a few words for building a surface out of Blender's texture nodes"""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
        s.co = s.n('ShaderNodeNewGeometry').outputs['Position']; s.nor = s.t.nodes[-1].outputs['Normal']
    def n(s, kind, inp=None, **kw):
        x = s.t.nodes.new(kind)
        for k, v in kw.items(): setattr(x, k, v)
        for k, v in (inp or {}).items():
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, x.inputs[k])
            else: x.inputs[k].default_value = v
        return x
    def map(s, sc=(1, 1, 1), rot=(0, 0, 0), co=None): return s.n('ShaderNodeMapping', {'Vector': co or s.co, 'Scale': sc, 'Rotation': rot}).outputs[0]
    def noise(s, scale, detail=5, rough=.55, co=None, dist=0): return s.n('ShaderNodeTexNoise', {'Vector': co or s.co, 'Scale': scale, 'Detail': detail, 'Roughness': rough, 'Distortion': dist}).outputs[0]
    def ramp(s, f, *stops):
        x = s.n('ShaderNodeValToRGB', {'Fac': f}); e = x.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = rgb(c) if isinstance(c, str) else (c, c, c, 1)
        return x.outputs[0]
    def math(s, op, a, b=0): return s.n('ShaderNodeMath', {0: a, 1: b}, operation=op).outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode)
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, x.inputs[i])
            else: x.inputs[i].default_value = rgb(v) if isinstance(v, str) else v
        return x.outputs[2]
    def z(s): return s.n('ShaderNodeSeparateXYZ', {'Vector': s.co}).outputs[2]
    def up(s): return s.n('ShaderNodeSeparateXYZ', {'Vector': s.nor}).outputs[2]
    def end(s, col, bump=None, k=.3, d=.02, rough=.9, metal=0, emit=0):
        b = s.n('ShaderNodeBsdfPrincipled', {'Base Color': col if isinstance(col, bpy.types.NodeSocket) else rgb(col), 'Roughness': rough, 'Metallic': metal})
        if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = .15 if rough > .5 else .5
        if bump is not None: s.t.links.new(s.n('ShaderNodeBump', {'Height': bump, 'Strength': k, 'Distance': d}).outputs[0], b.inputs['Normal'])
        if emit: b.inputs['Emission Strength'].default_value = emit; b.inputs['Emission Color'].default_value = rgb(col)
        s.t.links.new(b.outputs[0], s.n('ShaderNodeOutputMaterial').inputs[0]); return s.m

def mat(name):
    if name not in MATS: MATS[name] = MAKE[name.split(':')[0]](name)
    return MATS[name]

def m_plain(name):  # plain:#aabbcc[:strength of mottling]
    q = name.split(':'); c = q[1]; k = float(q[2]) if len(q) > 2 else .18; s = Net(name); n = s.noise(9, 6)
    return s.end(s.mix(1, c, s.ramp(n, (.25, 1 - k), (.75, 1)), 'MULTIPLY'), n, .2, .01)
def m_mud(name):  # mud plaster over brick: hand-smoothed, streaked by rain, pale where it dried, dark at the foot
    c = name.split(':')[1] if ':' in name else '#c98f5c'; s = Net(name)
    big, fine = s.noise(2.6, 4), s.noise(26, 6, .7); streak = s.noise(1, 4, .6, s.map((11, 11, .9)))
    a = s.mix(s.ramp(big, (.3, 0), (.7, 1)), c, '#e2b27c'); a = s.mix(s.ramp(streak, (.45, 0), (.75, .38)), a, '#8f5a36')
    a = s.mix(s.ramp(s.z(), (.0, .5), (.09, 0)), a, '#7d4d30'); a = s.mix(s.ramp(fine, (.55, 0), (.8, .35)), a, '#f0cd9a')
    h = s.math('ADD', s.math('MULTIPLY', big, .6), s.math('MULTIPLY', fine, .5)); return s.end(a, h, .5, .02)
def m_brick(name):  # coursed mud brick, worn
    c = name.split(':')[1] if ':' in name else '#bd8354'; s = Net(name); w = s.noise(3, 4)
    wave = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 9.5, 'Distortion': .7, 'Detail': 2, 'Detail Scale': 2.2}, bands_direction='Z').outputs[1]
    a = s.mix(s.ramp(w, (.3, 0), (.7, 1)), c, '#d9a470'); a = s.mix(s.ramp(wave, (.05, .55), (.3, 0)), a, '#7f5030'); a = s.mix(s.ramp(s.z(), (0, .5), (.1, 0)), a, '#744629')
    return s.end(a, s.math('ADD', wave, s.math('MULTIPLY', s.noise(24), .6)), .5, .02)
def m_rock(name):  # red sandstone: bands laid down flat, varnish down the faces, sand-pale tops
    q = name.split(':'); c = q[1] if len(q) > 1 else '#b0603a'; c2 = q[2] if len(q) > 2 else '#d38a5a'; s = Net(name)
    warp = s.noise(1.1, 4); zz = s.math('ADD', s.math('MULTIPLY', s.z(), 1), s.math('MULTIPLY', warp, .32))
    band = s.noise(9, 4, .65, s.n('ShaderNodeCombineXYZ', {0: 0, 1: 0, 2: zz}).outputs[0]); a = s.mix(s.ramp(band, (.32, 0), (.62, 1)), c, c2)
    a = s.mix(s.ramp(band, (.6, 0), (.75, .6)), a, '#eab88a'); streak = s.noise(1, 5, .65, s.map((7, 7, .7)))
    a = s.mix(s.ramp(streak, (.5, 0), (.72, .62)), a, '#5e2c1c'); a = s.mix(s.ramp(s.up(), (.72, 0), (.96, .6)), a, '#e0a46c')
    h = s.math('ADD', s.math('MULTIPLY', band, .7), s.math('MULTIPLY', s.noise(14, 7, .65), .7)); return s.end(a, h, .7, .04)
def m_cut(name):  # freshly dressed sandstone, as on a tomb front
    c = name.split(':')[1] if ':' in name else '#d69362'; s = Net(name); band = s.noise(5, 4, .6, s.map((.5, .5, 5))); f = s.noise(30, 5)
    a = s.mix(s.ramp(band, (.3, 0), (.7, 1)), c, '#e9b586'); a = s.mix(s.ramp(s.noise(1, 5, .6, s.map((9, 9, .8))), (.52, 0), (.75, .5)), a, '#8a4a2c'); return s.end(a, f, .25, .01)
def m_rose(name):  # a clipped rose hedge in flower
    s = Net(name); v = s.n('ShaderNodeTexVoronoi', {'Vector': s.co, 'Scale': 46}); n = s.noise(12); a = s.mix(s.ramp(n, (.3, 0), (.7, 1)), '#4f6430', '#7c8a44'); a = s.mix(s.ramp(v.outputs[0], (.34, 1), (.46, 0)), a, s.mix(s.ramp(s.noise(5), (.4, 0), (.6, 1)), '#c8486c', '#eaa0ac')); return s.end(a, n, .3, .01)
def m_basalt(name):
    s = Net(name); n = s.noise(5, 7, .7); a = s.ramp(n, (.3, '#2b2422'), (.55, '#4a3a34'), (.75, '#6e4a3a')); a = s.mix(s.ramp(s.up(), (.75, 0), (1, .35)), a, '#a2714c'); return s.end(a, s.noise(16, 7, .7), .8, .04)
def m_coral(name):  # white coral-stone plaster, weathered
    c = name.split(':')[1] if ':' in name else '#efe2c8'; s = Net(name); a = s.mix(s.ramp(s.noise(3, 5), (.35, 0), (.75, .8)), c, '#d9c19a'); a = s.mix(s.ramp(s.noise(1, 5, .6, s.map((12, 12, .8))), (.52, 0), (.75, .5)), a, '#a68a68'); return s.end(a, s.noise(22), .3, .01)
def m_slate(name):  # the dark dry-stone courses of the Asir towers
    s = Net(name); wave = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 12, 'Distortion': 1.4, 'Detail': 3, 'Detail Scale': 3}, bands_direction='Z').outputs[1]; v = s.n('ShaderNodeTexVoronoi', {'Vector': s.map((14, 14, 30)), 'Scale': 1}).outputs[0]
    a = s.mix(.5, s.mix(s.ramp(s.noise(4), (.3, 0), (.7, 1)), '#7b6350', '#a08468'), v, 'OVERLAY'); a = s.mix(s.ramp(wave, (.05, .7), (.35, 0)), a, '#3c2e25'); return s.end(a, wave, .6, .02)
def m_wood(name):
    c = name.split(':')[1] if ':' in name else '#7a4b2b'; s = Net(name); n = s.noise(6, 5, .6, s.map((3, 3, .7), (.3, .2, 0))); return s.end(s.mix(1, c, s.ramp(n, (.3, .55), (.7, 1.15)), 'MULTIPLY'), n, .3, .01)
def m_sand(name):
    q = name.split(':'); c = q[1] if len(q) > 1 else '#dca765'; s = Net(name); rip = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 7, 'Distortion': 5, 'Detail': 2, 'Detail Scale': .8}, bands_direction='DIAGONAL').outputs[1]
    a = s.mix(s.ramp(s.noise(2.2), (.3, 0), (.7, 1)), c, q[2] if len(q) > 2 else '#e6b877'); a = s.mix(s.ramp(rip, (.1, .16), (.5, 0)), a, '#a4683a'); return s.end(a, rip, .16, .01)
def m_leaf(name):
    c = name.split(':')[1] if ':' in name else '#6f7d3c'; s = Net(name); n = s.noise(7); v = s.n('ShaderNodeTexVoronoi', {'Vector': s.co, 'Scale': 38}).outputs[0]; a = s.mix(s.ramp(n, (.3, 0), (.75, 1)), c, '#a5a35a'); a = s.mix(s.ramp(v, (.32, 0), (.62, .62)), a, '#333d1c'); a = s.mix(s.ramp(v, (.05, .4), (.25, 0)), a, '#c0bd72'); return s.end(a, v, -.5, .02)
def m_field(name):  # a sown bed, thin at the edges of the drills
    c = name.split(':')[1]; s = Net(name); w = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 16, 'Distortion': 1.2, 'Detail': 2}).outputs[1]; a = s.mix(s.ramp(w, (.15, .85), (.5, 0)), c, '#9a6d42'); return s.end(s.mix(s.ramp(s.noise(6), (.35, 0), (.8, .5)), a, '#c2a45e'), w, .3, .01)
def m_water(name):
    s = Net(name); return s.end(s.ramp(s.noise(5, 3), (.3, '#17626a'), (.7, '#3b9a98')), rough=.3)
def m_cloth(name):  # woven bands: cloth:base:stripe
    q = name.split(':'); s = Net(name); w = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': float(q[3]) if len(q) > 3 else 5, 'Distortion': .3}, bands_direction=q[4] if len(q) > 4 else 'X').outputs[1]; a = s.mix(s.ramp(w, (.55, 0), (.6, 1)), q[1], q[2]); a = s.mix(1, a, s.ramp(s.noise(16), (.3, .75), (.7, 1.05)), 'MULTIPLY'); return s.end(a, s.noise(60), .2, .005)
def m_hide(name):
    c = name.split(':')[1] if ':' in name else '#b98a55'; s = Net(name); n = s.noise(8, 5); return s.end(s.mix(s.ramp(n, (.3, 0), (.7, 1)), c, '#d6ac74'), s.noise(40), .3, .006)
MAKE = {k[2:]: v for k, v in list(globals().items()) if k.startswith('m_')}

# ---------- shapes ----------
def obj(bm, m, smooth=False, name='o'):
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    me.materials.append(mat(m)); 
    for p in me.polygons: p.use_smooth = smooth
    return o
def place(o, at=(0, 0, 0), rz=0, rx=0, ry=0, sc=(1, 1, 1)):
    M = Matrix.Translation(at) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Diagonal((*sc, 1)); o.data.transform(M)
    if sc[0] * sc[1] * sc[2] < 0: o.data.flip_normals()
    return o
def wear(bm, k, f=3.0, seed=0):
    for v in bm.verts: n = noise.noise_vector(v.co * f + Vector((seed * 7.1, seed * 3.3, 0))); v.co += n * k
def box(m, at, size, rz=0, bev=.012, taper=0, wearby=0, cuts=0, rx=0, ry=0, tapery=None, seg=1):
    """a box standing on `at`; taper draws the top in, wearby roughens it by hand"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); ty = taper if tapery is None else tapery
    for v in bm.verts:
        t = v.co.z + .5; v.co = Vector((v.co.x * size[0] * (1 - taper * t), v.co.y * size[1] * (1 - ty * t), t * size[2]))
    if cuts: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    if wearby: wear(bm, wearby, 3.5, at[0] * 3 + at[1])
    if bev: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .6], offset=min(bev, min(size) * .3), segments=seg, affect='EDGES', profile=.6)
    return place(obj(bm, m), at, rz, rx, ry)
def lathe(m, prof, at=(0, 0, 0), n=20, smooth=True, wearby=0, cap=True, rz=0, sc=(1, 1, 1), rx=0, ry=0, arc=2 * PI):
    """spin a profile of (radius, height) round the upright axis"""
    bm = bmesh.new(); rings = []; full = arc > 6.28; k = n if full else n + 1
    for r, z in prof: rings.append([bm.verts.new((math.cos(i / n * arc) * r, math.sin(i / n * arc) * r, z)) for i in range(k)] if r > 1e-5 else [bm.verts.new((0, 0, z))])
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % k; q = [a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]]; q = list(dict.fromkeys(q))
            if len(q) > 2: bm.faces.new(q)
    if cap:
        for r, up in ((rings[0], 0), (rings[-1], 1)):
            if len(r) > 2: bm.faces.new(r if up else r[::-1])
    if wearby: wear(bm, wearby, 4, at[0] * 5 + at[1])
    o = obj(bm, m, smooth); 
    if smooth: sharp(o)
    return place(o, at, rz, rx, ry, sc)
def sharp(o, ang=.75):
    bm = bmesh.new(); bm.from_mesh(o.data)
    for e in bm.edges: e.smooth = e.calc_face_angle(0) < ang
    bm.to_mesh(o.data); bm.free()
def cyl(m, at, r, h, n=16, r2=None, **k): return lathe(m, [(r, 0), (r2 if r2 is not None else r, h)], at, n, **k)
def rod(m, a, b, r, n=6, r2=None):
    a, b = Vector(a), Vector(b); d = b - a; o = lathe(m, [(r, 0), (r if r2 is None else r2, d.length)], n=n); o.data.transform(Matrix.Translation(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()); return o
def tube(m, pts, rad, n=8, closed_ends=True, flat=1, up=(0, 0, 1)):
    """a limb along a path, with a radius at each point"""
    bm = bmesh.new(); P = [Vector(p) for p in pts]; rings = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.cross(Vector(up)); u = (u if u.length > .05 else t.cross(Vector((1, 0, 0)))).normalized(); w = u.cross(t); r = rad[i] if isinstance(rad, (list, tuple)) else rad
        ru, rw = r if isinstance(r, tuple) else (r, r * flat); rings.append([bm.verts.new(p + u * math.cos(a / n * 2 * PI) * ru + w * math.sin(a / n * 2 * PI) * rw) for a in range(n)])
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if closed_ends: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return obj(bm, m, True)
def sheet(m, f, nu, nv, two=True, smooth=True, thick=.004):
    """a surface from a function of (u, v) in 0..1"""
    bm = bmesh.new(); g = [[bm.verts.new(f(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    for i in range(nu):
        for j in range(nv): bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
    if two:
        bm.normal_update(); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=thick)
    o = obj(bm, m, smooth); sharp(o, 1.0); return o
def prism(m, poly, depth, at=(0, 0, 0), rz=0, bev=0, rx=PI / 2):
    """a flat outline in x,z pushed back along y"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in poly]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, depth, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=1, affect='EDGES')
    return place(obj(bm, m), at, rz)
def rock(m, at, size, sub=4, seed=0, rough=.35, terrace=0, f=1.3, flat_top=0, tris=None, rz=0, sink=.12):
    """a weathered boulder or a mountain: a ball pushed about by noise, with ledges cut into it"""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); o = Vector((seed * 13.7, seed * 7.9, seed * 3.1))
    for v in bm.verts:
        d = v.co.normalized(); n = noise.fractal(d * f + o, .9, 2.1, 5); r = 1 + n * rough; c = noise.cell(d * 1.7 * f + o) * .1; p = d * (r + c * rough)
        if terrace: z = p.z * terrace; q = math.floor(z); t = z - q; t = t * t * t * (t * (6 * t - 15) + 10); t = t * t * (3 - 2 * t); p.z = (q + t) / terrace; p.xy *= 1 + .07 * math.sin(z * 2 * PI + n * 3)
        if flat_top and p.z > flat_top: p.z = flat_top + (p.z - flat_top) * .12
        v.co = p
    for v in bm.verts: v.co = Vector((v.co.x * size[0] * .5, v.co.y * size[1] * .5, max(-.02, (v.co.z + 1 - sink * 2) * .5 * size[2] / (1 - sink))))
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
    ob = obj(bm, m, True); ob = place(ob, at, rz)
    if tris: thin(ob, tris)
    sharp(ob, .8); return ob
def thin(o, tris):
    n = sum(len(p.vertices) - 2 for p in o.data.polygons)
    if n <= tris: return o
    md = o.modifiers.new('d', 'DECIMATE'); md.ratio = tris / n; apply(o); return o
def apply(o):
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old)
def cut(o, *tools):
    for t in tools:
        md = o.modifiers.new('b', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = t; md.solver = 'EXACT'; md.material_mode = 'TRANSFER'; apply(o); bpy.data.objects.remove(t)
    return o
def copy(o, at=(0, 0, 0), rz=0, sc=(1, 1, 1)):
    c = o.copy(); c.data = o.data.copy(); bpy.context.collection.objects.link(c); return place(c, at, rz, sc=sc)
def group(fn, *a, at=(0, 0, 0), rz=0, sc=1, **k):
    """build something, then move the whole of it"""
    was = set(bpy.data.objects); fn(*a, **k)
    for o in [o for o in bpy.data.objects if o not in was]: place(o, at, rz, sc=(sc, sc, sc))

# ---------- laying out, painting and writing ----------
def bake(name, size=768, samples=40, quality=84, sky=1.0, out=None, lift=1.12, ground=0, angle=66):
    obs = [o for o in bpy.data.objects if o.type == 'MESH']; bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = name; me = o.data
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges[:]); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    if ground: bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < ground], context='FACES')
    # nothing that lies flat on the ground and faces down is ever seen
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -.99 and max(v.co.z for v in f.verts) < .004], context='FACES'); bm.to_mesh(me); bm.free()
    for u in list(me.uv_layers): me.uv_layers.remove(u)
    me.uv_layers.new(name='u'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(angle), island_margin=0, area_weight=.0, scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True, margin=2.2 / size, margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT')
    img = bpy.data.images.new('bake', size, size, float_buffer=True); img.colorspace_settings.name = 'Non-Color'
    for m in me.materials: nd = m.node_tree.nodes.new('ShaderNodeTexImage'); nd.image = img; m.node_tree.nodes.active = nd
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 3; sc.render.bake.margin = 6; sc.view_settings.view_transform = 'Raw'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (1, .985, .96, 1); w.node_tree.nodes['Background'].inputs[1].default_value = sky
    # a floor, so walls darken towards the ground
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -.003)); fl = bpy.context.object; fl.data.materials.append(mat('plain:#c79a63')); fl.select_set(False); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.bake(type='COMBINED', pass_filter={'DIRECT', 'INDIRECT', 'DIFFUSE', 'EMIT'}); bpy.data.objects.remove(fl)
    px = np.empty(size * size * 4, np.float32); img.pixels.foreach_get(px); px = px.reshape(size, size, 4)[::-1, :, :3]
    px = np.clip(px * lift, 0, 1); s = np.where(px <= .0031308, px * 12.92, 1.055 * np.maximum(px, 1e-9) ** (1 / 2.4) - .055); pic = Image.fromarray((np.clip(s, 0, 1) * 255 + .5).astype(np.uint8))
    write(o, pic, out or os.path.join(OUT, name + '.glb'), quality); return o

def arrays(o):
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); li = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('loops', li)
    vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', co)
    nr = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', nr); uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv)
    P = co.reshape(-1, 3)[vi[li]]; N = nr.reshape(-1, 3)[li]; U = uv.reshape(-1, 2)[li]; sw = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1); return sw(P), sw(N), np.stack([U[:, 0], 1 - U[:, 1]], 1)

def write(o, pic, dst, quality=84, credit='Made for Concord, 2026'):
    """stand it on y = 0, centred, its wider footprint side one unit; one WebP picture"""
    P, N, U = arrays(o); lo, hi = P.min(0), P.max(0); k = 1 / max(hi[0] - lo[0], hi[2] - lo[2]); P = (P - [(lo[0] + hi[0]) / 2, 0, (lo[2] + hi[2]) / 2]) * k
    ext = np.maximum(np.abs(P).max(0), 1e-6); q = np.zeros((len(P), 10), np.int32); q[:, :3] = np.round(P / ext * 32767); q[:, 4:7] = np.round(N * 127); q[:, 8:] = np.round(np.clip(U, 0, 1) * 65535)
    u, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.reshape(-1); assert len(u) < 65536, len(u); bio = io.BytesIO(); pic.save(bio, 'WEBP', quality=quality, method=6)
    pb = np.zeros((len(u), 4), np.int16); pb[:, :3] = u[:, :3]; nb = np.zeros((len(u), 4), np.int8); nb[:, :3] = u[:, 4:7]
    parts = [pb.tobytes(), nb.tobytes(), u[:, 8:].astype(np.uint16).tobytes(), inv.astype(np.uint16).tobytes(), bio.getvalue()]; views, blob = [], b''
    for i, b in enumerate(parts):
        blob += b'\0' * (-len(blob) % 4); bv = {'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(b)}
        if i < 3: bv['byteStride'] = [8, 4, 4][i]
        views.append(bv); blob += b
    blob += b'\0' * (-len(blob) % 4); X = ['KHR_mesh_quantization', 'EXT_texture_webp']; f = lambda a: [float(x) for x in a]
    g = {'asset': {'version': '2.0', 'generator': 'Concord maps/saudi/build/models', 'copyright': credit}, 'extensionsUsed': X, 'extensionsRequired': X, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'scale': f(ext)}],
         'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'TEXCOORD_0': 2}, 'indices': 3, 'material': 0}]}], 'materials': [{'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0, 'roughnessFactor': .85}}],
         'textures': [{'extensions': {'EXT_texture_webp': {'source': 0}}}], 'images': [{'bufferView': 4, 'mimeType': 'image/webp'}], 'buffers': [{'byteLength': len(blob)}], 'bufferViews': views,
         'accessors': [{'bufferView': 0, 'componentType': 5122, 'normalized': True, 'count': len(u), 'type': 'VEC3', 'min': f(pb[:, :3].min(0) / 32767), 'max': f(pb[:, :3].max(0) / 32767)}, {'bufferView': 1, 'componentType': 5120, 'normalized': True, 'count': len(u), 'type': 'VEC3'},
                       {'bufferView': 2, 'componentType': 5123, 'normalized': True, 'count': len(u), 'type': 'VEC2'}, {'bufferView': 3, 'componentType': 5123, 'count': len(inv), 'type': 'SCALAR'}]}
    js = json.dumps(g, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(blob)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(blob)) + b'BIN\0' + blob)
    print(f'{os.path.basename(dst)}: {len(inv) // 3} triangles, {len(u)} points, height {hi[1] * k:.2f}, {os.path.getsize(dst) / 1024:.0f} KB', flush=True)
