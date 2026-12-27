"""A small building kit on top of Blender's Python package: walls, arches, domes and columns with real surfaces, baked into one
painted picture per model and saved as a small .glb for the board.
Blender's own axes: x right, y away from the viewer, z up. One unit is one unit of the game's scenery scale."""
import json, math, os, struct, io
import bpy, numpy as np
from mathutils import Vector, Matrix
from mathutils.geometry import tessellate_polygon
from PIL import Image

pi, sin, cos = math.pi, math.sin, math.cos
TEX = os.environ.get('IRAN_TEX', '/tmp/iran/tex')
FLAT = {}  # plain colours made on demand: '#aabbcc'

class Model:
    def __init__(s, name): s.name, s.v, s.f, s.uv, s.m, s.mats, s.M, s.sm = name, [], [], [], [], [], [Matrix()], []; s.smooth = 40; s.sheet, s.sheets = [], 0
    # ---- where things go: with m.at(x, y, z, turn, scale): ...
    def at(s, x=0, y=0, z=0, turn=0, k=1, tilt=0, lean=0):
        class Ctx:
            def __enter__(c): s.M.append(s.M[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(tilt, 4, 'X') @ Matrix.Rotation(lean, 4, 'Y') @ Matrix.Scale(k, 4)); return s
            def __exit__(c, *a): s.M.pop()
        return Ctx()
    def _mat(s, n):
        if n not in s.mats: s.mats.append(n)
        return s.mats.index(n)
    def face(s, pts, mat, uv=None, k=1.0, sheet=0):
        """one flat face, corners anticlockwise seen from outside. Without uv the surface is laid on by its own plane, courses level"""
        P = [s.M[-1] @ Vector(p) for p in pts]; b = len(s.v); s.v += [tuple(p) for p in P]; s.f.append(list(range(b, b + len(P)))); s.m.append(s._mat(mat))
        if uv is None:
            n = Vector((0, 0, 0))
            for i in range(len(P)): a, c = P[i], P[(i + 1) % len(P)]; n += Vector(((a.y - c.y) * (a.z + c.z), (a.z - c.z) * (a.x + c.x), (a.x - c.x) * (a.y + c.y)))
            n = n.normalized() if n.length else Vector((0, 0, 1)); t = Vector((-n.y, n.x, 0)); t = t.normalized() if t.length > .2 else Vector((1, 0, 0)); u = n.cross(t); uv = [(p.dot(t) / k, p.dot(u) / k) for p in P]
        s.uv.append(uv); s.sheet.append(sheet)
    # ---- solids
    def box(s, x, y, z, w, d, h, mat, top=None, k=.5, turn=0, taper=1.0, bev=0):
        """centre of the base at x y z; taper narrows the top; bev cuts the top edge"""
        with s.at(x, y, z, turn):
            a, b = w / 2, d / 2; q, r = a * taper, b * taper; hh = h - bev; lo = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)]; hi = [(-q, -r, hh), (q, -r, hh), (q, r, hh), (-q, r, hh)]
            for i in range(4): j = (i + 1) % 4; s.face([lo[i], lo[j], hi[j], hi[i]], mat, k=k)
            if bev:
                t = [(-q + bev, -r + bev, h), (q - bev, -r + bev, h), (q - bev, r - bev, h), (-q + bev, r - bev, h)]
                for i in range(4): j = (i + 1) % 4; s.face([hi[i], hi[j], t[j], t[i]], top or mat, k=k)
                hi = t
            s.face(hi, top or mat, k=k)
    def lathe(s, x, y, z, prof, seg, mat, k=.5, around=None, plan=None, a0=0, a1=2 * pi, inside=False, mats=None):
        """spin a profile [(radius, height)...]. plan(angle) bends the radius for flutes and flanges. around: times the surface repeats"""
        n = len(prof); R = max(p[0] for p in prof); full = abs(a1 - a0 - 2 * pi) < 1e-6; L = [0]
        for i in range(1, n): L.append(L[-1] + math.hypot(prof[i][0] - prof[i - 1][0], prof[i][1] - prof[i - 1][1]))
        U = around if around else max(1, round((a1 - a0) * R / k)) if full else (a1 - a0) * R / k; kv = (a1 - a0) * R / U if around else k
        pt = lambda i, a: (x + prof[i][0] * (plan(a) if plan else 1) * cos(a), y + prof[i][0] * (plan(a) if plan else 1) * sin(a), z + prof[i][1])
        for i in range(n - 1):
            for j in range(seg):
                p, q = a0 + (a1 - a0) * j / seg, a0 + (a1 - a0) * (j + 1) / seg; c = [(p, i), (q, i), (q, i + 1), (p, i + 1)]
                if prof[i + 1][0] < 1e-5: c = c[:3]
                elif prof[i][0] < 1e-5: c = [c[0], c[2], c[3]]
                if inside: c = c[::-1]
                s.face([pt(r, a) for a, r in c], (mats[i] if mats else mat), uv=[((a - a0) / (a1 - a0) * U, L[r] / kv) for a, r in c])
    def ring(s, x, y, z, r, w, h, seg, mat, k=.4, a0=0, a1=2 * pi): s.lathe(x, y, z, [(r, 0), (r + w, h * .25), (r + w, h * .75), (r, h)], seg, mat, k, a0=a0, a1=a1)
    def dome(s, x, y, z, r, h, mat, seg=28, rows=9, bulge=.06, tip=.0, around=6, neck=None, k=.5):
        """a Persian dome: it swells a little over its drum and draws to a point"""
        pr = []
        for i in range(rows + 1):
            t = i / rows; a = t * pi / 2; rr = cos(a) ** .82 * (1 + bulge * sin(min(1, t * 2.2) * pi)) * r; zz = sin(a) ** .96 * h * (1 - tip) + tip * h * t ** 5; pr.append((0 if i == rows else rr, zz))
        s.lathe(x, y, z, pr, seg, mat, k, around=around)
        s.lathe(x, y, z + h - .004, [(r * .035, 0), (r * .05, r * .05), (r * .02, r * .09), (r * .035, r * .13), (r * .012, r * .17), (0, r * .3)], 6, '#d9b24e')
    def slab(s, shape, holes, depth, mat, k=.5, back=None, face=None, jamb=None, edge=True):
        """an upright sheet: shape and holes are [(x, z)...], its front at y = 0, running back by depth. back: what stands behind the holes"""
        def area(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))
        shape = shape if area(shape) > 0 else shape[::-1]; holes = [h if area(h) < 0 else h[::-1] for h in holes]; every = [shape] + holes; flat = [p for q in every for p in q]
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]):
            a = [flat[i] for i in t]; a = a if area(a) > 0 else a[::-1]; s.face([(p[0], 0, p[1]) for p in a], face or mat, k=k)
            if edge: s.face([(p[0], depth, p[1]) for p in a[::-1]], mat, k=k)
        for n, q in enumerate(every):
            if n == 0 and not edge: continue
            for i in range(len(q)):
                a, b = q[i], q[(i + 1) % len(q)]
                if abs(a[1]) < 1e-6 and abs(b[1]) < 1e-6: continue  # a doorway has no sill: it would lie in the ground and bake black
                s.face([(a[0], depth, a[1]), (b[0], depth, b[1]), (b[0], 0, b[1]), (a[0], 0, a[1])], (jamb or mat) if n else mat, k=k)
        if back:
            for q in holes:
                for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q]]): a = [q[i] for i in t]; a = a if area(a) > 0 else a[::-1]; s.face([(p[0], depth * .98, p[1]) for p in a], back, k=k)
    def prism(s, pts, z, h, mat, top=None, k=.5, taper=1.0):
        """a plan [(x, y)...] raised by h"""
        n = len(pts); ar = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)); pts = pts if ar > 0 else pts[::-1]; cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; up = [(cx + (p[0] - cx) * taper, cy + (p[1] - cy) * taper) for p in pts]
        for i in range(n): a, b, c, d = pts[i], pts[(i + 1) % n], up[(i + 1) % n], up[i]; s.face([(a[0], a[1], z), (b[0], b[1], z), (c[0], c[1], z + h), (d[0], d[1], z + h)], mat, k=k)
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in up]]):
            a = [up[i] for i in t]; q = (a[1][0] - a[0][0]) * (a[2][1] - a[0][1]) - (a[2][0] - a[0][0]) * (a[1][1] - a[0][1]); a = a if q > 0 else a[::-1]; s.face([(p[0], p[1], z + h) for p in a], top or mat, k=k)
    def tube(s, path, r, mat, seg=6, k=.3, r1=None):
        """a round bar along points in space"""
        P = [Vector(p) for p in path]; rings = []
        for i, p in enumerate(P):
            t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))).normalized(); w = t.cross(u); q = r + ((r1 if r1 is not None else r) - r) * i / (len(P) - 1); rings.append([p + (u * cos(a * 2 * pi / seg) + w * sin(a * 2 * pi / seg)) * q for a in range(seg)])
        for i in range(len(P) - 1):
            for a in range(seg): b = (a + 1) % seg; s.face([rings[i][a], rings[i][b], rings[i + 1][b], rings[i + 1][a]], mat, k=k)
        s.face(rings[0][::-1], mat, k=k); s.face(rings[-1], mat, k=k)
    def both(s, pts, mat, k=.3): s.face(pts, mat, k=k); s.face(pts[::-1], mat, k=k)
    # ---- living things
    def cypress(s, x, y, z, h, seed=0):
        s.lathe(x, y, z, [(h * .02, 0), (h * .02, h * .08), (h * .1, h * .14), (h * .125, h * .3), (h * .105, h * .55), (h * .06, h * .8), (h * .02, h * .95), (0, h)], 9, 'leafdark', k=h * .5, plan=lambda a: 1 + .16 * sin(a * 3 + seed) + .08 * sin(a * 5 + seed * 2))
    def bush(s, x, y, z, r, mat='leaf', seed=0, k=None, sq=.85, seg=8):
        s.lathe(x, y, z - r * .1, [(r * .55, 0), (r * .95, r * .35 * sq), (r, r * .75 * sq), (r * .72, r * 1.3 * sq), (r * .3, r * 1.62 * sq), (0, r * 1.7 * sq)], seg, mat, k=k or r * 2.4, plan=lambda a: 1 + .14 * sin(a * 3 + seed * 1.7) + .1 * sin(a * 4 + seed * 3.1))
    def tree(s, x, y, z, h, mat='leaf', seed=0):
        s.tube([(x, y, z), (x + h * .02, y, z + h * .5)], h * .035, 'wood', 5, r1=h * .02)
        for i in range(8): a = i * 2.4 + seed; t = i / 7; q = h * .17 * (1 - t ** 2) + h * .02; s.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.36 + .42 * t), h * (.15 + .035 * rnd(i, seed)), mat, seed + i, seg=7, sq=.8)
    def palm(s, x, y, z, h, seed=0, n=11):
        a = seed * 2.4; b = h * .1; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * t) for t in (0, .33, .66, 1)]; s.tube(P, h * .035, 'wood', 6, r1=h * .024, k=.1); c = P[-1]
        for i in range(n):
            q = i * 2.399 + seed; up = .5 - .75 * (i % 3) / 2; L = h * (.44 + .06 * (i % 2)); W = h * .055; o = []
            for t in (0, .25, .5, .75, 1): r = L * t; o.append((c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (up * t - .85 * t * t), W * (sin(pi * min(1, t * .9 + .12)) + .05)))
            for i2 in range(4):
                (x0, y0, z0, w0), (x1, y1, z1, w1) = o[i2], o[i2 + 1]
                for sd in (-1, 1): nx, ny = -sin(q) * sd, cos(q) * sd; s.both([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .45), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .45)], 'frond' if i % 3 else 'leaf', k=h * .3)
        for i in range(3): q = i * 2.1 + seed; s.bush(c[0] + cos(q) * h * .06, c[1] + sin(q) * h * .06, c[2] - h * .1, h * .035, '#a8571f', i)
    def water(s, pts, z, mat='water'):
        a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))); pts = pts if a > 0 else pts[::-1]
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in pts]]):
            q = [pts[i] for i in t]; ar = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]); q = q if ar > 0 else q[::-1]; s.face([(p[0], p[1], z) for p in q], mat, k=.9)
    def hill(s, x, y, r, h, mat, seed=0, seg=36, rows=12, shape=1.4, rough=.16, flat=0, uv=None, z=0, freq=2.2):
        """rising ground or rock; flat: how much of the top is level"""
        def f(u, v):
            a = u * 2 * pi; t = 1 - v; q = flat + (1 - flat) * t; ww = min(1, v * 3) * min(1, t * 5 + (0 if flat else .0)); n = fbm(cos(a) * q * freq + seed * 3.3, sin(a) * q * freq, v * .7, seed); rr = r * q * (1 + n * rough * min(1, (1 - v) * 3.5) * 1.6 * min(1, 2 * (1 - flat)) * min(1, v * 2 + .35)); hh = h * v ** shape + n * rough * h * .7 * ww
            return (x + cos(a) * rr, y + sin(a) * rr, z + hh)
        if flat and not uv: uv = (max(2, round(2 * pi * r * (1 + flat) / 2 / .6)), math.hypot(h, r * (1 - flat)) / .6)  # the picture runs unbroken round the slope
        s.mesh(f, seg, rows, mat, k=.6, uv=uv)
        if flat: P = [f(i / seg, 1) for i in range(seg)]; s.water([(p[0], p[1]) for p in P], z + h - .002, mat if isinstance(mat, str) else 'mud')
        return f
    def mesh(s, fn, nu, nv, mat, k=.5, uv=None):
        """a sheet from fn(u, v) -> point, for rock, cloth and water; mat may be a function of the middle of each face"""
        s.sheets += 4
        for i in range(nu):
            for j in range(nv):
                c = [(i / nu, j / nv), ((i + 1) / nu, j / nv), ((i + 1) / nu, (j + 1) / nv), (i / nu, (j + 1) / nv)]; p = [fn(*q) for q in c]; m = mat(*[sum(q[a] for q in p) / 4 for a in range(3)], fn) if callable(mat) else mat
                if sum(abs(q[2]) < 5e-4 for q in p) >= 3: continue  # lies flat in the ground: nothing to see, and it would bake black
                s.face(p, m, k=k, uv=[(q[0] * uv[0], q[1] * uv[1]) for q in c] if uv else None, sheet=s.sheets - 3 + i * 4 // nu if uv else 0)

def arch(w, spring, top, n=8, base=0, x=0):
    """a Persian pointed arch, as an outline from its left foot: steep shoulders, then nearly straight to the point"""
    h = w / 2; L = []
    for i in range(n + 1): t = i / n; a = t * pi / 2; L.append((-h * (cos(a) ** .9 if i < n else 0), spring + (top - spring) * (sin(a) ** .8 * .9 + .1 * t ** 3)))
    return [(x - h, base)] + [(x + p, q) for p, q in L] + [(x - p, q) for p, q in L[-2::-1]] + [(x + h, base)]
def rect(x0, z0, x1, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
def rnd(i, s=0): a = sin(i * 127.1 + s * 311.7) * 43758.5453; return a - math.floor(a)
def noise3(x, y, z=0, s=0):
    from mathutils import noise as N
    return N.noise(Vector((x + s * 17.3, y - s * 9.1, z + s * 5.7)))
def fbm(x, y, z=0, s=0, o=4): return sum(noise3(x * 2 ** i, y * 2 ** i, z * 2 ** i, s + i) / 2 ** i for i in range(o))

# ---------- baking ----------
def _material(name):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .9
    L, N = nt.links, nt.nodes; mix = N.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1
    if name.startswith('#'):
        c = [int(name[i:i + 2], 16) / 255 for i in (1, 3, 5)]; mix.inputs[1].default_value = [*(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c), 1]
    else:
        t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{TEX}/{name}.png', check_existing=True); u = N.new('ShaderNodeUVMap'); u.uv_map = 'src'; L.new(u.outputs[0], t.inputs[0]); L.new(t.outputs[0], mix.inputs[1])
    # weather: slow stains across the whole piece
    g, n, r = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeTexNoise'), N.new('ShaderNodeValToRGB'); n.inputs['Scale'].default_value = 3.4; n.inputs['Detail'].default_value = 5
    r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .3, .7; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (.74, .7, .64, 1), (1.0, 1.0, 1.0, 1)
    L.new(g.outputs['Position'], n.inputs['Vector']); L.new(n.outputs[0], r.inputs[0]); L.new(r.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], b.inputs['Base Color']); return m

def bake(s, out, size=1024, samples=48, reach=.35, ground=True, quality=86, dark=.38):
    """s: the Model. Writes out/<name>.glb and returns its numbers"""
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(s.name); me.from_pydata(s.v, [], s.f); ob = bpy.data.objects.new(s.name, me); sc.collection.objects.link(ob)
    for n in s.mats: me.materials.append(_material(n))
    me.polygons.foreach_set('material_index', s.m); src = me.uv_layers.new(name='src'); src.data.foreach_set('uv', np.array([c for q in s.uv for p in q for c in p], 'f')); me.uv_layers.new(name='bake')
    me.attributes.new('sheet', 'INT', 'FACE').data.foreach_set('value', s.sheet)
    bpy.context.view_layer.objects.active = ob; ob.select_set(True); me.uv_layers.active_index = 1; me.uv_layers['bake'].active_render = True
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=2e-4)
    bpy.ops.uv.smart_project(angle_limit=1.05, island_margin=.0025, area_weight=.0, scale_to_bounds=False)
    # a slope is unrolled in four long pieces, not cut up by angle, so no odd scrap of it sits beside another colour
    bpy.ops.object.mode_set(mode='OBJECT'); me = ob.data; A, B, F = me.uv_layers['src'].data, me.uv_layers['bake'].data, me.attributes['sheet'].data
    for p in me.polygons:
        k = F[p.index].value
        if k:
            for l in p.loop_indices: B[l].uv = (A[l].uv[0] + 40 * k, A[l].uv[1])
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0025, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    me = ob.data; me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(s.smooth))
    if ground: bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, -.001)); bpy.context.object.select_set(False)
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob
    im = bpy.data.images.new('bake', size, size, float_buffer=True)
    for m in me.materials: t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; t.name = 'target'; m.node_tree.nodes.active = t
    sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.light_settings.distance = reach; px = {}
    for kind, n in (('DIFFUSE', 4), ('AO', samples)):
        sc.cycles.samples = n; bpy.ops.object.bake(type=kind, **({'pass_filter': {'COLOR'}} if kind == 'DIFFUSE' else {}), margin=6, use_clear=True); a = np.empty(size * size * 4, 'f'); im.pixels.foreach_get(a); px[kind] = a.reshape(size, size, 4)[::-1, :, :3].copy()
    for m in me.materials: m.node_tree.nodes.remove(m.node_tree.nodes['target'])
    bpy.data.images.remove(im)
    from PIL import ImageFilter
    ao = Image.fromarray((px['AO'].mean(-1).clip(0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)); ao = np.asarray(ao, 'f')[..., None] / 255; shade = dark + (1 - dark) * ao ** 1.15
    lin = px['DIFFUSE'] * shade * np.array([1, 1, 1]) + px['DIFFUSE'] * (1 - ao) * np.array([.05, .02, 0]); srgb = np.where(lin <= .0031308, lin * 12.92, 1.055 * np.maximum(lin, 1e-6) ** (1 / 2.4) - .055)
    buf = io.BytesIO(); Image.fromarray((srgb.clip(0, 1) * 255).astype('uint8')).save(buf, 'WEBP', quality=quality, method=6); return pack(me, buf.getvalue(), os.path.join(out, s.name + '.glb'), size)

def pack(me, pic, path, size):
    """a .glb with small whole numbers: 16-bit places, 8-bit directions"""
    me.calc_loop_triangles(); T = len(me.loop_triangles); li = np.empty(T * 3, 'i'); me.loop_triangles.foreach_get('loops', li); vi = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', vi)
    co = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[:, [0, 2, 1]] * [1, 1, -1]; no = np.empty(len(me.loops) * 3, 'f'); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3)[:, [0, 2, 1]] * [1, 1, -1]
    uv = np.empty(len(me.loops) * 2, 'f'); me.uv_layers['bake'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2) * [1, -1] + [0, 1]
    S = np.abs(co).max(); q = np.zeros((len(li), 9), 'i4'); q[:, :3] = np.round(co[vi[li]] / S * 32767); q[:, 4:7] = np.round(no[li] * 127); q[:, 7:] = np.round(uv[li].clip(0, 1) * 65535)
    u, ix = np.unique(q, axis=0, return_inverse=True); ix = ix.ravel(); order = np.full(len(u), -1); k = 0
    n = len(u); vb = np.zeros(n, [('p', 'i2', 4), ('n', 'i1', 4), ('t', 'u2', 2)]); vb['p'][:, :3] = u[:, :3]; vb['n'][:, :3] = u[:, 4:7]; vb['t'] = u[:, 7:]
    ib = ix.astype('u2' if n < 65536 else 'u4').tobytes(); pad = lambda b, c=b'\0': b + c * (-len(b) % 4); parts = [vb.tobytes(), pad(ib), pad(pic)]; o = np.cumsum([0] + [len(p) for p in parts])
    js = {'asset': {'version': '2.0', 'generator': 'Concord maps/iran/build/models'}, 'extensionsUsed': ['KHR_mesh_quantization', 'EXT_texture_webp'], 'extensionsRequired': ['KHR_mesh_quantization', 'EXT_texture_webp'], 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'scale': [float(S)] * 3}],
        'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'TEXCOORD_0': 2}, 'indices': 3, 'material': 0}]}], 'materials': [{'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0, 'roughnessFactor': .85}}],
        'textures': [{'extensions': {'EXT_texture_webp': {'source': 0}}}], 'images': [{'bufferView': 2, 'mimeType': 'image/webp'}], 'buffers': [{'byteLength': int(o[-1])}],
        'bufferViews': [{'buffer': 0, 'byteOffset': 0, 'byteLength': len(parts[0]), 'byteStride': 16, 'target': 34962}, {'buffer': 0, 'byteOffset': int(o[1]), 'byteLength': len(ib), 'target': 34963}, {'buffer': 0, 'byteOffset': int(o[2]), 'byteLength': len(pic)}],
        'accessors': [{'bufferView': 0, 'componentType': 5122, 'normalized': True, 'count': n, 'type': 'VEC3', 'min': (u[:, :3].min(0) / 32767).tolist(), 'max': (u[:, :3].max(0) / 32767).tolist()}, {'bufferView': 0, 'byteOffset': 8, 'componentType': 5120, 'normalized': True, 'count': n, 'type': 'VEC3'},
            {'bufferView': 0, 'byteOffset': 12, 'componentType': 5123, 'normalized': True, 'count': n, 'type': 'VEC2'}, {'bufferView': 1, 'componentType': 5123 if n < 65536 else 5125, 'count': len(ix), 'type': 'SCALAR'}]}
    j = pad(json.dumps(js, separators=(',', ':')).encode(), b' '); b = b''.join(parts); open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(j) + len(b)) + struct.pack('<II', len(j), 0x4E4F534A) + j + struct.pack('<II', len(b), 0x4E4942) + b)
    return dict(triangles=T, corners=n, kb=round(os.path.getsize(path) / 1024), size=size)

def look(path, png, px=640, az=-.5, el=.5, far=3.5, aim=.35):
    """photograph a finished .glb the way the board lights it, to check it"""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.ops.import_scene.gltf(filepath=path); sc = bpy.context.scene; ob = [o for o in sc.objects if o.type == 'MESH'][0]; R = max(ob.dimensions.x, ob.dimensions.y, ob.dimensions.z) / 2
    bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; m = bpy.data.materials.new('g'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.5, .36, .2, 1); g.data.materials.append(m)
    sun = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); sun.data.energy = 3.6; sun.data.angle = .03; sun.data.color = (1, .9, .74); sun.rotation_euler = (.85, .1, -.8); sc.collection.objects.link(sun)
    w = sc.world; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .9, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
    t = Vector((0, 0, R * aim * 2)); c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = 60; D = R * far * 1.6; c.location = t + Vector((sin(az) * cos(el), -cos(az) * cos(el), sin(el))) * D; c.rotation_euler = (t - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(c); sc.camera = c
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = px, int(px * .78); sc.view_settings.view_transform = 'Standard'; sc.render.filepath = png; bpy.ops.render.render(write_still=True)
