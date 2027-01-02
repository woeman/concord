"""The north: an oak hamlet, Hazor, the arched gate of Dan, Acco, a harbour on the Sea of Galilee, the Carmel caves, a winepress and a threshing floor."""
from parts import *
from mathutils.geometry import delaunay_2d_cdt
import parts

# ---------- helpers (no docstrings, so they are not taken for models) ----------
def smooth(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def rim_of(rx, front, back, wob=.07, seed=0):
    def r(a): ry = front if sin(a) < 0 else back; return (1 / math.sqrt((cos(a) / rx) ** 2 + (sin(a) / ry) ** 2)) * (1 + wob * 2 * noise3(cos(a) * 2.2, sin(a) * 2.2, 0, seed))
    return r
def land(m, rim, h, mat, n=64, rings=12, cx=0, cy=0, k=.6, edge=.86):  # open ground from a height function, running out to nothing at its rim
    def z(x, y):
        a = math.atan2(y - cy, x - cx); t = math.hypot(x - cx, y - cy) / rim(a); e = 1 - smooth(edge, 1, t); return (h(x, y) + .012) * e - .012
    def p(i, j): a = i * 2 * pi / n; r = rim(a) * (j / rings) ** .85; x, y = cx + cos(a) * r, cy + sin(a) * r; return (x, y, -.012 if j == rings else z(x, y))
    for i in range(n):
        for j in range(rings):
            q = [p(i, j), p(i, j + 1), p(i + 1, j + 1), p(i + 1, j)] if j else [p(0, 0), p(i, 1), p(i + 1, 1)]; c = [sum(v[a] for v in q) / len(q) for a in range(3)]; zs = [v[2] for v in q]
            m.face(q, mat(*c, (max(zs) - min(zs)) / (rim(0) / rings)) if callable(mat) else mat, uv=[((v[0] + v[2] * .6) / k, (v[1] + v[2] * .8) / k) for v in q])
    return z
import kit
class _Wrap:  # bpy as it is, save for one call: how the unwrapped pieces are packed into the picture
    def __init__(s, real, **own): s.__dict__.update(real=real, own=own)
    def __getattr__(s, k): return s.own[k] if k in s.own else getattr(s.real, k)
def _tight(was):  # the shared baker leaves four fifths of the picture empty; for Fine models the pieces go in close together, so stone and leaf come out nearly twice as sharp, and slivers are not lost as black
    def bake(s, *a, **k):
        if not isinstance(s, Fine): return was(s, *a, **k)
        real = kit.bpy; kit.bpy = _Wrap(real, ops=_Wrap(real.ops, uv=_Wrap(real.ops.uv, pack_islands=lambda **q: real.ops.uv.pack_islands(margin=.0015, rotate=True, margin_method='FRACTION'))))
        try: return was(s, *a, **k)
        finally: kit.bpy = real
    bake.tight = True; return bake
if not hasattr(kit.bake, 'tight'): kit.bake = _tight(kit.bake)
SUNNY = {'oak': 1.75, 'fig': 1.6, 'vine': 1.45, 'leaf': 1.5, 'leafdark': 1.6, 'olive': 1.25}
def _sunny(was):  # leaves for Fine models, a name ending in *: the game's light is harder than the bake's and turned the trees nearly black, so they start from a lighter green
    def f(name):
        import bpy
        if not name.endswith('*') or bpy.data.materials.get(name): return was(name)
        m = was(name[:-1]).copy(); m.name = name; L, N = m.node_tree.links, m.node_tree.nodes; t = next(n for n in N if n.type == 'TEX_IMAGE'); l = t.outputs[0].links[0]; to = l.to_socket; h = N.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value = SUNNY[name[:-1]]; h.inputs['Saturation'].default_value = 1.45; L.new(t.outputs[0], h.inputs['Color']); L.new(h.outputs[0], to); return m
    f.sunny = True; return f
if not hasattr(kit._material, 'sunny'): kit._material = _sunny(kit._material)
class Fine(Model):
    # a model whose thin sheets keep both their sides: the shared both() lays two faces on the same corners, and the weld before baking throws one away
    def both(s, pts, mat, k=.3):
        P = [Vector(p) for p in pts]; n = Vector((0, 0, 0))
        for i in range(1, len(P) - 1): n += (P[i] - P[0]).cross(P[i + 1] - P[0])
        n = n.normalized() * (3.2e-4 / s.M[-1].to_scale().x) if n.length else Vector((0, 0, 1e-3)); flat = all(abs((p - P[0]).dot(n)) < n.length * 2e-4 / s.M[-1].to_scale().x for p in P)
        N = (s.M[-1].to_3x3() @ n).normalized(); t = Vector((-N.y, N.x, 0)); t = t.normalized() if t.length > .2 else Vector((1, 0, 0)); U = N.cross(t); uv = lambda q: [((s.M[-1] @ p).dot(t) / k, (s.M[-1] @ p).dot(U) / k) for p in q]
        for q in ([P] if flat else [[P[0], P[i], P[i + 1]] for i in range(1, len(P) - 1)]): s.face([p + n for p in q], mat, uv=uv(q)); s.face([p - n for p in q[::-1]], mat, uv=uv(q[::-1]))  # a bent sheet folds the same way on both sides, its stripes running on
    def tube(s, path, r, mat, seg=6, k=.3, r1=None):  # the same bar, but its rings turn smoothly: the shared one twists shut where a bar bends past upright
        P = [Vector(p) for p in path]; N = len(P); rings = []; u = None; r1 = r if r1 is None else r1
        for i, p in enumerate(P):
            t = (P[min(i + 1, N - 1)] - P[max(i - 1, 0)]).normalized()
            if u is None: u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0)))
            u = (u - t * u.dot(t)).normalized(); w = t.cross(u); q = r + (r1 - r) * i / (N - 1); rings.append([p + (u * cos(a * 2 * pi / seg) + w * sin(a * 2 * pi / seg)) * q for a in range(seg)])
        for i in range(N - 1):
            for a in range(seg): b = (a + 1) % seg; s.face([rings[i][a], rings[i][b], rings[i + 1][b], rings[i + 1][a]], mat, k=k)
        s.face(rings[0][::-1], mat, k=k); s.face(rings[-1], mat, k=k)
    def _mat(s, n): return Model._mat(s, n + '*' if n in SUNNY else n)
    def bush(s, x, y, z, r, mat='leaf', seed=0, k=None, sq=.85, seg=8):
        if mat in LEAFY: clump(s, x, y, z + r * .45, r * 1.02, mat, seed, sq)
        else: Model.bush(s, x, y, z, r, mat, seed, k, sq, seg)
LEAFY = {'olive': ('olive', 'olive'), 'oak': ('fig', 'vine'), 'fig': ('fig', 'vine'), 'leaf': ('fig', 'oak'), 'leafdark': ('oak', 'leaf'), 'vine': ('vine', 'fig'), 'almond': ('almond', 'almond')}
def clump(m, x, y, z, r, mat, seed=0, sq=.8, n=6, rows=3, k=None, leaves=None):  # a knot of foliage: a soft body under loose sprays of leaf, laid like shingles so its edge is broken
    thin = mat in LEAFY; e = .84 if thin else .98
    def f(u, v): a = u * 2 * pi; b = (v - .42) / .58 * pi / 2 if v > .42 else (v - .42) / .42 * 1.25; c = cos(b); q = r * (e + .5 * noise3(cos(a) * c * 1.9, sin(a) * c * 1.9, b * 1.3, seed)); return (x + cos(a) * c * q, y + sin(a) * c * q, z + sin(b) * q * sq)
    small = r * m.M[-1].to_scale().x < .032; m.mesh(f, min(n, 5) if small else n, rows - (small and rows > 2 and not thin), mat, k=k or max(.16, r * 2.2)); L = (getattr(m, 'leaves', 18) * (.55 if small else 1) if leaves is None else leaves) if thin else 0; L = int(L)
    for i in range(L):
        h = 1 - (i + .5) / L * 1.55; c = math.sqrt(max(0, 1 - h * h)); a = i * 2.4 + seed * 1.3; d = Vector((cos(a) * c, sin(a) * c, h)); j = Vector((rnd(i, seed) * 1.6 - .8, rnd(i, seed + 1) * 1.6 - .8, -.75)); t = (j - d * j.dot(d)).normalized() + d * (.12 + .5 * rnd(i, seed + 5)); t.normalize(); w = (t.cross(d).normalized() + d * (rnd(i, seed + 3) - .5) * .7).normalized(); s = r * (.42 + .26 * rnd(i, seed + 4)); p = Vector((x + d.x * r * .86, y + d.y * r * .86, z + d.z * r * .9 * sq)); q = [p - t * s * .55, p + t * s * .1 - w * s * .5, p + t * s, p + t * s * .05 + w * s * .5]
        g = (q[1] - q[0]).cross(q[2] - q[0]); m.face(q if g.dot(d) > 0 else q[::-1], (mat, *LEAFY[mat])[i % 3], k=.16)
def stone(m, x, y, z, r, h, mat, seed=0, seg=6):  # a worn boulder: a flat shoulder and a rounded top, never a spike
    w = lambda a, e=.34: 1 + e * noise3(cos(a) * 1.3, sin(a) * 1.3, seed * .7, seed); m.lathe(x, y, z, [(r * .92, -h * .12), (r, h * .34), (r * .72, h * .84), (r * .25, h)] if seg > 5 else [(r * 1.08, -h * .15), (r * .84, h * .62), (r * .25, h)], seg, mat, k=.3, plan=w, a0=seed * .9, a1=seed * .9 + 2 * pi); q = [(x + cos(seed * .9 + i * 2 * pi / seg) * r * .25 * w(seed * .9 + i * 2 * pi / seg), y + sin(seed * .9 + i * 2 * pi / seg) * r * .25 * w(seed * .9 + i * 2 * pi / seg), z + h) for i in range(seg)]; m.face(q, mat, k=.3)
def person(m, x, y, z, c=0, h=.085, turn=0, load=None, seg=None, legs=False):  # a townsman in few faces: robe, bare arms, a face under hair or headcloth
    seg = seg or getattr(m, 'seg', 6); skin = ['#a9744c', '#9a6641', '#b98459'][c % 3]
    with m.at(x, y, z, turn, h / .085):
        b = .014 if legs else 0; m.lathe(0, 0, 0, [(.019 if legs else .021, b), (.0145, .036), (.0180, .056), (.0065, .066)], seg, CLOTHES[c % 7], k=.1, plan=lambda a: 1 - .16 * abs(sin(a))); m.lathe(0, -.001, .064, [(.006, 0), (.0092, .007), (.0095, .014)], seg, skin, k=.1); m.lathe(0, .0012, .0745, [(.0108, -.005 if c % 2 else 0), (.0114, .006), (0, .0135)], seg, ('#9b3b32' if c % 2 else '#3f6186') if c % 4 == 1 and c % 7 in (1, 5) else ['#33231b', '#e9dcc0', '#2b1d16', '#9b3b32'][c % 4], k=.1)
        up = load == 'jar'
        for q in (-1, 1): m.tube([(q * .015, 0, .056), (q * .022, -.003, .075), (q * .010, -.002, .088)] if up and q > 0 else [(q * .016, 0, .056), (q * .021, -.013, .034)], .0042, skin, 3)
        if legs: [m.tube([(q * .007, 0, .02), (q * .008, -.004 * q, 0)], .0042, skin, 4) for q in (-1, 1)]
        if legs: m.lathe(0, 0, .036, [(.0150, 0), (.0155, .003), (.0152, .006)], seg, ['#e9dcc0', '#9b3b32', '#e9dcc0', '#3f6186'][c % 4], k=.1, plan=lambda a: 1 - .16 * abs(sin(a)))
        if up: pot(m, 0, 0, .086, .042, 'clay', 6)
        if load == 'staff': m.tube([(.024, -.014, 0), (.022, -.012, .09)], .0025, 'timber', 3)
def kine(m, x, y, z, kind='goat', h=.045, turn=0, seed=0, load=None, graze=None):  # a small animal in few faces; h: height at the shoulder, head towards +x
    hide = {'goat': ['#3a2c26', '#6b4a34', '#d9c7a6'], 'sheep': ['#efe6d2', '#e2d6bc'], 'donkey': ['#8d7d70', '#a08c78'], 'ox': ['#9a5a34', '#c49a6a'], 'gazelle': ['#c79a64', '#b98a55']}[kind]; hide = hide[seed % len(hide)]; leg = {'sheep': '#4a3a30', 'gazelle': '#e0cba4'}.get(kind, hide); fat = {'sheep': 1.35, 'ox': 1.2, 'gazelle': .8}.get(kind, 1); graze = seed % 3 == 0 if graze is None else graze
    with m.at(x, y, z, turn, h):
        loft(m, [(-.68, .80, .08 * fat, .10), (-.56, .76, .20 * fat, .22 * fat), (0, .72, .22 * fat, .25 * fat), (.44, .80, .17 * fat, .22 * fat), (.60, .88, .09, .13)], hide, 6); tall = {'donkey': .30, 'gazelle': .36}.get(kind, .14); a = (1.02, .12) if graze else (.86, 1.0 + tall); m.tube([(.46, 0, .84), a[:1] + (0,) + a[1:]], .12 * fat ** .5, hide, 5, r1=.09); m.tube([(a[0] - .06, 0, a[1] + .03), (a[0] + .30, 0, a[1] - .10)], .10, '#4a3a30' if kind == 'sheep' else hide, 5, r1=.05)
        for q in (-1, 1):
            m.tube([(a[0] - .02, q * .05, a[1] + .06), (a[0] - .10, q * (.12 if kind != 'sheep' else .18), a[1] + (.34 if kind in ('donkey', 'goat', 'gazelle') else .10))], .04 if kind != 'gazelle' else .022, '#2c211c' if kind in ('goat', 'gazelle') else hide, 3, r1=.008)
            for X in (-.46, .40): m.tube([(X, q * .12 * fat, .66), (X + .03 * q, q * .12 * fat, 0)], .058, leg, 3, r1=.036)
        if load: m.box(-.05, 0, .96, .62, .46, .05, 'red', k=2); [m.box(-.05, q * .34, .46, .56, .22, .50, load, k=2, taper=.9) for q in (-1, 1)]
def twin(m, q, uv, o, mat):  # both sides of a bent square of cloth, folded along the same corner line so neither side pokes through the other
    for t in ((0, 1, 2), (0, 2, 3)): m.face([q[i] + o for i in t], mat, uv=[uv[i] for i in t]); m.face([q[i] - o for i in t[::-1]], mat, uv=[uv[i] for i in t[::-1]])
def cloth(m, x, y, z, w, d, h, mat='red', turn=0, sag=.14, pole=.0045):  # a shade on four poles: both sides of it woven, hanging a little between them
    with m.at(x, y, z, turn):
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * w * .45, b * d * .45, 0), (a * w * .45, b * d * .45, h - .002 + .05 * h * b)], pole, 'timber', 4)
        g = lambda u, v: Vector(((u - .5) * w, (v - .5) * d, h + .05 * h * (v * 2 - 1) - sag * h * sin(pi * u) * (.5 + .5 * sin(pi * v))))
        for i in range(4):
            for j in range(2): q = [g(i / 4, j / 2), g((i + 1) / 4, j / 2), g((i + 1) / 4, (j + 1) / 2), g(i / 4, (j + 1) / 2)]; uv = [(p.x / .32, p.y / .32) for p in q]; twin(m, q, uv, Vector((0, 0, .0025)), mat)
def opening(m, x, y, z, w, h, turn=0, sill=True, mat='timber', dark=DARK):  # a dark window or door in a wall that faces local -y, under its lintel
    with m.at(x, y, z, turn):
        m.face([(-w / 2, -.0015, 0), (w / 2, -.0015, 0), (w / 2, -.0015, h), (-w / 2, -.0015, h)], dark); a, b, t, o = w * .74, h, min(.014, h * .22), min(.010, w * .3)
        m.face([(-a, -o, b), (a, -o, b), (a, -o, b + t), (-a, -o, b + t)], mat, k=.1); m.face([(-a, -o, b + t), (a, -o, b + t), (a, 0, b + t), (-a, 0, b + t)], mat, k=.1); m.face([(-a, 0, b), (a, 0, b), (a, -o, b), (-a, -o, b)], mat, k=.1)
        if sill: m.face([(-a * .8, -o * .8, -t * .5), (a * .8, -o * .8, -t * .5), (a * .8, 0, 0), (-a * .8, 0, 0)], mat, k=.1)
def washing(m, a, b, z, h, mats=('linen', 'red', 'blue'), seed=0):  # clothes drying on a line between two poles
    for p in (a, b): m.tube([(*p, z), (*p, z + h)], h * .035, 'timber', 3)
    at = lambda t, dz=0: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z + h * .96 - h * .16 * sin(pi * t) + dz); m.tube([at(0), at(.5), at(1)], h * .012, '#d8c8a0', 3); n = len(mats)
    for i, c in enumerate(mats): t0, t1 = (i + .18) / n, (i + .84) / n; l = h * (.42 + .22 * rnd(i, seed)); m.both([at(t0), at(t1), at(t1, -l), at((t0 + t1) / 2, -l * 1.06), at(t0, -l * .94)], c, k=h * 1.2)
def oven(m, x, y, z, r):  # a clay bread oven, its mouth black with smoke
    m.lathe(x, y, z, [(r, 0), (r * .96, r * .5), (r * .70, r * 1.0), (r * .42, r * 1.22)], 9, 'clay', k=.2, plan=lambda a: 1 + .05 * sin(a * 2 + 1), mats=['clay', 'clay', '#5c3a2a']); m.lathe(x, y, z, [(r * .42, r * 1.22), (.0, r * 1.02)], 9, '#1d1310'); m.hill(x + r * 1.15, y - r * .7, r * .42, r * .25, '#4a4038', 3, seg=6, rows=2, z=z - .002)
def ladder(m, a, b, w=.03, n=5):  # leaning from a to b
    a, b = Vector(a), Vector(b); d = b - a; s = Vector((-d.y, d.x, 0)); s = s.normalized() * w / 2 if s.length > 1e-5 else Vector((w / 2, 0, 0))
    for q in (-1, 1): m.tube([a + s * q, b + s * q + d * .06], w * .10, 'timberpale', 3)
    for i in range(n): p = a + d * ((i + .7) / (n + .4)); m.tube([p - s, p + s], w * .075, 'timberpale', 3)
def logs(m, x, y, z, l, r, turn=0, rows=(4, 3, 2)):
    with m.at(x, y, z, turn):
        for j, n in enumerate(rows):
            for i in range(n): X = (i - (n - 1) / 2) * r * 2.02; m.tube([(X, -l / 2 * (.92 + .16 * rnd(i, j)), r + j * r * 1.75), (X, l / 2, r + j * r * 1.75)], r, ['#7c5a3c', '#8f6b48'][(i + j) % 2], 5)
def rushes(m, x, y, z, h, n=14, seed=0, r=.05):  # reeds whose blades face every way, with brown heads on real stalks
    for i in range(n):
        a = i * 2.4 + seed; q = r * math.sqrt((i + .5) / n); X, Y = x + cos(a) * q, y + sin(a) * q; l = h * (.65 + .5 * rnd(i, seed)); b = a + 1.57 * (i % 2); w = h * .06; e = h * .2
        m.both([(X - cos(b) * w, Y - sin(b) * w, z), (X + cos(b) * w, Y + sin(b) * w, z), (X + cos(a) * e, Y + sin(a) * e, z + l)], 'reeds', k=.1)
        if i % 4 == 0: m.tube([(X, Y, z), (X + e * .25, Y, z + l * 1.05)], h * .012, '#8f9a4c', 3); m.tube([(X + e * .22, Y, z + l * .88), (X + e * .27, Y, z + l * 1.16)], h * .034, '#7a5634', 4)
def ribbon(m, C, N, w, mat):  # a trodden line over points C with sideways steps N: narrow at the ends, uneven, lying just on the ground
    n = len(C) - 1; W = [w * min(1, .25 + 5 * min(i, n - i) / n) * (.8 + .5 * rnd(i, 3)) for i in range(n + 1)]; P = [[N(i, s * W[i]) for s in (-1, 1)] for i in range(n + 1)]
    for i in range(n): p = [P[i][0], P[i][1], P[i + 1][1], P[i + 1][0]]; g = (Vector(p[1]) - Vector(p[0])).cross(Vector(p[2]) - Vector(p[0])); m.face(p if g.z > 0 else p[::-1], mat, k=.5)
def trail(m, S, u0, u1, v0=.0, v1=.97, w=.012, mat='tellbare', n=14, bend=.0):  # a path up the slope that tell() gave back
    ribbon(m, range(n + 1), lambda i, s: (lambda p: (p[0], p[1], max(.004, p[2]) + .006))(S(u0 + (u1 - u0) * i / n + bend * sin(pi * i / n) + s, v0 + (v1 - v0) * i / n)), w, mat)
def footpath(m, Z, pts, w=.028, mat='tellbare', each=3):  # a path across open ground
    C = [tuple(a[k] + (b[k] - a[k]) * j / each for k in (0, 1)) for a, b in zip(pts, pts[1:]) for j in range(each)] + [pts[-1]]
    def N(i, s): a, b = C[max(0, i - 1)], C[min(len(C) - 1, i + 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]); x, y = C[i][0] - (b[1] - a[1]) / l * s, C[i][1] + (b[0] - a[0]) / l * s; return x, y, max(0, Z(x, y)) + .008
    ribbon(m, C, N, w, mat)
def rocks(m, x, y, z, r, n=5, mat='limecrag', seed=0):
    for i in range(n): a = i * 2.4 + seed; q = r * (.25 + .75 * rnd(i, seed)) * (i > 0); stone(m, x + cos(a) * q, y + sin(a) * q, z - .004, r * (.26 + .26 * rnd(i, seed + 1)), r * (.22 + .28 * rnd(i, seed + 2)), mat, seed + i)
def near(S, x, y): return min(range(240), key=lambda i: math.dist(S(i / 240, 1)[:2], (x, y))) / 240  # how far round the mound a place is
def on(S, u, v, dz=0): p = S(u, v); return p[0], p[1], p[2] + dz
def postern(m, W, T, x, y, t=.05, w=.045, h=.075):  # a small back door in a town wall, on the side nearest to x, y
    n = len(W); W = W if area(W) > 0 else W[::-1]; i = min(range(n), key=lambda i: math.hypot((W[i][0] + W[(i + 1) % n][0]) / 2 - x, (W[i][1] + W[(i + 1) % n][1]) / 2 - y)); (a, b), (c, d) = W[i], W[(i + 1) % n]
    with m.at((a + c) / 2, (b + d) / 2, T, math.atan2(d - b, c - a)):
        for s in (-1, 1): m.box(s * (w * .5 + .009), -t / 2 - .004, -.015, .018, .016, h + .018, 'honeysmall', k=.2)
        m.box(0, -t / 2 - .004, h, w + .05, .018, .016, 'honeysmall', k=.2); m.face([(-w / 2, -t / 2 - .0025, -.01), (w / 2, -t / 2 - .0025, -.01), (w / 2, -t / 2 - .0025, h), (-w / 2, -t / 2 - .0025, h)], '#5a3d28'); m.box(0, -t / 2 - .012, -.02, w * 1.3, .03, .014, 'honeysmall', k=.2); return (a + c) / 2, (b + d) / 2
def bigoak(m, x, y, z, h, seed=0, n=12, wide=.42, mats=('fig', 'vine', 'fig')):  # an old broad oak: thick trunk on spreading roots, heavy boughs, a broken crown that shows sky
    a0 = seed * 1.9; f = (x + cos(a0) * h * .04, y + sin(a0) * h * .04, z + h * .30); bark = '#6b4a33'; m.lathe(x, y, z - .02, [(h * .13, 0), (h * .072, h * .08), (h * .056, h * .19), (h * .068, h * .33)], 8, bark, plan=lambda a: 1 + .2 * sin(a * 3 + seed) + .08 * sin(a * 5))
    for i in range(n):
        t = (i + .5) / n; a = i * 2.4 + seed; q = h * wide * math.sqrt(1 - (1 - t) ** 2) * (.84 + .3 * rnd(i, seed)); X, Y, Z = x + cos(a) * q, y + sin(a) * q * .95, z + h * (.52 + .36 * (1 - t) + .07 * rnd(i, seed + 2))
        if i % 2 or i > n - 4: m.tube([f, (f[0] + (X - f[0]) * .55, f[1] + (Y - f[1]) * .55, z + h * (.42 + .05 * rnd(i, 4))), (X, Y, Z)], h * .030, bark, 4, r1=h * .010)
        clump(m, X, Y, Z, h * (.155 + .05 * rnd(i, seed + 1)), mats[i % len(mats)], seed * 7 + i, .74)
def swapped(name, f, go):  # run go() with one shared part changed for a lighter or safer one
    was = getattr(parts, name); setattr(parts, name, f)
    try: return go()
    finally: setattr(parts, name, was)
def deck2(m, plan, z, mat, holes=(), k=.5):  # a level floor that keeps to its holes, whatever their shape
    V = []; E = []
    for q in [plan, *holes]: b = len(V); V += [Vector((p[0], p[1])) for p in q]; E += [(b + i, b + (i + 1) % len(q)) for i in range(len(q))]
    P, _, T, *_ = delaunay_2d_cdt(V, E, [], 0, 1e-6)
    for t in T:
        c = [(P[i].x, P[i].y) for i in t]; g = sum(a[0] for a in c) / 3, sum(a[1] for a in c) / 3
        if inside(list(plan), *g) and not any(inside(list(h), *g) for h in holes): m.face([(*a, z) for a in (c if area(c) > 0 else c[::-1])], mat, k=k)
def cot(m, x, y, z, w, d, h, wash='mudwash', turn=0, seed=0, foot='field', upper=None, things=True):  # a flat-roofed house in few faces: for towns that must be dense
    with m.at(x, y, z, turn):
        fa, fb, fh = w * .515, d * .515, h * .25; [m.face([(x0, y0, 0), (x1, y1, 0), (x1, y1, fh), (x0, y0, fh)], foot, k=.3) for (x0, y0), (x1, y1) in (((-fa, -fb), (fa, -fb)), ((fa, -fb), (fa, fb)), ((fa, fb), (-fa, fb)), ((-fa, fb), (-fa, -fb)))]; a, b, H, t, r = w / 2, d / 2, h + .022, .013, h; o = [(-a, -b), (a, -b), (a, b), (-a, b)]; q = [(-a + t, -b + t), (a - t, -b + t), (a - t, b - t), (-a + t, b - t)]
        for i in range(4): j = (i + 1) % 4; m.face([(*o[i], 0), (*o[j], 0), (*o[j], H), (*o[i], H)], wash, k=.35); m.face([(*o[i], H), (*o[j], H), (*q[j], H), (*q[i], H)], wash, k=.35); m.face([(*q[j], r), (*q[i], r), (*q[i], H), (*q[j], H)], wash, k=.35)
        m.face([(*c, r) for c in q], 'roof' if seed % 3 else 'roofpale', k=.35); dx = (rnd(seed, 1) - .5) * w * .4; dh = min(.07, h * .62); m.face([(dx - .018, -b * 1.03 - .003, .0), (dx + .018, -b * 1.03 - .003, .0), (dx + .018, -b * 1.03 - .003, dh), (dx - .018, -b * 1.03 - .003, dh)], DARK); m.box(dx, -b - .006, dh, .052, .016, .009, 'timber', k=.1) if h > .1 and w > .13 else m.face([(dx - .026, -b - .004, dh), (dx + .026, -b - .004, dh), (dx + .026, -b - .004, dh + .009), (dx - .026, -b - .004, dh + .009)], 'timber')
        for e in range(3 if w > .06 else 0): X = -a * .7 + e * a * .7; m.box(X, -b - .005, h - .022, .009, .02, .009, 'timber', k=.1) if w > .16 else m.face([(X - .005, -b - .0015, h - .02), (X + .005, -b - .0015, h - .02), (X + .005, -b - .0015, h - .010), (X - .005, -b - .0015, h - .010)], 'timber')
        for e in (-1, 1): X = e * (a + .0015); v = [(X, -b * .2 - .01, h * .55), (X, -b * .2 + .01, h * .55), (X, -b * .2 + .01, h * .55 + .026), (X, -b * .2 - .01, h * .55 + .026)]; m.face(v if e > 0 else v[::-1], DARK)
        for e in (-1, 1): q = [(e * (a + .004), -b * .2 - .016, h * .55 + .026), (e * (a + .004), -b * .2 + .016, h * .55 + .026), (e * (a + .002), -b * .2 + .016, h * .55 + .034), (e * (a + .002), -b * .2 - .016, h * .55 + .034)]; m.face(q if e > 0 else q[::-1], 'timber')
        if h > .05: R = [(.0, dh * .92, .030)] if seed % 3 == 0 else [(-w * .22, .026, .020), (w * .2, .026, .020)]; [(m.face([(X + o, b + .003, l), (X - o, b + .003, l), (X - o, b + .003, l + H2), (X + o, b + .003, l + H2)], DARK), m.face([(X + o * 1.5, b + .006, l + H2), (X - o * 1.5, b + .006, l + H2), (X - o * 1.5, b + .004, l + H2 + .008), (X + o * 1.5, b + .004, l + H2 + .008)], 'timber')) for X, H2, W2 in R for o, l in ((W2 / 2, 0 if seed % 3 == 0 else h * .56),)]
        up = rnd(seed, 2) > .6 if upper is None else upper; s = 1 if rnd(seed, 3) > .5 else -1
        if up: cot(m, s * w * .2, d * .16, h, w * .5, d * .55, h * .6, wash, 0, seed + 31, wash, False, False)
        if things:
            g = rnd(seed, 4); X, Y = -s * w * .22, -d * .1
            if g < .3: shade(m, X, Y, h, w * .4, d * .5, .045, ['red', 'linen', 'blue', 'ochre'][int(rnd(seed, 5) * 4)])
            elif g < .55: m.box(X, Y, h + .001, w * .34, d * .4, .006, ['figs', 'flour', 'barley'][int(rnd(seed, 6) * 3)], k=.2)
            elif g < .74: [pot(m, X + (i - .5) * .035, Y, h, .042, ['clay', 'claypale'][i], 5) for i in range(2)]
def either(m, x, y, z, w, d, h, wash='mudwash', turn=0, seed=0, foot='field', **k): cot(m, x, y, z, w, d, h, wash, turn + (pi if seed % 5 in (1, 3) else 0), seed, foot, **k)  # doors on both sides of the lanes
def town(m, *a, **k): return swapped('house', either, lambda: packed(m, *a, **k))
def shallows(m, plan, a, b, z, mat, seed=0, each=3, back=9):  # a band of paler water along a shore
    p = plan if area(plan) > 0 else plan[::-1]; n = len(p); A = inset(p, -a); B = inset(p, -b); at = lambda P, u: (P[int(u) % n][0] + (P[(int(u) + 1) % n][0] - P[int(u) % n][0]) * (u % 1), P[int(u) % n][1] + (P[(int(u) + 1) % n][1] - P[int(u) % n][1]) * (u % 1))
    def q(u): u %= n; g, e = at(A, u), at(B, u); t = .55 + .9 * noise3(g[0] * 7, g[1] * 7, 0, seed); return g, (g[0] + (e[0] - g[0]) * (.5 + t * .5), g[1] + (e[1] - g[1]) * (.5 + t * .5))
    for i in range(n * each): (g, e), (h, f) = q(i / each), q((i + 1) / each); max(g[1], h[1]) < back and m.face([(*g, z), (*e, z), (*f, z), (*h, z)], mat, k=.5)
def loft(m, S, hide, seg=8):  # rings (x, height, half width, half height) along a body
    o = [[(x, cos(j * 2 * pi / seg) * a, z + sin(j * 2 * pi / seg) * b) for j in range(seg)] for x, z, a, b in S]
    for p, q in zip(o, o[1:]):
        for j in range(seg): i = (j + 1) % seg; m.face([p[j], p[i], q[i], q[j]], hide, k=.5)
    m.face(o[0][::-1], hide); m.face(o[-1], hide)
def bigbeast(m, x, y, z, kind, h, turn=0, hide='#9a5a34', leg=None, step=0):  # an ox or a donkey large enough to have a real head; h: height at the shoulder, head towards +x
    leg = leg or hide
    with m.at(x, y, z, turn, h):
        if kind == 'ox':
            loft(m, [(-.76, .76, .07, .10), (-.70, .73, .19, .22), (-.42, .70, .25, .26), (-.02, .66, .28, .30), (.30, .69, .25, .31), (.44, .75, .20, .29), (.62, .77, .13, .21), (.80, .78, .10, .15), (.88, .80, .11, .13), (1.0, .72, .095, .105), (1.14, .60, .07, .075), (1.19, .56, .05, .05)], hide)
            for s in (-1, 1): m.tube([(.88, s * .07, .90), (.90, s * .20, .95), (.96, s * .23, 1.12)], .030, '#e6d9bd', 5, r1=.006); m.tube([(.85, s * .09, .85), (.82, s * .22, .82)], .035, leg, 4, r1=.012)
        else:
            loft(m, [(-.62, .80, .06, .09), (-.56, .77, .15, .18), (-.32, .74, .19, .21), (.0, .71, .20, .22), (.28, .75, .18, .22), (.42, .84, .13, .21), (.56, .99, .085, .16), (.66, 1.13, .08, .13), (.76, 1.14, .085, .10), (.90, 1.03, .065, .08), (1.02, .92, .05, .055)], hide); m.tube([(1.0, 0, .93), (1.07, 0, .87)], .052, '#e4dac8', 6, r1=.04)
            for s in (-1, 1): m.tube([(.68, s * .05, 1.20), (.64, s * .09, 1.34), (.66, s * .11, 1.50)], .034, leg, 4, r1=.008)
            m.tube([(.40, 0, 1.02), (.54, 0, 1.17), (.66, 0, 1.26)], .03, '#3b2c25', 4)
        for a, X in ((1, .34), (-1, -.50)):
            for s in (-1, 1): d = .09 * s * a * step; m.tube([(X, s * .13, .62), (X + d * .5 - .02 * (a < 0), s * .13, .32), (X + d, s * .13, .05), (X + d + .015, s * .13, 0)], .088 if kind == 'ox' else .066, leg, 6, r1=.045)
        m.tube([(-.73, 0, .84), (-.82, 0, .58), (-.80, 0, .32)], .022, leg, 4, r1=.034)
def tree3(m, x, y, z, h, seed=0, mat='olive', bark='timber'):  # a small orchard tree
    a = seed * 2.1; m.tube([(x, y, z - .01), (x + cos(a) * h * .06, y + sin(a) * h * .06, z + h * .22), (x + cos(a + 1) * h * .08, y + sin(a + 1) * h * .08, z + h * .5)], h * .06, bark, 5, r1=h * .03)
    for i in range(4): t = i * 2.1 + seed; q = h * (.21 if i else .03); clump(m, x + cos(t) * q, y + sin(t) * q, z + h * (.56 + .05 * rnd(i, seed) + (.16 if not i else 0)), h * (.23 + .04 * rnd(i, seed + 1)), mat, seed + i, .78, 6, 3)
def palm2(m, x, y, z, h, seed=0, n=8):
    a = seed * 2.4; c = (x + cos(a) * h * .08, y + sin(a) * h * .08, z + h); m.tube([(x, y, z - .005), ((x * 2 + c[0]) / 3, (y * 2 + c[1]) / 3, z + h * .5), c], h * .036, 'wood', 5, r1=h * .024, k=.1)
    for i in range(n):
        q = i * 2.399 + seed; up = .45 - .35 * (i % 3); L = h * .5; o = [(c[0] + cos(q) * L * t, c[1] + sin(q) * L * t, c[2] + L * (up * t - .85 * t * t), h * w) for t, w in ((0, .012), (.35, .062), (.7, .055), (1, .005))]
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for sd in (-1, 1): nx, ny = -sin(q) * sd, cos(q) * sd; m.both([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .45), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .45)], 'frond' if i % 3 else 'leaf', k=h * .3)
def shade(m, x, y, z, w, d, h, cloth):  # an awning in few faces
    for a in (-1, 1):
        for b in (-1, 1): m.tube([(x + a * w * .46, y + b * d * .46, z), (x + a * w * .46, y + b * d * .46, z + h)], .004, 'timber', 3)
    for a in (-1, 1): q = [(x, y - d / 2, z + h - .008), (x + a * w / 2, y - d / 2, z + h + .004), (x + a * w / 2, y + d / 2, z + h + .004), (x, y + d / 2, z + h - .008)]; m.both(q if a > 0 else q[::-1], cloth, k=.2)
def scrub(m, x, y, z, r, seed=0, mats=('fig', 'olive', 'vine')):
    for i in range(3): a = i * 2.1 + seed; clump(m, x + cos(a) * r * .6, y + sin(a) * r * .5, z + r * .25, r * (.55 + .3 * rnd(i, seed)), mats[(i + seed) % len(mats)], seed + i, .75, 6, 3)
def pot(m, x, y, z, h=.05, mat='clay', seg=7): m.lathe(x, y, z, [(h * .12, 0), (h * .33, h * .35), (h * .36, h * .62), (h * .14, h * .86), (h * .2, h), (0, h * .97)] if seg > 5 else [(h * .15, 0), (h * .37, h * .5), (h * .14, h * .86), (h * .2, h), (0, h * .97)], seg, mat, k=.15)
def basket(m, x, y, z, r, what='#5a1f4a', h=None, mat='thatch'):
    h = h or r * 1.1; m.lathe(x, y, z, [(r * .7, 0), (r, h), (r * .88, h), (0, h * .9)], 9, mat, k=.12)
    for i in range(5 if r > .03 else 3): a = i * (1.26 if r > .03 else 2.1); clump(m, x + cos(a) * r * .45, y + sin(a) * r * .45, z + h * .95, r * .42, what, i, .7, 5, 3)
def folk(m, x, y, z, h=.16, turn=0, cloth='#9b3b32', hands=((-.2, -.16, .5), (.2, -.16, .5)), head='#3a271c', stride=.08, sash=None, skin='#a9744c', sit=False, bend=0):  # a figure large enough to have legs and arms; faces -y; hands in parts of its height
    with m.at(x, y, z, turn, h):
        for q in (-1, 1): m.tube([(q * .06, 0, .42), (q * .07, -.02 * q, .2), (q * .07, -q * stride, 0)], .042, skin, 5, r1=.032) if not sit else m.tube([(q * .07, 0, .12), (q * .1, -.2, .16), (q * .09, -.28, .02)], .045, skin, 5, r1=.032)
        with m.at(0, 0, -.3 if sit else 0), m.at(0, 0, .4, 0, 1, bend), m.at(0, 0, -.4):
            fl = lambda a: 1 - .28 * abs(sin(a)); m.lathe(0, 0, .26, [(.155, 0), (.115, .28), (.135, .48), (.06, .565)], 8, cloth, k=.5, plan=fl); m.lathe(0, 0, .52, [(.125, 0), (.13, .02), (.12, .045)], 8, sash or '#e9dcc0', k=.5, plan=fl)
            m.lathe(0, -.005, .80, [(.04, 0), (.072, .06), (.074, .12)], 7, skin, k=.5); m.lathe(0, .008, .895, [(.084, 0), (.088, .05), (.05, .1), (0, .115)], 7, head, k=.5)
            for q, (a, b, c) in zip((-1, 1), hands): m.tube([(q * .125, 0, .74), ((q * .17 + a) / 2 + q * .04, b * .35, (.70 + c) / 2 - .03), (a, b, c)], .036, skin, 5, r1=.027)
def sheaf(m, x, y, z, h, lean=0, turn=0):  # cut stalks tied at the waist, the ears standing loose at the top
    with m.at(x, y, z, turn, h, 0, lean):
        m.lathe(0, 0, 0, [(.24, 0), (.14, .44), (.23, .76), (0, .88)], 6, 'goldthatch', k=.9, plan=lambda a: 1 + .1 * sin(a * 4)); m.face([(cos(a) * .24, sin(a) * .24, 0) for a in [-i * 2 * pi / 6 for i in range(6)]], 'goldthatch', k=.5) if lean == 0 and z < 0 or z == 0 else None; m.lathe(0, 0, .40, [(.168, 0), (.168, .1)], 6, '#7a5a2c')
        for i in range(7): a = i * 2.4 + turn; c, q = cos(a), sin(a); r = .10 + .10 * (i % 2); m.face([(c * r - q * .07, q * r + c * .07, .70), (c * r + q * .07, q * r - c * .07, .70), (c * (r + .17) + q * .05, q * (r + .17) - c * .05, 1.0 + .10 * rnd(i, 2)), (c * (r + .10), q * (r + .10), 1.10 + .08 * rnd(i, 3))][::1], ['goldthatch', '#e6c877', '#cfa750'][i % 3], k=.5)
def mole(m, path, w, h, mat, z=-.01, seed=0, rough=.25, n=None, k=.35):  # a bank of heaped stone along a curved line
    L = [0]
    for a, b in zip(path, path[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    def at(u):
        d = min(u, .9999) * L[-1]; i = max(j for j in range(len(path) - 1) if L[j] <= d + 1e-9); t = (d - L[i]) / (L[i + 1] - L[i]); a, b = path[i], path[i + 1]; return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    S = [(-1, 0), (-.62, .8), (-.3, 1), (.3, 1), (.62, .8), (1, 0)]
    def f(u, v):
        (x, y), (p, q), (r, s) = at(u), at(max(0, u - .04)), at(min(1, u + .04)); dx, dy = r - p, s - q; l = math.hypot(dx, dy) or 1; o, t = S[round(v * 5)]; e = min(1, .25 + min(u, 1 - u) * 9); g = noise3(x * 13, y * 13, v * 4, seed) * rough * (t > 0)
        return (x + dy / l * o * w * (.6 + .4 * e) * (1 + g), y - dx / l * o * w * (.6 + .4 * e) * (1 + g), z + (h - z) * t * (e if e < 1 else 1) * (1 + g * .8))
    n = n or max(6, round(L[-1] / .05)); m.mesh(lambda u, v: f(u, 1 - v), n, 5, mat, k=k); m.face([f(0, j / 5) for j in range(5, -1, -1)], mat); m.face([f(1, j / 5) for j in range(6)], mat)
def foam(m, plan, a, b, z, mat='#d9efe6', seed=0):  # broken white water along a shore
    p = plan if area(plan) > 0 else plan[::-1]; A, B = inset(p, -a), inset(p, -b); n = len(p)
    for i in range(n):
        for s in range(4):
            if rnd(i * 4 + s, seed) < .25: continue
            l = lambda P, t: (P[i][0] + (P[(i + 1) % n][0] - P[i][0]) * t, P[i][1] + (P[(i + 1) % n][1] - P[i][1]) * t); t0, t1 = s / 4, (s + .9) / 4; m.face([(*l(A, t0), z), (*l(B, t0 + .03), z), (*l(B, t1 - .03), z), (*l(A, t1), z)], mat)
def lightsail(m, x, z0, z1, w, mat, belly=.12):
    f = lambda u, v: (x + belly * sin(pi * min(1, v * .9 + .05)) * (1 - .4 * (2 * u - 1) ** 2), (u - .5) * w * (1 - .08 * sin(pi * v)), z1 - (z1 - z0) * v)
    for i in range(5):
        for j in range(5): c = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]; twin(m, [Vector(f(a / 5, b / 5)) for a, b in c], [(a / 5, b / 5 * .9) for a, b in c], Vector((.004, 0, 0)), mat)
    m.tube([(x, -w * .55, z1), (x, w * .55, z1)], .012, 'timber', 5)
    for s in (-1, 1): m.tube([(x + .0, s * w * .5, z0), (x - .22, s * w * .22, .17)], .004, '#e9dcc0', 3)
def ends(m, got, n):  # a little deck in each end of a hull, or the sea shows through the boards
    hull, dk = got
    for a, b in ((1, 0), (n - 1, n)): p, q, e = hull(a / n, 1, -1, .012), hull(a / n, 1, 1, .012), hull(b / n, 1, 1); t = [(p[0], p[1], dk(a / n)), (e[0], 0, e[2] - .03), (q[0], q[1], dk(a / n))]; m.face(t if a == 1 else t[::-1], 'timberpale', k=.2)
    return got
def trader(m, x, y, z, L, turn=0, cloth='red', up=True, horse=True, cargo=True):  # a round-bellied merchantman; built at length 1 and shrunk
    with m.at(x, y, z, turn, L):
        hull, dk = ends(m, ship(m, 1, .17, .17, side=('timber', '#8d2f2a', '#d8b56a'), n=10, w=3, rise=1.25), 10); m.tube([(0, 0, .03), (0, 0, .82)], .014, 'timber', 6); m.tube([(0, 0, .80), (.48, 0, .28)], .004, '#d8c8a0', 3); m.tube([(0, 0, .80), (-.48, 0, .28)], .004, '#d8c8a0', 3)
        if up: lightsail(m, .018, .30, .74, .56, cloth)
        else: m.tube([(0, -.30, .70), (0, 0, .71), (0, .30, .70)], .010, 'timber', 5); [m.tube([(.015, -.26 + i * .13, .675), (.015, -.13 + i * .13, .675)], .022, 'ochre', 5, r1=.018) for i in range(4)]
        a, b = hull(1, 1, 1), hull(0, 1, 1)
        if horse: m.tube([(a[0] - .03, 0, a[2] - .05), (a[0] + .02, 0, a[2] + .06), (a[0] + .03, 0, a[2] + .14)], .032, 'timber', 6, r1=.024); m.tube([(a[0] + .01, 0, a[2] + .15), (a[0] + .11, 0, a[2] + .10)], .027, 'timber', 6, r1=.014)
        m.tube([(b[0] + .02, 0, b[2] - .03), (b[0] - .02, 0, b[2] + .09), (b[0] + .07, 0, b[2] + .16)], .025, '#d8b56a', 5, r1=.012); m.box(-.33, 0, dk(.17) - .01, .14, .17, .07, 'timberpale', k=.2)
        for s in (-1, 1): m.tube([(-.36, s * .12, .26), (-.44, s * .19, .0)], .012, 'timberpale', 4)
        if cargo:
            for i in range(5): pot(m, -.15 + (i % 3) * .12 + (.04 if i > 2 else 0), -.055 + .11 * (i // 3), dk(.5) - .005, .15, ['clay', 'claypale'][i % 2], 5)
def net(m, a, b, c, d, nu=7, nv=4, col='#d9c79c', sag=.0, r=.0022):  # a net hung between four corners, as crossing cords
    p = lambda u, v: tuple((a[i] * (1 - u) + b[i] * u) * (1 - v) + (d[i] * (1 - u) + c[i] * u) * v - (sag * sin(pi * u) * (1 - v * .3) if i == 2 else 0) for i in range(3))
    for i in range(nu + 1): m.tube([p(i / nu, 0), p(i / nu, .5), p(i / nu, 1)], r, col, 3)
    for j in range(nv + 1): m.tube([p(t / 4, j / nv) for t in range(5)], r, col, 3)
def strip(m, a, b, w0, w1, mat, k=.3): dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l; m.face([(a[0] - nx * w0, a[1] - ny * w0, a[2]), (b[0] - nx * w1, b[1] - ny * w1, b[2]), (b[0] + nx * w1, b[1] + ny * w1, b[2]), (a[0] + nx * w0, a[1] + ny * w0, a[2])], mat, k=k)
def climb(m, a, b, n, w, mat='honeysmall', deep=.07):  # stone steps from a low place to a high one
    t = math.atan2(b[1] - a[1], b[0] - a[0]) - pi / 2; L = math.hypot(b[0] - a[0], b[1] - a[1])
    for i in range(n): q = (i + .5) / n; m.box(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, a[2] + (b[2] - a[2]) * (i + 1) / n - deep, w * (.94 + .12 * rnd(i)), L / n * 1.02, deep, mat, k=.25, turn=t)

# ---------- 1 ----------
def oakhamlet():
    """A hamlet of the Upper Galilee: fieldstone houses under great oaks on a terraced hill, with a threshing yard and goats"""
    m = Fine('oakhamlet'); m.smooth = 75; m.leaves = 10; m.seg = 5; cx, cy = -.05, .22; rim = rim_of(.98, 1.08, .66, .06, 3)
    B = [(1, -.012, -.012, 'tell'), (.94, .02, .025, 'tell'), (.82, .05, .09, 'turf'), (.805, .125, .10, 'terrace'), (.675, .135, .17, 'redearth'), (.66, .215, .18, 'terrace'), (.545, .225, .25, 'turf'), (.53, .305, .26, 'terrace'), (.30, .315, .315, 'court'), (0, .32, .32, 'court')]
    def w(a): return smooth(-.25, .15, cos(a + pi / 2 - .1) + .18)
    def prof(a, i): t, zt, zs, _ = B[i]; g = w(a); return (t * (1 + (.07 * noise3(cos(a) * 3, sin(a) * 3, 0, 8) if 1 < i < 8 else 0)), zt * g + zs * (1 - g))
    def P(a, i): t, z = prof(a, i); r = rim(a) * t; return (cx + cos(a) * r, cy + sin(a) * r, z + (.02 * noise3(cos(a) * 9, sin(a) * 9, i, 4) * (1 - w(a)) if 0 < i < 8 else 0))
    n = 72
    for i in range(1, len(B)):
        for j in range(n):
            a, b = j * 2 * pi / n, (j + 1) * 2 * pi / n; q = [P(a, i - 1), P(b, i - 1), P(b, i), P(a, i)][:4 if i < len(B) - 1 else 3]; mat = B[i][3]; g = w((a + b) / 2)
            if g < .5 and mat in ('terrace', 'redearth'): mat = 'turf'
            m.face(q, mat, k=.35 if mat == 'terrace' else .6, uv=None if mat == 'terrace' else [(v[0] / .6, (v[1] + v[2] * (1.2 if sin(a) < 0 else -1.2)) / .6) for v in q])  # the slope's own fall, so the back is not smeared
    def Z(x, y):
        a = math.atan2(y - cy, x - cx); t = math.hypot(x - cx, y - cy) / rim(a); F = [prof(a, i) for i in range(len(B))]
        for (t0, z0), (t1, z1) in zip(F, F[1:]):
            if t <= t0 and t >= t1: return z0 + (z1 - z0) * (t0 - t) / max(1e-6, t0 - t1)
        return -.01 if t > 1 else .32
    def at(a, t): x, y = cx + cos(a) * rim(a) * t, cy + sin(a) * rim(a) * t; return x, y, Z(x, y)
    # houses of fieldstone, round a small yard
    for i, (x, y, ww, d, h, t, up) in enumerate(((-.29, .40, .23, .17, .14, .12, True), (-.02, .45, .22, .16, .12, -.03, False), (.25, .38, .21, .17, .14, -.14, True), (-.42, .17, .20, .16, .12, .26, False), (-.39, -.02, .18, .15, .115, .30, False), (.31, .12, .21, .16, .12, -.20, False), (.23, -.10, .22, .16, .125, -.16, True), (-.05, -.15, .22, .15, .12, .03, False))):
        cot(m, x, y, .30, ww, d, h, ['field', 'terrace', 'fieldbig'][i % 3], t, 11 + i, 'fieldbig', up)
    for i, (x, y, ww) in enumerate(((.10, -.01, .0), (-.25, -.03, .12), (-.20, .27, .08))): awning(m, x, y, .31, .11, .09, .075, ['red', 'ochre', 'linen'][i]) if i < 2 else None
    well(m, .03, .17, .315, .03); person(m, .09, .13, .315, 1, .075, .6, 'jar'); person(m, -.02, .10, .315, 0, .075, 2.4); person(m, -.19, .15, .315, 3, .075, 1)
    for i in range(3): pot(m, -.20 + i * .04, .245, .315, .05, ['clay', 'claypale'][i % 2])
    # the oaks
    for i, (x, y, h) in enumerate(((-.66, .34, .50), (.52, .48, .54), (-.10, .70, .50), (.58, .08, .38), (-.76, -.02, .40))): bigoak(m, x, y, Z(x, y) - .01, h, i + 1, 12 if h > .45 else 10)
    # behind the houses: the back way down, the woodpile, the oven, washing, a pen for the kids
    oven(m, -.30, .10, .315, .028); logs(m, .06, .575, Z(.06, .575) - .004, .10, .012, 1.45); washing(m, (-.15, .295), (.10, .30), .315, .085, ('linen', 'red', 'linen', 'blue'), 2); ladder(m, (.155, .47, .315), (.145, .385, .445), .03, 5)
    footpath(m, Z, [(.10, .52), (.19, .60), (.235, .70), (.20, .80), (.13, .87)], .030)
    for i, (x, y) in enumerate(((.19, .62), (.24, .74))): person(m, x, y, Z(x, y) + .010, i + 2, .075, [3.0, -.2][i], ['jar', 'staff'][i])
    for i, (x, y) in enumerate(((-.34, .66), (-.42, .74), (-.30, .76), (.52, .72), (.60, .66))): kine(m, x, y, Z(x, y) + .002, 'goat' if i < 3 else 'sheep', .042, i * 1.9, i)
    for i in range(9): a = .55 + i * .19 + .22 * (rnd(i, 7) - .5); x, y, z = at(a, (.90, .62, .80, .94, .70, .88, .58, .92, .76)[i]); stone(m, x, y, z - .004, .022 + .02 * rnd(i, 2), .022 + .02 * rnd(i, 3), 'limecrag', i)
    # the terraces: olives, vines and barley on their shelves, and the way up
    climb(m, at(-1.95, .95), (*at(-1.84, .50)[:2], .315), 15, .085, 'honeysmall', .09)
    for i in range(18): x, y, z = at(-1.66 + (i % 9) * .15 + .07 * (i // 9), .775 - .062 * (i // 9)); m.tube([(x, y, z), (x, y, z + .035)], .005, 'timber', 3); clump(m, x, y, z + .045, .037, 'vine', i, .8, 6, 3)
    for i in range(4): x, y, z = at(-1.50 + i * .27, .602); tree3(m, x, y, z, .14, i) if i % 2 == 0 else clump(m, x, y, z + .03, .035, 'fig', i, .8, 6, 3)
    for i in range(10): x, y, z = at(-2.95 + (i % 5) * .17, .775 - .062 * (i // 5)); clump(m, x, y, z + .04, .038, 'vine', i + 20, .8, 6, 3)
    for i in range(8): x, y, z = at(-2.95 + i * .30, .535 + .012); m.hill(x, y, .022, .022, 'limecrag', i, seg=6, rows=2, z=z - .004) if i != 3 else None
    # the threshing yard, on its own round shelf
    X, Y = .58, -.54; m.hill(X, Y, .36, .09, 'tell', 4, seg=22, rows=4, rough=.2, flat=.55, z=-.008); terrace(m, oval(.235, .20, 20, 0, X, Y, .05, 2), .0, .115, 'dust'); m.lathe(X, Y, .117, [(.155, 0), (.15, .012), (.06, .017), (0, .016)], 20, 'goldthatch', k=.25, plan=lambda a: 1 + .05 * sin(a * 5))
    for i in range(15): a = i * 2 * pi / 15 + .2; m.box(X + cos(a) * .20, Y + sin(a) * .168, .115, .04, .024, .018 + .008 * rnd(i), 'limecrag', k=.2, turn=a + pi / 2, taper=.8)
    kine(m, X - .04, Y - .055, .13, 'ox', .058, .15, 0, None, False); kine(m, X - .03, Y - .005, .13, 'ox', .058, .15, 1, None, False); m.box(X + .03, Y - .03, .185, .012, .10, .008, 'timber', turn=.15); m.box(X - .145, Y - .05, .132, .08, .05, .008, 'timber', turn=.15); person(m, X - .145, Y - .05, .14, 2, .078, 1.7, 'staff')
    m.lathe(X + .08, Y + .07, .13, [(.05, 0), (.03, .03), (0, .046)], 9, 'grain', k=.2); person(m, X + .13, Y + .0, .13, 4, .078, -1.2, 'staff')
    for i in range(5): sheaf(m, X - .15 + i * .035, Y + .125 + .01 * (i % 2), .12, .075, .12 * (i % 3 - 1), i)
    # goats on the left slope, with their herd
    for i in range(7): x, y, z = at(-2.62 + i * .105, [.86, .91, .85, .90, .86, .92, .87][i]); kine(m, x, y, z, 'goat', .046, i * 2.2, i)
    x, y, z = at(-2.74, .88); person(m, x, y, z, 5, .08, .8, 'staff')
    for i, (x, y, r) in enumerate(((.92, .0, .06), (-.90, .10, .06), (-.22, -.80, .05), (.30, -.70, .045), (.86, .42, .05), (-.72, .58, .06), (.34, .76, .05))): scrub(m, x, y, Z(x, y), r, i)
    for i, (x, y) in enumerate(((-.44, -.72), (.12, -.80), (.96, .22), (-.94, .36))): rocks(m, x, y, Z(x, y), .06, 3, 'limecrag', i)
    return m, 1024

# ---------- 2 ----------
def hazor():
    """Hazor, the great city of the Canaanites: a mudbrick palace on a foot of black basalt, two huge column bases in its porch, a hall of standing pillars, and the town packed round them"""
    m = Fine('hazor'); m.smooth = 75; m.leaves = 9; m.seg = 5; T = .20
    top = [(-.94, .02), (-.90, -.26), (-.66, -.46), (-.34, -.55), (.02, -.56), (.34, -.53), (.62, -.42), (.82, -.24), (.98, -.02), (1.0, .17), (.84, .28), (.56, .36), (.26, .46), (-.08, .56), (-.46, .57), (-.78, .42), (-.92, .22)]
    W = inset(top, .035); S = tell(m, top, T, .24, 'tell', 'court', seed=9, n=72, rows=6, steep=1.5)
    n = len(W); G = (.46, -.452); mid = lambda i: ((W[i][0] + W[(i + 1) % n][0]) / 2, (W[i][1] + W[(i + 1) % n][1]) / 2); skip = [i for i in range(n) if math.hypot(mid(i)[0] - G[0], mid(i)[1] - G[1]) < .10]; gt = math.atan2(W[(skip[0] + 1) % n][1] - W[skip[0]][1], W[(skip[0] + 1) % n][0] - W[skip[0]][0])
    wall(m, W, T, .10, .055, 'basalt', 'mudwarm', towers=[i for i in range(0, n, 2) if i not in skip and (i - 1) not in skip], tw=.12, gap=skip, step=.105)
    with m.at(G[0], G[1], 0, gt): gate6(m, 0, .09, T, .30, .22, .13, 0, 'honey', 'mudwarm', .14); R = [(-.07, -.06, T), (.07, -.06, T), (.13, -.40, .0), (-.06, -.40, .0)]; m.face([R[3], R[2], R[1], R[0]], 'pave', k=.25); m.face([R[0], (R[0][0] - .08, -.03, .02), R[3]], 'terrace', k=.3); m.face([R[1], R[2], (R[1][0] + .08, -.03, .02)], 'terrace', k=.3)
    # ---- the palace: orthostats of black basalt under mudbrick, timber laid between them
    px, py = -.34, .02; q = .86; C = m.at(px * (1 - q), (py + .1) * (1 - q), T * (1 - q), 0, q); C.__enter__()
    def block(x, y, w, d, h, roof='roof', k=.3): m.box(x, y, T, w * 1.03, d * 1.03, .056, 'basaltcut', k=.28); m.box(x, y, T + .055, w * 1.01, d * 1.01, .011, 'timber', k=.2); m.box(x, y, T + .065, w, d, h - .065, 'mudred', roof, k=.5); m.box(x, y, T + h * .72, w * 1.008, d * 1.008, .009, 'timber', k=.2)
    def rim2(x, y, w, d, h):
        with m.at(x, y, T): parapet(m, w * 1.02, d * 1.02, h - .002, 'mudred', .018, .028)
    m.box(px, py - .05, T, .74, .66, .012, 'pave', k=.3)
    block(px, py + .16, .36, .20, .25); rim2(px, py + .16, .36, .20, .25)  # the throne hall
    for s in (-1, 1): block(px + s * .255, py + .11, .15, .34, .17); rim2(px + s * .255, py + .11, .15, .34, .17); block(px + s * .145, py + .01, .065, .11, .20); crown(m, px + s * .145, py + .01, T + .20, .065, .11, 'mudred', .035, .022, .014)
    block(px, py + .29, .66, .07, .15)
    m.box(px, py - .005, T + .01, .225, .15, .018, 'honeybig', k=.3); [m.box(px, py - .088 - i * .018, T + .01, .26, .02, .013 - i * .005, 'honeybig', k=.3) for i in range(2)]  # the porch and its steps
    m.box(px, py + .058, T + .028, .07, .012, .10, DARK, k=.1); m.box(px, py + .054, T + .128, .10, .018, .014, 'timber', k=.1)
    for s in (-1, 1):
        x, y = px + s * .062, py - .038; m.lathe(x, y, T + .026, [(.036, 0), (.040, .012), (.038, .026), (.031, .034), (.030, .038), (0, .038)], 16, 'basaltcut', k=.3); m.lathe(x, y, T + .062, [(.019, 0), (.0175, .12), (.024, .135), (.024, .145), (0, .145)], 10, 'timber', k=.2)
    m.box(px, py - .038, T + .206, .215, .036, .022, 'timber', 'timberpale', k=.2)
    for i in range(7): m.box(px - .09 + i * .03, py + .005, T + .212, .010, .10, .012, 'timberpale', k=.2)  # porch beams left open, to show the bases
    for s in (-1, 1): m.box(px + s * .355, py - .20, T, .024, .30, .03, 'basaltcut', k=.25); m.box(px + s * .355, py - .20, T + .03, .022, .30, .05, 'mudred', 'mudwarm', k=.25); m.box(px + s * .225, py - .355, T, .28, .024, .03, 'basaltcut', k=.25); m.box(px + s * .225, py - .355, T + .03, .28, .022, .05, 'mudred', 'mudwarm', k=.25); tower(m, px + s * .078, py - .355, T, .06, .06, .13, 'basaltcut', 'mudred')
    for i in range(7): person(m, [px - .03, px + .05, px - .18, px + .18, px - .22, px + .24, px + .01, px + .12][i], [py - .15, py - .19, py - .22, py - .14, py - .27, py - .27, py - .31, py - .24][i], T + .012, i, .062, i * 1.1, 'jar' if i in (2, 5) else 'staff' if i in (0, 1) else None)
    shade(m, px - .27, py - .20, T + .012, .13, .12, .07, 'purple'); shade(m, px + .28, py - .17, T + .012, .10, .10, .065, 'blue'); [pot(m, px + .25 + i * .03, py - .15, T + .012, .045, 'clay', 6) for i in range(3)]; [palm2(m, px + s * .165, py - .105, T + .01, .18, i + 4, 9) for i, s in enumerate((-1, 1))]
    # the palace from behind: buttressed walls, high slits, a kitchen door; and the life of its roofs
    yb = py + .29 + .0362
    for i in range(6): m.box(px - .30 + i * .12, yb + .006, T, .026, .018, .142, 'mudred', k=.5) if i not in (2, 3) else None
    for i in (-.24, -.12, .12, .24): opening(m, px + i, yb - .0005, T + .092, .022, .026, pi)
    opening(m, px + .02, yb - .0005, T + .012, .046, .072, pi, False); m.box(px + .02, yb + .022, T, .075, .04, .011, 'honeybig', k=.3)
    for s in (-1, 1):
        for i in range(4): m.box(px + s * .333, py - .03 + i * .092, T, .016, .024, .150, 'mudred', k=.5)
        for i in range(3): opening(m, px + s * .3315, py + .016 + i * .092, T + .105, .022, .028, s * pi / 2)
        for i in range(2): opening(m, px + s * .1815, py + .10 + i * .09, T + .196, .024, .026, s * pi / 2)
    for i in range(4): opening(m, px - .12 + i * .08, py + .2605, T + .192, .024, .028, pi)
    m.box(px + .10, py + .19, T + .25, .09, .08, .055, 'mudwarm', 'roof', k=.3); opening(m, px + .055, py + .19, T + .251, .026, .042, -pi / 2, False); shade(m, px - .08, py + .15, T + .25, .11, .08, .055, 'ochre'); person(m, px - .01, py + .12, T + .25, 1, .06, .4); ladder(m, (px - .23, py + .245, T + .172), (px - .185, py + .235, T + .262), .026, 5)
    for s, c in ((-1, 'barley'), (1, 'figs')): m.box(px + s * .255, py + .09, T + .171, .08, .11, .006, c, k=.2); [pot(m, px + s * .225 + i * .028, py + .20, T + .171, .042, ['clay', 'claypale'][i % 2], 6) for i in range(3)]
    person(m, px + .29, py + .03, T + .171, 4, .06, 2.0); [pot(m, px - .29 + i * .03, py + .29, T + .151, .036, 'claypale', 5) for i in range(4)]
    C.__exit__()
    # ---- the pillared storehouse: two rows of standing stones, its roof left off
    with m.at(.45, .17, T, -.20):
        L, D = .58, .22; m.box(0, 0, 0, L, D, .012, 'dust', k=.3)
        for s in (-1, 1): m.box(0, s * (D / 2), 0, L + .03, .032, .07 if s > 0 else .034, 'field', 'honeysmall', k=.25); m.box(s * (L / 2), 0, 0, .032, D - .03, .06, 'field', 'honeysmall', k=.25)
        for s in (-1, 1):
            for i in range(9): m.box(-L / 2 + .05 + i * (L - .1) / 8, s * .042, .01, .022, .022, .088 + .01 * rnd(i, s + 3), 'marble', k=.2, taper=.88, turn=(rnd(i, s) - .5) * .3)
        for i in range(9): pot(m, -L / 2 + .06 + i * .057, .085, .012, .045, ['clay', 'claypale', 'clay'][i % 3], 5)
        for i in range(4): m.lathe(-.20 + i * .13, -.078, .012, [(.02, 0), (.024, .015), (.012, .03), (0, .032)], 7, ['grain', 'linen'][i % 2], k=.1)
        person(m, .05, .0, .012, 1, .06, 1.4, 'jar'); person(m, -.12, .005, .012, 3, .06, 4)
    # ---- the town
    keep = [(.60, -.10, .035)]; well(m, .60, -.10, T, .025); person(m, .55, -.11, T, 0, .06); kine(m, .55, -.05, T, 'donkey', .040, .4, 0, 'clay', False)
    with m.at(0, 0, 0): solid = [quad(px, py - .03, .65, .63), quad(G[0] - sin(gt) * .09, G[1] + cos(gt) * .09, .34, .36, gt), quad(.45, .17, .66, .29, -.20)]
    k = town(m, inset(W, .034), T, .082, .008, 8, (.055, .095), ('mudwash', 'mudpale', 'mudwarm', 'lime', 'mudwash', 'mudwarm'), .05, keep, .3, 'basalt', 60, solid); print('hazor houses', k)
    # ---- the foot of the mound
    for i, (x, y) in enumerate(((-1.06, .18), (-.90, .58), (-.16, .76), (.62, .58), (1.14, .22), (.98, -.38), (-1.02, -.42))): tree3(m, x, y, .005, .15, i, 'olive' if i % 3 else 'almond')
    # round the back: a postern, the path up to it, the flock on the slope and the scrub
    bx, by = postern(m, W, T, .05, .54); uu = min(range(200), key=lambda i: math.hypot(S(i / 200, 1)[0] - bx, S(i / 200, 1)[1] - by)) / 200; trail(m, S, uu - .07, uu, .0, .96, .007, 'dust', 12, .03)
    for i, (du, v, l) in enumerate(((-.045, .35, 'jar'), (-.005, .80, None))): person(m, *on(S, uu + du + .03 * sin(pi * v), v, .006), i + 1, .06, [-1.0, 2.6][i], l)
    for i in range(7): kine(m, *on(S, uu + .05 + .019 * i + .006 * rnd(i), .20 + .45 * rnd(i, 2), .002), ['sheep', 'goat', 'sheep'][i % 3], .032, i * 2.1, i)
    person(m, *on(S, uu + .20, .5, .002), 3, .06, 2.5, 'staff')
    for i in range(11): u = (i + .3 * rnd(i)) / 11; (abs(u - uu + .03) > .05 and not (.70 < u < .82)) and (clump(m, *on(S, u, .12 + .5 * rnd(i, 4), .004), .024 + .014 * rnd(i, 5), ['olive', 'oak', 'fig'][i % 3], i, .7, 5, 3, leaves=8) if i % 3 else stone(m, *on(S, u, .1 + .3 * rnd(i, 4), -.004), .026, .022, 'basalt', i))
    for i, (x, y) in enumerate(((-.52, .76), (.36, .73))): tree3(m, x, y, .0, .12 + .02 * (i % 2), i + 3)
    # kitchens and washing in the open corners of the town
    oven(m, .70, -.20, T, .020); washing(m, (.56, -.19), (.66, -.23), T, .055, ('linen', 'blue', 'red'), 3); logs(m, .76, -.12, T, .05, .007, .4)
    for i in range(3): person(m, [.50, .53, .58][i], [-.58, -.68, -.80][i], [T * .78, T * .46, .03][i], i + 2, .06, i * 2, 'jar' if i == 1 else None)
    kine(m, .60, -.72, T * .3, 'donkey', .042, 1.9, 1, 'claypale', False)
    return m, 1536

# ---------- 3 ----------
def dan():
    """The gate of Dan about 1750 BC: three mudbrick arches one behind another between two towers, set in an earth rampart, with a stone stair down, by the spring and its great trees"""
    m = Fine('dan'); m.smooth = 75; m.leaves = 10; m.seg = 5; F = .15; gx = -.14; sx, sy = .66, -.60; ry = .16
    def h(x, y):
        d = abs(x - gx); r = .36 * smooth(-.50, -.02, y - ry + .16) * (1 - smooth(.10, .58, y - ry + .0)) + .03; r *= 1 - .12 * abs(x); g = .03 + (F - .045) * smooth(-.62, -.14, y); g -= (g - .05) * smooth(.45, .85, y); g = min(g, .004 + .02 * smooth(-.62, -.72, y)) if d < .15 and y < -.17 else g; s = smooth(.27, .40, d); z = g * (1 - s) + r * s + .016 * noise3(x * 5, y * 5, 0, 2) * s
        w = 1 - smooth(.13, .27, math.hypot(x - sx, (y - sy) * 1.25)); return z * (1 - w) + .004 * w
    Z = land(m, rim_of(1.04, .90, .86, .06, 5), h, lambda x, y, z, s: 'tell' if z > .07 or s > .5 else 'turf', 68, 15, k=.55)
    # ---- the gate
    with m.at(gx, 0, F):
        H = .34; ys = (-.14, .11, .36); m.box(0, .11, -.03, .24, .62, .032, 'pave', k=.25)
        for s in (-1, 1):
            m.box(s * .215, .13, -.10, .20, .56, H - .02 + .08, 'mudbrick', 'roof', k=.36); m.box(s * .215, .13, -.10, .212, .572, .135, 'fieldbig', k=.3)  # the thick side walls with their rooms
            with m.at(s * .215, .13, H - .042): parapet(m, .20, .56, 0, 'mudbrick', .02, .03)
            m.box(s * .215, -.13, -.12, .222, .17, .165, 'fieldbig', k=.3); m.box(s * .215, -.13, .03, .208, .156, H + .02, 'mudbrick', 'roof', k=.36, taper=.97); crown(m, s * .215, -.13, H + .048, .202, .152, 'mudbrick', .052, .034, .02)
            m.box(s * .215, -.13, H * .78, .213, .161, .012, 'timber', k=.2); m.box(s * .215, -.212, H * .50, .022, .012, .045, DARK, k=.1); m.box(s * .215, .36, .03, .205, .11, H + .01, 'mudbrick', 'roof', k=.36); crown(m, s * .215, .36, H + .038, .20, .105, 'mudbrick', .052, .03, .018)
            for y in (-.015, .235): m.box(s * .114, y, .0, .008, .09, .15, DARK, k=.1)
        for i, y in enumerate(ys):
            hh = H - .035 if i == 0 else .235; A = rarch(.138, .115, 10); O = rarch(.198, .115, 10); I = rarch(.140, .115, 10)
            with m.at(0, y - .03, 0): m.slab(rect(-.118, 0, .118, hh), [A], .062, 'lime' if i else 'mudbrick', k=.36, jamb='mudpale')
            with m.at(0, y - .0385, 0):
                for a in range(len(O) - 1): m.face([(O[a][0], 0, O[a][1]), (I[a][0], 0, I[a][1]), (I[a + 1][0], 0, I[a + 1][1]), (O[a + 1][0], 0, O[a + 1][1])], 'mudred' if (a % 2) else 'mudwarm', k=.2); m.face([(O[a][0], .009, O[a][1]), (O[a][0], 0, O[a][1]), (O[a + 1][0], 0, O[a + 1][1]), (O[a + 1][0], .009, O[a + 1][1])], 'mudwarm', k=.2)
            m.box(0, y + .001, hh - .001, .234, .066, .014, 'mudwarm', k=.3); i == 0 and merlons(m, -.11, .11, y - .022, hh + .012, 4, .032, .03, .018, 'mudbrick')
    # ---- the stair of basalt, with its two low walls
    stair(m, gx, -.62, .0, .235, .445, F, 13, 'basaltcut')
    for s in (-1, 1): [m.box(gx + s * .138, -.60 + i * .075, -.01, .042, .077, .055 + F * (i + .7) / 6 + .012 * (i % 2), 'fieldbig', 'terrace', k=.3) for i in range(6)]
    strip(m, (gx, -.61, .045), (gx + .02, -.78, .034), .12, .15, 'pave')
    # ---- the spring
    m.water(oval(.185, .145, 18, 0, sx, sy, .14, 4), .022, 'spring'); m.water([(sx + .05, sy - .10), (sx + .10, sy - .17), (sx + .15, sy - .19), (sx + .15, sy - .05)], .021, 'spring')
    for i in range(13): a = i * 2 * pi / 13; (abs(a - 5.2) > .35) and m.hill(sx + cos(a) * .195, sy + sin(a) * .155, .034 + .022 * rnd(i), .03 + .035 * rnd(i, 2), 'limecrag', i, seg=7, rows=3, rough=.5, z=-.0)
    rushes(m, sx - .14, sy + .10, .01, .10, 12, 2, .06); rushes(m, sx + .17, sy - .12, .01, .09, 10, 5, .05)
    for i, (x, y, k) in enumerate(((.90, -.36, .56), (.56, -.33, .46), (.96, -.72, .42), (-.84, -.48, .50), (-.62, .60, .46), (.66, .56, .5))): bigoak(m, x, y, Z(x, y) - .01, k * .94, i + 2, 9, .41, ('fig', 'vine', 'leaf') if i % 2 else ('vine', 'fig', 'fig'))
    # ---- the town inside, people at the gate
    for i, (x, y, t) in enumerate(((-.40, .62, .1), (-.16, .66, -.05), (.08, .64, -.1), (.31, .60, -.2))): cot(m, x, y, max(.02, Z(x, y) - .02), .20 - .02 * (i % 2), .15, .13 + .02 * (i % 3), ['mudpale', 'mudwarm', 'mudwash'][i % 3], t + pi * (i in (1, 2)), i + 3, upper=i in (0, 3))
    # the town's side of the gate: a paved way through, ovens, washing, a ladder to the wall top, and the people of the street
    gz = lambda x, y: max(.008, Z(x, y)); stair(m, gx, .415, .07, .20, .05, .058, 2, 'pave', 0) if 0 else m.box(gx, .445, .05, .20, .07, .088, 'pave', k=.3); footpath(m, lambda x, y: gz(x, y) + .004, [(gx, .46), (gx + .01, .54), (gx + .035, .62), (gx + .05, .72), (gx + .04, .84)], .050, 'pave')
    oven(m, .11, .775, gz(.11, .775), .034); logs(m, -.52, .70, gz(-.52, .70), .09, .012, .5); washing(m, (-.30, .745), (-.10, .775), gz(-.2, .76), .10, ('linen', 'red', 'blue', 'linen'), 1)
    ladder(m, (gx + .215, .475, gz(gx + .2, .48)), (gx + .215, .425, F + .335), .035, 9); ladder(m, (gx - .215, .225, F + .315), (gx - .215, .315, F + .395), .03, 4)
    for i, (x, y, c, l, t) in enumerate(((gx + .04, .56, 0, 'jar', 2.9), (gx - .03, .63, 3, None, .3), (.05, .775, 1, None, -1.2), (-.33, .78, 2, None, 2.0), (.22, .74, 5, 'staff', 2.6))): person(m, x, y, gz(x, y) + .008, c, .075, t, l)
    kine(m, gx + .09, .66, gz(gx + .09, .66), 'donkey', .060, 1.8, 1, 'claypale', False); [pot(m, .16 + i * .034, .71, gz(.18, .71), .05, ['clay', 'claypale'][i % 2], 7) for i in range(3)]
    # on the roofs of the gate: the watch, a shade, stores
    with m.at(gx, 0, F): cloth(m, .215, .10, .298, .12, .15, .085, 'red'); cloth(m, -.215, .14, .298, .11, .12, .08, 'linen'); person(m, -.20, .0, .298, 2, .072, .2, 'staff'); person(m, .20, -.14, .378, 4, .072, .3, 'staff'); person(m, -.22, -.14, .378, 4, .072, -.3, 'staff'); [pot(m, -.26 + i * .03, .27, .298, .045, ['clay', 'claypale'][i % 2], 6) for i in range(3)]; [pot(m, .18 + i * .035, .24, .298, .045, 'clay', 6) for i in range(2)]
    # the sides of the gate: small high windows, beam ends where the upper floors rest, and worn plaster low down
    with m.at(gx, 0, F):
        for s in (-1, 1):
            for y in (.03, .15, .27): opening(m, s * .3155, y, .17, .024, .036, s * pi / 2)
            for i in range(7): m.box(s * .322, -.02 + i * .052, .232, .016, .012, .012, 'timber', k=.1)
    # the earth rampart: a path along its crest, goats, thorn and stone
    footpath(m, Z, [(gx + .35, .17), (.34, .20), (.50, .18), (.66, .22), (.78, .33)], .024); footpath(m, Z, [(gx - .35, .19), (-.58, .23), (-.70, .19), (-.86, .24)], .024)
    person(m, .42, .205, Z(.42, .205) + .008, 4, .075, -.4, 'staff'); [kine(m, x, y, Z(x, y), 'goat', .044, i * 2.3, i) for i, (x, y) in enumerate(((-.72, .24), (-.64, .33), (-.78, .36), (.52, .34), (.62, .40)))]
    for i in range(12): x = -.9 + 1.75 * rnd(i, 7); y = [-.08, .40][i % 2] + .14 * rnd(i, 8); abs(x - gx) > .38 and stone(m, x, y, Z(x, y) - .006, .020 + .018 * rnd(i, 3), .018 + .018 * rnd(i, 4), 'limecrag', i)
    sz = lambda y: F * min(1, max(0, (y + .62) / .445)) + .008
    for i, (x, y, c, l, t) in enumerate(((gx - .05, -.30, 0, None, .2), (gx + .05, -.44, 2, 'jar', 3.0), (gx - .06, -.52, 3, 'staff', .4), (gx, -.10, 1, 'staff', 0), (gx + .02, .10, 5, None, 1), (gx - .07, -.215, 4, 'staff', 0), (gx + .075, -.215, 4, 'staff', 0))): person(m, x, y, sz(y), c, .075, t, l)
    kine(m, gx + .08, -.72, .045, 'donkey', .058, 2.0, 0, 'claypale', False); person(m, gx + .01, -.76, .04, 6, .075, 1.6); kine(m, gx - .10, -.74, .045, 'donkey', .058, 1.2, 1, 'ochre', False)
    person(m, sx - .18, sy - .05, .03, 0, .075, 1.3, 'jar'); person(m, sx - .24, sy + .04, .035, 1, .075, 2.0); [kine(m, .20 + .075 * i, -.72 + .05 * (i % 2), .03, 'sheep', .040, .3 + i * 1.7, i) for i in range(5)]
    for i, (x, y) in enumerate(((-.60, -.36), (-.42, -.52), (.34, -.40), (-.92, .12), (.96, .22), (.10, .86))): scrub(m, x, y, Z(x, y), .05, i)
    for i, (x, y) in enumerate(((-.52, -.64), (.24, -.50), (-.76, -.12))): rocks(m, x, y, Z(x, y), .05, 3, 'limecrag', i)
    return m, 1024

# ---------- 4 ----------
def acco():
    """Acco: a walled harbour town on its point of land, with a stone quay, a breakwater and round-bellied merchant ships"""
    m = Fine('acco'); m.smooth = 75; m.leaves = 9; m.seg = 5; T = .085
    land(m, rim_of(1.10, .90, .40, .05, 7), lambda x, y: .016, 'sea', 52, 3, .06, -.05, .7, .93)
    coast = [(-.94, .30), (-.92, .02), (-.80, -.24), (-.62, -.46), (-.38, -.60), (-.16, -.62), (-.03, -.52), (.02, -.34), (.05, -.16), (.16, -.07), (.40, -.04), (.66, -.04), (.90, .04), (.96, .30), (.84, .58), (.50, .76), (.06, .82), (-.42, .76), (-.78, .58)]
    top = inset(coast, .05); S = tell(m, top, T, .085, lambda x, y, z, f: 'tell' if y > .30 + .09 * noise3(x * 4, y * 4, 0, 2) else 'kurkar', 'court', seed=3, n=64, rows=4, steep=1.2, rough=.09)  # rock on the sea side, green bank to landward; shallows(m, coast, -.02, .085, .0178, 'pool', 1, 3, .30); shallows(m, coast, -.01, .030, .0192, '#b5dbd3', 2, 3, .28)
    for i in range(28): a, b = coast[i // 2 % 19], coast[(i // 2 + 1) % 19]; t = .25 + .5 * (i % 2); x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; (i // 2 in (0, 1, 2, 3, 4, 5, 12)) and stone(m, x + (rnd(i) - .5) * .06, y - .03 * rnd(i, 2), .006, .030 + .026 * rnd(i, 4), .026 + .024 * rnd(i, 3), 'kurkar', i, 5)
    # the town wall, with a sea gate on the quay
    W = [(-.82, .28), (-.80, .03), (-.69, -.20), (-.52, -.38), (-.33, -.49), (-.17, -.49), (-.10, -.34), (-.07, -.14), (.03, .04), (.26, .09), (.52, .09), (.74, .14), (.78, .34), (.66, .52), (.38, .65), (.02, .70), (-.40, .65), (-.68, .50)]
    wall(m, W, T, .12, .05, 'honey', 'lime', towers=(0, 2, 5, 8, 11, 13, 15, 17), tw=.115, th=1.5, step=.108)
    with m.at(.39, .062, T): m.slab(rect(-.07, 0, .07, .17), [rarch(.07, .06)], .06, 'honeybig', k=.3, back=DARK); merlons(m, -.07, .07, .012, .169, 4, .02, .026, .02, 'honey'); [tower(m, s * .105, .02, 0, .085, .10, .20, 'honey', 'lime') for s in (-1, 1)]
    # the quay, paved, and the two arms of the harbour
    quay(m, (.10, -.12), (.86, -.05), .0, .12, T + .004, 'honeybig'); quay(m, (.03, -.50), (.075, -.16), .0, .10, T + .002, 'honeybig')
    for i in range(5): m.box(.16 + i * .15, -.172 + i * .0138, .01, .022, .02, .10, 'timber', k=.1)
    bw = [(-.02, -.55), (.10, -.69), (.28, -.755), (.47, -.735)]; mole(m, bw, .060, .062, 'honeybig', .0, 2, .16, 18, .25); mole(m, [(.90, -.02), (.96, -.20), (.92, -.38)], .055, .060, 'honeybig', .0, 4, .16, 9, .25)
    for i in range(16): u = i / 15; p = bw[min(2, int(u * 3))]; q = bw[min(2, int(u * 3)) + 1]; t = u * 3 - min(2, int(u * 3)); stone(m, p[0] + (q[0] - p[0]) * t + .03 * (rnd(i) - .5), p[1] + (q[1] - p[1]) * t - .065 - .015 * rnd(i, 2), .004, .024 + .014 * rnd(i, 3), .030, 'kurkar', i, 5)
    tower(m, .475, -.73, .01, .10, .10, .19, 'honeybig', 'lime'); m.lathe(.475, -.73, .20, [(.02, 0), (.028, .02), (.02, .022), (0, .02)], 8, 'bronze', k=.1); m.lathe(.475, -.73, .218, [(.016, 0), (.012, .02), (0, .045)], 6, '#f2a33a')
    # ships
    trader(m, .38, -.45, .010, .40, -2.05, 'red'); trader(m, .66, -.225, .010, .36, .10, 'ochre', False); trader(m, .17, -.34, .010, .30, 1.47, 'blue', False, False); trader(m, .73, -.50, .010, .38, -2.1, 'ochre', True, True, False)
    for i, (x, y, t) in enumerate(((.56, -.52, 1.0), (-.46, -.735, .15))):
        with m.at(x, y, .012, t, .15): ends(m, ship(m, 1, .17, .16, side=('timber', 'timberpale', 'timber'), n=8, w=2), 8)
    # life on the quay
    for i in range(9): pot(m, .22 + (i % 5) * .036 + (.3 if i > 4 else 0), -.065 + (i % 2) * .028 + (.022 if i > 4 else 0), T + .004, .045, ['clay', 'claypale', 'clay'][i % 3], 5)
    for i in range(5): m.box(.76 + (i % 3) * .03, -.03 + .03 * (i // 3), T + .004, .026, .024, .022, 'timberpale', k=.1, turn=i)
    for i, (x, y, l) in enumerate(((.30, -.13, 'jar'), (.44, -.03, None), (.50, -.10, None), (.66, -.09, 'jar'), (.045, -.28, 'jar'), (.06, -.40, None), (.18, -.08, 'staff'), (.84, -.07, None))): person(m, x, y, T + .004, i, .07, i * 1.3, l)
    shade(m, .71, .015, T + .002, .11, .07, .07, 'red'); shade(m, .17, .0, T + .002, .09, .06, .07, 'blue')
    # the landward side: a gate in the wall, the road out, gardens, and the flock coming home
    with m.at(-.215, .722, T, pi - .12): m.slab(rect(-.075, 0, .075, .17), [rarch(.07, .06)], .06, 'honeybig', k=.3, back='#4a3222'); merlons(m, -.075, .075, .012, .169, 4, .02, .026, .02, 'honey'); [tower(m, s * .112, .02, -.01, .085, .10, .20, 'honey', 'lime') for s in (-1, 1)]; m.box(0, -.02, -.012, .09, .05, .014, 'pave', k=.2)
    R = [(-.21, .70, T + .004), (-.212, .755, T * .9), (-.21, .80, T * .45), (-.24, .87, .012), (-.27, .94, .004)]; [m.face([(a + .045, b, z), (a - .045, b, z), (c - .05, d, w), (c + .05, d, w)][::-1], 'pave', k=.3) for (a, b, z), (c, d, w) in zip(R, R[1:])]
    person(m, -.20, .775, T * .68 + .006, 0, .07, 2.9, 'jar'); kine(m, -.235, .855, .030, 'donkey', .050, 1.4, 0, 'claypale', False); person(m, -.28, .90, .010, 3, .07, .4, 'staff')
    for i in range(5): a = i * .11; kine(m, .02 + a * .6, .80 + .05 * rnd(i) - .1 * a, .030, 'sheep' if i % 3 else 'goat', .036, 3.0 + rnd(i, 3), i)
    for i, (x, y, h) in enumerate(((-.50, .80, .17), (-.68, .72, .14), (.32, .84, .16), (.50, .80, .14), (.78, .62, .15))): tree3(m, x, y, .012, h, i, ['olive', 'fig', 'olive', 'almond'][i % 4])
    ug = near(S, -.21, .70)
    for i in range(9): u = ug - .30 + .5 * i / 9 + .02 * rnd(i, 8); v = .25 + .4 * rnd(i, 3); abs(u - ug) > .03 and clump(m, *on(S, u, v, .002), .022 + .012 * rnd(i), ['olive', 'oak', 'fig'][i % 3], i, .7, 5, 3, leaves=8)
    # the town: lime-washed, close built, one tall merchant's house
    cot(m, -.34, .18, T, .24, .20, .17, 'lime', .03, 5, 'honey', True); cot(m, -.06, .30, T, .19, .17, .15, 'mudpale', -.04, 8, 'honey', True); solid = [quad(-.34, .18, .28, .24), quad(-.06, .30, .23, .21)]
    k = town(m, inset(W, .034), T, .105, .010, 6, (.075, .125), ('lime', 'mudpale', 'lime', 'mudwash', 'rose', 'lime'), .04, [(-.28, -.16, .03), (.38, .20, .04)], .3, 'honey', 36, solid); print('acco houses', k)
    for i, (x, y) in enumerate(((-.28, -.16), (.38, .20))): palm2(m, x, y, T, .23, i + 2, 9)
    for i, (x, y) in enumerate(((.88, .36), (-.80, .46))): scrub(m, x, y, T - .01, .04, i)
    m.v = [(-x, y, z) for x, y, z in m.v]; m.f = [f[::-1] for f in m.f]; m.uv = [u[::-1] for u in m.uv]  # the other way round: the sea is to the west
    return m, 1024

# ---------- 5 ----------
def rockhouse(m, x, y, z, w, d, h, turn=0, seed=0, flat=False):  # dark basalt under a pale thatch
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h, 'basalt', 'timber', k=.3, taper=.98); dx = (rnd(seed) - .5) * w * .4; m.box(dx, -d / 2 - .002, 0, .042, .012, h * .66, '#17110e', k=.1); m.box(dx, -d / 2 - .006, h * .66, .062, .018, .012, 'timberpale', k=.1); m.box(dx + (w * .28 if dx < 0 else -w * .28), -d / 2, h * .5, .024, .008, .026, '#17110e', k=.1); opening(m, -dx, d / 2 - .001, 0 if seed % 2 else h * .42, .040 if seed % 2 else .026, h * .6 if seed % 2 else .028, pi, False, 'timberpale', '#17110e'); opening(m, w / 2 - .001, 0, h * .40, .026, .028, pi / 2, False, 'timberpale', '#17110e'); opening(m, -w / 2 + .001, 0, h * .40, .026, .028, -pi / 2, False, 'timberpale', '#17110e')
        if flat: parapet(m, w * .98, d * .98, h - .001, 'basalt', .016, .022); m.box(0, 0, h, w * .9, d * .9, .006, 'roofpale', k=.3); return
        r = d * .46; o = .026; S = lambda a, b, n: [tuple(a[i] + (b[i] - a[i]) * j / n for i in range(3)) for j in range(n + 1)]; W, D = w / 2 + o, d / 2 + o
        for s in (-1, 1):
            f = lambda u, v, s=s: ((u - .5) * 2 * W * (1 - .16 * v) * s, -s * D * (1 - v) , h - .02 + (r + .02) * (1 - (1 - v) ** 1.25) + .008 * noise3(u * 9, v * 5, s, seed)); m.mesh(f, 5, 3, ['goldthatch', 'thatch'][seed % 3 == 1], k=.35)
            m.face([(s * W, -s * D, h - .02), (s * W, s * D, h - .02), (s * W * .84, 0, h + r)], 'goldthatch', k=.35)
        m.face([(-W, D, h - .021), (W, D, h - .021), (W, -D, h - .021), (-W, -D, h - .021)], 'timber'); m.tube([(-W * .86, 0, h + r + .004), (W * .86, 0, h + r + .004)], .012, 'thatch', 5)
def skiff(m, x, y, z, L, turn=0, sailc=None, netted=True, seed=0):  # an open fishing boat, drawn at length 1 and shrunk
    with m.at(x, y, z, turn, L):
        ends(m, ship(m, 1, .17, .16, side=('timber', 'timberpale', '#c9a468'), n=8, w=3), 8)
        if sailc: m.tube([(0, 0, .03), (0, 0, .78)], .014, 'timber', 5); lightsail(m, .018, .28, .74, .56, sailc)
        for i in (-.24, .06, .28): m.box(i, 0, .125, .05, .27, .02, 'timberpale', k=.2)
        if netted: clump(m, -.10, 0, .13, .13, '#cdb98c', seed, .6, 7, 3); clump(m, -.16, .04, .15, .08, '#a9946a', seed + 1, .6, 6, 3)
        for s in (-1, 1): m.tube([(.10, s * .10, .17), (.02, s * .42, .04)], .012, 'timberpale', 3)
def kinneret():
    """A fishing harbour on the Sea of Galilee: two curved breakwaters of black basalt, boats and their nets, fish on the drying racks, and dark stone houses under thatch"""
    m = Fine('kinneret'); m.smooth = 75; m.leaves = 8; m.seg = 5; T = .07
    land(m, rim_of(1.04, .74, .30, .05, 4), lambda x, y: .016, 'spring', 52, 3, .0, -.20, .7, .93)
    coast = [(-1.0, .16), (-.94, -.08), (-.80, -.20), (-.60, -.16), (-.38, -.05), (-.14, .0), (.12, .01), (.36, -.04), (.58, -.14), (.78, -.20), (.95, -.08), (1.02, .16), (.94, .44), (.66, .64), (.26, .74), (-.20, .74), (-.64, .64), (-.92, .44)]
    S = tell(m, inset(coast, .11), T, .13, lambda x, y, z, f: 'tell' if y > .34 + .12 * noise3(x * 4, y * 4, 0, 2) else 'tellbare', 'court', seed=6, n=72, rows=4, steep=1.0, rough=.05); shallows(m, coast, -.05, .075, .0178, 'pool', 3, 3, .10); shallows(m, coast, -.06, .006, .0192, '#b5dbd3', 5, 3, .08)
    for i in range(30):  # a beach of black boulders
        k = i / 30 * 10.5; a, b = coast[int(k)], coast[int(k) + 1]; t = k % 1; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        if not (-.30 < x < .30): stone(m, x + .05 * (rnd(i) - .5), y + .05 * (rnd(i, 1) - .3), .006, .018 + .022 * rnd(i, 2), .016 + .022 * rnd(i, 3), 'basalt' if i % 3 else 'darkrock', i, 5)
    # the two arms, curving round to leave a narrow mouth
    def arm(pts, seed):
        mole(m, pts, .070, .066, 'basalt', .0, seed, .5, 24, .24); L = len(pts) - 1
        for i in range(28): u = i / 27 * L * .999; a, b = pts[int(u)], pts[int(u) + 1]; t = u % 1; s = 1 if i % 2 else -1; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); o = s * (.052 + .026 * rnd(i, 9)); stone(m, a[0] + dx * t + dy / l * o, a[1] + dy * t - dx / l * o, .002, .032 + .018 * rnd(i, seed), .032 + .034 * rnd(i, seed + 1), 'darkrock' if i % 3 == 0 else 'basalt', i, 5)
    A = [(-.66 + .60 * (1 - cos(t * 1.55)) - .04 * t, -.14 - .62 * sin(t * 1.5)) for t in [i / 8 for i in range(9)]]; C = [(.70 - .40 * (1 - cos(t * 1.5)), -.16 - .48 * sin(t * 1.5)) for t in [i / 8 for i in range(9)]]
    arm(A, 1); arm(C, 5); ax, ay = A[-1]; m.lathe(ax, ay, .06, [(.045, 0), (.038, .05), (.044, .052), (.044, .062), (0, .06)], 9, 'basaltcut', k=.2); m.lathe(ax, ay, .121, [(.02, 0), (.014, .02), (0, .045)], 6, '#f2a33a')
    # boats: in the basin, at the jetty, drawn up on the shore
    m.box(-.02, -.10, .045, .07, .26, .016, 'timberpale', k=.3); [m.tube([(-.02 + s * .03, -.21 + i * .07, .0), (-.02 + s * .03, -.21 + i * .07, .085)], .008, 'timber', 5) for i in range(4) for s in (-1, 1)]
    skiff(m, -.17, -.20, .010, .25, 1.45, None, True, 1); skiff(m, .13, -.19, .010, .25, 1.75, None, True, 2); skiff(m, .10, -.44, .010, .30, -2.2, 'linen', False, 3); skiff(m, -.36, -.30, .010, .24, .5, None, True, 4); skiff(m, .44, -.33, .010, .23, 1.0, None, True, 5); skiff(m, .15, -.74, .010, .27, -2.0, 'ochre', True, 6)
    skiff(m, .29, .07, .045, .23, 1.35, None, False, 7)
    for s, (x, y) in enumerate(((-.17, -.20), (-.36, -.30), (.13, -.19))): person(m, x + .03 * (s - 1), y + .02, .035, s, .08, s * 2)
    # nets and fish on their racks
    for i, (x, y, t) in enumerate(((-.36, .09, .15), (-.12, .11, .0), (.52, .03, -.25))):
        with m.at(x, y, T - .003, t):
            for s in (-1, 1): m.tube([(s * .10, 0, -.01), (s * .10, 0, .125)], .0055, 'timber', 4)
            m.tube([(-.115, 0, .12), (.115, 0, .12)], .005, 'timber', 4); net(m, (-.095, 0, .118), (.095, 0, .118), (.10, -.075, .008), (-.10, -.075, .008), 7, 4, ['#e6d6ac', '#c9a06a', '#9db7a8'][i], .012, .0024)
    for r in range(3):
        with m.at(-.66 + r * .0, .04 + r * .055, T - .003, .12):
            for s in (-1, 1): m.tube([(s * .10, 0, -.01), (s * .10, 0, .085 + r * .01)], .005, 'timber', 4)
            m.tube([(-.11, 0, .08 + r * .01), (.11, 0, .08 + r * .01)], .004, 'timber', 4)
            for i in range(9): x = -.088 + i * .022; z = .078 + r * .01; m.both([(x, 0, z), (x + .008, -.003, z - .02), (x, 0, z - .042), (x - .008, .003, z - .02)], '#dfe6e6' if i % 3 else '#a9b9bd', .1)
    # the village
    for i, (x, y, w, d, h, t, fl) in enumerate(((-.64, .31, .22, .17, .12, .42, 0), (-.36, .28, .20, .16, .13, -.06, 0), (-.08, .36, .25, .17, .14, .10, 0), (.20, .29, .19, .16, .12, -.05, 1), (.47, .26, .23, .16, .125, -.24, 0), (.74, .19, .19, .15, .115, -.55, 0), (-.46, .54, .22, .16, .12, .1, 0), (-.18, .57, .21, .16, .12, 0, 1), (.10, .55, .23, .16, .13, -.04, 0), (.38, .49, .20, .16, .12, -.12, 0), (.64, .42, .22, .16, .11, -.28, 0))): rockhouse(m, x, y, T - .004, w, d, h, t, i, fl)
    # behind the houses: doors, ovens, washing, wood, a boat turned over for mending, a garden plot and the way up from the fields
    for i, (x, y, t) in enumerate(((-.43, .435, 0), (.02, .655, .0), (.44, .60, -.1))): washing(m, (x - .07, y), (x + .07, y - .01), T, .085, (('linen', 'blue', 'linen'), ('red', 'linen', 'ochre'), ('linen', 'blue', 'red'))[i], i) if i != 1 else None
    oven(m, .27, .60, T - .006, .030); logs(m, -.30, .655, T - .008, .09, .011, .2); [pot(m, -.02 + i * .036, .645, T - .004, .05, ['clay', 'claypale'][i % 2], 6) for i in range(3)]; person(m, .22, .635, T - .006, 1, .075, 2.2); person(m, -.38, .655, T - .006, 3, .075, .8)
    with m.at(-.63, .45, T + .045, .5, .22, 0, 0), m.at(0, 0, 0, 0, 1, pi): ship(m, 1, .17, .16, side=('timber', 'timberpale', '#c9a468'), n=8, w=3)
    for r in range(2): [clump(m, .60 + i * .042 + r * .012, .545 + r * .040 - i * .012, T - .004, .016, ['vine', 'fig', 'olive'][r], i + r * 5, .7, 5, 2, leaves=5) for i in range(5)]
    ub = near(S, .28, .7); trail(m, S, ub + .03, ub, .0, .98, .009, 'dust', 10, .02); person(m, *on(S, ub + .03, .40, .006), 0, .075, 2.9, 'jar')
    for i in range(5): kine(m, *on(S, ub + .07 + .022 * i, .25 + .4 * rnd(i, 3), .002), 'goat', .040, i * 2.2, i)
    for i in range(11): u = ub - .20 + .44 * i / 11; (abs(u - ub - .01) > .03) and (stone(m, *on(S, u, .15 + .3 * rnd(i, 2), -.004), .022 + .012 * rnd(i), .022, 'basalt', i, 5) if i % 2 else clump(m, *on(S, u, .2 + .4 * rnd(i, 2), .002), .026, ['olive', 'oak', 'fig'][i % 3], i, .7, 5, 3, leaves=8))
    for i in range(6): basket(m, -.24 + i * .042 + (.34 if i > 2 else 0), .20 - .01 * (i % 2), T, .019, '#c9d4d6')
    for i, (x, y, l) in enumerate(((-.26, .05, None), (-.03, .09, 'jar'), (.06, .16, None), (-.52, .10, None), (.40, .10, 'staff'), (-.48, .21, 'jar'), (.60, .09, None), (.30, .18, None), (-.02, -.08, 'jar'))): person(m, x, y, T if y > 0 else .06, i, .08, i * 1.7, l)
    for i, (x, y) in enumerate(((-.84, .22), (.90, .12), (-.76, .48), (.84, .36), (.24, .66), (-.32, .66))): palm2(m, x, y, T - .01, .26, i, 9) if i % 3 == 0 else tree3(m, x, y, T - .01, .19, i)
    rushes(m, -.86, -.20, .012, .11, 11, 1, .07); rushes(m, .84, -.22, .012, .11, 11, 4, .07)
    return m, 1024

# ---------- 6 ----------
def caves():
    """The caves of Carmel: a tall limestone cliff with three great mouths, people of the Stone Age at a fire below them, and scrub on the ledges"""
    m = Fine('caves'); m.smooth = 62; m.leaves = 8; K = 7
    top = lambda x: max(-.01, (.86 - .16 * (x + .25) ** 2) * (1 - abs(x) ** 3.4) ** .8 + .05 * noise3(x * 5, 1, 0, 3) * (1 - abs(x) ** 4) - .006)
    def Y(x, z):
        led = (z * 6.5 + .5 * noise3(x * 2, 0, 0, 5)) % 1; return .02 + .42 * abs(x) ** 2.6 + .15 * z + .035 * (led ** 3) + .11 * noise3(x * 2.3, z * 2.1, 0, 7) + .05 * noise3(x * 6, z * 5, 0, 2) + .02 * noise3(x * 15, z * 13, 0, 9) - .05 * math.exp(-((x - .2) / .09) ** 2) - .05 * math.exp(-((x + .29) / .07) ** 2)
    def mouth(x, w, spring, rise, seed, lean=0, n=14):
        r = w / 2; P = [(x - r, .035)] + [(x - r * cos(pi * i / n) + lean * sin(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, .035)]; k = lambda b: max(0, min(1, (b - .035) / .13)); return [(a + .03 * noise3(a * 9, b * 9, 0, seed) * k(b), b + .03 * noise3(a * 9, b * 9, 4, seed) * k(b)) for a, b in P]
    M = [mouth(-.02, .36, .17, .20, 1, .03), mouth(-.52, .21, .30, .17, 2, -.02), mouth(.46, .27, .11, .14, 3, .02)]
    N = 44; xs = [-1 + 2 * i / N for i in range(N + 1)]; out = [(x, top(x)) for x in xs]; out = [(-1, -.012)] + out[1:-1] + [(1, -.012)]; base = [(x, -.012) for x in xs[1:-1]][::-1]; O = out + base
    pts = [Vector(p) for p in O]; E = [(i, (i + 1) % len(O)) for i in range(len(O))]
    for c in M: b = len(pts); pts += [Vector(p) for p in c]; E += [(b + i, b + (i + 1) % len(c)) for i in range(len(c))]
    for j in range(17):
        for i in range(38):
            x = -1 + 2 * (i + .5 * (j % 2) + .3 * rnd(i, j)) / 38; z = .03 + j * .052 + .018 * rnd(i, j + 50)
            if z < top(x) - .025 and not any(inside(c, x, z) or min(math.hypot(x - p, z - q) for p, q in c) < .022 for c in M): pts.append(Vector((x, z)))
    V, _, T, *_ = delaunay_2d_cdt(pts, E, [], 0, 1e-5); loop = [(x, z) for x, z in O]
    for t in T:
        c = [(V[i].x, V[i].y) for i in t]; gx, gz = sum(p[0] for p in c) / 3, sum(p[1] for p in c) / 3
        if not inside(loop, gx, gz) or any(inside(q, gx, gz) for q in M): continue
        c = c if area(c) > 0 else c[::-1]; m.face([(x, Y(x, z), z) for x, z in c], 'limecrag', uv=[(x / .62, z / .62) for x, z in c])
    for q in M:  # the halls behind the mouths, going back into the dark
        q = q if area(q) > 0 else q[::-1]; cx = sum(p[0] for p in q) / len(q); R = []
        for d, s, mat in ((0, 1, 0), (.05, .95, 'limecrag'), (.13, .88, 'chalk'), (.24, .74, 'darkrock'), (.36, .5, '#1d1512')): R.append(([(cx + (x - cx) * s, Y(x, z) * (1 - min(1, d * 4)) + .12 * min(1, d * 4) + d * (1 if cx < .3 else .55), .035 + (z - .035) * s) for x, z in q], mat))
        for (a, _), (b, mat) in zip(R, R[1:]):
            for i in range(len(q)): j = (i + 1) % len(q); fl = a[i][2] < .05 and a[j][2] < .05; m.face([a[i], a[j], b[j], b[i]], ('tellbare' if mat in ('limecrag', 'chalk') else 'earth') if fl else mat, k=.45)
        for t in tessellate_polygon([[Vector((p[0], p[2], 0)) for p in R[-1][0]]]): a = [R[-1][0][i] for i in t]; a = a if area([(p[0], p[2]) for p in a]) > 0 else a[::-1]; m.face(a, '#120d0b')
    # the green back of the ridge
    def B(i, j): x = xs[i]; z = top(x); y0 = Y(x, z); s = j / K; bk = .46 + .30 * (1 - abs(x) ** 2.5) + .05 * noise3(x * 4, 0, 0, 6); return (x * (1 - .04 * s), y0 + (bk - y0 + .15) * s, out[i][1] if j == 0 else -.012 if j == K else max(-.012, (z + .012) * (1 - s ** 2.1) - .012 + .05 * noise3(x * 5, s * 4, 0, 8) * (1 - s) * (1 - x * x)))
    FL = {}
    def fall(i, j):  # how far down the slope: the surface is laid on by this, so it does not smear where the ridge is steep
        if (i, j) not in FL: FL[i, j] = 0 if j == 0 else fall(i, j - 1) + math.dist(B(i, j), B(i, j - 1))
        return FL[i, j]
    for i in range(N):
        for j in range(K): q = [B(i, j), B(i + 1, j), B(i + 1, j + 1), B(i, j + 1)]; c = [sum(p[a] for p in q) / 4 for a in range(3)]; bare = j == 0 or abs(c[0]) > .88; m.face(q, 'limecrag' if bare else 'tell', uv=[(xs[i + (a in (1, 2))] / .6, fall(i + (a in (1, 2)), j + (a > 1)) / .6) for a in range(4)])
    BP = lambda x, t: (lambda i, j: tuple((B(i, j)[a] * (1 - (x + 1) / 2 * N % 1) + B(min(N, i + 1), j)[a] * ((x + 1) / 2 * N % 1)) * (1 - t * K % 1) + (B(i, min(K, j + 1))[a] * (1 - (x + 1) / 2 * N % 1) + B(min(N, i + 1), min(K, j + 1))[a] * ((x + 1) / 2 * N % 1)) * (t * K % 1) for a in range(3)))(min(N - 1, int((x + 1) / 2 * N)), min(K - 1, int(t * K)))
    for i in range(22):  # ledges and boulders breaking through the grass
        x = -.80 + 1.6 * rnd(i, 21); t = .18 + .72 * rnd(i, 22); p = BP(x, t); r = .030 + .045 * rnd(i, 23) ** 2; stone(m, p[0], p[1], p[2] - r * .45, r, r * .95, 'limecrag', i, 6 if r > .05 else 5)
    for i in range(10): x = -.78 + 1.56 * rnd(i, 31); t = .25 + .66 * rnd(i, 32); p = BP(x, t); scrub(m, p[0], p[1], p[2] - .006, .036 + .034 * rnd(i, 33), i, ('oak', 'olive', 'fig'))
    ribbon(m, range(17), lambda i, s: (lambda p: (p[0], p[1], p[2] + .010))(BP(-.62 + .80 * i / 16 + .10 * sin(i * .9), .93 - .60 * i / 16 + s)), .022, 'tellbare')
    for i, (x, t, k) in enumerate(((-.30, .62, 2.6), (-.16, .58, .4), (-.24, .74, 3.4), (.0, .70, 1.0))): p = BP(x, t); kine(m, *p[:2], p[2] - .004, 'gazelle', .062, k, i)
    x = [BP(.20, .86), BP(.42, .9)]; folk(m, *x[0], .15, 2.4, '#a8452c', ((-.2, -.16, .5), (.22, -.20, .66)), sash='#c49a6a')
    with m.at(*x[0], 2.4, .15): m.tube([(.22, -.21, 0), (.22, -.20, 1.45)], .018, 'timberpale', 5); m.lathe(.22, -.20, 1.42, [(.035, 0), (.045, .04), (0, .18)], 4, '#3a3634')
    # the terrace before the caves
    g = lambda x, y: .036 * smooth(-.60, -.10, y) + .012 + .012 * noise3(x * 5, y * 5, 0, 1); Z = land(m, rim_of(1.0, .66, .42, .08, 8), g, lambda x, y, z, s: 'tellbare' if math.hypot(x * .8, y + .15) < .45 + .1 * noise3(x * 4, y * 4) else 'tell', 60, 11, 0, -.02, .55)
    for i in range(22): x = -.86 + 1.72 * i / 21; y = Y(x, .03) - .05 - .10 * rnd(i, 4); any(abs(x - a) < b for a, b in ((-.02, .2), (-.52, .12), (.46, .17))) or stone(m, x, y, Z(x, y) - .012, .038 + .042 * rnd(i, 2), .04 + .06 * rnd(i, 3), 'limecrag', i, 7)
    # fire
    fx, fy = -.06, -.30; z = Z(fx, fy)
    for i in range(9): a = i * .698; m.hill(fx + cos(a) * .062, fy + sin(a) * .055, .018, .022, 'darkrock', i, seg=6, rows=2, z=z - .004)
    m.lathe(fx, fy, z - .002, [(.05, 0), (.03, .012), (0, .014)], 9, '#2b201b')
    for i in range(5): a = i * 1.257; m.tube([(fx + cos(a) * .055, fy + sin(a) * .05, z + .008), (fx - cos(a) * .006, fy - sin(a) * .006, z + .04)], .007, 'timber', 4)
    for i, (dx, dy, r, h, c) in enumerate(((0, 0, .024, .11, '#f08a24'), (.018, -.01, .016, .075, '#ffc23d'), (-.018, -.006, .017, .085, '#f4a02c'), (.0, -.02, .012, .05, '#ffe08a'))): m.lathe(fx + dx, fy + dy, z + .012, [(r, 0), (r * 1.1, h * .25), (r * .55, h * .62), (0, h)], 6, c)
    # people: one sitting, one standing with a spear, one working a hide, one knapping stone, a child
    H = .15; folk(m, fx + .15, fy + .03, z, H, -1.3, '#c9a070', ((-.12, -.25, .55), (.12, -.25, .52)), sit=True, sash='#c49a6a'); folk(m, fx - .15, fy + .02, z, H, 1.5, '#e0c79a', ((-.14, -.24, .58), (.14, -.24, .58)), sit=True, sash='#6b4a34'); folk(m, fx + .31, fy - .10, Z(fx + .31, fy - .1), H * 1.06, -.5, '#a8452c', ((-.2, -.1, .45), (.24, -.16, .62)), sash='#c49a6a')
    with m.at(fx + .31, fy - .10, Z(fx + .31, fy - .1), -.5, H * 1.06): m.tube([(.25, -.17, 0), (.24, -.16, 1.5)], .018, 'timberpale', 5); m.lathe(.24, -.16, 1.48, [(.035, 0), (.045, .04), (0, .18)], 4, '#3a3634')
    folk(m, .50, -.06, Z(.50, -.06), H, .5, '#d8b98a', sash='#5a3d2a'); folk(m, -.40, -.16, Z(-.40, -.16), H * .7, -.8, '#9a6a3c', sash='#e0c79a')
    with m.at(-.66, -.20, Z(-.66, -.20), .35):  # a hide stretched on a frame
        for s in (-1, 1): m.tube([(s * .085, 0, 0), (s * .07, .02, .19)], .007, 'timber', 4)
        m.tube([(-.09, .018, .175), (.09, .018, .175)], .006, 'timber', 4); m.tube([(-.095, .005, .03), (.095, .005, .03)], .006, 'timber', 4); m.both([(-.055, .006, .045), (.0, .004, .035), (.055, .006, .045), (.045, .01, .10), (.06, .016, .155), (.0, .014, .165), (-.06, .016, .155), (-.045, .01, .10)], '#b07c4a')
    folk(m, -.60, -.34, Z(-.6, -.34), H, 2.7, '#c98a4a', ((-.1, -.26, .72), (.12, -.26, .62)), sash='#c49a6a')
    for i in range(7): a = i * 2.4; x, y = .24 + cos(a) * .05, -.22 + sin(a) * .04; m.hill(x, y, .014, .012, '#4c4643' if i % 2 else '#d9cfb8', i, seg=5, rows=2, z=Z(x, y) - .003)
    # scrub on the crown, the ledges and the ground
    for i, (x, j) in enumerate(((8, 1), (13, 1), (18, 1), (22, 2), (27, 1), (31, 1), (36, 2), (15, 3), (25, 4), (33, 4), (10, 4), (20, 5))): p = B(x, j); scrub(m, p[0], p[1], p[2] - .01, .055 + .03 * rnd(i), i)
    for i, (x, z) in enumerate(((-.27, .46), (.24, .42), (.34, .60), (-.76, .40), (.76, .36), (.06, .62), (-.34, .70))): y = Y(x, z); [clump(m, x + e * .042, y + .012 - .004 * e, z - .012 * abs(e), .042 - .012 * abs(e), ['oak', 'fig', 'olive'][(i + e) % 3], i + e, .62, 5, 2) for e in (-1, 0, 1)]
    for i, (x, y, r) in enumerate(((-.88, -.14, .08), (.80, -.12, .08), (.88, .06, .07), (.28, -.50, .06), (-.34, -.54, .06), (.62, -.40, .05), (-.80, -.36, .05))): scrub(m, x, y, Z(x, y), r, i + 2)
    bigoak(m, .80, -.28, Z(.80, -.28) - .01, .30, 2, 10, .42, ('olive', 'vine', 'fig'))
    return m, 1024

# ---------- 7 ----------
def winepress():
    """A winepress cut in the rock: people treading grapes on the upper floor, juice running by a channel to the settling vat and the deep vat of new wine, with jars and vines beside it"""
    m = Fine('winepress'); m.smooth = 75; m.leaves = 13; cap = .11; up = .235
    Z = land(m, rim_of(1.04, .86, .84, .07, 2), lambda x, y: .02 + .006 * noise3(x * 5, y * 5), lambda x, y, z, s: 'redearth' if y > .36 + .1 * noise3(x * 3, 1) or (x > .60 + .06 * noise3(y * 4, 2) and y > -.34) else 'tellbare', 60, 12)
    lo = [(-.66, -.12), (-.60, -.38), (-.34, -.52), (-.02, -.56), (.26, -.52), (.46, -.36), (.50, -.10), (.44, .16), (.0, .30), (-.50, .22)]; T1 = quad(-.26, -.21, .17, .14); T2 = quad(.14, -.28, .40, .29)
    swapped('deck', deck2, lambda: tell(m, lo, cap, .10, 'limecrag', 'limecrag', [T1, T2], 3, 5, .07, 56, 1.2))
    hi = [(-.70, .04), (-.60, -.05), (-.30, -.065), (.02, -.065), (.34, -.05), (.42, .10), (.40, .36), (.22, .50), (-.16, .54), (-.52, .50), (-.70, .30)]; F = [(-.58, .03), (-.29, .03), (-.29, -.035), (-.225, -.035), (-.225, .03), (.33, .03), (.33, .40), (-.58, .40)]
    swapped('deck', deck2, lambda: (tell(m, hi, up, .07, 'limecrag', 'limecrag', [F], 5, 4, .06, 56, 1.3), pit(m, F, up - .001, .05, 'chalk', 'wine', .4)))
    for i in range(125):  # the trodden heap of grapes, in bunches
        x, y = -.55 + .86 * rnd(i, 1), .055 + .32 * rnd(i, 2); m.lathe(x, y, up - .052, [(.015 + .010 * rnd(i, 3), 0), (.010, .010), (0, .014)], 5, ['#7c2350', '#4b1a4a', '#93345a', '#6a7a34'][i % 4])
    # channel and vats
    m.box(-.2575, -.085, up - .075, .10, .11, .030, 'chalk', k=.3); m.box(-.2575, -.088, up - .046, .046, .115, .004, 'wine', k=.3); [m.box(-.2575 + s * .038, -.085, up - .046, .022, .11, .020, 'chalk', k=.3) for s in (-1, 1)]
    m.tube([(-.2575, -.143, up - .045), (-.2575, -.165, up - .075), (-.2575, -.172, .05)], .011, '#a02a52', 6, r1=.008)
    for q, d, lvl in ((T1, .12, .035), (T2, .17, .042)): pit(m, q, cap - .001, d, 'chalk', 'wine', .4); deck(m, inset(q, .001), cap - lvl, 'wine')
    for (x, y, w, d) in ((-.26, -.21, .17, .14), (.14, -.28, .40, .29)):
        for s in (-1, 1): m.box(x, y + s * (d / 2 + .016), cap - .004, w + .064, .032, .018, 'chalk', k=.3); m.box(x + s * (w / 2 + .016), y, cap - .004, .032, d, .018, 'chalk', k=.3)
    m.box(-.118, -.235, cap - .003, .13, .045, .019, 'chalk', k=.3); m.box(-.118, -.235, cap + .014, .125, .022, .004, 'wine', k=.3)
    for i in range(3): m.box(.305 - i * .0, -.385 + i * .035, cap - .17, .06, .035, .15 - i * .035, 'chalk', k=.3)
    # treaders, holding to a pole on two posts
    for x in (-.60, .32): m.tube([(x, .24, up - .05), (x + .006, .242, up + .10), (x, .24, up + .235)], .011, 'timber', 6, r1=.008)
    m.tube([(-.64, .24, up + .215), (.36, .24, up + .215)], .009, 'timberpale', 5); H = .20
    for i, (x, c, s) in enumerate(((-.47, '#ece2cc', .14), (-.27, '#9b3b32', -.14), (-.06, '#3f6186', .14), (.15, '#c08a3e', -.14))): folk(m, x, .205, up - .045, H, 0 if i % 3 else .15, c, ((-.20, .15, 1.04), (.20, .15, 1.04)), ['#3a271c', '#e9dcc0', '#3a271c', '#2a1d16'][i], s, ['#9b3b32', '#e9dcc0', '#c08a3e', '#3f6186'][i])
    # bringing grapes, drawing wine
    def carrier(x, y, z, t, c): folk(m, x, y, z, H, t, c, ((-.17, -.02, 1.02), (.17, -.02, 1.02)), '#e9dcc0', .12, '#7c8a52'); basket(m, x, y, z + H * 1.0, .052, '#5a1f4a')
    carrier(-.78, .18, Z(-.78, .18), 1.0, '#6c3a5a'); carrier(.56, .22, Z(.56, .22), -1.2, '#7c8a52')
    folk(m, .24, -.465, cap - .01, H, pi, '#3f6186', ((-.14, -.30, .42), (.14, -.30, .42)), '#3a271c', .05, '#e9dcc0', bend=.45); pot(m, .24, -.398, cap + .012, .07, 'clay')
    folk(m, .60, -.33, Z(.6, -.33), H, -1.4, '#9b3b32', ((-.10, -.24, .55), (.12, -.24, .55)), '#e9dcc0'); pot(m, .548, -.322, .125, .075, 'claypale')
    for i in range(9): jar(m, .52 + (i % 5) * .068 + .02 * (i // 5), -.50 - .07 * (i // 5) + .012 * rnd(i), .018, .125, 0, ['clay', 'claypale', 'clay'][i % 3], i)
    for i, (x, y) in enumerate(((-.72, -.16), (-.80, -.08), (-.82, -.20), (-.52, .475), (-.40, .50))): basket(m, x, y, (.02 if y < .3 else up - .005), .052, ['#5a1f4a', '#6f8a3a', '#7a2a50'][i % 3])
    bigbeast(m, -.74, -.44, .018, 'donkey', .155, .35, '#8d7d70', '#6c5d52', .6)
    with m.at(-.74, -.44, .018, .35): m.box(0, 0, .142, .10, .075, .008, 'red', k=.15); [basket(m, 0, s * .062, .072, .044, '#5a1f4a', .07) for s in (-1, 1)]
    # vine rows behind, on red earth, trained on stakes
    def vinestock(x, y, t, i, k=1):  # a stock that climbs its stake, with arms of leaf along the cord and grapes hanging under them
        with m.at(x, y, .008, t, k):
            m.tube([(0, 0, 0), (0, 0, .150)], .0065, 'timber', 4); m.tube([(.012, .004, 0), (-.006, .008, .05), (.008, 0, .098)], .009, '#5a4032', 4, r1=.005); n = 3
            for q in range(n): clump(m, (q - 1) * .062, .006 * (q % 2), .108 + .016 * rnd(i, q) - .012 * abs(q - 1), .046 + .008 * rnd(i, q + 4), 'vine', i * 3 + q, .72, 6, 3, leaves=12)
            for q in (-1, 1): m.lathe(q * .045, -.034, .038, [(0, 0), (.013, .016), (.016, .034), (0, .046)], 5, ['#4b1a4a', '#5a1f4a', '#6a7a34'][(i + q) % 3], k=.1)
    for r in range(3):
        Y = .590 + r * .094; X = .86 * math.sqrt(max(0, .84 - (Y / .84) ** 2)) ; n = int(X * 2 / .20)
        for i in range(n): vinestock(-X + (i + .5) * 2 * X / n, Y + .010 * sin(i * 2), 0, i + r * 11)
        m.tube([(-X, Y, .118), (X, Y, .118)], .0022, '#c9b48c', 3)
    for i in range(4): vinestock(.765 + .035 * (i % 2), -.20 + i * .15, 1.45, i + 40)
    # among the vines: someone cutting grapes, and the full baskets waiting
    folk(m, .30, .655, .012, H, 2.9, '#c08a3e', ((-.10, -.28, .60), (.14, -.30, .66)), '#e9dcc0', .08, '#9b3b32', bend=.15); folk(m, -.34, .735, .012, H, .2, '#6c3a5a', ((-.12, -.28, .52), (.12, -.28, .58)), '#3a271c', .08, '#e6d3ae', bend=.25); basket(m, .42, .665, .010, .046, '#5a1f4a'); basket(m, -.22, .725, .010, .046, '#7a2a50')
    for i in range(11): a = .35 + i * .235; x, y = -.13 + .62 * cos(a), .25 + .33 * sin(a); stone(m, x, y, .004, .022 + .024 * rnd(i, 2), .020 + .026 * rnd(i, 3), 'limecrag', i, 5)
    fig(m, -.86, .36, .01, .34, 3); rocks(m, -.50, -.62, .012, .08, 5, 'limecrag', 3); rocks(m, .36, -.66, .012, .06, 4, 'limecrag', 8); scrub(m, -.14, -.68, .015, .06, 3)
    return m, 1024

# ---------- 8 ----------
def threshing():
    """A threshing floor at harvest: oxen drawing a sledge round over the barley, winnowers tossing the chaff, stacked sheaves and the heap of clean grain"""
    m = Fine('threshing'); m.smooth = 75; m.leaves = 12; X, Y, R = -.06, -.10, .56; H = .20
    Z = land(m, rim_of(1.04, .84, .84, .08, 6), lambda x, y: .018 + .008 * noise3(x * 5, y * 5), lambda x, y, z, s: 'goldthatch' if y > .50 + .06 * noise3(x * 4, 1) else 'tellbare' if math.hypot(x - X, y - Y) > .78 + .1 * noise3(x * 3, y * 3) else 'dust', 64, 12)
    m.lathe(X, Y, .0, [(R + .075, 0), (R + .06, .04), (0, .042)], 40, 'terrace', k=.35, mats=['terrace', 'dust'])
    def bed(x, y): r = math.hypot(x - X, y - Y) / (R - .03); return .042 + (.030 - .016 * math.exp(-((r - .66) / .17) ** 2) + .012 * noise3(x * 9, y * 9, 0, 3)) * (1 - smooth(.86, 1, r)) + .001
    for i in range(44):
        for j in range(9):
            p = lambda a, b: (lambda q, r: (X + cos(q) * r, Y + sin(q) * r, bed(X + cos(q) * r, Y + sin(q) * r)))(a * 2 * pi / 44, (R - .03) * b / 9 * (1 + (.06 * noise3(a % 44, 3, 0, 2) if b == 9 else 0))); q = [p(i, j), p(i, j + 1), p(i + 1, j + 1), p(i + 1, j)] if j else [p(0, 0), p(i, 1), p(i + 1, 1)]
            m.face(q, 'grain' if j in (5, 6) else 'goldthatch', uv=[(v[0] / .4, v[1] / .4) for v in q])
    for i in range(34): a = i * 2 * pi / 34; m.box(X + cos(a) * (R + .035), Y + sin(a) * (R + .035), .03, .082 + .02 * rnd(i), .05, .034 + .024 * rnd(i, 2), 'limecrag', k=.3, turn=a + pi / 2 + .2 * (rnd(i, 5) - .5), taper=.82)
    for i in range(110): a = i * 2.4; r = (R - .06) * math.sqrt((i + .5) / 110); x, y = X + cos(a) * r, Y + sin(a) * r; t = i * 1.7; z = bed(x, y) + .006; l = .022 + .016 * rnd(i, 7); m.face([(x - cos(t) * l + sin(t) * .003, y - sin(t) * l - cos(t) * .003, z), (x + cos(t) * l + sin(t) * .003, y + sin(t) * l - cos(t) * .003, z + .006), (x + cos(t) * l - sin(t) * .003, y + sin(t) * l + cos(t) * .003, z + .006), (x - cos(t) * l - sin(t) * .003, y - sin(t) * l + cos(t) * .003, z)], ['#f3df9c', '#b98a35', '#f0d892'][i % 3])
    # the yoke of oxen and the sledge, going round
    with m.at(X + .02, Y - .345, .058, .06):
        for s, c in ((-1, '#8f4a2a'), (1, '#d2ab7c')): bigbeast(m, .14, s * .078, 0, 'ox', .165, 0, c, None, s)
        m.tube([(.238, -.13, .168), (.238, .13, .168)], .010, 'timber', 6); m.tube([(.238, 0, .166), (-.14, 0, .03)], .008, 'timber', 5)
        m.box(-.24, 0, .006, .20, .17, .018, 'timber', 'timberpale', k=.2); m.both([(-.14, -.085, .018), (-.14, .085, .018), (-.095, .085, .065), (-.095, -.085, .065)], 'timberpale', .2); [m.box(-.30 + i * .06, 0, .024, .018, .168, .008, 'timber', k=.2) for i in range(3)]
        folk(m, -.24, 0, .028, H, pi / 2, '#9b3b32', ((-.16, -.34, .60), (.16, -.34, .66)), '#e9dcc0', .1, '#e6d3ae')
        m.tube([(-.172, .030, .16), (.02, .05, .27)], .005, 'timberpale', 4); [m.tube([(-.172, s * .03, .15), (.06, s * .05, .165), (.27, s * .07, .15)], .003, '#5a3d2a', 3) for s in (-1, 1)]
        m.box(-.285, -.045, .03, .05, .05, .045, 'fieldbig', k=.2, taper=.8)
    # the clean grain, with its shovel
    gx, gy = X + .17, Y + .13; m.lathe(gx, gy, .055, [(.19, 0), (.13, .045), (.06, .105), (.018, .135), (0, .138)], 16, 'grain', k=.35, plan=lambda a: 1 + .06 * sin(a * 3) + .04 * sin(a * 5)); m.tube([(gx - .06, gy - .09, .11), (gx - .16, gy - .17, .24)], .007, 'timberpale', 5); m.box(gx - .045, gy - .08, .085, .055, .05, .02, 'timberpale', k=.2, turn=.8)
    # winnowers: forks up, the chaff blowing away to the right
    def fork(x, y, z, t, a, b):
        with m.at(x, y, z, t, H):
            a, b = Vector(a), Vector(b); e = b + (b - a) * .0; m.tube([a, e], .024, 'timberpale', 5); d = (b - a).normalized()
            for s in (-1, 0, 1): m.tube([e, e + d * .12 + Vector((s * .09, 0, .0)), e + d * .30 + Vector((s * .11, 0, .06))], .016, 'timberpale', 4)
            clump(m, *(e + d * .24 + Vector((0, 0, .10))), .17, 'goldthatch', 3, .7, 7, 3, .6)
    for i, (x, y, t, c, sa) in enumerate(((X - .17, Y + .10, 2.2, '#ece2cc', '#3f6186'), (X + .10, Y + .36, .8, '#3f6186', '#e9dcc0'))): folk(m, x, y, .065, H, t, c, ((-.12, -.24, .66), (.10, -.34, .98)), ['#3a271c', '#e9dcc0'][i], .13, sa); fork(x, y, .065, t, (-.16, -.14, .50), (.16, -.52, 1.34))
    # sheaves: a stack at the back, more coming in on a donkey
    for r, k in enumerate((6, 5, 4)):
        for i in range(k):
            with m.at(-.74 + .075 * i + .037 * r, .44 + .0 * r, .07 + .085 * r, 0, 1, -pi / 2 + .06): sheaf(m, 0, 0, -.11, .22, 0, i)
    for i, (x, y) in enumerate(((-.86, .18), (-.78, .22), (-.83, .28), (.48, .56), (.56, .52), (.63, .57), (.56, .62), (.20, .62), (.28, .66))): sheaf(m, x, y, .012, .19, .12 * (i % 3 - 1), i)
    bigbeast(m, .78, .02, .018, 'donkey', .155, 2.6, '#8d7d70', '#6c5d52', .6); [[sheaf(m, .78 + .05 * j + s * .035, .02 + s * .07 - .02 * j, .085, .15, .25 * (j * 2 - 1), 2.6) for j in range(2)] for s in (-1, 1)]; folk(m, .64, -.06, Z(.64, -.06) + .02, H, -1.0, '#c08a3e', sash='#9b3b32', head='#e9dcc0')
    # sieving, sacks and jars at the near edge
    folk(m, .60, -.44, .020, H, -.5, '#6c3a5a', ((-.22, -.26, .56), (.22, -.26, .56)), '#e9dcc0', .05, '#e6d3ae')
    with m.at(.60, -.44, .02, -.5): m.lathe(0, -.062, .108, [(.052, 0), (.056, .016), (.048, .016), (.046, .008), (0, .008)], 12, 'timberpale', k=.2); m.lathe(0, -.062, .114, [(.04, 0), (.02, .012), (0, .014)], 9, 'grain', k=.2)
    m.lathe(.63, -.56, .016, [(.085, 0), (.04, .03), (0, .045)], 11, 'grain', k=.3)
    for i, (x, y) in enumerate(((.76, -.36), (.83, -.29), (.75, -.27), (-.66, -.50), (-.73, -.43))): m.lathe(x, y, .012, [(.042, 0), (.054, .03), (.046, .08), (.018, .105), (.030, .125), (0, .12)], 9, ['linen', '#b08a58', 'linen'][i % 3], k=.3, plan=lambda a, i=i: 1 + .08 * sin(a * 3 + i))
    for i in range(3): jar(m, -.56 + i * .065, -.63 - .01 * i, .012, .11, 0, ['clay', 'claypale'][i % 2], i)
    with m.at(-.80, -.10, .015, .25):  # a booth of boughs for the watchman
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * .10, b * .085, 0), (a * .10, b * .085, .22)], .009, 'timber', 5)
        m.box(0, 0, .215, .25, .22, .012, 'timber', k=.2)
        for i in range(7): clump(m, -.09 + .09 * (i % 3) + .04 * (i // 3), -.07 + .07 * (i // 3), .235, .062, ['fig', 'oak', 'olive'][i % 3], i, .45, 6, 3)
        m.box(0, .02, 0, .19, .14, .010, 'red', k=.3); jar(m, .06, .04, .01, .08)
    folk(m, -.80, -.12, .025, H, .5, '#7c8a52', ((-.12, -.24, .56), (.12, -.24, .56)), '#e9dcc0', sit=True, sash='#e6d3ae')
    # at the back: a gleaner in the stubble, a reaper with the last stand, tied sheaves dropped behind, and weeds along the wall
    folk(m, .30, .70, .014, H, 2.8, '#6c3a5a', ((-.10, -.30, .30), (.12, -.32, .24)), '#e9dcc0', .08, '#e9dcc0', bend=.75); folk(m, .44, .74, .014, H, -1.9, '#ece2cc', ((-.14, -.26, .50), (.16, -.28, .56)), '#3a271c', .14, '#9b3b32', bend=.2); m.tube([(.36, .72, .11), (.335, .70, .125), (.33, .675, .10)], .005, '#8d8478', 4, r1=.002)
    for i, (x, y, t) in enumerate(((.12, .72, .4), (-.10, .58, 1.3))):
        with m.at(x, y, .030, t, 1, -pi / 2 + .1): sheaf(m, 0, 0, -.08, .17, 0, i)
    for i in range(12): a = i * .52 + .2; x, y = X + cos(a) * (R + .095), Y + sin(a) * (R + .095); clump(m, x, y, .020, .022 + .014 * rnd(i), ['olive', 'fig', 'oak'][i % 3], i, .7, 5, 3, leaves=7) if i % 2 else stone(m, x, y, .004, .026, .022, 'limecrag', i, 5)
    # barley still standing behind
    for r in range(4):
        y = .555 + r * .06; w = 1.0 * math.sqrt(max(0, 1 - (y / .86) ** 2)) * .88
        for i in range(int(w * 2 / .07)): x = -w + .07 * (i + .5); (x < -.02 or x > .72 or r >= 2) and y + .0 * x > .5 and not (x < -.3 and r == 0) and [m.both([(x + e * .018 - .009 * cos(e * 1.3), y + .02 * (e % 2) - .009 * sin(e * 1.3), 0), (x + e * .018 + .009 * cos(e * 1.3), y + .02 * (e % 2) + .009 * sin(e * 1.3), 0), (x + e * .024 + .008 + .012 * rnd(i, e), y - .012 + .02 * (e % 2), .095 + .03 * rnd(i * 5 + e, r)), (x + e * .024 + .012 * rnd(i, e), y - .008 + .02 * (e % 2), .125 + .035 * rnd(i * 5 + e, r))], ['#f2d685', '#dcb658', '#f7e3a4', '#cdbd62'][(i + e) % 4]) for e in (-3, -2, -1, 0, 1, 2, 3)]
    return m, 1024
