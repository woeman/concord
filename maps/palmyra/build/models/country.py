"""The open country round Palmyra: volcano, tells, villages, springs, desert camps. Eleven models.
Land is grown, not assembled: every one starts as a height map that is weathered by running water, thinned to a few thousand
triangles where the shape needs them, and painted as one picture (ground, paths, crops, silt in the gullies), so that no colour
ends at the edge of a triangle. See Land below. Blender's axes: x right, y away from the viewer, z up."""
from stone import *
import numpy as np
from scipy import ndimage as nd
from mathutils.bvhtree import BVHTree
SPAN, PX, GRID = 1.08, 1024, 420

# ---------- arithmetic on whole pictures ----------
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): t = t[..., None] if np.ndim(t) == 2 and np.ndim(a) == 3 or np.ndim(t) == 2 and np.ndim(b) in (1, 3) else t; return a * (1 - t) + b * t
def rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
_T = {}
def gnoise(X, Y, seed=0):
    """smooth gradient noise over arrays, about -.7 .. .7"""
    if seed not in _T: r = np.random.default_rng(seed + 9000); a = r.random((64, 64)) * 2 * np.pi; _T[seed] = (np.cos(a), np.sin(a))
    gx, gy = _T[seed]; xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); fx, fy = X - xi, Y - yi; u, v = fx ** 3 * (fx * (fx * 6 - 15) + 10), fy ** 3 * (fy * (fy * 6 - 15) + 10)
    d = lambda i, j: gx[(xi + i) % 64, (yi + j) % 64] * (fx - i) + gy[(xi + i) % 64, (yi + j) % 64] * (fy - j)
    return (d(0, 0) * (1 - u) + d(1, 0) * u) * (1 - v) + (d(0, 1) * (1 - u) + d(1, 1) * u) * v
def turb(X, Y, f, seed=0, o=4, ridge=False):
    """layered noise; ridge: sharp crests, as on lava and bare rock"""
    s = 0; a = 1
    for i in range(o): n = gnoise(X * f * 2 ** i + 7.3 * i, Y * f * 2 ** i - 3.1 * i, seed + i); s = s + a * ((1 - 2.4 * np.abs(n)) if ridge else n); a *= .5
    return s / (1.9 if ridge else 1.2)
def toline(X, Y, pts):
    """distance to a line of points, and how far along it (0..1)"""
    D = np.full(X.shape, 9.); T = np.zeros(X.shape); L = [0]
    for (a, b), (c, d) in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(c - a, d - b))
    for i, ((a, b), (c, d)) in enumerate(zip(pts, pts[1:])):
        l2 = (c - a) ** 2 + (d - b) ** 2; t = np.clip(((X - a) * (c - a) + (Y - b) * (d - b)) / l2, 0, 1); q = np.hypot(X - a - t * (c - a), Y - b - t * (d - b)); k = q < D; D[k] = q[k]; T[k] = ((L[i] + t * (L[i + 1] - L[i])) / L[-1])[k]
    return D, T
def curve(pts, n=6):
    """a smooth line through points"""
    P = [pts[0]] + list(pts) + [pts[-1]]; o = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(q, float) for q in P[i - 1:i + 3])
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
    return o + [tuple(map(float, pts[-1]))]
def inbox(X, Y, x, y, w, d, turn=0, soft=.03):
    """1 inside a turned rectangle, fading out over soft"""
    c, s = cos(turn), sin(turn); a, b = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; q = np.maximum(np.abs(a) - w / 2, np.abs(b) - d / 2); return 1 - ss(0, soft, q)
def erode(Z, cell, drops=40000, life=46, seed=1, bite=.32, keep=5.0, mask=None):
    """rain: thousands of drops run downhill together, cut where they hurry and drop silt where they slow. Returns land and where water ran"""
    r = np.random.default_rng(seed); Z = Z / cell; W = np.zeros_like(Z); n = Z.shape[0]; B = 4000; ix = np.arange(n * n)
    def four(p): i = p.astype(int); f = p - i; return i, f, [((1 - f[:, 0]) * (1 - f[:, 1]), 0, 0), (f[:, 0] * (1 - f[:, 1]), 1, 0), ((1 - f[:, 0]) * f[:, 1], 0, 1), (f[:, 0] * f[:, 1], 1, 1)]
    for _ in range(max(1, drops // B)):
        p = r.random((B, 2)) * (n - 3) + 1; d = np.zeros((B, 2)); v = np.ones(B); w = np.ones(B); s = np.zeros(B)
        for _ in range(life):
            i, f, q = four(p); a, b, c, e = (Z[i[:, 0] + u, i[:, 1] + k] for _, u, k in q); g = np.stack([(b - a) * (1 - f[:, 1]) + (e - c) * f[:, 1], (c - a) * (1 - f[:, 0]) + (e - b) * f[:, 0]], 1); h = sum(k[0] * x for k, x in zip(q, (a, b, c, e)))
            d = d * .12 - g * .88; l = np.hypot(d[:, 0], d[:, 1]) + 1e-9; d /= l[:, None]; p2 = np.clip(p + d, 1, n - 3); _, _, q2 = four(p2); j = p2.astype(int); h2 = sum(k[0] * Z[j[:, 0] + k[1], j[:, 1] + k[2]] for k in q2); dh = h2 - h
            cap = np.maximum(-dh, .006) * v * w * keep; up = dh > 0; dep = np.where(up, np.minimum(dh, s), np.where(s > cap, (s - cap) * .3, 0)); cut = np.where(~up & (s <= cap), np.minimum((cap - s) * bite, -dh), 0); s += cut - dep; ch = dep - cut
            if mask is not None: ch = ch * mask[i[:, 0], i[:, 1]]
            for k, u, t in q: at = (i[:, 0] + u) * n + i[:, 1] + t; Z += np.bincount(at, ch * k, n * n).reshape(n, n); W += np.bincount(at, w * k, n * n).reshape(n, n)
            v = np.sqrt(np.maximum(v * v - dh * .8, .02)); w *= .975; p = p2
        Z = Z * .9 + nd.gaussian_filter(Z, .8) * .1
    return Z * cell, W

class Pic:
    """the ground seen from straight above, being painted"""
    def __init__(s, L): s.L = L; z = (PX - 1) / (GRID - 1); up = lambda a: np.transpose(nd.zoom(a, PX / GRID, order=1, grid_mode=True, mode='nearest'))[::-1]; s.X, s.Y = up(L.X), up(L.Y); s.Z, s.S, s.W, s.t = up(L.Z), up(L.slope), up(L.flow), up(L.t); s.c = None
    def tile(s, name, k=.5, turn=0):
        """a surface from the shared box, one repeat k wide"""
        im = Image.open(f'{TEX}/{name}.png').convert('RGB'); n = max(8, round(k * PX / (2 * SPAN))); a = np.asarray(im.resize((n, n), Image.LANCZOS), float)
        if turn: u, v = s.X * cos(turn) + s.Y * sin(turn), -s.X * sin(turn) + s.Y * cos(turn); return a[(-v / k * n).astype(int) % n, (u / k * n).astype(int) % n]
        r = PX // n + 2; return np.tile(a, (r, r, 1))[:PX, :PX]
    def lay(s, what, mask=None, k=.5, turn=0):
        c = what if isinstance(what, np.ndarray) else rgb(what) + np.zeros((PX, PX, 3)) if what[0] == '#' else s.tile(what, k, turn); s.c = c if mask is None else mix(s.c, c, np.clip(mask, 0, 1)); return s
    def n(s, f, seed=0, o=4, ridge=False): return turb(s.X, s.Y, f, seed, o, ridge)
    def near(s, pts, w, soft=.02, wob=.0, f=7, seed=3): return 1 - ss(w, w + soft, toline(s.X, s.Y, pts)[0] + wob * s.n(f, seed))
    def spot(s, x, y, rx, ry=None, soft=.3, wob=.2, seed=5): return 1 - ss(1 - soft, 1 + soft * .3, np.hypot((s.X - x) / rx, (s.Y - y) / (ry or rx)) + wob * s.n(5, seed))
    def dim(s, mask, k): s.c = s.c * (1 + (k - 1) * np.clip(mask, 0, 1))[..., None]; return s
    def rows(s, mask, a, b, turn=0, w=.03, deep=.35):
        """a planted field: soil a, crop b, in rows w apart"""
        u = s.X * cos(turn) + s.Y * sin(turn) + .004 * s.n(4, 8); q = .5 + .5 * np.cos(u / w * 2 * np.pi); s.lay(a, mask, .4); return s.lay(b, mask * ss(deep, deep + .3, q + .25 * s.n(20, 2)), .22)

class Land:
    """height(X, Y) -> heights; rain: drops of rain; after(Z, X, Y): flat places cut in afterwards. Fades to nothing at an uneven rim"""
    def __init__(s, name, height, rx=1, ry=.8, seed=0, wob=.09, rain=40000, after=None, fade=.80, bite=.32, life=46, soft=.7, floor=0):
        s.name = name; a = np.linspace(-SPAN, SPAN, GRID); s.X, s.Y = np.meshgrid(a, a, indexing='ij'); A = np.arctan2(s.Y / ry, s.X / rx)
        e0 = lambda q: 1 + wob * 1.3 * turb(np.cos(q) * 1.5 + 3, np.sin(q) * 1.5, 1.1, seed, 4); top = e0(np.linspace(0, 2 * np.pi, 400)).max(); s.edge = lambda q: e0(q) / top; s.rx, s.ry, s.fade = rx, ry, fade; s.t = np.hypot(s.X / rx, s.Y / ry) / s.edge(A); f = 1 - ss(fade, 1, s.t); Z = height(s.X, s.Y) * f; s.flow = np.zeros_like(Z)
        if rain: Z, s.flow = erode(Z, 2 * SPAN / (GRID - 1), rain, life, seed + 1, bite); s.flow = nd.gaussian_filter(np.log1p(s.flow), .8); s.flow /= s.flow.max()
        if after: Z = after(Z, s.X, s.Y) * f
        s.Z = np.maximum(nd.gaussian_filter(Z, soft), floor) ; s.Z = np.where(s.t > .999, 0, s.Z); gx, gy = np.gradient(s.Z, 2 * SPAN / (GRID - 1)); s.slope = np.hypot(gx, gy); s.gx, s.gy = gx, gy
    def h(s, x, y): g = (GRID - 1) / (2 * SPAN); return float(nd.map_coordinates(s.Z, [[(x + SPAN) * g], [(y + SPAN) * g]], order=1, mode='nearest')[0])
    def z(s, x, y, sink=.003):
        """where a foot stands on the finished surface"""
        q = s.tree.ray_cast(Vector((x, y, 5)), Vector((0, 0, -1)))[0]; return (q.z if q else 0) - sink
    def add(s, m, tris=2600, rings=70, seg=190, cliff=None, steep=1.15, k=.34):
        """grow the surface finely, then let Blender thin it: triangles stay where ridges and gullies are"""
        V = [(0, 0, s.h(0, 0))]; F = []
        for j in range(1, rings + 1):
            for i in range(seg): a = 2 * pi * (i + .5 * (j % 2)) / seg; r = (j / rings) * float(s.edge(np.array(a))); x, y = s.rx * cos(a) * r, s.ry * sin(a) * r; V.append((x, y, max(s.h(x, y), .004) if j < rings else 0))
        at = lambda j, i: 1 + (j - 1) * seg + i % seg
        for i in range(seg): F.append((0, at(1, i), at(1, i + 1)))
        for j in range(1, rings):
            for i in range(seg):
                a, b, c, d = at(j, i), at(j, i + 1), at(j + 1, i), at(j + 1, i + 1); F += [(a, c, b), (b, c, d)] if j % 2 == 0 else [(a, c, d), (a, d, b)]
        me = bpy.data.meshes.new('land'); me.from_pydata(V, [], F); ob = bpy.data.objects.new('land', me); bpy.context.scene.collection.objects.link(ob); d = ob.modifiers.new('d', 'DECIMATE'); d.ratio = tris / len(F); ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles()
        P = [tuple(v.co) for v in ev.vertices]; T = [tuple(t.vertices) for t in ev.loop_triangles]; bpy.data.objects.remove(ob); s.P, s.T = P, T; s.tree = BVHTree.FromPolygons(P, T); flat = []
        for t in T:  # where the land stands too steep to be painted from above, its beds are laid on from the side, level all the way round
            a, b, c = (Vector(P[i]) for i in t); n = (b - a).cross(c - a); n = -n if n.z < 0 else n; n.normalize()
            if cliff and math.hypot(n.x, n.y) > steep * n.z and max(a.z, b.z, c.z) > .05: q = [a, b, c] if (b - a).cross(c - a).z > 0 else [a, c, b]; m.face(q, cliff, uv=[((v.x if abs(n.y) > abs(n.x) else v.y) / k, v.z / k) for v in q])
            else: flat.append([P[i] for i in t])
        s.sheet(m, flat, s.name); return s
    def sheet(s, m, tris, name):
        m.sheets += 4; uv = lambda p: ((p[0] + SPAN) / (2 * SPAN), (p[1] + SPAN) / (2 * SPAN))
        for t in tris:
            if (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[2][0] - t[0][0]) * (t[1][1] - t[0][1]) < 0: t = t[::-1]
            m.face(t, 'ctry_' + name, uv=[uv(p) for p in t], sheet=m.sheets - 3)
    def save(s, name, c): Image.fromarray(np.clip(c, 0, 255).astype('uint8')).save(f'{TEX}/ctry_{name}.png')
    def paint(s, fn, rim, relief=1.0, fromto=(.8, .98)):
        """fn(Pic) lays the colours; then light on the small relief, silt, and the board's own colour at the rim"""
        p = Pic(s); fn(p); c = p.c; g = nd.gaussian_filter(p.Z, 1.2); gy, gx = np.gradient(g, 2 * SPAN / PX); lit = np.clip(-(gx * .75 - gy * -.45) * .55 * relief, -.3, .3); lit = np.clip((-gx * .8 - gy * .2) * -.0 + (-(gx) * .8 + gy * .4) * .35 * relief, -.26, .26)
        hollow = np.clip((nd.gaussian_filter(g, 5) - g) * 55, -1, 1) * .17 * relief; c = c * (1 + lit - hollow)[..., None]; k = ss(*fromto, p.t + .07 * p.n(6, 77)); c = mix(c, rgb(rim) * (1 + .22 * p.n(9, 31))[..., None], k); s.save(s.name, c); return s
    def inland(s, pts, k=.975):
        """an outline cut off at the rim, so that no water runs out over the board"""
        o = []
        for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
            for i in range(4): x, y = a + (c - a) * i / 4, b + (d - b) * i / 4; e = float(s.edge(np.array(math.atan2(y / s.ry, x / s.rx)))) * k; r = math.hypot(x / s.rx, y / s.ry); f = min(1, e / max(r, 1e-6)); o.append((x * f, y * f, f < 1))
        q = [v for i, v in enumerate(o) if i % 4 == 0 or v[2] or o[i - 1][2] or o[(i + 1) % len(o)][2]]; return [(a, b) for i, (a, b, _) in enumerate(q) if math.hypot(a - q[i - 1][0], b - q[i - 1][1]) > 2e-3]
    def fall(s, x, y): t = math.hypot(x / s.rx, y / s.ry) / float(s.edge(np.array(math.atan2(y / s.ry, x / s.rx)))); return 1 - float(ss(s.fade, 1, t))
    def water(s, m, pts, level, deep='#12566b', mid='#1f9a9a', edge='#a9e6d2', d0=.03, name='w', fn=None, streak=None):
        """water laid over the land, painted by how deep it is. level: height, or a function of x, y. pts may run on under the banks"""
        lv = level if callable(level) else lambda x, y: level; p = Pic(s); L = np.vectorize(lv)(s.X[::8, ::8], s.Y[::8, ::8]) if callable(level) else None
        L = np.transpose(nd.zoom(L, PX / L.shape[0], order=1, grid_mode=True, mode='nearest'))[::-1] if callable(level) else level; d = np.clip(L - p.Z, 0, 1); q = 1 - np.exp(-d / d0); c = mix(rgb(mid) + np.zeros((PX, PX, 3)), rgb(deep), ss(.35, 1, q)); c = mix(c, rgb(edge), 1 - ss(.05, .5, q + .12 * p.n(16, 4)))
        r = 1 - np.abs(2 * ((p.n(7, 12, 3) * 2.2) % 1) - 1); c = mix(c, rgb(edge), .30 * r ** 6)
        if fn: p.c = c; p.d = d; fn(p); c = p.c
        s.save(s.name + name, c); pts = s.inland(pts); pts = pts if sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))) > 0 else pts[::-1]
        s.sheet(m, [[(*pts[i], lv(*pts[i])) for i in t] for t in tessellate_polygon([[Vector((a, b, 0)) for a, b in pts]])], s.name + name)

# ---------- own surfaces ----------
def made(name, fn):
    """paint a surface of this module once: 'ctry_' + name"""
    p = f'{TEX}/ctry_{name}.png'; fn().convert('RGB').save(p); return 'ctry_' + name
def updown(tile, lo, hi, size=256, gamma=1.0, over=None):
    """a surface that is dark at the foot and light at the top: lay it with v from 0 to 1"""
    def f():
        a = np.asarray(Image.open(f'{TEX}/{tile}.png').convert('RGB').resize((size, size), Image.LANCZOS), float); t = (np.linspace(1, 0, size) ** gamma)[:, None, None]; a = a * (np.array(lo) * (1 - t) + np.array(hi) * t); return Image.fromarray(np.clip(over(a) if over else a, 0, 255).astype('uint8'))
    return f
def strata(base, light, dark, seed, beds=9):
    """a cliff seen from the front: level beds of uneven thickness, cracks, broken corners"""
    def f():
        S = 512; r = np.random.default_rng(seed); y = np.arange(S)[:, None] / S; n = lambda a, b: (lambda q: (q - q.mean()) / q.std())(nd.gaussian_filter(r.random((S, S)), (a, b), mode='wrap')); big = n(30, 46); v = (y + .006 * big) % 1; e = np.cumsum(.6 + r.random(beds)); e = np.concatenate([[0], e / e[-1]]); i = np.clip(np.searchsorted(e, v, 'right') - 1, 0, beds - 1); tone = r.random(beds)[i]; u = (v - e[i]) / (e[i + 1] - e[i]); c = mix(mix(rgb(base) + np.zeros((S, S, 3)), rgb(light), ss(.5, 1, tone) * .8), rgb(dark), ss(.55, 0, tone) * .45)
        c = c * (1 + .07 * n(1.4, 3) + .06 * n(9, 4) - .34 * np.exp(-(u / .10) ** 2) + .13 * np.exp(-((u - .25) / .12) ** 2))[..., None]; x = np.arange(S)[None] / S; off = r.random(beds)[i]; m = 4 + (off * 4).astype(int); w = (x * m + off + .05 * n(5, 5)) % 1; c *= (1 - .30 * np.exp(-((w - .5) / .016) ** 2))[..., None]; return Image.fromarray(np.clip(c, 0, 255).astype('uint8'))
    return f
def tuftlet(m, x, y, z, r, mat='ctry_sage', seed=0, n=9):
    """a dry desert tussock: stiff blades springing from one root"""
    for i in range(n):
        a = i * 2.4 + seed; l = r * (.8 + .5 * rnd(i, seed)); up = (.62, .95, 1.25)[i % 3]; w = r * .20; dx, dy = -sin(a) * w, cos(a) * w; q = (.9, .55, .22)[i % 3]; P = [(x - dx, y - dy, z - .004), (x + dx, y + dy, z - .004), (x + cos(a) * l * q, y + sin(a) * l * q, z + l * up)]; U = [(.1 + i * .1, .05), (.2 + i * .1, .05), (.15 + i * .1, .98)]; m.face(P, mat, uv=U); m.face(P[::-1], mat, uv=U[::-1])
def crenels(m, x0, x1, y, z, n, h, d, mat, fill=.60):
    """plain battlements"""
    for i in range(n): w = (x1 - x0) / n; m.box(x0 + w * (i + .5), y, z, w * fill, d, h, mat, k=.3)
def crown(m, x, y, z, w, mat, n=3, h=.028, t=.015, d=None):
    for i in range(4):
        a, b = (w, d or w) if i % 2 == 0 else (d or w, w)
        with m.at(x, y, z, i * pi / 2): crenels(m, -a / 2, a / 2, -b / 2 + t / 2, 0, n, h, t, mat)
def foliage():
    for n, t, lo, hi in (('oak', 'leafdark', (.50, .58, .60), (1.35, 1.28, .95)), ('oaklight', 'leaf', (.55, .62, .55), (1.18, 1.14, .88)), ('shrublight', 'olive', (.6, .64, .55), (1.38, 1.34, 1.05)), ('shrub', 'olive', (.5, .55, .5), (1.2, 1.18, .95)), ('reed', 'vine', (.5, .55, .5), (1.35, 1.25, .9)), ('vinetop', 'vine', (.5, .6, .5), (1.25, 1.2, .9)), ('sage', 'dry', (.55, .58, .5), (1.15, 1.18, 1.0))): made(n, updown(t, lo, hi))
_ICO = {}
def blob(m, x, y, z, rx, ry, rz, mat, seed=0, sub=1, rough=.22, cut=-.55, f=2.0):
    """an uneven lump of leaf or rock, lit from foot to crown; what nobody sees underneath is left off"""
    if sub not in _ICO:
        import bmesh
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub + 1, radius=1); b.verts.index_update(); _ICO[sub] = ([tuple(v.co) for v in b.verts], [tuple(v.index for v in q.verts) for q in b.faces]); b.free()
    V, F = _ICO[sub]; P = []
    for a, b, c in V: k = 1 + rough * (noise3(a * f + seed * 3.7, b * f - seed * 1.3, c * f, 2) + .5 * noise3(a * f * 2.3 + seed, b * f * 2.3, c * f * 2.3, 5)) * 1.6; P.append((x + a * rx * k, y + b * ry * k, z + c * rz * k))
    for t in F:
        if sum(V[i][2] for i in t) / 3 < cut: continue
        A = [math.atan2(V[i][1], V[i][0]) for i in t]; A = [q + 2 * pi * (q < max(A) - pi) for q in A]; m.face([P[i] for i in t], mat, uv=[(q * .5, .03 + .94 * (V[i][2] + 1) / 2) for q, i in zip(A, t)])
def rocklump(m, x, y, z, r, mat='lava', seed=0, sq=.7, sub=0, turn=0): 
    """a broken stone: flat breaks, no roundness"""
    import random
    q = random.Random(seed); blob(m, x, y, z + r * sq * .25, r * (.85 + .4 * q.random()), r * (.85 + .4 * q.random()), r * sq, mat, seed, sub, .55, -.5, 1.4)
def scatter(n, seed, box, ok):
    """n places inside box that pass ok(x, y)"""
    r = np.random.default_rng(seed); o = []; k = 0
    while len(o) < n and k < n * 60:
        k += 1; x, y = box[0] + r.random() * (box[2] - box[0]), box[1] + r.random() * (box[3] - box[1])
        if ok(x, y): o.append((x, y))
    return o

# ---------- life: one skin over a spine, so that necks grow out of shoulders ----------
def skin(m, pts, mat, seg=7, side=(0, 1, 0), vmap=None, caps=True, arc=None, grow=0):
    """a body: rings (x, y, z, half width, half height) threaded on a path. arc: only part of the way round (cloth over a back)"""
    P = [Vector(p[:3]) for p in pts]; S = Vector(side); R = []; A = [arc[0] + (arc[1] - arc[0]) * a / seg for a in range(seg + 1)] if arc else [a * 2 * pi / seg for a in range(seg)]
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.cross(S).normalized(); R.append([p + S * cos(a) * (pts[i][3] + grow) + u * sin(a) * (pts[i][4] + grow) for a in A])
    zs = [q.z for r in R for q in r]; lo, hi = (min(zs), max(zs)) if vmap is None else vmap; n = len(A); L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
    uv = lambda i, a, q: ((a / seg) if mat.startswith('ctry_robe') else L[i] * 4 + a * .1, min(.99, max(.01, (q.z - lo) / (hi - lo + 1e-6))))
    for i in range(len(P) - 1):
        for a in range(seg):
            b = a + 1 if arc else (a + 1) % seg; c = [(i, a, a), (i, b, a + 1), (i + 1, b, a + 1), (i + 1, a, a)]; q = [R[j][e] for j, e, _ in c]; U = [uv(j, g, R[j][e]) for j, e, g in c]
            m.face(q, mat, uv=U)
    if caps and not arc: m.face(R[0][::-1], mat, uv=[uv(0, a, q) for a, q in enumerate(R[0])][::-1]); m.face(R[-1], mat, uv=[uv(len(P) - 1, a, q) for a, q in enumerate(R[-1])])
HIDES = {'camel': ('#cf9a62', .62, 1.14), 'camelpale': ('#e2bd8b', .66, 1.1), 'cameldark': ('#8d5b36', .6, 1.15), 'donkey': ('#9a8c80', .62, 1.15), 'ox': ('#a35f38', .6, 1.15), 'oxpale': ('#dcc19a', .6, 1.1), 'goat': ('#2e2726', .7, 1.3), 'goatbrown': ('#7d4f30', .6, 1.2), 'gazelle': ('#d99f5d', 1.0, 1.05), 'horse': ('#7b4326', .6, 1.2), 'horsegrey': ('#d8d2c8', .6, 1.05), 'dog': ('#e3c08e', .7, 1.1), 'sheep': ('#f1e6cf', .6, 1.06), 'sheepdark': ('#5b4536', .6, 1.2)}
ROBES = [('#b3163c', '#f0c05a', '#7d0f2c'), ('#efe0c2', '#1f8f92', '#c9a877'), ('#1f8f92', '#f3dfae', '#15606e'), ('#6a2383', '#f0be55', '#45145c'), ('#e0a030', '#b3163c', '#b0701c'), ('#2f4f93', '#efe0c2', '#1f3468')]
def _robe(c, trim, cloak):
    from PIL import ImageDraw
    im = Image.new('RGB', (128, 128), c); d = ImageDraw.Draw(im); d.polygon([(0, 40), (70, 0), (128, 0), (128, 34), (60, 88), (0, 96)], fill=cloak); d.line([(0, 96), (60, 88), (128, 34)], fill=trim, width=4); d.rectangle([0, 112, 128, 119], fill=trim); d.line([(20, 78), (88, 78)], fill=trim, width=3)
    a = np.asarray(im, float); x = np.arange(128)[None]; f = (.86 + .16 * np.cos(x / 128 * 2 * np.pi * 9)) * (.66 + .46 * np.linspace(1, 0, 128)[:, None]); return Image.fromarray(np.clip(a * f[..., None], 0, 255).astype('uint8'))
def _gazhide():
    im = Image.new('RGB', (64, 64), '#cf9656'); from PIL import ImageDraw; d = ImageDraw.Draw(im); d.rectangle([0, 33, 64, 37], fill='#6b4327'); d.rectangle([0, 37, 64, 44], fill='#f6ead2'); d.rectangle([0, 44, 64, 64], fill='#d8a667'); return im.resize((64, 64))
def living():
    for n, (c, lo, hi) in HIDES.items(): made('hide_' + n, (lambda: _gazhide()) if n == 'gazelle' else lambda c=c, lo=lo, hi=hi: Image.fromarray(np.clip(np.asarray(tx.plaster(64, c, 5, .12, 90), float) * np.linspace(hi, lo, 64)[:, None, None], 0, 255).astype('uint8')))
    for i, r in enumerate(ROBES): made(f'robe{i}', lambda r=r: _robe(*r))
def folk(m, x, y, z, c=0, h=.088, turn=0, pose='stand', head=None, pole=None):
    """someone in a long tunic and mantle. turn 0 looks at the viewer (-y). pose: stand, work (both hands out), lift, sit, lead"""
    with m.at(x, y, z, turn, h / .088):
        M = f'ctry_robe{c % 6}'; X = (1, 0, 0); q = .0
        if pose == 'sit': skin(m, [(0, 0, 0, .022, .020), (0, -.004, .012, .021, .019), (0, .002, .026, .0135, .011), (0, .003, .038, .0165, .0095), (0, .003, .044, .006, .006)], M, 8, X); q = -.027
        else: skin(m, [(0, 0, 0, .0185, .0150), (0, 0, .022, .0155, .0125), (0, -.0005, .043, .0125, .0098), (0, 0, .058, .0155, .0098), (0, 0, .0655, .0125, .0082), (0, 0, .069, .005, .005)], M, 7, X)
        cloth = head or ['#f0e4cc', '#3a2722', '#c9973a', '#f0e4cc', '#3a2722', '#8e1f3a'][(c * 5 + 1) % 6]; m.lathe(0, -.0015, .066 + q, [(.0045, 0), (.0078, .0055), (.0074, .013), (.0035, .0175)], 6, '#b57a52'); m.lathe(0, .0012, .070 + q, [(.0096, -.003), (.0100, .006), (.0088, .0135), (0, .0180)], 6, cloth, a0=-.5, a1=pi + .5) if cloth != '#3a2722' else m.lathe(0, .0006, .0735 + q, [(.0089, 0), (.0086, .007), (.0045, .0125), (0, .0135)], 6, cloth)
        arm = {'stand': [(.018, -.003, .040), (.012, -.012, .034)], 'work': [(.017, -.012, .044), (.010, -.024, .044)], 'lift': [(.019, -.008, .066), (.010, -.013, .084)], 'sit': [(.018, -.008, .030), (.010, -.018, .020)], 'lead': [(.018, -.012, .047), (.014, -.026, .050)]}[pose]
        for s in (-1, 1):
            A = arm if not (pose == 'lead' and s < 0) else [(.018, -.003, .040), (.016, -.008, .030)]; y0 = .061 if pose != 'sit' else .035; m.tube([(s * .0125, 0, y0)] + [(s * a, b, c2) for a, b, c2 in A], .0042, ROBES[c % 6][0], 4, r1=.0030); e = A[-1]; m.lathe(s * e[0], e[1], e[2] - .003, [(.0036, 0), (0, .006)], 4, '#b57a52')
        if pole: m.tube([(.016, -.014, 0), (.014, -.014, pole)], .0025, 'timber', 4)
def quad(m, x, y, z, turn=0, k=1, hide='donkey', H=.060, L=.086, W=.015, B=.018, neck=(.022, .026), head=(.026, -.010), nr=.0075, leg=.0036, ears=.012, horns=None, tail=.03, mane=None, belly=None, graze=False, wool=False, dark=None, hump=0):
    """a four-legged animal facing +x: H height at the shoulder, L length of the body"""
    h = 'ctry_hide_' + hide; b = H - B; a = L / 2
    with m.at(x, y, z, turn, k):
        nx, nz = (neck[0] * 1.25, -H * .42) if graze else neck; hx, hz = (head[0] * .45, -abs(head[0]) * .8) if graze else head; e = (a + nx, b + B * .5 + nz)
        S = [(-a - B * .25, 0, b + B * .25, W * .3, B * .35), (-a + B * .1, 0, b + B * .05, W * .85, B * .86), (-a * .4, 0, b, W, B), (0, 0, b - B * .06, W * 1.06, B * 1.0), (a * .45, 0, b + hump * .4, W, B * 1.02 + hump * .6), (a - B * .15, 0, b + B * .1, W * .82, B * .92), (a + nx * .35, 0, b + B * .5 + nz * .35, nr * 1.15, nr * 1.75), (a + nx * .8, 0, b + B * .5 + nz * .82, nr * .86, nr * 1.2), (e[0] + nr * .3, 0, e[1], nr * .92, nr * 1.05), (e[0] + hx * .5, 0, e[1] + hz * .5, nr * .78, nr * .82), (e[0] + hx * .92, 0, e[1] + hz * .92, nr * .55, nr * .55), (e[0] + hx, 0, e[1] + hz, nr * .32, nr * .32)]
        if wool: blob(m, -a * .05, 0, b + .001, a * 1.12, W * 1.32, B * 1.22, h, int(abs(x * 977 + y * 313)) % 40, 1, .13, -.8, 2.6); skin(m, S[5:], dark or h, 6, vmap=(0, H * 1.3))
        else: skin(m, S, h, 7, vmap=(0, H * 1.25))
        for X in (-a + B * .35, a - B * .45):
            for q in (-1, 1): back = X < 0; skin(m, [(X, q * W * .62, b - B * .2, leg * 1.5, leg * (2.3 if back else 1.8)), (X + (-.05 if back else .03) * H, q * W * .68, b * .5, leg * 1.05, leg * 1.15), (X + .03 * H, q * W * .68, 0, leg * .98, leg * 1.15)], dark or h, 4, vmap=(0, H * 1.25))
        u = (e[0] + nr * .1, e[1] + nr * .6)
        for q in (-1, 1):
            if ears: m.tube([(u[0], q * nr * .6, u[1]), (u[0] - ears * .35, q * (nr * .6 + ears * .45), u[1] + ears * (.9 if ears > .013 else .25))], nr * .30, dark or h, 4, r1=nr * .12)
            if horns == 'ox': m.tube([(u[0] + .001, q * nr * .5, u[1]), (u[0] + .003, q * nr * 2.1, u[1] + nr * .5), (u[0] + .009, q * nr * 2.3, u[1] + nr * 1.9)], nr * .26, '#ece0c4', 5, r1=nr * .08)
            if horns == 'goat': m.tube([(u[0] + .001, q * nr * .4, u[1]), (u[0] - nr * .7, q * nr * .8, u[1] + nr * 1.7), (u[0] - nr * 2.1, q * nr * 1.3, u[1] + nr * 1.9)], nr * .27, '#b9a684', 5, r1=nr * .08)
            if horns == 'gazelle': m.tube([(u[0] + .001, q * nr * .4, u[1]), (u[0] - nr * .7, q * nr * .6, u[1] + nr * 1.9), (u[0] - nr * .3, q * nr * .75, u[1] + nr * 3.2)], nr * .25, '#3a2c26', 4, r1=nr * .1)
        if mane: m.tube([(a - B * .1, 0, b + B * .95), (a + nx * .5, 0, b + B * .5 + nz * .5 + nr * 1.5), (e[0], 0, e[1] + nr * 1.1)], nr * .42, mane, 4)
        if tail: m.tube([(-a - B * .2, 0, b + B * .45), (-a - B * .55, 0, b - tail * .2), (-a - B * .5, 0, b - tail * .8)], .0024, mane or dark or h, 4)
def flock(m, x, y, z, turn=0, k=1, pale=True, graze=False): quad(m, x, y, z, turn, k, 'sheep' if pale else 'sheepdark', H=.044, L=.050, W=.0135, B=.0155, neck=(.009, .010), head=(.016, -.007), nr=.0062, leg=.0029, ears=.008, tail=0, wool=True, dark='ctry_hide_sheepdark' if pale else 'ctry_hide_sheepdark', graze=graze)
def nanny(m, x, y, z, turn=0, k=1, brown=False, graze=False): quad(m, x, y, z, turn, k, 'goatbrown' if brown else 'goat', H=.046, L=.052, W=.0095, B=.0125, neck=(.011, .016), head=(.015, -.007), nr=.0052, leg=.0027, ears=.008, horns='goat', tail=.008, graze=graze)
def ass(m, x, y, z, turn=0, k=1, load=None, graze=False):
    quad(m, x, y, z, turn, k, 'donkey', L=.076, W=.0172, B=.0195, ears=.0155, mane='#3c342f', graze=graze)
    if load:
        with m.at(x, y, z, turn, k): [m.box(-.004, q * .024, .034, .036, .017, .024, load, k=.08, bev=.005) for q in (-1, 1)]; m.box(-.004, 0, .061, .038, .030, .006, 'leatherdark', bev=.002)
def bull(m, x, y, z, turn=0, k=1, pale=False, graze=False): quad(m, x, y, z, turn, k, 'oxpale' if pale else 'ox', H=.072, L=.104, W=.020, B=.0245, neck=(.022, .012), head=(.028, -.014), nr=.0108, leg=.0052, ears=.010, horns='ox', tail=.045, hump=.006, graze=graze)
def gaz(m, x, y, z, turn=0, k=1, graze=False): quad(m, x, y, z, turn, k, 'gazelle', H=.052, L=.060, W=.0105, B=.0135, neck=(.013, .018), head=(.018, -.007), nr=.0050, leg=.0023, ears=.010, horns='gazelle', tail=.010, graze=graze)
def steed(m, x, y, z, turn=0, k=1, grey=False, rider=None):
    quad(m, x, y, z, turn, k, 'horsegrey' if grey else 'horse', H=.080, L=.098, W=.018, B=.0215, neck=(.030, .038), head=(.032, -.016), nr=.0095, leg=.0044, ears=.010, tail=.05, mane='#2a1a14' if not grey else '#8d867c')
    if rider is not None:
        with m.at(x, y, z, turn, k): skin(m, [(-.018, 0, .0585, .019, .023), (.016, 0, .0585, .019, .023)], 'silkred', 6, arc=(-.5, pi + .5), grow=.0015); folk(m, 0, 0, .066, rider, .078, pi / 2, 'sit'); [m.tube([(0, q * .012, .078), (.010, q * .0225, .058), (.004, q * .0225, .038)], .005, '#efe0c2', 5, r1=.0035) for q in (-1, 1)]
def hound(m, x, y, z, turn=0, k=1): quad(m, x, y, z, turn, k, 'dog', H=.034, L=.040, W=.0055, B=.0082, neck=(.010, .012), head=(.016, -.003), nr=.0038, leg=.0019, ears=.006, tail=.018)
def dromedary(m, x, y, z, turn=0, k=1, hide='camel', load='silkred', lying=False, rider=None, rope=None):
    """a one-humped camel facing +x, about .24 long at k=1, with a saddle cloth and lashed bales"""
    h = 'ctry_hide_' + hide; d = -.064 if lying else 0
    with m.at(x, y, z, turn, k):
        S = [(-.083, .100, .006, .008), (-.075, .101, .019, .021), (-.056, .102, .026, .030), (-.034, .107, .0285, .035), (-.014, .117, .026, .046), (.003, .117, .025, .046), (.022, .106, .027, .035), (.044, .101, .026, .031), (.062, .100, .020, .026), (.080, .098, .0125, .018), (.096, .105, .0095, .0145), (.107, .124, .0082, .0122), (.112, .148, .0078, .0105), (.116, .166, .0088, .0105), (.126, .174, .0094, .0098), (.140, .170, .0076, .0080), (.153, .164, .0058, .0060), (.158, .162, .003, .003)]
        skin(m, [(a, 0, b + d, w, g) for a, b, w, g in S], h, 8, vmap=(d, .175 + d))
        for X in (-.056, .050):
            for q in (-1, 1):
                if lying: skin(m, [(X, q * .020, .040, .011, .014), (X + .026, q * .026, .012, .009, .010), (X - .02, q * .027, .007, .007, .007)], h, 6, vmap=(0, .12))
                else: back = X < 0; skin(m, [(X, q * .014, .096, .010, .018 if back else .013), (X + (-.006 if back else .002), q * .0165, .056, .0066, .0078), (X + (.002 if back else 0), q * .0165, .016, .0048, .0052), (X + .002, q * .0165, 0, .0074, .0086)], h, 5, vmap=(0, .175))
        m.tube([(-.082, 0, .106 + d), (-.090, 0, .086 + d), (-.088, 0, .066 + d)], .0030, h, 4)
        for q in (-1, 1): m.tube([(.120, q * .006, .180 + d), (.114, q * .009, .189 + d)], .0026, h, 4, r1=.001)
        if load:
            skin(m, [(-.040, 0, .1055 + d, .0285, .034), (-.014, 0, .117 + d, .026, .046), (.003, 0, .117 + d, .025, .046), (.030, 0, .104 + d, .0275, .034)], load, 8, arc=(-.35, pi + .35), grow=.003)
            for q in (-1, 1):
                with m.at(-.006, q * .0435, .086 + d, 0, 1, tilt=q * .22): m.box(0, 0, 0, .066, .027, .046, load, k=.07, bev=.008); [m.box(t, 0, -.001, .006, .0295, .0485, 'leatherdark', k=.1, bev=.007) for t in (-.018, .018)]
            m.tube([(-.040, .0, .150 + d), (.032, .0, .146 + d)], .0115, 'leather', 6, k=.1)
        if rider is not None: folk(m, -.004, 0, .160 + d, rider, .085, pi / 2, 'sit')
        if rope: m.tube([(.150, 0, .158 + d), ((.150 + rope[0]) / 2, rope[1] / 2, (.14 + rope[2]) / 2 + d), rope], .0022, '#5e452e', 4)

# ---------- Desert of Safa ----------
def _carving(d, S, x, y, k, kind, ink):
    """pecked figures in the Safaitic manner: thin legs, bold bodies. x y: the middle, in parts of the picture"""
    P = lambda a, b: ((x + a * k) * S, (y + b * k * 1.0) * S); w = lambda t: max(2, int(t * k * S)); ln = lambda pts, t: d.line([P(*p) for p in pts], fill=ink, width=w(t), joint='curve')
    if kind == 'camel':
        ln([(-.34, -.02), (-.2, -.1), (-.06, -.3), (.08, -.1), (.24, -.04), (.36, -.16), (.42, -.42), (.58, -.4)], .085); ln([(-.34, -.02), (.26, 0)], .13)
        for a, b in ((-.34, -.38), (-.24, -.2), (.2, .18), (.28, .36)): ln([(a, 0), (b, .28), (b - .02, .5)], .05)
        ln([(-.38, -.04), (-.48, .16)], .035)
    if kind == 'lion':
        ln([(-.36, 0), (.26, -.04)], .16); d.ellipse([*P(.2, -.3), *P(.5, .06)], fill=ink); ln([(.46, -.14), (.6, -.08)], .09); ln([(-.38, -.02), (-.56, -.2), (-.46, -.42), (-.34, -.4)], .045)
        for a, b in ((-.34, -.42), (-.26, -.18), (.16, .1), (.26, .38)): ln([(a, 0), (b, .24), (b + .04, .42)], .06)
        for i in range(7): a = -2.5 + i * .5; ln([(.35 + .17 * cos(a), -.12 + .18 * sin(a)), (.35 + .27 * cos(a), -.12 + .28 * sin(a))], .03)
    if kind == 'rider':
        ln([(-.3, 0), (.24, -.02), (.36, -.24), (.5, -.2)], .09); ln([(-.02, -.06), (0, -.34)], .07); d.ellipse([*P(-.07, -.5), *P(.07, -.35)], fill=ink); ln([(-.3, -.42), (.62, -.3)], .025)
        for a, b in ((-.28, -.36), (-.2, -.12), (.16, .1), (.22, .34)): ln([(a, 0), (b, .22), (b - .03, .42)], .045)
def _carved():
    from PIL import ImageDraw, ImageFilter
    S = 512; im = Image.open(f'{TEX}/basaltplain.png').convert('RGB').resize((S, S)); im = Image.fromarray((np.asarray(im, float) * .8).astype('uint8')); g = Image.new('L', (S, S), 0); d = ImageDraw.Draw(g)
    _carving(d, S, .32, .36, .46, 'camel', 255); _carving(d, S, .70, .68, .42, 'lion', 255); _carving(d, S, .27, .76, .30, 'rider', 255); _carving(d, S, .77, .28, .26, 'camel', 255)
    a = np.asarray(g.filter(ImageFilter.GaussianBlur(1.2)), float) / 255; r = np.random.default_rng(3).random((S, S)); a = np.clip(a * 1.1 - .28 * (nd.gaussian_filter(r, 1.2) > .52), 0, 1)[..., None]; return Image.fromarray((np.asarray(im, float) * (1 - a) + rgb('#e2c49a') * a).astype('uint8'))
def _slabrock(m, x, y, z, w, h, d, mat, face, seed, turn=0, lean=.25):
    """a split block whose broad front face is dressed by nature: the picture goes there"""
    with m.at(x, y, z, turn, tilt=-lean):
        o = [(-.5, 0), (.48, -.02), (.53, .45), (.36, .96), (-.1, 1.03), (-.44, .86), (-.55, .4)]; n = len(o); F = [(a * w, 0, b * h) for a, b in o]; m.face(F, face, uv=[(a * .88 + .5, .04 + b * .9) for a, b in o])
        r = [(a * w * (1.06 + .1 * rnd(i, seed)), d * (.3 + .2 * rnd(i, seed + 1)), b * h * (1.0 - .05 * rnd(i, seed + 2))) for i, (a, b) in enumerate(o)]; q = [(a * w * .8, d * (.8 + .4 * rnd(i, seed + 3)), b * h * .72) for i, (a, b) in enumerate(o)]
        for A, B in ((F, r), (r, q)):
            for i in range(n): j = (i + 1) % n; m.face([A[j], A[i], B[i], B[j]], mat, k=.3)
        m.face(q[::-1], mat, k=.3)
def fold(m, L, x, y, r, n=17, gap=-1.2, seed=0, mat='lava', rows=2, hh=.03):
    """a sheepfold: a ring of piled field stones with one way in"""
    for j in range(rows):
        for i in range(n):
            a = 2 * pi * (i + .5 * j) / n
            if abs((a - gap + pi) % (2 * pi) - pi) < .34: continue
            u, v = x + r * cos(a) * (1 + .06 * rnd(i, seed)), y + r * .92 * sin(a); rocklump(m, u, v, L.z(u, v) + j * hh * .75, hh * (.72 + .3 * rnd(i, seed + j)), mat, i + j * 31 + seed * 7, .8)
def safa():
    """a dead cinder cone, rust over black, broken open to the south where its lava ran out"""
    m = Model('safa'); m.smooth = 64; foliage(); living(); made('carved', _carved); C1, C2, C3 = (-.16, .24), (.55, .42), (-.73, .30)
    way = curve([(-.10, .08), (.02, -.12), (.26, -.24), (.42, -.44), (.62, -.56), (.84, -.62)]); arm = curve([(.1, -.18), (-.02, -.38), (-.08, -.6), (-.02, -.8)])
    def cone(X, Y, c, H, rc, w, deep, breach, cut, seed, n=15):
        x, y = X - c[0], Y - c[1]; r = np.hypot(x, y * 1.06); a = np.arctan2(y, x); ca, sa = np.cos(a), np.sin(a); w2 = w * (1 + .30 * turb(ca + 5, sa, 1.3, seed)); rc2 = rc * (1 + .16 * turb(ca, sa + 4, 1.5, seed + 1)); op = np.exp(-((np.angle(np.exp(1j * (a - breach)))) / .46) ** 2); top = H * (1 + .17 * turb(ca, sa, 1.1, seed + 2, 2)) * (1 - cut * op)
        u = np.clip(1 - (r - rc2) / w2, 0, 1); out = top * (.60 * u + .40 * u ** 2.3); g = np.abs(np.sin(a * n / 2 + 1.5 * turb(X, Y, 3, seed + 4))) ** .7; out = out - .17 * H * (1 - g) * np.sin(np.pi * np.clip(1 - u, 0, 1)) ** .8 * (.6 + .6 * turb(ca, sa, 3, seed + 6, 2)); i = np.clip(r / rc2, 0, 1); inn = top - (deep * (1 - op * .62)) * (1 - i ** 2.2); k = .022; return -k * np.logaddexp(-inn / k, -out / k) + k * .5
    def height(X, Y):
        z = .030 + .020 * turb(X, Y, 3, 3); d, t = toline(X, Y, way); d = d + .034 * turb(X, Y, 5, 11); w = .10 + .10 * t; f1 = 1 - ss(w * .86, w * 1.08, d); d2, t2 = toline(X, Y, arm); d2 = d2 + .04 * turb(X, Y, 6, 12); f2 = 1 - ss(.085, .115, d2); f = np.maximum(f1, f2)
        rope = .5 + .5 * np.sin(t * 74 + 30 * d * d / w + 2 * turb(X, Y, 3, 9)); lava = f * (.052 + .022 * rope * f1 + .034 * np.exp(-((d - w * .80) / .028) ** 2) * f1 + .016 * turb(X, Y, 12, 8, 3, True)); s.flowmask = f
        old = ss(-.02, .22, turb(X, Y, 1.9, 21)) * .030 * (1 + .7 * turb(X, Y, 9, 6, 3, True)); z = z + old * (1 - f) + lava
        k1 = cone(X, Y, C1, .50, .205, .50, .24, -1.15, .50, 40); k2 = cone(X, Y, C2, .24, .095, .32, .11, -.7, .25, 50, 11); k3 = cone(X, Y, C3, .17, .065, .27, .06, .3, .1, 60, 9); z = np.maximum(z, np.maximum(k1, np.maximum(k2, k3)) + .02); return z - .075 * np.exp(-(((X + .50) / .25) ** 2 + ((Y + .40) / .15) ** 2) ** 1.5)
    class s: pass
    L = Land('safa', height, 1.0, .86, 4, .17, 46000, lambda Z, X, Y: Z - .018 * np.exp(-(((X + .50) / .13) ** 2 + ((Y + .41) / .075) ** 2) ** 2), fade=.80, bite=.30).add(m, 3300); up = lambda a: np.transpose(nd.zoom(a, PX / GRID, order=1, grid_mode=True, mode='nearest'))[::-1]
    def paint(p):
        p.lay('lava', k=.42); p.lay('#7c7077', .42 + .3 * p.n(5, 1)); dust = ss(-.08, .22, p.n(2.4, 15) - p.Z * 2.2 + .12 + .3 * p.n(13, 2)) * (1 - ss(.25, .5, p.S)); p.lay('packed', dust * .68, .5)
        for c, h, r0 in ((C1, .5, .22), (C2, .24, .11), (C3, .17, .08)):
            r = np.hypot(p.X - c[0], p.Y - c[1]) + .05 * p.n(4, 44); k = ss(.07, .15, p.Z) * (1 - ss(r0 * 2.1, r0 * 3.1, r)); hot = ss(.34, .86, p.Z / h + .34 * p.n(5, 17) + .25 * p.W); p.lay('#3a333c', k * .85); p.lay('lava', k * .4, .3); p.lay('scoria', k * hot, .36); p.lay('#b85a3a', k * ss(.72, 1.05, p.Z / h + .25 * p.n(7, 18)) * .6)
            inn = 1 - ss(r0 * .86, r0 * 1.0, r); p.lay('#8e3526', inn * ss(.0, .8, p.n(6, 9) + .7) * .5); p.lay('#dba06a', inn * (1 - ss(.15, .6, r / r0)) * .7); p.lay('#c9824f', inn * ss(.2, .6, p.n(3, 19, 3, True)) * .35)
        f = np.maximum(up(s.flowmask), 0) * (1 - ss(.16, .26, p.Z)); p.lay('#1f1c24', f * .88 * (.9 + .3 * p.n(14, 3))); p.lay('#8b8194', f * ss(.35, .9, p.n(13, 8, 3, True)) * .5); p.lay('#17141a', ss(.45, .85, p.W) * ss(.1, .3, p.S) * .4)
        g = p.spot(-.50, -.40, .30, .185, .5, .35); p.lay('#8c7a44', g * .8); p.lay('grass', g * ss(.1, .6, g + .2 * p.n(9, 4)), .22); p.lay('rice', p.spot(-.5, -.41, .19, .115, .5, .3), .2); p.lay('#6a5136', p.spot(-.50, -.41, .125, .075, .3, .2) * .8)
    L.paint(paint, '#5a5158', 1.3); L.water(m, oval(.145, .09, 18, 0, -.50, -.41), .018, '#1d6f78', '#3fa79d', '#c5d9a8', .012)
    fold(m, L, .30, -.64, .105, 16, 2.4, 1); fold(m, L, .475, -.70, .07, 11, 2.9, 2); fold(m, L, -.80, -.08, .09, 13, -1.0, 3)
    for i, (x, y) in enumerate([(.27, -.63), (.32, -.60), (.33, -.67), (.255, -.68), (.455, -.70), (.49, -.69), (-.80, -.07), (-.84, -.1)]): flock(m, x, y, L.z(x, y), (i % 2) * pi + .9 * (rnd(i, 4) - .5), 1.25, i % 4 != 2)
    for i, (x, y, a) in enumerate([(-.325, -.45, 2.95), (-.63, -.51, .35), (-.72, -.42, .1), (-.46, -.545, 2.75)]): flock(m, x, y, L.z(x, y), a, 1.25, i != 2, True)
    dromedary(m, -.46, -.275, L.z(-.46, -.275), -2.7, .95, 'camel', None); dromedary(m, -.23, -.34, L.z(-.23, -.34), 2.75, .95, 'camelpale', 'silkred'); folk(m, -.24, -.47, L.z(-.24, -.47), 0, .1, .4); folk(m, .15, -.66, L.z(.15, -.66), 4, .1, -.2, pole=.115)
    _slabrock(m, -.10, -.735, L.z(-.10, -.735, .015), .30, .215, .12, 'lava', 'ctry_carved', 5, -.10, .30); rocklump(m, .075, -.755, L.z(.075, -.755), .055, 'lava', 4); rocklump(m, -.29, -.72, L.z(-.29, -.72), .06, 'lava', 9); rocklump(m, -.235, -.775, L.z(-.235, -.775), .032, 'lava', 12)
    for i, (x, y) in enumerate(scatter(28, 8, (-.93, -.78, .93, .2), lambda x, y: math.hypot(x / 1, y / .84) < .90 and L.h(x, y) < .14 and math.hypot((x + .5) / .32, (y + .4) / .2) > 1 and math.hypot(x - .3, y + .64) > .16 and math.hypot(x - .47, y + .7) > .12 and math.hypot(x + .1, y + .73) > .2)): rocklump(m, x, y, L.z(x, y), .016 + .032 * rnd(i, 4) ** 2, 'lava' if i % 4 else 'scoria', i + 40)
    for i, (x, y) in enumerate(scatter(22, 5, (-.8, -.58, -.2, -.22), lambda x, y: .62 < math.hypot((x + .5) / .24, (y + .405) / .15) < 1.15)): tuftlet(m, x, y, L.z(x, y), .034 + .018 * rnd(i, 2), 'ctry_reed' if i % 3 else 'ctry_oaklight', i)
    return done(m, 1536)
# ---------- shared by the villages ----------
def ridge(m, pts, w, h, mat, seed=0, n=None):
    """a row of standing crop: an uneven crest with two leafy sides. pts carry their own ground height"""
    P = [Vector(p) for p in pts]; o = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); s = Vector((-t.y, t.x, 0)) * w / 2 * (.8 + .45 * rnd(i, seed)); e = .55 if i in (0, len(P) - 1) else 1; o.append((p + s, p + Vector((0, 0, h * e * (.72 + .5 * rnd(i, seed + 3)))), p - s))
    for i in range(len(o) - 1):
        a, b = o[i], o[i + 1]; U = lambda j, v: (j * .31 + seed * .17, v); m.face([a[0], a[1], b[1], b[0]], mat, uv=[U(i, .05), U(i, .95), U(i + 1, .95), U(i + 1, .05)]); m.face([a[2], b[2], b[1], a[1]], mat, uv=[U(i, .05), U(i + 1, .05), U(i + 1, .95), U(i, .95)])
def stand(m, L, pts, h=.036, top='ctry_barleytop', side='ctry_barley', cell=.055, turn=0, seed=0):
    """a field of standing corn: one soft heaving top, ears all round its edge. pts: its outline on the land"""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; c, s = cos(turn), sin(turn); import mathutils
    P = [Vector(p) for p in pts]; E = []
    for a, b in zip(P, P[1:] + P[:1]): n = max(1, round((b - a).length / cell)); E += [a + (b - a) * (k / n) + Vector((rnd(k, seed) - .5, rnd(k, seed + 9) - .5)) * cell * .28 for k in range(n)]
    def inside(q): return sum((a.y > q.y) != (b.y > q.y) and q.x < (b.x - a.x) * (q.y - a.y) / (b.y - a.y) + a.x for a, b in zip(E, E[1:] + E[:1])) % 2
    near = lambda q: min((mathutils.geometry.intersect_point_line(q, a, b)[0] - q).length if 0 <= mathutils.geometry.intersect_point_line(q, a, b)[1] <= 1 else min((a - q).length, (b - q).length) for a, b in zip(E, E[1:] + E[:1])); I = []
    for i in range(int((max(xs) - min(xs)) / cell) + 1):
        for j in range(int((max(ys) - min(ys)) / cell) + 1):
            q = Vector((min(xs) + (i + .5 + .3 * (rnd(i * 7 + j, seed) - .5)) * cell, min(ys) + (j + .5 * (i % 2) + .3 * rnd(j * 5 + i, seed)) * cell))
            if inside(q) and near(q) > cell * .55: I.append(q)
    n = len(E); V, _, F, *_ = mathutils.geometry.delaunay_2d_cdt([Vector(q) for q in E + I], [(k, (k + 1) % n) for k in range(n)], [], 1, 1e-6); Q = [(v.x, v.y, L.z(v.x, v.y) + h * (.80 if k < n else .95 + .22 * rnd(k, seed + 1))) for k, v in enumerate(V)]; m.sheets += 4
    for f in F:
        t = [Q[k] for k in f]; t = t if (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[2][0] - t[0][0]) * (t[1][1] - t[0][1]) > 0 else t[::-1]; m.face(t, top, uv=[((a * c + b * s) / .24, (-a * s + b * c) / .24) for a, b, _ in t], sheet=m.sheets - 3)
    ccw = sum(a.x * b.y - b.x * a.y for a, b in zip(E, E[1:] + E[:1])) > 0; l = 0
    for k in range(n):
        a, b = Q[k], Q[(k + 1) % n]; o = [(Vector(v[:2]) - sum(E, Vector((0, 0))) / n).normalized() * .006 for v in (a, b)]; w = math.hypot(a[0] - b[0], a[1] - b[1]) / .1; f = [(a[0] + o[0].x, a[1] + o[0].y, a[2] - h * .80 - .004), (b[0] + o[1].x, b[1] + o[1].y, b[2] - h * .80 - .004), b, a]; u = [(l, .03), (l + w, .03), (l + w, .97), (l, .97)]; l += w; m.face(f if ccw else f[::-1], side, uv=u if ccw else u[::-1])
def stook(m, x, y, z, h=.05, seed=0):
    """sheaves leaned together"""
    for i in range(3): a = i * 2.1 + seed; m.lathe(x + cos(a) * h * .22, y + sin(a) * h * .22, z - .002, [(h * .20, 0), (h * .13, h * .52), (h * .27, h * .92), (0, h * 1.0)], 6, 'goldthatch', k=.06)
def done(m, px, reach=1.02):
    """grow or shrink the whole thing until it fills its place"""
    k = reach / max(max(abs(v[0]), abs(v[1])) for v in m.v); m.v = [(a * k, b * k, c * k) for a, b, c in m.v]; return m, px
def croptex():
    for n, t, lo, hi in (('barley', 'barley', (.62, .58, .42), (1.22, 1.18, 1.05)), ('greens', 'greenfield', (.5, .58, .5), (1.3, 1.25, 1.0)), ('reedbed', 'vine', (.45, .5, .45), (1.3, 1.22, .8))): made(n, updown(t, lo, hi))
    def rows(tile, dark, light):
        a = np.asarray(Image.open(f'{TEX}/{tile}.png').convert('RGB').resize((256, 256), Image.LANCZOS), float); y = np.arange(256)[:, None] / 256; q = .5 + .5 * np.cos(y * 2 * np.pi * 6); return Image.fromarray(np.clip(a * (dark + (light - dark) * q ** .7)[..., None], 0, 255).astype('uint8'))
    made('barleytop', lambda: rows('barley', .66, 1.24)); made('greentop', lambda: rows('greenfield', .55, 1.2))
def tree(m, x, y, z, h, mat='ctry_oak', seed=0, n=5, spread=.34, flat=.8, trunk='wood', light=None):
    """a broad old tree: forked trunk, a few dark masses with many small sunlit clumps breaking their outline"""
    m.tube([(x, y, z - .01), (x + h * .03 * cos(seed), y, z + h * .22), (x + h * .02, y + h * .02, z + h * .5)], h * .046, trunk, 6, r1=h * .026); light = light or mat + 'light'; C = []
    for i in range(n):
        a = i * 2 * pi / max(1, n - 1) + seed * 1.3; top = i == n - 1; q = 0 if top else spread * h * (.72 + .5 * rnd(i, seed)); r = h * (.20 + .08 * rnd(i, seed + 2)) * (1.15 if top else 1); zz = z + h * (.76 if top else .50 + .20 * rnd(i, seed + 4)); c = (x + cos(a) * q, y + sin(a) * q, zz); C.append((c, r))
        if not top and i % 2 == 0: m.tube([(x + h * .01, y, z + h * .24), (c[0] * .8 + x * .2, c[1] * .8 + y * .2, zz - r * .3)], h * .020, trunk, 4, r1=h * .011)
        blob(m, *c, r, r, r * flat, mat, seed * 7 + i, 1 if top or i % 2 else 0, .34, -.5, 2.6)
    for i in range(n * 2 + 2):
        (a, b, c), r = C[i % n]; q = i * 2.4 + seed; e = .25 + .55 * rnd(i, seed + 8); k = r * (.50 + .22 * rnd(i, seed + 6)); blob(m, a + cos(q) * r * .74 * cos(e), b + sin(q) * r * .74 * cos(e), c + r * flat * .80 * sin(e), k * 1.08, k * 1.08, k * .86, light if i % 3 else mat, i + seed * 3, 0, .26, -.5, 2)
def reeds(m, L, x, y, n=12, h=.085, seed=0, low=None, wide=1.6):
    """a clump of reeds: separate bent blades, some with brown heads"""
    for i in range(n):
        a = i * 2.4 + seed; r = .0105 * math.sqrt(i + .5); u, v = x + r * cos(a) * wide, y + r * sin(a); z = max(L.z(u, v), low if low is not None else -1) - .004; hh = h * (.65 + .6 * rnd(i, seed)); b = a + .8; w = .0052; dx, dy = -sin(b) * w, cos(b) * w; e = .16 * hh; mid = (u + cos(a) * e * .4, v + sin(a) * e * .4, z + hh * .6); tip = (u + cos(a) * e * 1.5, v + sin(a) * e * 1.5, z + hh)
        P = [(u - dx, v - dy, z), (u + dx, v + dy, z), (mid[0] + dx * .9, mid[1] + dy * .9, mid[2]), tip, (mid[0] - dx * .9, mid[1] - dy * .9, mid[2])]; U = [(.1 + i * .1, .02), (.16 + i * .1, .02), (.16 + i * .1, .6), (.13 + i * .1, .98), (.1 + i * .1, .6)]; m.face(P, 'ctry_reedbed', uv=U); m.face(P[::-1], 'ctry_reedbed', uv=U[::-1])
        if i % 5 == 1: m.lathe(mid[0], mid[1], mid[2] + hh * .30, [(.0015, 0), (.0042, .006), (.0038, .020), (0, .025)], 5, '#6f4729')
def flames(m, x, y, z, s=1, seed=0):
    """a fire: hot tongues over glowing wood"""
    for i in range(5): a = i * 1.257 + seed; m.tube([(x + cos(a) * .022 * s, y + sin(a) * .022 * s, z + .003), (x - cos(a) * .006 * s, y - sin(a) * .006 * s, z + .012 * s)], .0042 * s, '#4a2c1e', 4)
    for i, (r, h, c) in enumerate([(.0135, .046, '#f2681e'), (.0085, .038, '#ffc23c'), (.008, .030, '#ff8f24'), (.007, .026, '#ffdd6a')]): a = i * 2.3 + seed; q = (0, .007, .009, .008)[i] * s; m.lathe(x + cos(a) * q, y + sin(a) * q, z + .004 * s, [(r * .6 * s, 0), (r * s, h * .25 * s), (r * .5 * s, h * .66 * s), (0, h * s)], 5, c)
def well(m, x, y, z, r=.05, mat='goldpale', beam=True):
    """a stone well-head with worn kerb, a pole frame and a skin bucket"""
    m.lathe(x, y, z, [(r * 1.18, 0), (r * 1.1, r * .62), (r * 1.2, r * .66), (r * 1.14, r * .9), (r * .76, r * .9), (r * .72, r * .5)], 12, mat, k=.1); m.water(oval(r * .75, r * .75, 12, 0, x, y), z + r * .52, '#2f8a8e')
    if beam:
        for q in (-1, 1): m.tube([(x + q * r * 1.35, y, z), (x + q * r * 1.1, y, z + r * 3.0)], r * .11, 'timber', 5)
        m.tube([(x - r * 1.35, y, z + r * 2.85), (x + r * 1.35, y, z + r * 2.85)], r * .10, 'timber', 5); m.tube([(x, y, z + r * 2.8), (x, y, z + r * 1.3)], r * .045, '#6b5137', 4); m.lathe(x, y, z + r * .95, [(r * .16, 0), (r * .26, r * .2), (r * .2, r * .42)], 6, 'leatherdark')
def pot(m, x, y, z, h=.03, c='#b4683c'): m.lathe(x, y, z, [(h * .2, 0), (h * .40, h * .34), (h * .42, h * .58), (h * .17, h * .84), (h * .23, h), (0, h * .96)], 7, c)
def yard(m, L, pts, h=.045, t=.018, mat='adobeplain', cap='adobepale', gaps=()):
    """a low mud wall that follows the ground, with a rounded pale coping"""
    for i, ((a, b), (c, d)) in enumerate(zip(pts, pts[1:])):
        if i in gaps: continue
        z = min(L.z(a, b), L.z(c, d)) - .006; l = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, z, math.atan2(d - b, c - a)): m.box(0, 0, 0, l + t * .9, t, h, mat, k=.2, taper=1); m.box(0, 0, h, l + t * 1.15, t * 1.3, .009 + .002 * rnd(i, 3), cap, k=.3, bev=.004)

# ---------- the beehive village ----------
def _hivewall():
    """mud plaster laid in rings by hand, rain-streaked, darker where the splash reaches"""
    S = 256; v = np.linspace(1, 0, S)[:, None]; r = np.random.default_rng(6); n = nd.gaussian_filter(r.random((S, S)), (1.2, 7), mode='wrap'); n = (n - n.mean()) / n.std(); st = nd.gaussian_filter(r.random((S, S)), (26, 1.6), mode='wrap'); st = (st - st.mean()) / st.std(); ring = .5 + .5 * np.cos(v * 2 * np.pi * 15 + .7 * nd.gaussian_filter(n, 5) * 6)
    c = rgb('#e4c79a') * (1 - v[..., None]) ** 0 * (.80 + .26 * v ** .7)[..., None]; c = c * (1 + .05 * n + .075 * st * (v > .05) - .09 * ring ** 3)[..., None]; c = mix(c, rgb('#a87648'), ((1 - ss(.0, .16, v)) * .6)[..., None] * np.ones((S, S, 1))); return Image.fromarray(np.clip(c, 0, 255).astype('uint8'))
def hive(m, x, y, z, r, h, turn=0, door=True, seed=0, seg=14):
    """a beehive house: a low square room that turns into a tall pointed dome"""
    with m.at(x, y, z, turn):
        b = h * .24; w = r * 2.06; m.box(0, 0, -.015, w, w, b + .015, 'adobeplain', 'adobepale', k=.22, taper=.97, bev=.007); P = [(r * .965 * (1 - t) ** .60 * (1 + .10 * sin(pi * t) * (1 - t)), b - .004 + (h - b) * t) for t in (0, .14, .30, .47, .64, .80, .92, 1)]; L = [0]; P[-1] = (0, P[-1][1]); pl = lambda a: 1 + .018 * sin(3 * a + seed) + .012 * sin(7 * a + seed * 2)
        for (a0, z0), (a1, z1) in zip(P, P[1:]):
            for j in range(seg):
                q0, q1 = 2 * pi * j / seg, 2 * pi * (j + 1) / seg; c = [(q0, a0, z0, j), (q1, a0, z0, j + 1), (q1, a1, z1, j + 1), (q0, a1, z1, j)]; c = c[:3] if a1 < 1e-5 else c; m.face([(rr * pl(q) * cos(q), rr * pl(q) * sin(q), zz) for q, rr, zz, _ in c], 'ctry_hive', uv=[(u / seg * 2 + seed * .13, .02 + .96 * (zz - b) / (h - b)) for _, _, zz, u in c])
        m.lathe(0, 0, h - r * .16, [(r * .20, 0), (r * .17, r * .11), (r * .10, r * .12), (0, r * .05)], 7, 'adobepale', mats=['adobepale', 'adobeplain', '#3b261b'])
        for k, (t, n) in enumerate(((.26, 3), (.50, 2)) if r > .085 else ()):  # the steps left sticking out for whoever mends the roof
            for j in range(n): a = -pi / 2 + (j - (n - 1) / 2) * 1.05; rr = r * .965 * (1 - t) ** .60 * (1 + .10 * sin(pi * t) * (1 - t)); m.box(rr * cos(a) * 1.01, rr * sin(a) * 1.01, b + (h - b) * t, .020, .011, .008, '#b98e5e', turn=a)
        if door: m.box(0, -w * .492, -.006, r * .62, .012, b * .84 + .006, '#3b261b'); m.box(0, -w * .5, b * .80, r * .9, .020, .012, 'timber', k=.1); [m.box(q * r * .40, -w * .495, -.006, .014, .018, b * .84, 'limewash', k=.1) for q in (-1, 1)]; m.box(r * .12, -w * .515, -.004, r * .34, .008, b * .74, 'timberpale' if seed % 2 else '#2f7f88', k=.1, turn=-.5)
def beehives():
    """a village of mud beehive houses in barley country, at threshing time"""
    m = Model('beehives'); m.smooth = 64; foliage(); living(); croptex(); made('hive', _hivewall); T = (.06, -.50)
    def height(X, Y): r = np.hypot(X / .74, (Y - .12) / .50); return .030 + .022 * (1 - ss(.55, 1.05, r)) + .016 * turb(X, Y, 2.6, 5) + .005 * turb(X, Y, 9, 6)
    def after(Z, X, Y): k = 1 - ss(.15, .2, np.hypot(X - T[0], (Y - T[1]) * 1.1)); Z = Z * (1 - k) + .042 * k; return Z + .010 * np.exp(-((np.hypot(X - T[0], (Y - T[1]) * 1.1) - .185) / .014) ** 2)
    L = Land('beehives', height, 1.0, .80, 3, .09, 12000, after, bite=.2).add(m, 800)
    fields = [(-.52, -.50, .60, .26, .10), (.66, -.34, .40, .36, -.14), (-.80, .12, .22, .42, .05), (.80, .20, .22, .40, -.08), (-.05, .66, .9, .14, .02)]
    def paint(p):
        p.lay('packed', k=.5); p.lay('dry', ss(-.05, .3, p.n(3, 4) + .35 * ss(.5, .8, p.t)) * .75, .24); v = 1 - ss(.62, .95, np.hypot(p.X / .74, (p.Y - .1) / .52) + .1 * p.n(4, 2)); p.lay('#d9b889', v * .75); p.lay('#c79c6b', v * ss(.0, .4, p.n(8, 6)) * .4)
        for i, (x, y, w, d, a) in enumerate(fields): k = inbox(p.X + .012 * p.n(5, 2), p.Y, x, y, w, d, a, .02); p.rows(k, 'earth', 'barley' if i != 2 else 'greenfield', a + pi / 2, .036, .25)
        for q, w in ((curve([(-1, -.24), (-.5, -.20), (-.1, -.20), (.35, -.14), (1, -.10)]), .030), (curve([(.0, -.2), (-.16, -.5), (-.1, -.85)]), .022), (curve([(.0, -.2), (.05, .1), (-.02, .55)]), .022)): p.lay('#e6caa0', p.near(q, w, .03, .012) * .85); p.lay('#b98d60', p.near(q, .004, .006, .01) * .3)
        r = np.hypot(p.X - T[0], (p.Y - T[1]) * 1.1); p.lay('goldthatch', 1 - ss(.155, .18, r + .02 * p.n(9, 5)), .2); p.lay('#f2dc92', (1 - ss(.10, .17, r)) * ss(.2, .8, .5 + .5 * np.sin(r * 190)) * .5)
    L.paint(paint, '#c8ad69', 1.0); made_ = [(-.50, .30, .115, .36, 0), (-.27, .36, .105, .33, 0), (-.06, .40, .118, .38, 0), (.17, .385, .105, .33, 0), (.40, .34, .118, .37, -.05), (-.60, .05, .10, .31, .5), (.585, .13, .108, .33, -.5), (.37, .07, .092, .28, -.1), (-.37, .03, .092, .29, .12), (-.20, -.01, .078, .235, .05), (.215, .045, .08, .24, -.05), (.66, -.075, .078, .235, -.5), (-.655, -.15, .075, .225, .4)]
    for i, (x, y, r, h, a) in enumerate(made_): hive(m, x, y, L.z(x, y), r, h, a, True, i, 12 if r > .09 else 10)
    yard(m, L, [(-.70, -.07), (-.50, -.115), (-.30, -.115), (-.12, -.115)], .046, gaps=(1,)); yard(m, L, [(.12, -.07), (.30, -.05), (.47, -.02)], .046, gaps=(0,)); yard(m, L, [(-.39, .36), (-.385, .30)]); yard(m, L, [(.285, .36), (.29, .24), (.29, .17)], .042)
    well(m, .02, .14, L.z(.02, .14), .042, 'limestone'); folk(m, .085, .115, L.z(.085, .115), 2, .088, -1.2, 'work'); folk(m, -.055, .09, L.z(-.055, .09), 0, .088, .8, 'lift'); ass(m, .13, .20, L.z(.13, .20), 2.6, 1.05, 'leather')
    bull(m, T[0] - .05, T[1] + .065, .042, .1, .98); bull(m, T[0] - .045, T[1] + .018, .044, .1, .98, True)  # the threshing sledge goes round on the spread corn
    with m.at(T[0] - .145, T[1] + .03, .044, .1): m.box(0, 0, 0, .07, .062, .009, 'timber', k=.1, bev=.003); folk(m, 0, 0, .009, 4, .085, pi / 2, 'lead'); m.tube([(.035, 0, .006), (.14, .0, .045)], .0035, 'timber', 4)
    folk(m, T[0] + .125, T[1] - .07, .042, 5, .088, -1.0, 'work', pole=.10); blob(m, T[0] + .09, T[1] + .02, .055, .052, .048, .036, 'goldthatch', 3, 1, .2, -.3)
    for i, (x, y, h) in enumerate([(.34, -.53, .115), (.415, -.60, .085)]): z = L.z(x, y); m.lathe(x, y, z, [(h * .44, 0), (h * .52, h * .3), (h * .40, h * .75), (h * .16, h * 1.1), (0, h * 1.25)], 10, 'goldthatch', k=.13, plan=lambda a: 1 + .05 * sin(5 * a + i))
    stand(m, L, [(-.83, -.36), (-.80, -.50), (-.66, -.62), (-.46, -.60), (-.45, -.42)], .040, turn=.1, seed=2); stand(m, L, [(.48, -.22), (.50, -.47), (.66, -.50), (.86, -.33), (.88, -.16)], .040, turn=-.14, seed=5); [stook(m, a, b, L.z(a, b), .052, i) for i, (a, b) in enumerate([(-.36, -.44), (-.37, -.56), (-.27, -.53)])]; folk(m, -.44, -.36, L.z(-.44, -.36), 1, .088, .9, 'work')
    for i, (x, y) in enumerate([(-.33, -.27), (-.27, -.24), (-.25, -.30), (-.19, -.265), (-.30, -.34), (-.20, -.335)]): flock(m, x, y, L.z(x, y), -.2 + 1.2 * rnd(i, 5), 1.2, i != 3, i % 2 == 0)
    folk(m, -.385, -.29, L.z(-.385, -.29), 3, .09, 1.2, 'stand', pole=.115)
    for i, (x, y, h) in enumerate([(.30, -.105, .034), (.335, -.10, .028), (.27, -.09, .025), (-.46, -.155, .034), (-.43, -.16, .026), (-.11, .245, .03)]): pot(m, x, y, L.z(x, y), h, ('#b4683c', '#c98a58')[i % 2])
    z = L.z(.47, -.13); m.lathe(.47, -.13, z, [(.036, 0), (.034, .018), (.021, .036), (.013, .036), (.012, .02)], 9, 'adobered', k=.1); m.lathe(.47, -.13, z + .026, [(.013, 0), (0, .004)], 7, '#ff8a2a'); folk(m, .415, -.15, L.z(.415, -.15), 0, .088, 1.1, 'work')
    m.tube([(.155, -.085, L.z(.155, -.085)), (.155, -.085, .125)], .004, 'timber', 4); m.tube([(.285, -.145, L.z(.285, -.145)), (.285, -.145, .125)], .004, 'timber', 4); m.tube([(.155, -.085, .12), (.285, -.145, .12)], .002, 'timber', 4); m.both([(.17, -.092, .121), (.17, -.094, .066), (.215, -.115, .066), (.215, -.113, .121)], 'rug2', k=.08); m.both([(.226, -.118, .121), (.226, -.12, .072), (.27, -.14, .072), (.27, -.138, .121)], '#1f8f92')
    tree(m, -.79, .40, L.z(-.79, .40), .22, 'ctry_oak', 2, 5); tree(m, .72, .44, L.z(.72, .44), .20, 'ctry_oak', 4, 5)
    return done(m, 1024)
# ---------- the black tents ----------
def _hair():
    """goat-hair cloth: narrow woven strips sewn side by side, brown-black with a pale selvedge here and there"""
    S = 512; r = np.random.default_rng(4); y = np.arange(S)[:, None] / S; n = nd.gaussian_filter(r.random((S, S)), (1, 9), mode='wrap'); n = (n - n.mean()) / n.std(); c = np.zeros((S, S, 3)); k = 14
    for i in range(k):
        b = rgb(['#3a2f2c', '#2b2322', '#43352f', '#322927'][i % 4]); s = slice(i * S // k, (i + 1) * S // k); c[s] = b
        if i in (3, 10): c[i * S // k + 10:i * S // k + 18] = rgb('#cdb491')
        c[i * S // k:i * S // k + 2] *= .6
    return Image.fromarray(np.clip(c * (1 + .11 * n)[..., None], 0, 255).astype('uint8'))
def _divider():
    from PIL import ImageDraw
    im = Image.new('RGB', (256, 128), '#efe3c8'); d = ImageDraw.Draw(im); y = 0
    for h, c in ((12, '#2b2322'), (6, '#efe3c8'), (18, '#a8202e'), (4, '#efe3c8'), (22, '#2b2322'), (4, '#efe3c8'), (20, '#a8202e'), (5, '#e0a030'), (14, '#2b2322'), (6, '#efe3c8'), (17, '#a8202e')):
        d.rectangle([0, y, 256, y + h], fill=c)
        if h > 16: [d.polygon([(x, y + 3), (x + 8, y + h / 2), (x, y + h - 3), (x - 8, y + h / 2)], fill='#efe3c8' if c != '#a8202e' else '#e0a030') for x in range(8, 256, 22)]
        y += h
    return im
def hairtent(m, x, y, z, w, d, h, turn=0, bays=3, split=(.36,), rugs=('rug2', 'rug1'), seed=0):
    """a long low tent open to the front (-y): cloth slung over two rows of poles and a ridge, pulled down behind"""
    with m.at(x, y, z, turn):
        rows = ((-d * .5, h * .82), (-d * .12, h), (d * .25, h * .80), (d * .5, h * .34)); N = bays * 3
        def roof(u, v):
            V = v * (len(rows) - 1); i = min(int(V), len(rows) - 2); t = V - i; yy = rows[i][0] * (1 - t) + rows[i + 1][0] * t; zz = rows[i][1] * (1 - t) + rows[i + 1][1] * t; pole = abs(sin(u * bays * pi)); e = abs(2 * u - 1); zz = zz - h * (.13 * pole + .10 * sin(pi * t) ** 2 * .7) - h * .26 * ss(.86, 1, e); return ((u - .5) * w * (1 + .02 * sin(v * 9 + seed)), yy - (d * .05 * (1 - pole) if v == 0 else 0), float(zz))
        for s in (0, 1): m.mesh((lambda a, v: roof(a, v)) if s == 0 else (lambda a, v: (lambda p: (p[0], p[1], p[2] - .0075))(roof(1 - a, v))), N, 6, 'ctry_hair', uv=(w / .5, .8))
        for q in (0, 1):  # end walls
            E = [roof(q, v / 6) for v in range(7)]
            for a, b in zip(E[1:], E[2:]): f = [(a[0], a[1], 0), (b[0], b[1], 0), b, a]; m.both(f, 'ctry_hair', k=.5)
        B = [roof(i / N, 1) for i in range(N + 1)]
        for a, b in zip(B, B[1:]): m.both([(b[0], b[1] + .004, 0), (a[0], a[1] + .004, 0), (a[0], a[1], a[2]), (b[0], b[1], b[2])], 'ctry_hair', k=.5)
        for i in range(bays + 1):
            u = i / bays; u2 = min(.985, max(.015, u))
            for v in (0, 1 / 3): p = roof(u2, v); m.tube([(p[0], p[1], 0), (p[0], p[1], p[2] + .012)], .0042, 'timberpale', 5)
            p = roof(u2, 0); m.tube([(p[0], p[1], p[2] + .002), (p[0] + (u - .5) * .05, p[1] - h * .95, 0)], .0022, '#bda27a', 4); p = roof(u2, 1); m.tube([(p[0], p[1], p[2]), (p[0] + (u - .5) * .05, p[1] + h * .55, 0)], .0022, '#bda27a', 4)
        for q in split:
            X = (q - .5) * w; top = [roof(q, v / 4 * .84)[2] - .006 for v in range(5)]; Y = [roof(q, v / 4 * .84)[1] for v in range(5)]; Y[0] -= .03
            for i in range(4): P = [(X, Y[i], .002), (X, Y[i + 1], .002), (X, Y[i + 1], top[i + 1]), (X, Y[i], top[i] if i else top[0] * .8)]; uv = [(i / 4, .02), ((i + 1) / 4, .02), ((i + 1) / 4, .98), (i / 4, .98)]; m.face(P, 'ctry_divider', uv=uv); m.face(P[::-1], 'ctry_divider', uv=uv[::-1])
            uv = [(0, .02), (1, .02), (1, .98), (0, .98)]; P = [(X, d * .22, .002), (X + w * .22 * (1 if q < .5 else -1), d * .24, .002), (X + w * .22 * (1 if q < .5 else -1), d * .24, h * .52), (X, d * .22, h * .6)]; P = P if q < .5 else [P[1], P[0], P[3], P[2]]; m.face(P, 'ctry_divider', uv=uv)
        for i, rg in enumerate(rugs):
            X = ((i + .5) / len(rugs) - .5) * w * .84; a, b = w * .36 / len(rugs) * 1.05, d * .36; m.box(X, -d * .30, 0, a * 2, b * 2, .005, '#7d0f2c', k=.2); m.face([(X - a, -d * .30 - b, .0095), (X + a, -d * .30 - b, .0095), (X + a, -d * .30 + b, .0095), (X - a, -d * .30 + b, .0095)], rg, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
            for j in range(2): blob(m, X + (j - .5) * a * 1.2, d * .06, .018, .020, .013, .014, ('silkred', 'silkblue', 'silkgold', 'silkpurple')[(i + j + seed) % 4], j, 0, .1, -.8)
def hawk(m, x, y, z, turn=0, k=1, up=.5):
    """a falcon with its wings half open"""
    with m.at(x, y, z, turn, k):
        skin(m, [(-.026, 0, -.004, .004, .0012), (-.010, 0, .002, .005, .004), (.002, 0, .008, .006, .006), (.010, 0, .015, .004, .0045), (.016, 0, .0155, .0015, .0015)], '#6b4a34', 6)
        for q in (-1, 1): f = [(.006, q * .004, .012), (.010, q * .024, .012 + .020 * up), (-.002, q * .046, .012 + .034 * up), (-.012, q * .030, .010 + .020 * up), (-.008, q * .004, .008)]; f = f if q > 0 else f[::-1]; m.face(f, '#8a6443'); m.face([(a, b, c - .0035) for a, b, c in f][::-1], '#e6d3b0')
def tents():
    """a camp of black goat-hair tents, with camels, a fire and a falconer riding out"""
    m = Model('tents'); m.smooth = 60; foliage(); living(); made('hair', _hair); made('divider', _divider)
    class s: pass
    def height(X, Y):
        z = .030 + .020 * turb(X, Y, 2.2, 5); w = .07 * turb(X, Y, 3.5, 7, 3); rock = np.maximum(ss(.0, .62, 1 - np.hypot((X + .28) / .50, (Y - .64) / .19) + w), .62 * ss(.0, .55, 1 - np.hypot((X - .42) / .34, (Y - .62) / .15) + w)); q = rock * (1 + .22 * turb(X, Y, 2.6, 9)) * 5; fl = np.floor(q) + ss(.30, .62, q - np.floor(q)); s.rock = ss(.02, .2, rock); return z + .25 / 5 * (.25 * q + .75 * fl) + .012 * s.rock * turb(X, Y, 9, 4, 3, True)
    def after(Z, X, Y):
        for x, y, w, d, a, zz in TT: k = inbox(X, Y, x, y - .02, w * 1.02, d * 1.25, a, .07); Z = Z * (1 - k) + zz * k
        return Z + .006 * np.sin((Y * 1.1 + X * .35 + .05 * turb(X, Y, 3, 3)) * 75) * ss(.1, .4, turb(X, Y, 1.6, 31) + .12) * (1 - ss(.05, .12, Z))
    TT = [(-.42, .18, .74, .27, .07, .045), (.47, .24, .62, .25, -.10, .050), (.60, -.25, .46, .22, -.24, .040)]
    L = Land('tents', height, 1.0, .82, 7, .10, 9000, after, bite=.14, fade=.86).add(m, 2050, cliff=made('strata_rose', strata('#bd7558', '#e6b08a', '#7d4535', 5, 11)), k=.30)
    def paint(p):
        p.lay('rosesand', k=.6); p.lay('sandfloor', ss(-.1, .35, p.n(2, 4)) * .7, .5); rock = ss(.055, .10, p.Z) * ss(.18, .5, p.Y + .25 * p.S); p.lay('rockrose', rock, .4); p.lay('#efc89a', rock * (1 - ss(.15, .5, p.S)) * .5); p.lay('#9a5b41', ss(.5, 1.1, p.S) * .5 * rock); band = np.sin(p.Z * 210 + 2.5 * p.n(3, 8)); p.lay('#f3d6ae', rock * ss(.45, .9, band) * .55); p.lay('#8b4f3a', rock * ss(.5, .95, -band) * .5); p.lay('#f0cfa4', ss(.4, .8, .5 + .5 * np.sin((p.Y * 1.1 + p.X * .35 + .05 * p.n(3, 3)) * 75)) * ss(.1, .4, p.n(1.6, 31) + .12) * (1 - rock) * .45)
        for x, y, w, d, a, _ in TT: k = inbox(p.X, p.Y, x, y - .10, w * .9, d * .9, a, .10); p.lay('#b97b58', k * (.45 + .3 * p.n(8, 3)))
        p.lay('#a86e50', p.near(curve([(-.95, -.35), (-.5, -.25), (-.1, -.15), (.2, -.2), (.3, -.5), (.2, -.9)]), .022, .04, .02) * .4); p.lay('#5a4038', p.spot(.0, -.20, .07, .07, .9, .3) * .6)
    L.paint(paint, '#d9a679', 1.25)
    for i, (x, y, w, d, a, zz) in enumerate(TT): hairtent(m, x, y, L.z(x, y) + .003, w, d, (.168, .155, .135)[i], a, (4, 3, 2)[i], ((.40, .74), (.52,), (.5,))[i], (('rug2', 'rug4', 'rug1'), ('rug1', 'rug3'), ('rug3',))[i], i)
    for i, (x, y, c, a) in enumerate([(-.60, .06, 1, .2), (-.50, .065, 0, -.3), (-.36, .055, 3, .3), (.33, .12, 4, .3), (.60, .10, 5, -.2), (.58, -.345, 2, 0)]): folk(m, x, y, L.z(x, y) + .012, c, .094, a, 'sit')
    z = L.z(0, -.20); [rocklump(m, .052 * cos(i * .7), -.20 + .048 * sin(i * .7), z, .014, 'rockrose', i, .8) for i in range(9)]; flames(m, 0, -.20, z, 1.35)
    for i in range(3): a = i * 2.1 + .5; m.tube([(.045 * cos(a), -.20 + .045 * sin(a), z), (0, -.20, z + .105)], .0030, 'timber', 4)
    m.lathe(0, -.20, z + .060, [(.009, 0), (.017, .008), (.015, .020), (.017, .023), (0, .020)], 8, '#3a3130'); folk(m, -.085, -.165, L.z(-.085, -.165), 4, .094, 1.2, 'sit'); folk(m, .085, -.155, L.z(.085, -.155), 0, .094, -1.2, 'sit'); folk(m, .02, -.095, L.z(.02, -.095), 1, .094, 0, 'work')
    for i, (x, y, a, h, ly, ld) in enumerate([(-.70, -.30, .35, 'camel', False, 'silkred'), (-.50, -.46, .15, 'cameldark', True, None), (-.80, -.10, -.9, 'camelpale', True, 'silkblue'), (-.27, -.50, 2.9, 'camel', True, 'silkgold')]): dromedary(m, x, y, L.z(x, y), a, 1.15, h, ld, ly)
    x, y = .18, -.50; steed(m, x, y, L.z(x, y), -2.75, 1.28, True, 2); hawk(m, x - .05, y - .055, L.z(x, y) + .185, -2.75, 2.0, .7); hound(m, .05, -.60, L.z(.05, -.60), -2.9, 1.3); hound(m, .12, -.655, L.z(.12, -.655), 3.0, 1.3)
    folk(m, -.58, -.28, L.z(-.58, -.28), 5, .094, 1.0, 'lead'); [nanny(m, a, b, L.z(a, b), t, 1.25, i % 2, i % 2) for i, (a, b, t) in enumerate([(.40, -.47, .4), (.47, -.52, 2.4)])]
    x, y = .24, .02; z = L.z(x, y); [m.tube([(x + .04 * cos(i * 2.1), y + .035 * sin(i * 2.1), z), (x, y, z + .105)], .0032, 'timber', 4) for i in range(3)]; skin(m, [(x - .024, y, z + .050, .005, .006), (x - .006, y, z + .044, .014, .016), (x + .014, y, z + .048, .011, .012), (x + .028, y, z + .060, .004, .004)], 'leatherdark', 7)
    for i, (x, y) in enumerate(scatter(18, 9, (-.9, -.72, .9, -.1), lambda x, y: math.hypot(x, y / .82) < .9 and abs(x) > .28 and not (.3 < x < .9 and -.45 < y) and min(math.hypot(x - a, y - b) for a, b in ((-.7, -.3), (-.5, -.46), (-.8, -.1), (-.27, -.5), (.4, -.5))) > .13)): tuftlet(m, x, y, L.z(x, y), .034 + .012 * rnd(i, 1), 'ctry_sage', i)
    return done(m, 1024)
# ---------- Nagar ----------
def _eyeband():
    """clay-cone mosaic and inlay: blue, white and gold bands with the pairs of rings that the temple's little figures have for eyes"""
    from PIL import ImageDraw
    im = Image.new('RGB', (512, 128), '#fbf3df'); d = ImageDraw.Draw(im); d.rectangle([0, 14, 512, 114], fill='#1f5fa8')
    for i in range(4):
        x = 64 + i * 128
        for q in (-25, 25): d.ellipse([x + q - 27, 37, x + q + 27, 91], fill='#fbf3df'); d.ellipse([x + q - 18, 46, x + q + 18, 82], fill='#153a78'); d.ellipse([x + q - 9, 55, x + q + 9, 73], fill='#f2b93c')
        d.polygon([(x + 64, 22), (x + 73, 64), (x + 64, 106), (x + 55, 64)], fill='#f2b93c')
    return im
def _zigzag():
    from PIL import ImageDraw
    im = Image.new('RGB', (256, 128), '#f4ecd8'); d = ImageDraw.Draw(im)
    for k, c in ((0, '#1d3f7d'), (26, '#eab648'), (52, '#f4ecd8'), (78, '#a8402c'), (104, '#f4ecd8')): [d.line([(x, k + 18), (x + 16, k - 2), (x + 32, k + 18)], fill=c, width=11) for x in range(-32, 256, 32)]
    return im
def buttressed(m, x, y, z, w, d, h, n, e, mat='limewash', top='adobepale', out=.011, band=None, bandh=.3, dent=None):
    """a wall broken by piers and niches, as in every early temple of the two rivers. n, e: piers on the long and the short side"""
    with m.at(x, y, z):
        m.box(0, 0, 0, w, d, h, mat, top, k=.4)
        for i in range(4):
            a, b, k = (w, d, n) if i % 2 == 0 else (d, w, e)
            with m.at(0, 0, 0, i * pi / 2):
                for j in range(k): X = -a / 2 + a * (j + .5) / k; m.box(X, -b / 2 - out / 2 + .001, 0, a / k * .46, out, h * .985, mat, k=.3); dent and m.box(X + a / k / 2, -b / 2 - .0015, h * .16, a / k * .13, .004, h * .5, dent) if j < k - 1 else None
                if band: H = h * bandh; L = a + out * 2.4; r = max(1, round(L / (H * 4))); f = [(-L / 2, -b / 2 - out * 1.2, h - H), (L / 2, -b / 2 - out * 1.2, h - H), (L / 2, -b / 2 - out * 1.2, h), (-L / 2, -b / 2 - out * 1.2, h)]; m.face(f, band, uv=[(0, 0), (r, 0), (r, 1), (0, 1)])
        if band: L, D = w + out * 2.4, d + out * 2.4; m.box(0, 0, h, L + .006, D + .006, .010, 'gilt', top, k=.3); [m.box(0, 0, h - h * bandh - .005, L - .001, D - .001, .006, 'gilt', k=.3)]
def mudhouse(m, x, y, z, w, d, h, turn=0, seed=0, mat='adobeplain', dark='#35231a', stair=False):
    """a small flat-roofed mud house with a soft parapet, a door and things drying on its roof"""
    with m.at(x, y, z - .012, turn):
        h += .012; m.box(0, 0, 0, w, d, h, mat, 'packed', k=.3, taper=.97)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, h, i * pi / 2): m.box(0, -b * .485 + .006, -.001, a * .97 - .013, .011, .014, 'adobepale', k=.3)
        m.box((rnd(seed, 1) - .5) * w * .4, -d * .492, .008, .026, .010, min(.055, h * .6), dark); [m.box(q * w * .34, -d * .49, h * .66, .014, .008, .016, dark) for q in (-1, 1) if rnd(seed + q, 2) > .3]
        if rnd(seed, 5) > .5: m.box(w * .18, d * .1, h, w * .44, d * .5, h * .42, mat, 'packed', k=.3, taper=.97)
        elif rnd(seed, 6) > .45: m.box(-w * .12, d * .05, h, w * .34, d * .36, .004, ('goldthatch', 'goldthatch', '#a8402c')[seed % 3], k=.1, turn=.2); pot(m, w * .22, -d * .15, h, .024, '#b4683c')
def nagar():
    """the great bare mound of Nagar, its white Eye Temple on top; barley below, and the donkeys it was famous for"""
    m = Model('nagar'); m.smooth = 64; foliage(); living(); croptex(); made('eyeband', _eyeband); made('zigzag', _zigzag); C = (.0, .16); way = curve([(-.02, -.50), (.02, -.36), (.0, -.22), (.0, -.03)])
    class s: pass
    def height(X, Y):
        x, y = (X - C[0]) / .80, (Y - C[1]) / .53; a = np.arctan2(y, x); ca, sa = np.cos(a), np.sin(a); r = np.hypot(x, y) * (1 + .26 * turb(ca + 2, sa, 1.1, 5, 3)); g = np.clip(.5 + 1.1 * turb(ca * 2.2 + 3, sa * 2.2, 1.6, 7, 3) + .25 * turb(X, Y, 3, 8), 0, 1); u = np.clip((1 - r) / .52, 0, 1); body = ss(0, 1, u) * .74 + u * .26; notch = .26 * (1 - g) * np.sin(np.pi * np.clip(u, 0, 1)) ** .8 * (.7 + .8 * turb(ca, sa, 2.3, 9, 2)); h = .36 * np.clip(body - notch, 0, 1) * (1 + .12 * turb(X, Y, 2.2, 12, 2)); low = .16 * ss(.0, .6, 1 - np.hypot((X + .60) / .34, (Y - .10) / .30) + .15 * turb(X, Y, 3, 14)); s.u = u; return .026 + .008 * turb(X, Y, 3, 6) + np.maximum(h, low)
    H = .372
    def after(Z, X, Y):
        k = inbox(X, Y, .0, .20, .60, .36, 0, .07); Z = Z * (1 - k) + H * k; d, t = toline(X, Y, way); k = 1 - ss(.035, .075, d); return Z * (1 - k) + (.032 + (H - .032) * ss(-.05, 1, t) ** 1.1) * k
    L = Land('nagar', height, 1.0, .80, 11, .09, 60000, after, bite=.34, fade=.86).add(m, 2900)
    def paint(p):
        p.lay('packed', k=.5); p.lay('dry', ss(-.1, .3, p.n(3, 4)) * (1 - ss(.05, .10, p.Z)) * .8, .24); t = ss(.05, .10, p.Z); p.lay('adobeplain', t, .5); p.lay('#dbb583', t * ss(.0, .5, p.n(4, 3) + .2) * .5); band = np.sin(p.Z * 120 + 4 * p.n(2.4, 8)); cut = ss(.35, .8, p.S); p.lay('#9c6840', t * cut * ss(.1, .9, band) * .42); p.lay('#efd3a4', t * cut * ss(.3, .9, -band) * .34); p.lay('#8c5c3a', t * cut * ss(.35, .9, p.n(15, 41)) * .30); p.lay('#8a7443', t * ss(.5, .85, p.W) * .55); p.lay('dry', t * (1 - ss(.15, .45, p.S)) * ss(.0, .35, p.n(5, 21)) * .5, .22)
        for i, (x, y, w, d, a, c) in enumerate([(-.62, -.42, .50, .24, .28, 'barley'), (.66, -.30, .34, .22, -.35, 'barley'), (-.18, -.62, .40, .16, .02, 'greenfield'), (.90, .02, .16, .36, -.1, 'barley'), (-.90, -.02, .16, .36, .12, 'greenfield'), (.3, .74, .6, .10, -.1, 'barley')]): p.rows(inbox(p.X + .012 * p.n(5, 2), p.Y, x, y, w, d, a, .02) * (1 - ss(.06, .09, p.Z)), 'earth', c, a + pi / 2, .034, .22)
        p.lay('#ead0a2', p.near(way, .034, .02, .01) * .9); p.lay('#e2c396', p.near(curve([(-1, -.30), (-.45, -.24), (-.02, -.50), (.3, -.44), (.55, -.13), (1, -.12)]), .018, .025, .01) * .85); p.lay('#b88d60', p.spot(.36, -.52, .22, .14, .3, .15) * .7)
    L.paint(paint, '#c8ad69', 1.25); made('white', lambda: tx.plaster(256, '#fff8ea', 3, .07, 60))
    for i in range(15): t = (i + .5) / 15; a, b = way[int(t * (len(way) - 1))]; y = -.44 + .41 * t; x = float(np.interp(y, [q[1] for q in way], [q[0] for q in way])); z = L.z(x, y); m.box(x, y, z - .012, .078, .032, .020, 'limestone', k=.2)
    with m.at(0, .19, H - .006):
        buttressed(m, 0, 0, -.02, .50, .33, .085, 11, 7, 'adobepale', 'sandfloor', .012); m.box(0, 0, .065, .525, .355, .008, 'limestone', 'sandfloor', k=.3)
        for i in range(6): m.box(0, -.19 - .014 * i, -.02, .12, .030, .084 - .0125 * i, 'limestone', k=.2)
        buttressed(m, 0, .028, .073, .40, .215, .145, 8, 4, 'ctry_white', 'ctry_white', .011, 'ctry_eyeband', .40, '#c9a877'); buttressed(m, 0, .030, .224, .25, .125, .075, 5, 2, 'ctry_white', 'ctry_white', .008, 'ctry_zigzag', .44)
        m.box(0, -.0945, .073, .074, .012, .090, '#2a1c18'); [m.box(q * .046, -.0975, .073, .018, .020, .100, 'bronze', k=.1) for q in (-1, 1)]; m.box(0, -.0975, .1715, .116, .024, .012, 'gilt', k=.1)
        for q in (-1, 1):  # standards: the eye figures, as tall as a man
            X = q * .115; m.box(X, -.142, .073, .040, .034, .020, 'basaltplain'); m.lathe(X, -.142, .093, [(.013, 0), (.011, .050), (.018, .062), (.006, .074)], 8, 'limewash', k=.1)
            for e in (-1, 1): m.tube([(X + e * .013 + .0125 * cos(a), -.142, .180 + .0125 * sin(a)) for a in [j * 2 * pi / 8 for j in range(9)]], .0052, 'gilt', 5); m.lathe(X + e * .013, -.1445, .1755, [(.005, 0), (.005, .009)], 6, '#1d3f7d')
        for q in (-1, 1): m.lathe(q * .20, -.135, .073, [(.012, 0), (.017, .012), (.015, .026), (.019, .030), (0, .026)], 8, 'bronze'); m.lathe(q * .20, -.135, .100, [(.010, 0), (.008, .012), (0, .030)], 5, '#ff9a2c')
        for i, (x, y, c, a) in enumerate([(-.05, -.135, 1, 2.6), (.055, -.14, 4, -2.8)]): folk(m, x, y, .073, c, .085, a, 'lift')
    for i, (x, t, c, pose) in enumerate([(-.012, .12, 0, 'lead'), (.014, .30, 5, 'stand'), (-.008, .50, 2, 'lead'), (.01, .72, 3, 'stand')]): y = -.44 + .41 * t; folk(m, x, y, L.z(x, y) + .006, c, .088, pi, pose)
    for i, (x, y, w, d, h, a) in enumerate([(-.50, -.12, .12, .10, .075, .2), (-.63, -.06, .11, .10, .07, .35), (-.72, .06, .11, .10, .075, .5), (-.55, .03, .12, .10, .085, .25), (-.66, .17, .11, .11, .08, .3), (-.42, -.20, .10, .085, .065, .1), (.34, -.21, .11, .09, .07, -.15), (.47, -.14, .11, .10, .075, -.3), (.60, -.04, .11, .10, .08, -.45), (-.45, .14, .10, .10, .07, .2)]): mudhouse(m, x, y, L.z(x, y, .012), w, d, h, a, i, ('adobeplain', 'adobepale', 'adobe')[i % 3])
    pen = oval(.215, .135, 12, .2, .36, -.52); [(m.tube([(*pen[i], L.z(*pen[i])), (*pen[i], L.z(*pen[i]) + .045)], .0048, 'timber', 5), i != 7 and m.tube([(*pen[i], L.z(*pen[i]) + .034), (*pen[(i + 1) % 12], L.z(*pen[(i + 1) % 12]) + .034)], .0032, 'timberpale', 4), i != 7 and m.tube([(*pen[i], L.z(*pen[i]) + .019), (*pen[(i + 1) % 12], L.z(*pen[(i + 1) % 12]) + .019)], .0030, 'timberpale', 4)) for i in range(12)]
    for i, (x, y, a, k, g) in enumerate([(.265, -.49, .4, 1.25, 0), (.42, -.455, 2.9, 1.25, 1), (.45, -.56, 3.4, 1.25, 0), (.30, -.575, .1, .78, 1)]): ass(m, x, y, L.z(x, y), a, k, None, bool(g))
    ass(m, .06, -.55, L.z(.06, -.55), pi + .1, 1.3, 'silkred'); folk(m, -.06, -.575, L.z(-.06, -.575), 2, .09, -1.5, 'lead'); folk(m, .17, -.47, L.z(.17, -.47), 4, .09, .9, 'work')
    stand(m, L, [(-.86, -.28), (-.84, -.44), (-.62, -.58), (-.42, -.52), (-.44, -.36), (-.62, -.28)], .038, turn=.28, seed=4); stand(m, L, [(.60, -.20), (.62, -.40), (.76, -.42), (.90, -.22), (.84, -.14)], .038, turn=-.35, seed=8)
    for i, (x, y) in enumerate([(-.36, -.47), (-.33, -.56), (-.27, -.49)]): stook(m, x, y, L.z(x, y), .05, i)
    return done(m, 1024)
# ---------- springs ----------
def springs():
    """blue springs of Resaina: water wells up through white limestone into one pool, and leaves as a river to the right"""
    m = Model('springs'); m.smooth = 64; foliage(); living(); croptex(); LV = .038
    eyes = [(-.56, .26, .070, .115), (-.33, .36, .058, .10), (-.62, .00, .062, .10), (-.08, .30, .066, .11), (-.36, .09, .085, .13), (.14, .14, .05, .075), (-.42, -.17, .055, .085), (-.12, -.02, .07, .10)]; run = curve([(.0, .0), (.28, -.10), (.50, -.20), (.72, -.19), (.90, -.27), (1.12, -.28)]); fills = [curve(q) for q in ([(-.56, .26), (-.45, .18), (-.36, .09)], [(-.33, .36), (-.26, .22), (-.15, .10)], [(-.62, 0), (-.5, .02), (-.36, .05)], [(-.08, .30), (-.08, .15)])]
    def height(X, Y):
        z = .062 + .016 * turb(X, Y, 2.4, 5) + .006 * turb(X, Y, 8, 6); back = ss(-.1, .55, Y + .30 * turb(X, Y, 1.7, 9) - .35 * X - .12); q = back * 4.2 * (1 + .25 * turb(X, Y, 3, 8)); st = np.floor(q) + ss(.35, .65, q - np.floor(q)); z = z + .032 * (.35 * q + .65 * st) + back * .012 * turb(X, Y, 10, 3, 3, True); return z
    def after(Z, X, Y):
        w = .03 * turb(X, Y, 4.5, 15); pool = np.hypot((X + .15) / .50, (Y - .03) / .215) + w * 3; Z = np.minimum(Z, LV - .028 + .11 * ss(.80, 1.32, pool)); d, t = toline(X, Y, run); k = ss(.055, .125, d + w * .8); Z = np.where(k < 1, np.minimum(Z, (LV - .024 - .030 * ss(.2, 1, t)) + .16 * k), Z)
        for f in fills: d, _ = toline(X, Y, f); Z = np.minimum(Z, LV - .014 + .14 * ss(.022, .075, d + w * .5))
        for x, y, r, dp in eyes: q = np.hypot(X - x, (Y - y) * 1.08) + w * .5; Z = np.minimum(Z, LV - dp + (dp + .05) * ss(r * .45, r * 1.5, q))
        return np.maximum(Z, .0)
    L = Land('springs', height, 1.0, .78, 9, .10, 9000, after, bite=.16, fade=.76, soft=.9).add(m, 2500, cliff=made('strata_pale', strata('#dcc7a0', '#f6ead0', '#a58d68', 8, 10)), steep=1.05, k=.22)
    def paint(p):
        p.lay('grass', k=.24); p.lay('dry', ss(.0, .4, p.n(2.6, 4) + 1.2 * ss(.66, .98, p.t) - .45) * .9, .24); p.lay('packed', ss(.15, .5, p.n(5, 14)) * .5); wet = 1 - ss(LV + .004, LV + .036, p.Z); p.lay('rice', wet * .8, .2); rock = np.clip(ss(.35, .8, p.S) * ss(.05, .09, p.Z) + ss(.105, .15, p.Z) * (.55 + .5 * p.n(6, 3)), 0, 1) * ss(-.25, .1, p.Y - .3 * p.X); p.lay('rockpale', rock, .4); p.lay('#fbf0d6', rock * (1 - ss(.15, .5, p.S)) * .4); p.lay('#a78f6c', rock * ss(.55, 1.2, p.S) * .45); p.lay('#d8c89c', (1 - ss(LV - .004, LV + .010, p.Z)) * .8)
        p.lay('#dcc08e', p.near(curve([(-.9, -.42), (-.5, -.38), (-.1, -.36), (.2, -.42), (.46, -.44), (.60, -.62)]), .018, .03, .012) * .75)
        r = np.random.default_rng(4).random((PX, PX)); fl = nd.gaussian_filter((r > .9965).astype(float), 1.0) * 9 * ss(.05, .3, p.n(4, 51)) * (1 - rock) * (p.Z > LV + .01); p.lay('#d8402c', fl * (p.n(7, 52) > 0)); p.lay('#f4d04a', fl * (p.n(7, 52) <= 0))
        p.rows(inbox(p.X, p.Y, .64, .20, .30, .18, .1, .03), 'earth', 'greenfield', .1, .034, .25)
    L.paint(paint, '#c0ab66', 1.3); flow = lambda x, y: LV - .032 * float(ss(.15, 1.0, x))
    def tint(p):
        wx, wy = .05 * p.n(5, 41, 3), .05 * p.n(5, 42, 3)
        for x, y, r, dp in eyes: q = np.hypot(p.X - x + wx * 1.2, (p.Y - y) * 1.15 + wy * 1.2); p.lay('#0b4a86', (1 - ss(r * .15, r * 1.25, q)) * .95); p.lay('#062c5c', (1 - ss(0, r * .62, q)) * .75); p.lay('#bfeff0', np.exp(-((q - r * (.9 + .5 * p.n(4, 47))) / .007) ** 2) * ss(-.1, .3, p.n(9, 43)) * .32)
        d, t = toline(p.X, p.Y, run); k = (1 - ss(.05, .09, d)) * ss(.25, .5, t); p.lay('#d9f7ee', k * ss(.55, .9, .5 + .5 * np.sin(d * 260 + 5 * p.n(4, 6))) * ss(.0, .4, p.n(6, 16)) * .55)
    big = [(-.80, .18), (-.74, -.10), (-.50, -.30), (-.1, -.26), (.2, -.24), (.45, -.34), (.72, -.31), (.90, -.35), (.935, -.27), (.925, -.17), (.86, -.12), (.72, -.08), (.5, -.08), (.3, .05), (.26, .26), (.02, .42), (-.3, .48), (-.62, .40)]; L.water(m, [(x, y) for x, y in big], flow, '#0c5072', '#1c8792', '#b9dcc4', .026, fn=tint)
    # the mill: water turns an upright wheel on the bank
    x, y = .50, -.050; z = L.z(x, y); m.box(x, y, z - .03, .20, .15, .145, 'limestone', k=.22); gable(m, x, y, z + .115, .15, .20, .075, 'redtile', 'limestone', pi / 2, .016, .16); m.box(x - .045, y - .076, z - .01, .038, .010, .070, 'cedar'); m.box(x + .05, y - .0765, z + .055, .026, .008, .030, '#2f221c'); W = (x + .02, y - .118, flow(x, 0) + .048)
    with m.at(*W):
        for s in (-.014, .014): m.tube([(.070 * cos(a), s, .070 * sin(a)) for a in [j * 2 * pi / 14 for j in range(15)]], .0048, 'timber', 4)
        for j in range(14): a = j * 2 * pi / 14; m.tube([(.050 * cos(a), 0, .050 * sin(a)), (.080 * cos(a), 0, .080 * sin(a))], .0135, 'timberpale', 4)
        for j in range(4): a = j * pi / 4 + .2; m.tube([(-.068 * cos(a), 0, -.068 * sin(a)), (.068 * cos(a), 0, .068 * sin(a))], .0042, 'timber', 4)
        m.tube([(0, -.030, 0), (0, .050, 0)], .009, 'timber', 6)
    m.box(W[0], W[1] - .034, W[2] - .075, .022, .016, .085, 'limestone', k=.2)
    for i, (x, y, n, h) in enumerate([(-.24, -.155, 9, .085), (.02, -.155, 7, .075), (.24, .045, 8, .085), (-.50, .125, 7, .075), (-.56, -.10, 7, .07), (.70, -.275, 8, .075), (.84, -.17, 7, .07), (.30, -.235, 7, .07), (-.20, .215, 6, .075), (.06, .22, 6, .07)]): reeds(m, L, x, y, n + 5, h * 1.15, i, LV - .03)
    for i, (x, y, a, g) in enumerate([(-.30, -.265, 1.9, True), (-.19, -.31, 1.1, False), (-.42, -.335, .5, False), (-.06, -.29, 2.2, True)]): gaz(m, x, y, L.z(x, y), a, 1.2, g)
    for i, (x, y, a, pale, g) in enumerate([(.10, -.285, 1.7, False, True), (.22, -.36, .4, True, False), (.02, -.44, 2.7, False, True)]): bull(m, x, y, L.z(x, y), a, 1.12, pale, g)
    folk(m, .32, -.33, L.z(.32, -.33), 0, .092, -1.3, 'stand', pole=.12); folk(m, .385, -.165, L.z(.385, -.165), 4, .09, .6, 'work'); folk(m, -.70, -.14, L.z(-.70, -.14), 2, .09, 1.2, 'lift'); ass(m, .36, -.07, L.z(.36, -.07), 1.2, 1.15, 'leather')
    for i, (x, y, h, t) in enumerate([(-.80, .13, .25, 0), (.24, .36, .27, 0), (-.70, -.27, .19, 1)]): tree(m, x, y, L.z(x, y), h, ('ctry_oak', 'ctry_shrub')[t], i + 3, 5)
    for i, (x, y, h) in enumerate([(.74, .10, .30), (.80, .05, .26), (.68, .16, .27)]): poplar(m, x, y, L.z(x, y), h, i)
    for i, (x, y) in enumerate([(-.16, .02), (-.20, -.01), (.08, -.05)]): _bird(m, x, y, LV + .001, i * 1.3 + .4, 1.5)
    for i in range(20): a, b, r, _ = eyes[(0, 1, 2, 3, 6)[i % 5]]; q = .5 + i * 1.37; x, y = a + cos(q) * r * 1.75, b + sin(q) * r * 1.6; L.h(x, y) > LV + .004 and rocklump(m, x, y, L.z(x, y), .018 + .022 * rnd(i, 3), 'rockpale', i, .8)
    for i, (x, y) in enumerate(scatter(26, 14, (-.85, -.6, .9, -.3), lambda x, y: math.hypot(x, y / .78) < .9 and L.h(x, y) > LV + .005 and not (-.5 < x < .42 and y > -.5))): tuftlet(m, x, y, L.z(x, y), .042, 'ctry_greens', i)
    return done(m, 1024)
def _bird(m, x, y, z, turn=0, k=1, c='#f6f0e2', beak='#e08a2c'):
    """a white water bird, or a dove on a roof"""
    with m.at(x, y, z, turn, k): skin(m, [(-.019, 0, .010, .001, .001), (-.009, 0, .006, .0065, .0055), (.003, 0, .0055, .0068, .0058), (.009, 0, .012, .0035, .0040), (.012, 0, .019, .0036, .0036), (.017, 0, .0185, .0012, .0012)], c, 6)
def dove(m, x, y, z, turn=0, k=1, up=.9, c='#fbf7ec'):
    """a dove in the air"""
    with m.at(x, y, z, turn, k):
        skin(m, [(-.022, 0, -.001, .007, .0012), (-.012, 0, 0, .004, .003), (.002, 0, .001, .0058, .0052), (.011, 0, .003, .0034, .0034), (.017, 0, .003, .001, .001)], c, 6)
        for q in (-1, 1): f = [(.008, q * .003, .004), (.013, q * .020, .004 + .018 * up), (.000, q * .036, .004 + .026 * up), (-.008, q * .018, .003 + .014 * up), (-.007, q * .003, .003)]; f = f if q > 0 else f[::-1]; m.face(f, c); m.face([(a, b, e - .0045) for a, b, e in f][::-1], c)
# ---------- Roman stone, light enough to use by the dozen ----------
def pillar(m, x, y, z, h, r, mat='goldplain', seg=8, leafy=True):
    """a column for long rows: base, tapering shaft, capital, abacus"""
    m.box(x, y, z, r * 2.7, r * 2.7, r * .55, mat, k=.2); c = h - r * 2.3; m.lathe(x, y, z + r * .55, [(r * 1.25, 0), (r, r * .5), (r * .86, c - r * .55)], seg, mat, k=.3); m.lathe(x, y, z + c, [(r * .86, 0), (r * 1.0, r * .9), (r * 1.48, r * 1.75)] if leafy else [(r * .86, 0), (r * 1.4, r * 1.75)], seg, mat, k=.2, plan=(lambda a: 1 + .10 * cos(a * 4)) if leafy else None); m.box(x, y, z + h - r * .55, r * 2.9, r * 2.9, r * .55, mat, k=.2)
def leanroof(m, x0, y0, x1, y1, z, d, rise, tile='redtile', k=.16):
    """a tiled roof over a walk: low along the line, rising to the left of it; d deep"""
    a = math.atan2(y1 - y0, x1 - x0); l = math.hypot(x1 - x0, y1 - y0)
    with m.at(x0, y0, z, a): m.face([(0, 0, 0), (l, 0, 0), (l, d, rise), (0, d, rise)], tile, k=k); m.face([(0, d, rise), (l, d, rise), (l, d, rise - .02), (0, d, rise - .02)], 'goldplain'); [m.face(f, 'goldplain', k=.2) for f in ([(0, d, -.0), (0, 0, -.0), (0, 0, .001), (0, d, rise)], [(l, 0, 0), (l, d, 0), (l, d, rise), (l, 0, .001)])]; m.face([(l, 0, -.001), (0, 0, -.001), (0, d, -.001), (l, d, -.001)], 'timber', k=.2)
def _ring(n, rx, ry, x, y, p=4.0):
    """a rounded oblong"""
    o = []
    for i in range(n): a = 2 * pi * i / n; c, s = cos(a), sin(a); k = (abs(c) ** p + abs(s) ** p) ** (-1 / p); o.append((x + rx * c * k, y + ry * s * k))
    return o
def _lion(m, x, y, z, turn, k=1, mat='goldworn'):
    """a stone lion lying with its head up, facing +x"""
    with m.at(x, y, z, turn, k):
        skin(m, [(-.040, 0, .009, .006, .007), (-.032, 0, .014, .013, .014), (-.010, 0, .014, .011, .013), (.012, 0, .017, .012, .016), (.022, 0, .026, .009, .012)], mat, 7); blob(m, .020, 0, .034, .0125, .0145, .0155, mat, 3, 0, .2, -.9); skin(m, [(.024, 0, .036, .009, .010), (.033, 0, .034, .0062, .0065), (.038, 0, .033, .004, .004)], mat, 6)
        for q in (-1, 1): m.tube([(.010, q * .010, .006), (.042, q * .0095, .004)], .0050, mat, 5, k=.1); m.tube([(-.030, q * .014, .008), (-.014, q * .016, .004)], .0062, mat, 5, k=.1)
# ---------- Hierapolis ----------
def hierapolis():
    """the sacred lake: steps down to deep green water, an altar far out in it, pillared walks, a gilded temple, fish and doves"""
    m = Model('hierapolis'); m.smooth = 64; foliage(); living(); made('white', lambda: tx.plaster(256, '#fff8ea', 3, .07, 60)); F = .070; C = (0, -.13); RX, RY = .585, .385; LV = .038
    def height(X, Y): return .018 + .010 * turb(X, Y, 3, 5) + .050 * (1 - ss(.0, .09, np.maximum(np.abs(X) - .80, np.abs(Y + .01) - .715)))
    def after(Z, X, Y): k = 1 - ss(.0, .03, np.maximum(np.abs(X) - .795, np.abs(Y + .01) - .71)); Z = Z * (1 - k) + (F - .004) * k; q = (np.abs((X - C[0]) / (RX - .01)) ** 4 + np.abs((Y - C[1]) / (RY - .01)) ** 4) ** .25; return np.where(q < 1, np.minimum(Z, F - .05 - .09 * (1 - ss(.45, 1, q))), Z)
    L = Land('hierapolis', height, 1.03, .92, 5, .06, 6000, after, bite=.12, fade=.90, soft=.5).add(m, 1300)
    def paint(p):
        p.lay('packed', k=.5); p.lay('dry', ss(-.1, .3, p.n(3, 4) + .3 * ss(.7, .95, p.t)) * .8, .24); k = inbox(p.X, p.Y, 0, -.01, 1.60, 1.43, 0, .012); p.lay('paving', k, .30); p.lay('#d8b27a', k * ss(.0, .5, p.n(4, 3)) * .35); p.lay('#b88f5d', k * ss(.25, .6, p.n(9, 13)) * .25); p.lay('#e9cf9f', p.near([(0, -.6), (0, -1)], .05, .03) * .8)
        for x, y, w, d in ((-.70, .50, .14, .26), (.70, .50, .14, .26)): p.lay('grass', inbox(p.X, p.Y, x, y, w, d, 0, .01), .2)
    L.paint(paint, '#c0ab66', 1.0)
    N = 36; rings = [(RX + .020, F + .012), (RX - .014, F + .012), (RX - .014, F - .004), (RX - .036, F - .004), (RX - .036, F - .018), (RX - .058, F - .018), (RX - .058, F - .046), (RX - .075, F - .06)]; R = [[(*q, z) for q in _ring(N, r, r - RX + RY, *C)] for r, z in rings]; out = [(*q, F - .008) for q in _ring(N, RX + .020, RY + .020, *C)]
    for A, B in zip([out] + R, R):
        for i in range(N): j = (i + 1) % N; m.face([A[i], A[j], B[j], B[i]], 'goldpale', k=.20)
    def tint(p):
        q = (np.abs((p.X - C[0]) / RX) ** 4 + np.abs((p.Y - C[1]) / RY) ** 4) ** .25; p.c = mix(mix(rgb('#2f9a92') + np.zeros((PX, PX, 3)), rgb('#0d4f5e'), ss(.30, .86, 1.12 - q + .10 * p.n(3, 5))), rgb('#8fd6bd'), ss(.72, .84, q + .03 * p.n(9, 6)) * .55); i = np.hypot(p.X - C[0], (p.Y - C[1])); p.lay('#5fc0aa', (1 - ss(.10, .19, i + .02 * p.n(9, 2))) * .7); r = 1 - np.abs(2 * ((p.n(6, 12, 3) * 2.0) % 1) - 1); p.lay('#bff0df', .26 * r ** 7)
        from PIL import ImageDraw, ImageFilter
        S = PX * 2; g = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g); P = lambda x, y: ((x + SPAN) / (2 * SPAN) * S, (1 - (y + SPAN) / (2 * SPAN)) * S); rr = np.random.default_rng(8)
        for k in range(46):  # the fish that came when they were called
            a = rr.random() * 6.283; t = .36 + .42 * rr.random() ** .7; x, y = C[0] + RX * .92 * t * cos(a) * 1.05, C[1] + RY * .92 * t * sin(a) * 1.05; h = a + pi / 2 + rr.normal() * .5; l = .030 + .020 * rr.random(); col = ('#f0862a', '#f6c04a', '#e85f2a', '#f7ead0')[k % 4]
            for dx, c in ((.006, (6, 40, 50, 110)), (0, col)):
                pts = [(x + dx * .6 + l * (u * cos(h) - v * sin(h)), y - dx + l * (u * sin(h) + v * cos(h))) for u, v in ((.55, 0), (.34, .14), (.05, .17), (-.28, .07), (-.56, .20), (-.48, 0), (-.56, -.20), (-.28, -.07), (.05, -.17), (.34, -.14))]; d.polygon([P(*q) for q in pts], fill=c)
        g = np.asarray(g.resize((PX, PX), Image.LANCZOS), float); p.c = mix(p.c, g[..., :3], g[..., 3] / 255 * .92)
    L.water(m, _ring(N, RX - .057, RY - .057, *C), LV, fn=tint, name='lake')
    # water stairs, south and north, with lions of stone at their heads
    for s in (-1, 1):
        for i in range(4): m.box(C[0], C[1] + s * (RY - .008 - .022 * i), LV - .02, .20, .023, F + .014 - LV + .02 - .0095 * i, 'goldplain', k=.2)
        for q in (-1, 1): X, Y = C[0] + q * .125, C[1] + s * (RY - .020); m.box(X, Y, LV - .01, .036, .085, F - LV + .040, 'goldpale', k=.2); _lion(m, X, Y - .006, F + .040, pi / 2) if s < 0 else None
    # the altar out in the lake, hung with garlands, always smoking
    x, y = C; z = LV - .02
    for r, h in ((.108, .036), (.088, .052), (.068, .068)): m.lathe(x, y, z, [(r, 0), (r, h), (r * .7, h)], 18, 'goldpale', k=.16)
    m.box(x, y, z + .068, .070, .070, .016, 'ctry_white', k=.2); m.box(x, y, z + .084, .054, .054, .060, 'ctry_white', k=.2); m.box(x, y, z + .144, .072, .072, .012, 'gilt', k=.2); [m.lathe(x + a * .029, y + b * .029, z + .156, [(.008, 0), (.005, .008), (0, .020)], 5, 'gilt') for a in (-1, 1) for b in (-1, 1)]; flames(m, x, y, z + .155, 1.15); m.box(0, -.715, .0, .98, .030, F + .006, 'goldpale', k=.22); [m.box(q * .49, -.715, 0, .050, .050, F + .030, 'goldpale', k=.2) for q in (-1, 1)]; [m.lathe(q * .49, -.715, F + .030, [(.010, 0), (.022, .018), (.020, .024), (0, .022)], 8, 'bronze') for q in (-1, 1)]; [m.box(0, -.737 - .020 * i, .0, .34, .022, F - .012 - .014 * i, 'goldplain', k=.2) for i in range(4)]
    for i in range(4):
        with m.at(x, y, z + .122, i * pi / 2): m.tube([(-.028, -.031, .012), (-.014, -.033, -.006), (0, -.034, -.011), (.014, -.033, -.006), (.028, -.031, .012)], .0062, 'pomegranate', 5, k=.05)
    for a, b, h in ((-.20, .05, .2), (.15, -.10, 2.6), (.24, .07, 3.6)):  # swimmers with wreaths
        X, Y = C[0] + a, C[1] + b; skin(m, [(X - .020 * cos(h), Y - .020 * sin(h), LV, .005, .003), (X, Y, LV + .002, .010, .006), (X + .010 * cos(h), Y + .010 * sin(h), LV + .004, .006, .005)], '#b57a52', 6, side=(-sin(h), cos(h), 0)); m.lathe(X + .019 * cos(h), Y + .019 * sin(h), LV + .003, [(.006, 0), (.0085, .006), (.007, .013), (0, .017)], 7, '#3a2722'); m.ring(X + .019 * cos(h), Y + .019 * sin(h), LV + .009, .007, .004, .005, 7, 'pomegranate', .05); m.tube([(X, Y, LV + .004), (X + .022 * cos(h + .9), Y + .022 * sin(h + .9), LV + .004)], .004, '#b57a52', 4)
    # pillared walks on three sides
    H, r = .165, .0118; W = .765
    for q in (-1, 1):
        X = q * .665; n = 8
        for i in range(n): pillar(m, X, -.52 + 1.02 * i / (n - 1) * .86, F - .003, H, r, 'goldplain', 7)
        m.box(X, -.082, F + H - .003, .032, .91, .022, 'goldpale', k=.25); xb = q * W; m.box(xb, -.082, F - .01, .020, .93, H + .062, 'gold', 'goldpale', k=.28)
        for j in range(4): m.box(xb - q * .0115, -.43 + .235 * j, F + .035, .004, .11, .085, ('plasterred', 'ctry_white', 'plasterochre', 'ctry_white')[j], k=.3)
        a, b = X - q * .026, xb + q * .014; f = [(a, -.545, F + H + .019), (a, .380, F + H + .019), (b, .380, F + H + .060), (b, -.545, F + H + .060)]; m.face(f if q < 0 else f[::-1], 'redtile', k=.14); m.face(f[::-1] if q < 0 else f, 'timber', k=.2); g = [(a, -.545, F + H + .019), (b, -.545, F + H + .060), (b, -.545, F + H + .018)]; m.face(g if q > 0 else g[::-1], 'goldplain')
    for q in (-1, 1):
        for i in range(4): pillar(m, q * (.27 + .36 * i / 3.0), .355, F - .003, H, r, 'goldplain', 7)
        m.box(q * .45, .355, F + H - .003, .40, .032, .022, 'goldpale', k=.25); m.box(q * .45, .455, F - .01, .42, .020, H + .060, 'gold', 'goldpale', k=.28); f = [(q * .45 - .215, .330, F + H + .019), (q * .45 + .215, .330, F + H + .019), (q * .45 + .215, .468, F + H + .060), (q * .45 - .215, .468, F + H + .060)]; m.face(f, 'redtile', k=.14); m.face(f[::-1], 'timber', k=.2)
    # the temple: gold roof, gold doors, Ionic front
    with m.at(0, .50, F - .004):
        m.box(0, 0, 0, .46, .36, .055, 'goldpale', 'paving', k=.22); [m.box(0, -.186 - .016 * i, 0, .26, .032, .046 - .009 * i, 'goldplain', k=.2) for i in range(5)]; m.box(0, .035, .055, .36, .26, .215, 'goldbig', k=.24)
        for i in range(6): pillar(m, -.185 + .074 * i, -.145, .055, .215, .0150, 'goldplain', 8)
        for q in (-1, 1): [pillar(m, q * .200, -.065 + .110 * i, .055, .215, .0135, 'goldplain', 7) for i in range(2)]
        m.box(0, 0, .270, .445, .345, .016, 'goldplain', k=.2); m.box(0, 0, .286, .440, .340, .018, 'frieze', k=.10); made('gilttile', lambda: Image.fromarray(np.clip(np.asarray(rooftiles(256, '#f0bb45', '#8a5a1c', 7, 3), float), 0, 255).astype('uint8'))); gable(m, 0, 0, .304, .445, .345, .125, 'ctry_gilttile', 'goldpale', over=.014); m.box(0, -.0985, .055, .090, .012, .165, 'gilt', k=.1); m.box(0, -.1005, .060, .006, .012, .155, 'leatherdark'); m.box(0, -.0985, .222, .120, .020, .014, 'goldpale', k=.2)
        for q in (-1, 1): m.lathe(q * .228, -.172, .438 - .134, [(.006, 0), (.016, .010), (.006, .022), (.012, .030), (0, .042)], 7, 'gilt')
    x, y = 0, .255; m.box(x, y, F - .004, .125, .060, .046, 'bronze', k=.12); m.box(x, y, F + .042, .140, .072, .008, 'gilt'); flames(m, x, y, F + .050, 1.1, 2)  # the great bronze altar
    for i, (x, y, h) in enumerate([(-.70, .44, .30), (-.70, .58, .27), (.70, .44, .28), (.70, .58, .31), (-.33, .60, .26), (.34, .60, .25)]): m.cypress(x, y, L.z(x, y), h, i)
    for i, (x, y, c, a, ps) in enumerate([(-.09, -.515, 1, 2.9, 'lift'), (.06, -.53, 0, -2.9, 'stand'), (-.34, -.535, 3, 2.6, 'work'), (.40, -.53, 2, -2.7, 'work'), (.10, .225, 1, -1.2, 'lift'), (-.11, .225, 4, 1.2, 'stand'), (-.60, -.25, 5, 1.4, 'stand'), (.60, -.05, 1, -1.4, 'work'), (.30, .275, 0, .1, 'stand')]): folk(m, x, y, F - .002, c, .088, a, ps)
    bull(m, .33, .235, F - .003, 2.9, .92, True); steed(m, -.33, .25, F - .003, -.2, .95)
    for i, (x, y, z2, a) in enumerate([(-.60, -.30, F + H + .024, 1.2), (-.60, -.22, F + H + .024, .5), (.60, .1, F + H + .024, 2.4), (.11, .33, F + .335, -1), (.0, .335, F + .432, -.7), (-.48, .327, F + H + .024, -.9), (.28, -.51, F + .0, 1.2), (.24, -.54, F + .0, .2), (.20, -.515, F + .0, 2.0), (-.22, -.53, F, 1)]): _bird(m, x, y, z2, a, 1.25)
    for i, (x, y, z2, a, u) in enumerate([(-.16, -.02, .30, .5, .9), (-.06, .06, .36, .8, .3), (-.24, .07, .34, .3, -.3), (.24, -.18, .27, 2.5, .8)]): dove(m, x, y, z2, a, 1.25, u)
    return done(m, 1536)
# ---------- Cyrrhus ----------
def bridge(m, x, y, z, L, w, arches, rise, top=.03, mat='greylime', trim='limestone', n=22):
    """a humped bridge along x. arches: (middle, width, height of the crown above z)"""
    hump = lambda a: top + rise * (1 - abs(2 * a / L) ** 1.55)
    with m.at(x, y, z):
        P = [(-L / 2, -.02)] + [(L / 2, -.02)] + [(L / 2 - L * i / n, hump(L / 2 - L * i / n)) for i in range(n + 1)]; holes = []
        for c, aw, ah in arches: r = aw / 2; sp = max(.0, ah - r); holes.append([(c - r, -.0199)] + [(c - r * cos(pi * i / 10), sp + (ah - sp) * sin(pi * i / 10)) for i in range(11)] + [(c + r, -.0199)])
        with m.at(0, -w / 2, 0): m.slab(P, holes, w, mat, k=.20, jamb=trim)
        for i in range(n):  # paved back and parapets
            a, b = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; za, zb = hump(a) + .002, hump(b) + .002; m.face([(a, -w / 2 - .002, za), (b, -w / 2 - .002, zb), (b, w / 2 + .002, zb), (a, w / 2 + .002, za)], 'paving', k=.18)
            for s in (-1, 1): y0, y1 = s * (w / 2 + .006) - .009, s * (w / 2 + .006) + .009; h = .026; f = [(a, y0, za - .012), (b, y0, zb - .012), (b, y0, zb + h), (a, y0, za + h)]; m.face(f, trim, k=.16); m.face([(q[0], y1, q[2]) for q in f][::-1], trim, k=.16); m.face([(a, y0, za + h), (b, y0, zb + h), (b, y1, zb + h), (a, y1, za + h)], trim, k=.16)
        for c, aw, ah in arches:
            r = aw / 2 * 1.07; sp = max(.0, ah - aw / 2)
            for i in range(11):
                a0, a1 = pi * i / 11 + .008, pi * (i + 1) / 11 - .008; q = lambda a, k: (c - r * k * cos(a), -w / 2 - .004, sp + (ah - sp) * 1.07 * k * sin(a)); m.face([q(a0, .94), q(a1, .94), q(a1, 1.16), q(a0, 1.16)][::-1], trim if i % 2 else 'goldpale', k=.2)
        for (c, aw, ah), (c2, aw2, _) in zip(arches, arches[1:]): e = (c + aw / 2 + c2 - aw2 / 2) / 2; t = (c2 - aw2 / 2 - c - aw / 2) / 2 * .96; m.prism([(e - t, -w / 2 + .001), (e, -w / 2 - .050), (e + t, -w / 2 + .001)], -.03, .085, mat, trim, k=.2)
def cyrrhus():
    """a humped Roman bridge over a green stream, the theatre in its hillside, oaks"""
    m = Model('cyrrhus'); m.smooth = 64; foliage(); living(); croptex(); LV = .034; run = curve([(.72, .78), (.56, .48), (.40, .22), (.30, -.04), (.26, -.30), (.20, -.52), (.06, -.90)]); T = (-.46, .12); TF = .060
    def height(X, Y):
        h = .060 + .020 * turb(X, Y, 2.4, 5); hill = ss(0, 1, 1 - np.hypot((X + .52) / .56, (Y - .32) / .46) + .22 * turb(X, Y, 2.2, 8)); hill2 = ss(0, 1, 1 - np.hypot((X - .05) / .42, (Y - .62) / .24) + .2 * turb(X, Y, 2.6, 18)); h3 = ss(0, 1, 1 - np.hypot((X - .86) / .30, (Y - .22) / .34) + .2 * turb(X, Y, 2.8, 28)); return h + .36 * hill + .20 * hill2 + .10 * h3
    def after(Z, X, Y):
        q = np.hypot(X - T[0], Y - T[1]); a = np.arctan2(Y - T[1], X - T[0]); back = ss(-.12, .05, Y - T[1] + .0); bowl = TF + np.clip((q - .095) / .225, 0, 1) * .200; k = (1 - ss(.315, .36, q)) * back; Z = Z * (1 - k) + np.minimum(bowl, 9) * k - .010 * k; f = inbox(X, Y, T[0], T[1] - .10, .50, .22, 0, .06); Z = Z * (1 - f) + (TF - .004) * f; k = (1 - ss(.315, .36, q)) * back; Z = np.where(k > .5, np.minimum(Z, bowl - .008), Z)
        r = inbox(X, Y, -.14, -.295, .22, .10, 0, .07); Z = Z * (1 - r) + .070 * r; r = inbox(X, Y, .66, -.295, .20, .10, 0, .07); Z = Z * (1 - r) + .070 * r; w = .020 * turb(X, Y, 5, 15); d, t = toline(X, Y, run); return np.minimum(Z, LV - .026 + .15 * ss(.055, .150, d + w))
    L = Land('cyrrhus', height, 1.0, .84, 15, .10, 16000, after, bite=.2, fade=.74, soft=.8).add(m, 2150)
    def paint(p):
        p.lay('grass', k=.24); p.lay('#93a866', .35 + .3 * p.n(3, 9)); p.lay('leaf', ss(.05, .4, p.n(2.6, 4)) * .55, .22); p.lay('dry', ss(.05, .4, p.n(3.4, 14) + p.Z * .8 - .1) * .65, .24); p.lay('rockpale', ss(.55, 1.0, p.S + .35 * p.n(7, 3)) * .8, .4); p.lay('#d9c9a0', (1 - ss(LV - .004, LV + .016, p.Z + .01 * p.n(12, 2))) * .9); p.lay('#4f7a36', np.exp(-((p.Z - LV - .028) / .012) ** 2) * .5)
        p.lay('paving', p.near([(-1, -.33), (-.5, -.27), (-.2, -.295), (.7, -.295), (1, -.25)], .040, .012, .006) * .9, .2); p.lay('packed', p.near(curve([(-.5, -.27), (-.52, -.12), (-.46, -.02)]), .030, .03, .01) * .8); p.lay('sandfloor', p.spot(*T, .11, .10, .15, .05) * 1.0)
        p.rows(inbox(p.X, p.Y, -.62, -.50, .34, .18, .22, .03), 'earth', 'greenfield', .22, .05, .3); p.rows(inbox(p.X, p.Y, .70, -.52, .30, .18, -.3, .03), 'earth', 'vine', -.3, .05, .3)
    L.paint(paint, '#8fa163', 1.35)
    hw = lambda b: .075 + .055 * float(ss(-.62, -.36, b) * (1 - ss(.36, .56, b)))
    def tint(p): d, t = toline(p.X, p.Y, run); p.lay('#5aa382', ss(.70, .84, p.t) * .75); p.lay('#8fa163', ss(.90, 1.0, p.t + .05 * p.n(7, 5)) * .8); p.lay('#d6e6bd', ss(.050, .072, d + .012 * p.n(9, 8)) * ss(.66, .8, p.t) * .85); p.lay('#e6f7ea', (1 - ss(.03, .07, d)) * ss(.55, .92, .5 + .5 * np.sin(d * 230 + 6 * p.n(4, 6) + t * 20)) * ss(-.05, .4, p.n(6, 16)) * .5); p.lay('#f2fbf2', np.exp(-((p.Y + .24) / .02) ** 2) * ss(.0, .3, p.n(20, 3)) * .5)
    L.water(m, [(a - hw(b), b) for a, b in run[1:-1]] + [(a + hw(b), b) for a, b in run[1:-1]][::-1], lambda x, y: .004 + (LV - .004) * L.fall(x, y), '#2f6f55', '#58a07c', '#cfe6c0', .03, fn=tint)
    bridge(m, .255, -.295, LV, .78, .115, [(-.205, .115, .070), (0, .205, .128), (.205, .115, .070)], .145, .032)
    # theatre: seats in the hill, stage building in front with open doors
    seat, N = 9, 16
    with m.at(*T, TF - .004):
        for k in range(seat):
            r0, r1 = .098 + .0235 * k, .098 + .0235 * (k + 1); z = .010 + .021 * (k + 1) + (.010 if k > 4 else 0); z0 = z - .021 - (.010 if k == 5 else 0)
            for i in range(N):
                a, b = -.10 + (pi + .20) * i / N, -.10 + (pi + .20) * (i + 1) / N; P = lambda r, q, h: (r * cos(q), r * sin(q), h); m.face([P(r0, b, z0), P(r0, a, z0), P(r0, a, z), P(r0, b, z)], 'limestone', k=.16); m.face([P(r0, a, z), P(r1, a, z), P(r1, b, z), P(r0, b, z)], 'goldpale' if (i % 5 == 0) else 'limestone', k=.16)
        for i in range(N):
            a, b = -.10 + (pi + .20) * i / N, -.10 + (pi + .20) * (i + 1) / N; z = .010 + .021 * seat + .010; P = lambda r, q, h: (r * cos(q), r * sin(q), h); r0, r1 = .098 + .0235 * seat, .098 + .0235 * seat + .020; m.face([P(r0, b, z), P(r0, a, z), P(r0, a, z + .030), P(r0, b, z + .030)], 'greylime', k=.2); m.face([P(r0, a, z + .030), P(r1, a, z + .030), P(r1, b, z + .030), P(r0, b, z + .030)], 'limestone', k=.2); m.face([P(r1, a, z - .16), P(r1, b, z - .16), P(r1, b, z + .030), P(r1, a, z + .030)], 'greylime', k=.2)
        for q in (-.10, pi + .10):  # the ends of the seating
            s = 1 if q < 0 else -1; A = [(.098 * cos(q), .098 * sin(q), -.02), (.33 * cos(q), .33 * sin(q), -.02), (.33 * cos(q), .33 * sin(q), .245)] + [(r * cos(q), r * sin(q), h) for r, h in [(.3095, .209), (.215, .125), (.098, .031)]]; m.face(A if s > 0 else A[::-1], 'greylime', k=.2)
        m.box(0, -.095, 0, .36, .070, .020, 'timber', k=.1); m.box(0, -.155, 0, .44, .050, .125, 'limestone', 'limestone', k=.22)
        for i in range(3): X = (-.125, 0, .125)[i]; w = (.040, .056, .040)[i]; m.box(X, -.1815, 0, w, .006, .078 + .02 * (i == 1), '#2f241c'); m.box(X, -.183, .078 + .02 * (i == 1), w + .022, .012, .010, 'goldpale'); m.box(X, -.1285, .02, w, .006, .068 + .02 * (i == 1), '#2f241c')
        for q in range(6): X = -.19 + .076 * q; pillar(m, X, -.1105, .020, .098, .0078, 'goldplain', 6, False)
        for q in (-.205, -.085, -.040, .040, .085, .205): m.box(X := q, -.1825, 0, .016, .010, .122, 'goldpale', k=.2)
        m.box(0, -.113, .117, .43, .030, .012, 'goldpale', k=.2); m.box(0, -.155, .125, .46, .064, .009, 'goldpale', k=.2); a, b = -.190, -.126; m.face([(-.225, a, .135), (.225, a, .135), (.225, (a + b) / 2, .160), (-.225, (a + b) / 2, .160)], 'redtile', k=.10); m.face([(.225, b, .135), (-.225, b, .135), (-.225, (a + b) / 2, .160), (.225, (a + b) / 2, .160)], 'redtile', k=.10); [m.face(f, 'limestone') for f in ([(.225, a, .134), (.225, b, .134), (.225, (a + b) / 2, .160)], [(-.225, b, .134), (-.225, a, .134), (-.225, (a + b) / 2, .160)])]
        for i, (r, a, c) in enumerate([(.16, .5, 0), (.19, 1.0, 2), (.145, 1.7, 1), (.235, 1.45, 3), (.21, 2.2, 4), (.27, .8, 5), (.165, 2.5, 0), (.26, 2.6, 1)]): k = int((r - .098) / .0235); r = .098 + .0235 * (k + .55); z = .010 + .021 * (k + 1) + (.010 if k > 4 else 0); folk(m, r * cos(a), r * sin(a), z - .001, c, .078, a - pi / 2, 'sit')
        folk(m, -.02, -.085, .020, 3, .085, pi, 'lift'); folk(m, .05, -.088, .020, 1, .085, pi - .5, 'work')
    for i, (x, y, h) in enumerate([(.02, .46, .29), (.19, .56, .25), (-.11, .62, .24), (.74, .22, .27), (-.33, -.60, .20)]): tree(m, x, y, L.z(x, y), h, 'ctry_oak', i + 2, 4)
    hump = lambda a: LV + .034 + .145 * (1 - abs(2 * a / .78) ** 1.55); ass(m, .36, -.295, hump(.105), .0 + pi, 1.15, 'silkred'); folk(m, .25, -.30, hump(-.005) + .002, 4, .09, -1.5, 'lead'); folk(m, .07, -.275, hump(-.185), 1, .09, 1.5, 'stand'); folk(m, .505, -.285, hump(.25), 0, .09, -1.4)
    for i, (x, y, g) in enumerate([(.44, -.55, True), (.52, -.60, False), (.42, -.64, True)]): flock(m, x, y, L.z(x, y), 1.1 * i, 1.2, i != 1, g)
    folk(m, .60, -.50, L.z(.60, -.50), 2, .09, -1, pole=.115)
    for i, (x, y) in enumerate([(.13, -.14), (.44, .04), (.34, -.50), (.05, -.66)]): reeds(m, L, x, y, 12, .07, i, LV - .02)
    for i, (x, y) in enumerate([(.18, -.43), (.31, -.47), (.40, .10), (.27, .03), (.24, -.62)]): rocklump(m, x, y, max(L.z(x, y), LV - .012), .028, 'rockpale', i, .7)
    return done(m, 1024)
# ---------- Ebla ----------
def _tablets():
    """a wall of clay tablets on plank shelves: pillow shapes with faint ruled columns, nothing that can be read"""
    from PIL import ImageDraw
    S = 384; im = Image.new('RGB', (S, S), '#5d3d28'); d = ImageDraw.Draw(im); r = np.random.default_rng(2)
    for j in range(3):
        y = j * S // 3; d.rectangle([0, y + S // 3 - 12, S, y + S // 3], fill='#a87846'); x = 4
        while x < S - 20:
            w = int(40 + r.random() * 24); h = int(66 + r.random() * 34); c = rgb(['#f0bd88', '#e2a06a', '#f7d2a2', '#d08c58'][r.integers(4)]); y1 = y + S // 3 - 13; d.rounded_rectangle([x, y1 - h, x + w, y1], 6, fill=tuple(c.astype(int)), outline='#6b4128')
            for q in range(1, 3): d.line([x + w * q / 3, y1 - h + 5, x + w * q / 3, y1 - 5], fill=tuple((c * .74).astype(int)), width=1)
            for q in range(5): d.line([x + 4, y1 - h + 8 + q * (h - 12) / 5, x + w - 4, y1 - h + 8 + q * (h - 12) / 5], fill=tuple((c * .82).astype(int)), width=1)
            x += w + 3
    return im
def ebla():
    """Ebla about 2350 BC: an earth rampart with four stone-faced gates, and in the middle the palace, its tablet room open"""
    m = Model('ebla'); m.smooth = 50; foliage(); living(); croptex(); made('tablets', _tablets); made('white', lambda: tx.plaster(256, '#fff8ea', 3, .07, 60)); A = (.03, .20); gates = (-1.30, .15, 1.85, 3.45); ER, ES = .82, .655
    def height(X, Y):
        a = np.arctan2(Y / ES, X / ER); r = np.hypot(X / ER, Y / ES) * (1 + .05 * turb(np.cos(a) + 3, np.sin(a), 1.3, 7)); ridge = np.exp(-(np.abs((r - .93) / .088)) ** 2.2); cut = sum(np.exp(-((np.angle(np.exp(1j * (a - g)))) / .095) ** 4) for g in gates); gul = np.clip(.5 + 1.2 * turb(np.cos(a) * 3, np.sin(a) * 3, 2.2, 9, 3), 0, 1); z = .030 + .010 * turb(X, Y, 3, 5) + .128 * ridge * (1 - .42 * gul * ss(.0, .06, np.abs(r - .93))) * (1 + .32 * turb(np.cos(a), np.sin(a), 2.2, 17, 3)) * (1 - np.clip(cut, 0, 1))
        x, y = (X - A[0]) / .40, (Y - A[1]) / .27; q = np.hypot(x, y) * (1 + .2 * turb(X, Y, 2.5, 21)); return z + .165 * ss(0, .46, 1 - q)
    AZ = .190
    def after(Z, X, Y): k = inbox(X, Y, A[0], A[1] + .03, .50, .27, 0, .05); Z = Z * (1 - k) + AZ * k; k = inbox(X, Y, .02, -.085, .60, .17, 0, .05); Z = Z * (1 - k) + .050 * k; return Z
    L = Land('ebla', height, 1.0, .82, 19, .07, 26000, after, bite=.26, fade=.86).add(m, 2150)
    def paint(p):
        p.lay('packed', k=.5); p.lay('dry', ss(-.1, .3, p.n(3, 4) + .5 * ss(.85, .95, p.t)) * .8, .24); t = ss(.055, .085, p.Z); p.lay('adobeplain', t * .9, .5); p.lay('dry', t * (1 - ss(.15, .5, p.S)) * ss(-.15, .3, p.n(5, 21)) * .75, .22); p.lay('#dcb884', t * ss(.35, .8, p.S) * .5); p.lay('#9a6a42', t * ss(.45, .8, p.W) * .5)
        inn = (np.hypot(p.X / ER, p.Y / ES) < .84) & (p.Z < .06); p.lay('#cfa574', nd.gaussian_filter(inn.astype(float), 6) * (.6 + .4 * p.n(6, 2)))
        for g in gates: p.lay('#e6caa0', p.near(curve([(A[0] * .5, A[1] * .4 - .12), (cos(g) * ER * .55, sin(g) * ES * .55), (cos(g) * ER * .93, sin(g) * ES * .93), (cos(g) * 1.05, sin(g) * .86)]), .026, .03, .01) * .85 * (1 - ss(.08, .11, p.Z)))
        for i, (x, y, w, d, a, c) in enumerate([(.0, .76, .5, .07, 0, 'barley')]): p.rows(inbox(p.X, p.Y, x, y, w, d, a, .02), 'earth', c, a, .03, .25)
    L.paint(paint, '#c8ad69', 1.35)
    # gates: two towers on basalt footings, a dark passage, a lintel of cedar
    for gi, g in enumerate(gates):
        x, y = cos(g) * ER * .93, sin(g) * ES * .93; tn = math.atan2(y / ES ** 2, x / ER ** 2) + pi / 2; z = L.z(x, y)
        with m.at(x, y, z - .01, tn):
            for q in (-1, 1): m.box(q * .082, 0, 0, .082, .130, .040, 'basalt', k=.16); m.box(q * .082, 0, .040, .076, .122, .130, 'adobepale', 'packed', k=.24); merlons(m, q * .082 - .038, q * .082 + .038, -.055, .170, 3, .020, .012, 'adobepale'); merlons(m, q * .082 - .038, q * .082 + .038, .055, .170, 3, .020, .012, 'adobepale')
            m.box(0, 0, .098, .090, .100, .038, 'adobepale', 'packed', k=.24); m.box(0, 0, .088, .092, .108, .011, 'cedar', k=.1); m.box(0, .0, .002, .084, .010, .086, '#2b1e18')
    # the palace on its height
    with m.at(A[0], A[1] + .03, AZ - .005):
        m.box(-.10, .030, 0, .25, .16, .085, 'adobepale', 'packed', k=.26); m.box(-.14, .060, .085, .13, .085, .055, 'adobepale', 'packed', k=.26); m.box(.125, .045, 0, .19, .13, .110, 'ctry_white', 'adobepale', k=.26); m.box(.125, .050, .110, .12, .08, .050, 'ctry_white', 'adobepale', k=.26); m.box(.125, -.0215, 0, .034, .010, .064, '#2b1e18'); [m.box(.125 + q * .030, -.026, 0, .014, .014, .072, 'bronze', k=.1) for q in (-1, 1)]
        for cx, cy, w, d, h in ((-.10, .030, .25, .16, .085), (-.14, .060, .13, .085, .140), (.125, .045, .19, .13, .110), (.125, .050, .12, .08, .160)): [m.box(cx + (i - 2) * w * .2, cy - d / 2 + .004, h, w * .10, .010, .014, 'adobepale', k=.2) for i in range(5)]; [m.box(cx + q * (w / 2 - .004), cy, h, .010, d * .5, .014, 'adobepale', k=.2) for q in (-1, 1)]
        [m.box(-.19 + .045 * i, -.0525, .028, .014, .008, .026, '#2b1e18') for i in range(5)]
    # the court of audience at its foot: pillared porch, dais, painted walls; beside it the room of tablets
    with m.at(.02, -.085, .046):
        m.box(-.085, -.005, 0, .36, .185, .006, 'limewash', k=.3); m.box(-.085, .092, 0, .38, .016, .115, 'adobepale', k=.24); m.box(-.268, .0, 0, .016, .20, .085, 'adobepale', k=.24); m.box(-.085, .0825, .006, .34, .003, .030, 'plasterred', k=.3); m.box(-.085, .0822, .036, .34, .003, .006, '#1f5fa8')
        for i in range(7): x = -.240 + .052 * i; m.lathe(x, .035, .006, [(.0100, 0), (.0100, .008), (.0066, .010), (.0074, .078), (.0125, .086)], 8, 'cedar', k=.1)
        m.box(-.085, .035, .092, .345, .022, .010, 'timber', k=.1); m.box(-.085, .066, .102, .350, .070, .010, 'adobeplain', 'packed', k=.2)
        m.box(-.215, -.005, .006, .060, .058, .012, 'adobepale', k=.2); m.box(-.215, -.005, .018, .036, .036, .010, 'ctry_white', k=.2); m.box(-.226, -.005, .028, .008, .030, .032, 'gilt', k=.1); folk(m, -.212, -.005, .026, 3, .088, pi / 2, 'sit')
        for i, (x, y, c, a, ps) in enumerate([(-.145, -.02, 4, -pi / 2, 'lift'), (-.10, .005, 1, -1.7, 'stand'), (-.05, -.045, 0, -1.3, 'lead'), (.01, -.03, 5, -1.8, 'stand')]): folk(m, x, y, .006, c, .088, a, ps)
        # archive, drawn larger than life and unroofed towards us
        X = .215; W, D, H = .225, .175, .160; m.box(X, .0, 0, W, D, .006, 'limewash', k=.2); m.box(X, D / 2 + .008, 0, W + .032, .016, H, 'adobepale', k=.24); m.box(X + W / 2 + .008, .0, 0, .016, D, H * .82, 'adobepale', k=.24); m.box(X - W / 2 - .008, .010, 0, .016, D - .02, H * .82, 'adobepale', k=.24); m.box(X, -D / 2 + .006, 0, W + .03, .012, .022, 'adobepale', k=.24)
        y0 = D / 2 - .034; U = [(0, 0), (1, 0), (1, 1), (0, 1)]; f = lambda *q: list(q); m.face(f((X - W / 2 + .004, y0, .006), (X + W / 2 - .004, y0, .006), (X + W / 2 - .004, y0, H - .012), (X - W / 2 + .004, y0, H - .012)), 'ctry_tablets', uv=U); m.box(X, y0 + .018, H - .012, W - .006, .038, .007, 'timber', k=.1)
        for q in (-1, 1): a, b, e = X + q * (W / 2 - .030), y0 - .004, -D / 2 + .060; g = [(a, b, .006), (a, e, .006), (a, e, H * .62), (a, b, H * .62)]; m.face(g if q > 0 else g[::-1], 'ctry_tablets', uv=[(0, 0), (.7, 0), (.7, .75), (0, .75)] if q > 0 else [(0, 0), (.7, 0), (.7, .75), (0, .75)][::-1]); m.box(X + q * (W / 2 - .015), (b + e) / 2, H * .62, .032, b - e, .006, 'timber', k=.1)
        for i in range(8): u, v = X - .046 + .026 * (i % 4), -.045 + .024 * (i // 4); m.box(u, v, .006, .019, .015, .010 + .006 * (i % 3), ('#d99a63', '#c98450', '#e3b07a')[i % 3], bev=.003, turn=.3 * rnd(i, 2))
        folk(m, X - .066, .012, .006, 1, .085, 2.2, 'lift'); folk(m, X + .060, -.030, .006, 2, .085, -1.4, 'lead')
    # the town packed inside the rampart
    k = 0
    for i, (x, y) in enumerate(scatter(400, 21, (-.66, -.52, .66, .52), lambda x, y: math.hypot(x / ER, y / ES) < .755 and L.h(x, y) < .062)):
        w, d = .085 + .035 * rnd(i, 2), .075 + .03 * rnd(i, 3); R_ = .078
        if k >= 27 or any(math.hypot(x - a, (y - b) * 1.1) < .108 for a, b in (ebla.at if k else [])): continue
        if any(abs(math.sin(math.atan2(y / ES, x / ER) - g)) * math.hypot(x, y) < .055 and cos(math.atan2(y / ES, x / ER) - g) > 0 for g in gates) or (-.36 < x < .40 and -.25 < y < .04): continue
        ebla.at = (ebla.at if k else []) + [(x, y)]; mudhouse(m, x, y, L.z(x, y), w, d, .050 + .030 * rnd(i, 4), .24 * (rnd(i, 5) - .5), i, ('adobeplain', 'adobepale', 'adobe', 'adobepale')[i % 4]); k += 1
    for i, (x, y, a) in enumerate([(.20, -.72, 1.7), (.33, -.69, 2.0)]): ass(m, x, y, L.z(x, y), a, 1.2, ('silkblue', 'silkred')[i])
    for i, (x, y, c, a) in enumerate([(.22, -.33, 2, 0), (.12, -.40, 5, 1), (.25, -.78, 0, 3.0), (-.28, -.30, 4, .4)]): folk(m, x, y, L.z(x, y), c, .088, a)
    for i, (x, y, h) in enumerate([(-.45, -.30, .15), (.47, -.30, .15), (-.52, .22, .15)]): tree(m, x, y, L.z(x, y), h, 'ctry_shrub', i + 2, 3)
    return done(m, 1024)
# ---------- the quarry ----------
def _cutface():
    """a quarried face: level beds, each scored with slanting pick strokes, paler where it is fresh"""
    S = 512; r = np.random.default_rng(9); y, x = np.mgrid[0:S, 0:S] / S; n = nd.gaussian_filter(r.random((S, S)), 22, mode='wrap'); n = (n - n.mean()) / n.std(); f = nd.gaussian_filter(r.random((S, S)), 1.3, mode='wrap'); f = (f - f.mean()) / f.std(); bed = np.floor(y * 6); tone = np.array([.96, 1.05, .90, 1.02, 1.08, .94])[bed.astype(int) % 6]; d = np.where(bed % 2 == 0, x * 1.0 + y * .7, x * 1.0 - y * .7); tool = .5 + .5 * np.cos(d * 2 * np.pi * 30); c = rgb('#f3cb92') * (tone * (1 + .055 * n + .035 * f - .10 * tool ** 4))[..., None]; e = (y * 6) % 1; c *= (1 - .42 * np.exp(-(e / .045) ** 2) + .16 * np.exp(-((e - .12) / .05) ** 2))[..., None]; v = (x * 3 + .5 * (bed % 2)) % 1; c *= (1 - .20 * np.exp(-((v - .5) / .008) ** 2))[..., None]; c = mix(c, rgb('#d08f55'), np.clip(n * .5 - .35, 0, .5)[..., None] * np.ones((S, S, 1))); return Image.fromarray(np.clip(c, 0, 255).astype('uint8'))
def drumcol(m, x, y, z, l, r, turn=0, mat='goldpale', seg=12, collars=True):
    """a column lying on its side as it left the rock: rough sleeve, a collar at each end"""
    with m.at(x, y, z + r, turn): S = [(-l / 2, 0, 0, r * .92, r * .92), (-l / 2, 0, 0, r * 1.08, r * 1.08), (-l / 2 + r * .6, 0, 0, r * 1.08, r * 1.08), (-l / 2 + r * .7, 0, 0, r * .97, r * .97), (l / 2 - r * .7, 0, 0, r * .86, r * .86), (l / 2 - r * .6, 0, 0, r * .97, r * .97), (l / 2, 0, 0, r * .97, r * .97)] if collars else [(-l / 2, 0, 0, r, r), (l / 2, 0, 0, r * .9, r * .9)]; _tubey(m, S, mat, seg)
def _tubey(m, S, mat, seg):
    R_ = [[(x, r * cos(2 * pi * i / seg), r * sin(2 * pi * i / seg)) for i in range(seg)] for x, _, _, r, _ in S]
    for a, b in zip(R_, R_[1:]): [m.face([a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]], mat, k=.2) for i in range(seg)]
    m.face(R_[0][::-1], mat, k=.2); m.face(R_[-1], mat, k=.2)
def crane(m, x, y, z, h, turn=0, reach=.5, load=True, wheel=True):
    """a Roman shear-legs crane: two raking legs, stays, a pulley, and a wheel with a man walking inside it"""
    with m.at(x, y, z, turn):
        T_ = (h * reach, 0, h)
        for q in (-1, 1): m.tube([(0, q * h * .20, 0), T_], h * .024, 'timber', 6)
        for t in (.28, .56): a = h * .20 * (1 - t); m.tube([(T_[0] * t, -a - .004, h * t), (T_[0] * t, a + .004, h * t)], h * .018, 'timber', 5)
        m.tube([T_, (-h * .62, h * .10, 0)], .0026, '#c9ad7c', 4); m.tube([T_, (-h * .62, -h * .10, 0)], .0026, '#c9ad7c', 4); m.box(T_[0], 0, h * .93, .022, .020, .030, 'timberpale', k=.1)
        m.tube([(T_[0], -.004, h * .94), (T_[0], -.004, h * (.45 if load else .2))], .0028, '#c9ad7c', 4); m.tube([(T_[0], .004, h * .94), (h * .11, .0, h * .20)], .0026, '#c9ad7c', 4)
        if load: m.box(T_[0], 0, h * .22, .085, .060, .055, 'goldpale', k=.14); [m.tube([(T_[0] + q * .043, 0, h * .22 - .001), (T_[0] + q * .043, 0, h * .22 + .056), (T_[0], 0, h * .46)], .0030, '#8a6a42', 4) for q in (-1, 1)]
        if wheel:
            R_ = h * .17; c = (h * .09, h * .22)
            for s in (-.022, .022): m.tube([(c[0] + R_ * cos(a), -h * .27 + s, c[1] + R_ * sin(a)) for a in [j * pi / 6 for j in range(13)]], .0046, 'timber', 4)
            for j in range(12): a = j * pi / 6; m.tube([(c[0] + R_ * cos(a), -h * .27 - .022, c[1] + R_ * sin(a)), (c[0] + R_ * cos(a), -h * .27 + .022, c[1] + R_ * sin(a))], .0040, 'timberpale', 4)
            for j in range(3): a = j * pi / 3; m.tube([(c[0] - R_ * cos(a), -h * .27 - .024, c[1] - R_ * sin(a)), (c[0] + R_ * cos(a), -h * .27 - .024, c[1] + R_ * sin(a))], .0042, 'timber', 4)
            m.tube([(c[0], -h * .33, c[1]), (c[0], h * .06, c[1])], .0085, 'timber', 6)
def sledge(m, x, y, z, turn=0, what='column', pairs=2):
    with m.at(x, y, z, turn):
        for q in (-1, 1): m.tube([(-.105, q * .030, .010), (.085, q * .030, .010), (.118, q * .030, .026)], .0095, 'timber', 6)
        for t in (-.075, 0, .07): m.box(t, 0, .016, .016, .082, .010, 'timberpale', k=.1)
        if what == 'column': drumcol(m, -.01, 0, .026, .21, .028, 0, 'goldpale', 12); [m.tube([(t, -.034, .024), (t, -.030, .060), (t, 0, .0850), (t, .030, .060), (t, .034, .024)], .0026, '#8a6a42', 4) for t in (-.05, .05)]
        else: m.box(-.01, 0, .026, .13, .070, .058, 'goldpale', k=.14)
        for r, (a, b) in enumerate(((.20, .026), (.20, -.026), (.335, .026), (.335, -.026))[:pairs * 2]): bull(m, a, b, 0, 0, .98, (r + int(x * 50)) % 2 == 0)
        m.tube([(.118, 0, .026), (.25, 0, .056)] + [(.385, 0, .056)] * (pairs > 1), .0042, 'timber', 4); [m.box(t, 0, .072, .010, .078, .010, 'timber', k=.1) for t in (.245, .380)[:pairs]]
def quarry():
    """the gold-stone quarry: cut benches in a hillside, columns half free of the rock, a crane, ox sledges going down to the city"""
    m = Model('quarry'); m.smooth = 50; foliage(); living(); made('cut', _cutface); K = .34
    # the cuts go INTO the hill: each has a front line with square notches, a back where the rock goes on up, and its height
    B = [([(-.20, -.04), (.02, -.04), (.02, .05), (.20, .05), (.20, -.02), (.46, -.02), (.46, .05), (.62, .05)], .20, .125), ([(-.24, .13), (-.04, .13), (-.04, .21), (.16, .21), (.16, .14), (.34, .14), (.34, .22), (.52, .22)], .34, .235), ([(-.20, .26), (.06, .26), (.06, .33), (.24, .33), (.24, .29), (.38, .29)], .44, .350), ([(-.68, -.05), (-.46, -.05), (-.46, .03), (-.22, .03)], .22, .310), ([(-.60, .17), (-.42, .17), (-.42, .25), (-.26, .25)], .36, .430)]
    front = lambda pts, X: np.interp(X, *zip(*[(a + 1e-5 * k, b) for k, (a, b) in enumerate(pts)]))
    def height(X, Y):
        w = .09 * turb(X, Y, 2.3, 4, 3); h = ss(-.24, .34, Y + w - .10 + .42 * ss(.50, .85, np.abs(X + .02) + w)) * (1 - ss(.50, 1.02, np.abs(X + .10) + .5 * w)) ; h = np.maximum(h, .42 * ss(.0, .6, 1 - np.hypot((np.abs(X) - .78) / .24, (Y + .06) / .34) + w)); q = h * (1 + .20 * turb(X, Y, 2, 9)) * 6.5; st = np.floor(q) + ss(.20, .60, q - np.floor(q)); return .034 + .012 * turb(X, Y, 3, 5) + .53 / 6.5 * (.35 * q + .65 * st) + .030 * h * turb(X, Y, 7, 3, 3, True) + .07 * h * np.exp(-(((X + .30) / .26) ** 2 + ((Y - .46) / .2) ** 2))
    def after(Z, X, Y):
        f = inbox(X, Y, .02, -.30, 1.16, .44, 0, .09); Z = Z * (1 - f) + (.034 + .006 * turb(X, Y, 5, 8)) * f
        for pts, back, h in B:
            x0, x1 = pts[0][0], pts[-1][0]; y = front(pts, X); i = (X > x0) & (X < x1); k = i & (Y > y - .030) & (Y < y + .030); Z = np.where(k, np.minimum(Z, .034 if h < .13 or x0 < -.65 else h - .16), Z); k = i & (Y >= y + .030) & (Y < back); Z = np.where(k, h - .030, Z)
        return Z
    L = Land('quarry', height, 1.0, .82, 23, .09, 16000, after, bite=.20, fade=.84, soft=.45).add(m, 2700, cliff=made('strata_gold', strata('#cf9a63', '#f0cf9c', '#91603c', 6, 9)), k=.30)
    def paint(p):
        p.lay('packed', k=.5); p.lay('sandfloor', ss(-.2, .3, p.n(3, 4)) * .7, .5); rock = np.clip(ss(.055, .10, p.Z) + ss(.35, .7, p.S), 0, 1); p.lay('rock', rock, .42); p.lay('#a3683f', rock * .34); band = np.sin(p.Z * 105 + 2.6 * p.n(3, 8)); p.lay('#e9bd85', rock * ss(.3, .9, band) * .5); p.lay('#7f4f35', rock * ss(.4, .95, -band) * .42); p.lay('dry', ss(.05, .35, p.n(4, 9)) * (1 - ss(.3, .6, p.S)) * (ss(.10, .2, p.Z) + ss(.7, .9, p.t)) * .7, .22)
        dust = p.spot(0, -.22, .74, .24, .5, .3); p.lay('#f7e3ba', dust * (.62 + .35 * p.n(7, 3))); r = np.random.default_rng(6).random((PX, PX)); ch = nd.gaussian_filter((r > .996).astype(float), .9) * 7; p.lay('#fff0cf', dust * ch); p.lay('#a87448', np.roll(dust * ch, 3, 0) * .5)
        for q in (curve([(-.6, -.26), (-.2, -.30), (.2, -.38), (.60, -.44), (1.05, -.48)]), curve([(.05, -.14), (-.1, -.36), (-.45, -.52), (-.9, -.60)])): p.lay('#c99a68', p.near(q, .045, .03, .01) * .6); [p.lay('#96683f', p.near([(a, b + s) for a, b in q], .006, .006, .006) * .55) for s in (-.028, .028)]
    L.paint(paint, '#c9966a', 1.3)
    for pts, back, h in B:
        full = pts + [(pts[-1][0] + .03, pts[-1][1]), (pts[-1][0] + .03, back + .03), (pts[0][0] - .03, back + .03), (pts[0][0] - .03, pts[0][1])]; zz = .02 if pts[0][0] < -.65 else max(.02, h - .20); m.prism(full, zz, h - zz, 'ctry_cut', 'goldplain', k=K)
        for (a, b), (c, d) in zip(pts, pts[1:]): l = math.hypot(c - a, d - b); m.box((a + c) / 2, (b + d) / 2, h - .006, l + .010, .014, .010, 'goldpale', k=.3, turn=math.atan2(d - b, c - a))
    # columns still joined to their beds, in trenches; blocks marked out with wedge slots
    for i, (x, y, z, l, r, a) in enumerate([(.33, .035, .125, .24, .034, 0), (-.09, .025, .125, .20, .032, 0), (.02, .250, .235, .22, .030, 0), (.25, .185, .235, .16, .028, 0)]): m.box(x, y, z - .001, l + .05, r * 3.1, .005, '#a8713f', k=.2); drumcol(m, x, y, z - r * .55, l, r, a, 'goldpale', 12)
    for i, (x, y, z) in enumerate([(.53, .10, .125), (-.14, .18, .235), (.43, .27, .235), (-.02, .36, .350), (.31, .35, .350), (-.55, .03, .310), (-.34, .11, .310)]): w, d, hh = .085, .060, .042 + .01 * (i % 3); m.box(x, y, z, w, d, hh, 'ctry_cut', 'goldpale', k=.2, turn=.05 * (i % 3 - 1)); [m.box(x - w * .36 + w * .18 * j, y - d * .30, z + hh, .0055, .010, .003, '#8a5c36') for j in range(5)] if i in (0, 3, 6) else None
    # one great column stood up on the yard, ready to go
    for i, (x, y, l, a) in enumerate([(-.515, -.225, .26, .12), (-.495, -.295, .25, .09)]): drumcol(m, x, y, L.z(x, y), l, .032, a, 'goldpale', 12); 
    drumcol(m, -.50, -.262, L.z(-.5, -.21) + .050, .25, .030, .10, 'goldpale', 12)
    for i, (x, y, w, d, h, a) in enumerate([(.36, -.155, .10, .07, .06, .1), (.47, -.15, .085, .07, .055, -.1), (.41, -.150, .09, .065, .05, .05), (.12, -.13, .07, .06, .05, .3), (-.05, -.17, .08, .06, .055, -.2)]): m.box(x, y, L.z(x, y) + (.060 if i == 2 else 0), w, d, h, 'goldpale', k=.16, turn=a)
    m.lathe(.63, -.20, L.z(.63, -.20), [(.036, 0), (.040, .012), (.036, .034), (.054, .075), (.044, .080), (.060, .100)], 10, 'goldpale', k=.14, plan=lambda a: 1 + .07 * cos(a * 5)); m.box(.63, -.20, L.z(.63, -.20) + .100, .112, .112, .016, 'goldpale', k=.14)
    crane(m, .10, -.085, L.z(.10, -.12) - .002, .42, -.55, .42); folk(m, .136, -.190, .068, 1, .070, pi / 2, 'lead')
    sledge(m, .22, -.395, L.z(.22, -.39), -.17, 'column'); sledge(m, -.33, -.475, L.z(-.33, -.47), pi + .30, 'block', 1)
    for i, (x, y, z, c, a, ps) in enumerate([(.27, .095, .125, 0, 0, 'lift'), (.41, .09, .125, 1, .3, 'work'), (-.10, .085, .125, 4, .2, 'lift'), (-.02, .300, .235, 0, .1, 'lift'), (.24, .235, .235, 5, .2, 'work'), (-.50, .11, .310, 2, 0, 'stand'), (.50, -.43, None, 4, -1.2, 'lead'), (.30, -.30, None, 3, .3, 'lead'), (-.55, -.385, None, 1, 1.4, 'lead'), (-.66, -.28, None, 2, 1.3, 'work'), (.55, -.22, None, 0, .9, 'work')]): folk(m, x, y, L.z(x, y) if z is None else z, c, .085, a, ps, pole=.07 if ps == 'lift' and i % 2 == 0 else None)
    for i, (x, y) in enumerate(scatter(20, 6, (-.9, -.34, .9, .05), lambda x, y: L.h(x, y) < .14 and math.hypot(x, y / .82) < .88 and abs(x) > .60 and not -.5 < y < -.36)): rocklump(m, x, y, L.z(x, y), .018 + .022 * rnd(i, 2), ('goldpale', 'rock')[i % 2], i, .8)
    for i, (x, y) in enumerate(scatter(20, 16, (-.9, -.7, .9, .6), lambda x, y: .55 < math.hypot(x, y / .82) < .88 and abs(x) > .45 and not (y > -.60 and y < -.1))): tuftlet(m, x, y, L.z(x, y), .040, 'ctry_sage', i)
    return done(m, 1024)
# ---------- desert station ----------
def camelgroup(m, L, rows):
    for x, y, a, k, hide, load, ly in rows: dromedary(m, x, y, L.z(x, y), a, k, hide, load, ly)
def milestone(m, x, y, z, h=.11, seed=0):
    """a round road stone on a square foot, with a painted band: no lettering"""
    m.box(x, y, z - .006, h * .46, h * .46, h * .20, 'goldpale', k=.14); m.lathe(x, y, z + h * .18, [(h * .165, 0), (h * .15, h * .74), (h * .11, h * .82), (0, h * .84)], 10, 'goldpale', k=.12); m.lathe(x, y, z + h * .62, [(h * .164, 0), (h * .162, h * .12)], 10, '#a63a2c')
def station():
    """a road fort on the crossing to the east: well in its yard, milestones, a signal tower on the spur, a caravan resting outside"""
    m = Model('station'); m.smooth = 50; foliage(); living(); F = .058; C = (-.17, .10); S = .345; road = curve([(-1.05, -.34), (-.6, -.37), (-.16, -.40), (.3, -.36), (.65, -.26), (1.06, -.24)]); TW = (.66, .33)
    def height(X, Y):
        w = .10 * turb(X, Y, 2.4, 4, 3); spur = ss(.0, .70, 1 - np.hypot((X - .66 + .5 * (Y - .35)) / .33, (Y - .46) / .44) + 1.3 * w); back = .55 * ss(.0, .6, 1 - np.hypot((X + .25) / .75, (Y - .68) / .17) + w); h = np.maximum(spur, back); tilt = h * 5.2 + .9 * (X - .6) * h; q = np.maximum(tilt, 0) * (1 + .15 * turb(X, Y, 2.2, 9)); st = np.floor(q) + ss(.25, .62, q - np.floor(q)); return .034 + .016 * turb(X, Y, 2.6, 5) + .30 / 5.2 * (.3 * q + .7 * st) + .016 * h * turb(X, Y, 8, 3, 3, True)
    def after(Z, X, Y): k = inbox(X, Y, *C, S * 2.35, S * 2.25, 0, .07); Z = Z * (1 - k) + (F - .004) * k; q = np.hypot(X - TW[0], Y - TW[1]); Z = np.minimum(Z, TZ - .004 + np.clip(q - .26, 0, 1) * 2); k = 1 - ss(.10, .26 + .10 * turb(X, Y, 4, 17), q); Z = Z * (1 - k) + np.maximum(Z, TZ - .25 * np.clip(q - .10, 0, 1)) * k; Z = np.where(q < .10, TZ, Z); d, _ = toline(X, Y, road); k = 1 - ss(.055, .12, d); return Z * (1 - k) + .042 * k
    TZ = .315; L = Land('station', height, 1.0, .82, 31, .09, 14000, after, bite=.2, fade=.84, soft=.6).add(m, 1800, cliff=made('strata_gold', strata('#cf9a63', '#f0cf9c', '#91603c', 6, 9)), k=.30)
    def paint(p):
        p.lay('packed', k=.5); p.lay('sandfloor', ss(-.15, .35, p.n(2.4, 4)) * .7, .5); p.lay('dry', ss(.05, .35, p.n(4, 9)) * .55 * (1 - ss(.05, .1, p.Z)), .22); rock = np.clip(ss(.07, .11, p.Z) * ss(-.05, .2, p.Y + .5 * ss(.3, .5, p.X)) + ss(.35, .7, p.S), 0, 1) * (1 - inbox(p.X, p.Y, *C, .74, .72, 0, .03)); p.lay('rock', rock, .42); band = np.sin(p.Z * 120 + 9 * p.X * p.Z + 2.4 * p.n(3, 8)); p.lay('#f0cd98', rock * ss(.2, .9, band) * .5); p.lay('#94603e', rock * ss(.4, .95, -band) * .42); p.lay('dry', rock * ss(.1, .4, p.n(5, 19)) * (1 - ss(.25, .5, p.S)) * .6, .22)
        k = p.near(road, .050, .010, .006, 9); p.lay('paving', k, .17); p.lay('#b98d60', k * ss(.0, .5, p.n(6, 3)) * .4); D, _ = toline(p.X, p.Y, road); p.lay('#f2dcb2', np.exp(-((D - .054) / .008) ** 2) * .85); p.lay('#96683f', np.exp(-((D - .020) / .006) ** 2) * k * .35); p.lay('#e2c08f', p.near([(C[0], C[1] - S), (C[0], -.40)], .05, .03, .01) * .8); p.lay('packed', p.spot(.42, -.52, .34, .14, .5, .3) * .7); p.lay('sandfloor', inbox(p.X, p.Y, *C, .58, .58, 0, .01), .4)
        p.lay('#8c6a45', p.near(curve([(.50, -.30), (.47, -.05), (.56, .12), (.62, .22)]), .014, .02, .012) * .5)
    L.paint(paint, '#cf9f6e', 1.3); wall = .150; T = .036
    # the fort: curtain walls, square towers, a gate to the south with a round arch between two towers
    with m.at(C[0], C[1], F - .010):
        for i in range(1, 4):
            with m.at(0, 0, 0, i * pi / 2): m.box(0, -S + T / 2, 0, S * 2, T, wall, 'goldbig', 'goldplain', k=.26); crenels(m, -S + .05, S - .05, -S + .008, wall, 9, .030, .015, 'goldpale'); [m.box(x, -S - .001, .080, .012, .010, .030, '#3a281d') for x in (-.13, .0, .13)]
        for q in (-1, 1): m.box(q * .205, -S + T / 2, 0, .25, T, wall, 'goldbig', 'goldplain', k=.26); crenels(m, q * .205 - .105, q * .205 + .105, -S + .008, wall, 4, .030, .015, 'goldpale')
        for a in (-1, 1):
            for b in (-1, 1): X, Y = a * (S - .005), b * (S - .005); m.box(X, Y, 0, .130, .130, .026, 'goldbig', k=.24); m.box(X, Y, .026, .118, .118, .200, 'goldbig', 'goldplain', k=.24, taper=.97); m.box(X, Y, .200, .126, .126, .010, 'goldpale', k=.2); crown(m, X, Y, .226, .116, 'goldpale'); [m.box(X, Y + b * .0 - .0585, .130, .018, .006, .036, '#3a281d'), m.box(X + a * .0585, Y, .130, .006, .018, .036, '#3a281d')]
        with m.at(0, -S - .012, 0): m.slab(rect(-.066, 0, .066, .205), [rarch(.072, .070, 10)], .062, 'goldpale', k=.20); m.tube([(-.041 * cos(pi * i / 8), -.003, .070 + .041 * sin(pi * i / 8)) for i in range(9)], .0052, 'goldplain', 4); m.box(0, .031, .205, .146, .078, .010, 'goldpale', k=.2); crenels(m, -.066, .066, .0, .215, 4, .028, .015, 'goldpale'); m.box(0, -.003, .150, .050, .006, .030, 'bronze', k=.1)
        for q in (-1, 1): m.box(q * .100, -S - .008, 0, .078, .094, .026, 'goldbig', k=.24); m.box(q * .100, -S - .008, .026, .070, .086, .212, 'goldbig', 'goldplain', k=.24, taper=.97); crown(m, q * .100, -S - .008, .238, .068, 'goldpale', 2, .026, .014, .084); m.box(q * .100, -S - .0515, .130, .016, .006, .036, '#3a281d'); banner(m, q * .100, -S - .01, .238, .125, 'legionred', .046); m.box(q * .047, -S + .040, 0, .010, .046, .088, 'timber', k=.1, turn=q * .5)
        # rooms round the yard
        for i, (x, y, w, d, h) in enumerate([(0, .215, .46, .105, .095), (-.225, -.02, .095, .32, .085), (.225, -.02, .095, .32, .085)]): m.box(x, y, 0, w, d, h, 'goldplain', 'packed', k=.3); m.box(x, y, h, w * 1.01, d * 1.02, .007, 'goldpale', 'packed', k=.3)
        m.box(0, .225, .095, .17, .090, .065, 'goldplain', 'goldpale', k=.26); gable(m, 0, .225, .160, .090, .17, .045, 'redtile', 'goldpale', pi / 2, .010, .12)
        for i in range(7): x = -.20 + .0667 * i; pillar(m, x, .130, 0, .072, .0066, 'goldpale', 6, False)
        m.face([(-.215, .120, .073), (.215, .120, .073), (.215, .166, .094), (-.215, .166, .094)], 'redtile', k=.10); m.face([(-.215, .166, .0935), (.215, .166, .0935), (.215, .120, .0725), (-.215, .120, .0725)], 'timber', k=.1)
        for i in range(5): m.box(-.16 + .08 * i, .1615, 0, .030, .008, .058, 'cedar', k=.1)
        for q in (-1, 1): [m.box(q * .1765, -.12 + .085 * i, 0, .006, .028, .056, 'cedar', k=.1) for i in range(4)]
        well(m, .0, -.01, .010, .046, 'goldpale'); m.box(.085, -.02, .010, .030, .090, .020, 'goldpale', k=.15); m.box(.085, -.02, .028, .020, .078, .004, '#3a9aa0')
    steed(m, C[0] + .125, C[1] - .035, F, pi, .9, True); folk(m, C[0] - .060, C[1] - .005, F, 1, .085, 1.2, 'work'); folk(m, C[0] - .10, C[1] - .13, F, 0, .085, .4, pole=.13); 
    for q in (-1, 1): folk(m, C[0] + q * .075, C[1] - S - .10, L.z(C[0] + q * .075, C[1] - S - .10), 0, .09, .2 * q, 'stand', '#c08a3e', .15)
    # signal tower on its rock: plank gallery, ladder door, an iron basket of fire
    x, y = TW
    with m.at(x, y, TZ - .010):
        m.box(0, 0, 0, .150, .150, .030, 'goldbig', k=.22); m.box(0, 0, .030, .126, .126, .250, 'goldbig', 'goldplain', k=.22, taper=.90); m.box(0, -.060, .075, .030, .010, .050, 'cedar', k=.1); m.tube([(-.012, -.115, -.01), (-.012, -.066, .085)], .0036, 'timber', 4); m.tube([(.012, -.115, -.01), (.012, -.066, .085)], .0036, 'timber', 4); [m.tube([(-.014, -.110 + .0125 * i, .006 + .023 * i), (.014, -.110 + .0125 * i, .006 + .023 * i)], .0030, 'timber', 4) for i in range(4)]
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2): m.box(0, -.0585, .170, .018, .006, .034, '#3a281d'); [m.tube([(q * .040, -.054, .225), (q * .040, -.086, .256)], .0050, 'timber', 4) for q in (-1, 1)]; m.tube([(-.086, -.086, .288), (.086, -.086, .288)], .0036, 'timber', 4); m.tube([(-.086, -.086, .258), (-.086, -.086, .292)], .0042, 'timber', 4)
        m.box(0, 0, .254, .182, .182, .009, 'timberpale', k=.1); m.box(0, 0, .263, .090, .090, .060, 'goldbig', 'goldplain', k=.2); m.box(0, 0, .323, .104, .104, .010, 'goldpale', k=.2); m.lathe(0, 0, .333, [(.014, 0), (.010, .020), (.030, .050), (.034, .056), (.028, .050)], 8, '#3a3130'); flames(m, 0, 0, .368, 1.9, 1); folk(m, -.066, -.066, .263, 0, .078, .6, 'stand', '#c08a3e')
    for i, t in enumerate((.20, .72)): k = int(t * (len(road) - 1)); a, b = road[k]; milestone(m, a, b + .090, L.z(a, b + .090), .125)
    camelgroup(m, L, [(.20, -.55, .25, 1.15, 'camel', 'silkgold', True), (.44, -.52, 2.9, 1.15, 'cameldark', None, True), (-.44, -.385, .05, 1.20, 'camelpale', 'silkred', False), (-.16, -.60, .5, 1.15, 'camel', 'silkblue', True)]); folk(m, -.265, -.395, L.z(-.265, -.395), 2, .09, pi / 2, 'lead'); flames(m, .02, -.66, L.z(.02, -.66), .9, 1); folk(m, .07, -.68, L.z(.07, -.68), 5, .09, -1.9, 'sit'); folk(m, -.02, -.70, L.z(-.02, -.70), 1, .09, 2.6, 'sit')
    steed(m, .10, -.395, L.z(.10, -.395), pi, 1.15, False, 0)
    for i, (x, y, h) in enumerate([(-.64, -.08, .30), (-.72, -.02, .25)]): datepalm(m, x, y, L.z(x, y), h, i + 1, 9)
    for i, (x, y) in enumerate(scatter(9, 9, (-.9, -.76, .9, .3), lambda x, y: math.hypot(x, y / .82) < .88 and (y < -.50 or abs(x) > .62) and not (-.32 < x < .58 and y > -.72) and L.h(x, y) < .1 and abs(y + .33) > .12)): tuftlet(m, x, y, L.z(x, y), .040, 'ctry_sage', i)
    return done(m, 1024)
# ---------- the lava village ----------
def _basaltroof():
    """long basalt slabs laid side by side, as stone beams carry them"""
    from PIL import ImageDraw
    S = 256; im = Image.new('RGB', (S, S), '#242128'); d = ImageDraw.Draw(im); r = np.random.default_rng(3)
    for i in range(5):
        y = i * S // 5; x = -int(r.random() * 40)
        while x < S: w = int(S * (.16 + .22 * r.random())); c = rgb(['#9a8f92', '#877c82', '#aa9c98', '#8f8488'][r.integers(4)]); d.rectangle([x + 1, y + 1, x + w - 3, y + S // 5 - 3], fill=tuple(c.astype(int))); x += w
    return tx._tint(im, 5, .2)
def lavahouse(m, x, y, z, w, d, h, turn=0, seed=0, upper=0, arcade=False, stair=True):
    """a house built wholly of basalt: corbelled roof slabs with their ends showing, stone doors, an outside stair of single stones"""
    with m.at(x, y, z - .015, turn):
        h += .015; m.box(0, 0, 0, w, d, h, 'basaltbig', 'ctry_slabs', k=.24); m.box(0, 0, h, w + .020, d + .020, .010, 'basalt', 'ctry_slabs', k=.20)
        for i in range(max(3, int(w / .048))): m.box(-w / 2 + w * (i + .5) / max(3, int(w / .048)), -d / 2 - .008, h - .014, .018, .022, .012, '#a0949c')
        X = -w * .18 if not arcade else 0
        if arcade:
            n = max(2, round(w / .07)); aw = w / n
            with m.at(0, -d / 2 - .034, 0): m.slab(rect(-w / 2, 0, w / 2, h * .92), [rarch(aw * .66, h * .44, 8, 0, -w / 2 + aw * (i + .5)) for i in range(n)], .030, 'basalt', k=.2, jamb='basaltplain'); m.box(0, .004, h * .92, w + .016, .048, .010, '#857c88'); m.box(0, .032, 0, w * .96, .004, h * .88, '#17141a')
        else: m.box(X, -d / 2 - .001, 0, .046, .008, .074, '#17141a'); m.box(X, -d / 2 - .005, .074, .068, .016, .012, '#9a909c'); m.box(X - .011, -d / 2 - .006, .002, .022, .008, .070, '#8b828e', turn=-.35); m.box(w * .22, -d / 2 - .001, h * .55, .020, .008, .028, '#17141a'); m.box(w * .22, -d / 2 - .004, h * .55 + .028, .034, .012, .008, '#9a909c')
        if stair: [m.box(w / 2 + .012, -d * .42 + d * .78 * i / 6, h * (i + 1) / 7 - .010, .030, .018, .010, '#857c88') for i in range(6)]
        if upper: a, b = w * .52, d * .66; m.box(-w * .2, d * .12, h + .010, a, b, upper, 'basaltbig', 'ctry_slabs', k=.24); m.box(-w * .2, d * .12, h + .010 + upper, a + .018, b + .018, .009, 'basalt', 'ctry_slabs', k=.2); m.box(-w * .2, d * .12 - b / 2 - .001, h + .012, .034, .008, upper * .70, '#17141a'); m.box(-w * .2, d * .12 - b / 2 - .004, h + .012 + upper * .7, .050, .012, .010, '#9a909c')
def arbour(m, L, x, y, w, d, h, turn=0, seed=0):
    """vines over a frame of poles: thick leaf on top, dark grapes hanging under the front edge"""
    with m.at(x, y, 0, turn):
        g = L.z(x, y)
        for i in range(3):
            for q in (-1, 1): X = (i - 1) * w * .46; m.tube([(X, q * d * .44, g - .01), (X, q * d * .44, g + h)], .0050, 'timber', 5)
        for q in (-1, 1): m.tube([(-w * .52, q * d * .44, g + h), (w * .52, q * d * .44, g + h)], .0046, 'timber', 4)
        n = max(3, int(w / .07)); k = max(2, int(d / .075))
        for i in range(n):
            for j in range(k): blob(m, -w / 2 + w * (i + .5) / n + .012 * (rnd(i, j + seed) - .5), -d / 2 + d * (j + .5) / k, g + h + .010 + .010 * rnd(i * 3 + j, seed), w / n * .74, d / k * .74, .026, 'ctry_vinetop', i * 5 + j + seed, 0, .3, -.75)
        for i in range(n + 1): X = -w / 2 + w * (i + .25) / (n + .5); m.lathe(X, -d / 2 - .002, g + h - .034, [(0, 0), (.0085, .012), (.0105, .024), (.005, .034)], 6, ('#4b1f5e', '#5e2a72', '#3d1a50')[i % 3])
        m.tube([(-w * .44, d * .40, g), (-w * .40, d * .30, g + h * .5), (-w * .36, d * .2, g + h)], .0070, 'wood', 5)
def trachon():
    """a black village in the lava: houses of stone to the roof beams and the doors, green arbours, goats on everything"""
    m = Model('trachon'); m.smooth = 64; foliage(); living(); made('slabs', _basaltroof)
    flows = [(curve([(-.95, .55), (-.55, .62), (-.05, .60), (.35, .66), (.80, .50)]), .17, .15), (curve([(.95, .45), (.84, .15), (.90, -.15), (.72, -.42)]), .135, .12), (curve([(-.98, .40), (-.84, .10), (-.92, -.20), (-.70, -.42)]), .12, .11)]
    class s: pass
    def height(X, Y):
        z = .030 + .014 * turb(X, Y, 3, 5); f = 0; lump = 0; w = .05 * turb(X, Y, 4.5, 11, 3)
        for pts, wd, h in flows: d, t = toline(X, Y, pts); d = d + w; k = 1 - ss(wd * .62, wd, d); rope = .5 + .5 * np.sin(t * 60 + 30 * d * d / wd + 3 * turb(X, Y, 4, 9)); f = np.maximum(f, k); lump = np.maximum(lump, k * h * (.72 + .20 * rope + .5 * turb(X, Y, 3.5, 13) + .34 * turb(X, Y, 10, 8, 3, True) * .6 + .26 * np.exp(-((d - wd * .55) / .03) ** 2)))
        crack = np.exp(-(turb(X, Y, 3.2, 23, 2) / .030) ** 2) * f; s.f = f; return z + np.maximum(lump - .55 * crack * lump, 0)
    L = Land('trachon', height, 1.0, .83, 41, .11, 5000, None, bite=.10, fade=.86, soft=.6).add(m, 2700, cliff='lava', steep=.95, k=.30); up = lambda a: np.transpose(nd.zoom(a, PX / GRID, order=1, grid_mode=True, mode='nearest'))[::-1]
    def paint(p):
        f = np.clip(up(s.f), 0, 1); p.lay('earth', k=.5); p.lay('#8a5a44', .45 + .4 * p.n(4, 3)); p.lay('packed', p.spot(.0, .0, .62, .36, .5, .3) * .72); p.lay('#6d636a', ss(.1, .5, p.n(7, 8)) * .4); p.lay('dry', ss(.05, .35, p.n(4, 9)) * .6 * (1 - f), .22); p.lay('lava', ss(.15, .5, f), .36); p.lay('#232027', ss(.3, .8, f) * .35); p.lay('#8d8394', ss(.3, .8, f) * ss(.3, .85, p.n(12, 8, 3, True)) * .5); p.lay('#8c9a52', ss(.3, .7, f) * ss(.12, .35, p.n(6, 27)) * (1 - ss(.5, .9, p.S)) * .55)
        for i, (x, y, w, d, a) in enumerate([(.38, -.52, .44, .20, .10), (-.16, -.44, .28, .15, -.06)]): p.rows(inbox(p.X + .01 * p.n(5, 2), p.Y, x, y, w, d, a, .02), 'earth', 'greenfield', a + pi / 2, .040, .2)
        p.lay('#c9a27c', p.near(curve([(.12, -.80), (.10, -.5), (.05, -.25), (-.05, -.08), (-.3, .02), (-.5, .0)]), .026, .03, .01) * .75); p.lay('#c9a27c', p.near(curve([(.05, -.25), (.3, -.14), (.55, -.05)]), .022, .03, .01) * .75)
    L.paint(paint, '#564d53', 1.35)
    for i, (x, y, w, d, h, a, up_, arc) in enumerate([(-.44, .22, .26, .17, .115, .08, .085, False), (-.10, .31, .30, .17, .125, 0, .10, True), (.28, .28, .25, .17, .115, -.06, .08, False), (-.62, -.03, .18, .15, .10, .22, 0, False), (.58, .10, .20, .16, .11, -.22, .075, False), (-.27, .03, .17, .14, .10, .05, 0, False), (.24, .045, .20, .14, .10, -.06, 0, True), (.52, -.17, .17, .14, .095, -.28, 0, False), (-.47, -.20, .17, .13, .095, .18, 0, False)]): lavahouse(m, x, y, L.z(x, y), w, d, h, a, i, up_, arc, i % 2 == 0)
    # a square tower, as every such village had
    x, y = .02, .47; z = L.z(.02, .40); m.box(x, y, z - .05, .135, .135, .40, 'basaltbig', 'ctry_slabs', k=.24, taper=.92); [m.box(x, y, z + q, .140 - .01 * i, .140 - .01 * i, .010, '#857c88') for i, q in enumerate((.12, .24))]; m.box(x, y, z + .35, .142, .142, .012, 'basalt', 'ctry_slabs', k=.2); crown(m, x, y, z + .362, .136, 'basalt', 3, .024, .016)
    for q in (.16, .275): m.box(x, y - .066, z + q, .024, .010, .040, '#17141a'); m.box(x, y - .069, z + q + .040, .040, .012, .009, '#9a909c')
    arbour(m, L, -.02, -.075, .24, .15, .095, .03, 1); arbour(m, L, .36, -.27, .19, .13, .090, -.2, 5); arbour(m, L, -.60, -.33, .16, .11, .085, .2, 9)
    for i in range(4): ridge(m, [(.19 + .062 * j + .012 * i, -.43 - .048 * i + .006 * j, L.z(.19 + .062 * j + .012 * i, -.43 - .048 * i + .006 * j)) for j in range(7 - i)], .040, .044, 'ctry_vinetop', i)
    for i, (x, y, q, t) in enumerate([(-.58, -.04, .09, '#6a2f5e'), (-.50, -.21, .085, 'goldthatch'), (.56, -.17, .085, '#8a3a4a'), (.64, .07, .05, 'goldthatch')]): m.box(x, y, L.z(x, y) + .114, .085, .060, .004, t, k=.1, turn=.2)
    for i, (x, y, a) in enumerate([(-.18, -.30, .4), (-.10, -.33, 2.6), (-.25, -.36, 1.2), (.10, -.235, 3.0)]): nanny(m, x, y, L.z(x, y), a, 1.35, i % 2 == 0, i in (1, 4))
    R_ = lambda X, Y, h: L.z(X, Y) + h; nanny(m, .30, .045, R_(.24, .045, .112), 2.8, 1.25, False); nanny(m, -.27, .04, R_(-.27, .03, .111), .6, 1.25, True); nanny(m, -.80, .02, L.z(-.80, .02), 1.0, 1.3, False); nanny(m, .82, -.05, L.z(.82, -.05), 2.4, 1.3, True)
    for i, (x, y, c, a, ps) in enumerate([(-.06, -.10, 0, .5, 'sit'), (.03, -.095, 1, -.4, 'sit'), (-.19, -.22, 4, .6, 'stand'), (.36, -.285, 2, .2, 'lift'), (.16, -.37, 5, 1.2, 'work'), (-.36, -.10, 3, .4, 'stand'), (.40, -.06, 0, -.9, 'lead')]): folk(m, x, y, L.z(x, y), c, .09, a, ps, pole=.115 if i == 2 else None)
    ass(m, .09, -.60, L.z(.09, -.60), 1.7, 1.2, 'silkgold'); folk(m, .10, -.50, L.z(.10, -.50), 1, .09, pi, 'lead'); [pot(m, x, y, L.z(x, y), .034, '#c9763f') for x, y in ((-.17, -.06), (-.145, -.085), (.18, -.10))]
    for i, (x, y) in enumerate(scatter(18, 6, (-.95, -.75, .95, .7), lambda x, y: math.hypot(x, y / .83) < .92 and (L.h(x, y) > .07 or y < -.55) and not (.05 < x < .62 and y < -.3) and abs(y - .2) + abs(x) * .2 > .2)): rocklump(m, x, y, L.z(x, y), .022 + .030 * rnd(i, 2), 'lava', i, .8)
    return done(m, 1024)
