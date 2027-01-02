"""The middle of the map: Dhiban with Mesha's stele, the Arnon crossing, Karak, Ataroth, Areopolis and Mephaat."""
from parts import *
from mathutils.bvhtree import BVHTree

# ---------- helpers ----------
class Model(Model):
    """the kit's Model, with each box, bar and spun piece unrolled as one sheet. The kit cuts them into thousands of scraps, and the empty rim round each scrap uses up most of the painted picture: unrolled, the same picture is two to three times as sharp, and courses of stone run on round the corners"""
    def put(s, pts, mat, uv, sheet=1): s.face(pts, mat, uv=uv, sheet=sheet)
    def box(s, x, y, z, w, d, h, mat, top=None, k=.5, turn=0, taper=1.0, bev=0):
        s.boxes = getattr(s, 'boxes', 0) + 1; h += .0004 * (s.boxes % 6)
        with s.at(x, y, z, turn):
            a, b = w / 2, d / 2; q, r = a * taper, b * taper; hh = h - bev; lo = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)]; hi = [(-q, -r, hh), (q, -r, hh), (q, r, hh), (-q, r, hh)]; U = [0, w, w + d, 2 * w + d, 2 * w + 2 * d]; u0 = rnd(s.boxes, 1) * 5; v0 = (s.M[-1] @ Vector((0, 0, 0))).z; big = w + d > .5; top = top or mat; up = hh + b - r
            c = lambda u, v: (u0 + u / k, (v0 + v) / k); far = lambda i: 2 if big and i > 1 else 1
            for i in range(4): j = (i + 1) % 4; s.put([lo[i], lo[j], hi[j], hi[i]], mat, [c(U[i], 0), c(U[i + 1], 0), c(U[i + 1], up), c(U[i], up)], far(i))
            if bev:
                t = [(-q + bev, -r + bev, h), (q - bev, -r + bev, h), (q - bev, r - bev, h), (-q + bev, r - bev, h)]; f = bev * 1.41
                for i in range(4): j = (i + 1) % 4; s.put([hi[i], hi[j], t[j], t[i]], top, [c(U[i], up), c(U[i + 1], up), c(U[i + 1] - bev, up + f), c(U[i] + bev, up + f)], far(i))
                s.put(t, top, [c(bev, up + f), c(w - bev, up + f), c(w - bev, up + f + d - 2 * bev), c(bev, up + f + d - 2 * bev)])
            else: s.put(hi, top, [c(0, up), c(w, up), c(w, up + 2 * r), c(0, up + 2 * r)])
    def lathe(s, *a, **k):
        n = len(s.f); super().lathe(*a, **k); s.sheet[n:] = [1] * (len(s.f) - n)
    def tube(s, path, r, mat, seg=6, k=.3, r1=None):
        n = len(s.f); super().tube(path, r, mat, seg, k, r1); P = [Vector(p) for p in path]; L = 0
        for i in range(len(P) - 1):
            e = (P[i + 1] - P[i]).length
            for a in range(seg): w = 2 * pi * r / seg; j = n + i * seg + a; s.uv[j] = [(a * w / k, L / k), ((a + 1) * w / k, L / k), ((a + 1) * w / k, (L + e) / k), (a * w / k, (L + e) / k)]; s.sheet[j] = 1
            L += e
    def slab(s, shape, holes, depth, mat, k=.5, back=None, face=None, jamb=None, edge=True):
        area = lambda p: sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))); shape = shape if area(shape) > 0 else shape[::-1]; holes = [h if area(h) < 0 else h[::-1] for h in holes]; every = [shape] + holes; flat_ = [p for q in every for p in q]; o = rnd(len(s.f), 2) * 3
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]):
            a = [flat_[i] for i in t]; a = a if area(a) > 0 else a[::-1]; s.put([(p[0], 0, p[1]) for p in a], face or mat, [(o + p[0] / k, p[1] / k) for p in a], 1)
            if edge: s.put([(p[0], depth, p[1]) for p in a[::-1]], mat, [(o + p[0] / k, p[1] / k) for p in a[::-1]], 2)
        for n, q in enumerate(every):
            if n == 0 and not edge: continue
            L = 0
            for i in range(len(q)):
                a, b = q[i], q[(i + 1) % len(q)]; e = math.hypot(b[0] - a[0], b[1] - a[1]); L += e
                if abs(a[1]) < 1e-6 and abs(b[1]) < 1e-6: continue
                s.put([(a[0], depth, a[1]), (b[0], depth, b[1]), (b[0], 0, b[1]), (a[0], 0, a[1])], (jamb or mat) if n else mat, [((L - e) / k, 0), (L / k, 0), (L / k, depth / k), ((L - e) / k, depth / k)], 3)
        if back:
            for q in holes:
                for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q]]): a = [q[i] for i in t]; a = a if area(a) > 0 else a[::-1]; s.face([(p[0], depth * .98, p[1]) for p in a], back, k=k)

Model.__module__ = 'parts'  # so that make.py does not take it for one of the map's models

def ground(m):
    """a function that gives the height of what has been built so far under a point"""
    t = BVHTree.FromPolygons(m.v, m.f)
    def g(x, y, up=.0):
        h = t.ray_cast(Vector((x, y, 9)), Vector((0, 0, -1))); return (h[0].z if h[0] else 0) + up
    return g

def done(m, size, k=1):
    """the last step: leave out every face that cannot be seen from anywhere above the ground, so that the picture is spent on what shows"""
    t = BVHTree.FromPolygons(m.v, m.f); D = [Vector((cos(a) * cos(e), sin(a) * cos(e), sin(e))) for e, n in ((.25, 12), (.6, 12), (1.0, 8), (1.5, 2)) for a in [(i + e) * 2 * pi / n for i in range(n)]]; keep_ = []
    for i, f in enumerate(m.f):
        P = [Vector(m.v[q]) for q in f]; c = sum(P, Vector()) / len(P); N = Vector()
        for a, b in zip(P, P[1:] + P[:1]): N += (a - c).cross(b - c)
        if N.length < 1e-12: continue
        N.normalize(); S = [c] + [p.lerp(c, .12) for p in P] + [(a + b).lerp(c, .16) / 2 if False else ((a + b) / 2).lerp(c, .12) for a, b in zip(P, P[1:] + P[:1])]
        for a, b in zip(P[1:], P[2:]):  # a big face may show only in the middle of it
            q = int(max((P[0] - a).length, (a - b).length, (b - P[0]).length) / .045)
            if q > 1: S += [P[0] * (u / q) + a * (v / q) + b * ((q - u - v) / q) for u in range(q) for v in range(q - u)]
        if any(t.ray_cast(p + N * o, d)[0] is None for o in (5e-4, 3e-3) for d in D if d.dot(N) > .02 for p in S): keep_.append(i)
    m.v = [(x * k, y * k, z * k) for x, y, z in m.v]; use = sorted({q for i in keep_ for q in m.f[i]}); new = {q: j for j, q in enumerate(use)}
    m.v = [m.v[q] for q in use]; m.uv, m.m, m.sheet = [m.uv[i] for i in keep_], [m.m[i] for i in keep_], [m.sheet[i] for i in keep_]; m.f = [[new[q] for q in m.f[i]] for i in keep_]
    return m, size

def ell(cx, cy, rx, ry, n=44, wob=.05, seed=0, freq=1.5):
    """an uneven oval, always bulging in the same places for the same seed, so that ovals inside each other agree"""
    o = []
    for i in range(n): a = i * 2 * pi / n; r = 1 + wob * 2 * fbm(cos(a) * freq, sin(a) * freq, 0, seed, 3); o.append((cx + cos(a) * rx * r, cy + sin(a) * ry * r))
    return o

def rings(m, R, mats, k=.4, top=None):
    """a hill from outlines [(points, height)...], from the ground inwards; mats: the surface between each two"""
    n = len(R[0][0]); V = 0
    for (A, za), (B, zb), mt in zip(R, R[1:], mats):
        L = 0; s = sum(math.hypot(B[i][0] - A[i][0], B[i][1] - A[i][1]) for i in range(n)) / n; s = math.hypot(s, zb - za)
        for i in range(n):
            j = (i + 1) % n; e = math.hypot(A[j][0] - A[i][0], A[j][1] - A[i][1]); f = [(*A[i], za), (*A[j], za), (*B[j], zb), (*B[i], zb)]
            if s > .07 and zb - za < s * .5: m.face(f, mt, k=k)
            else: m.face(f, mt, k=k, sheet=1 + i * 7 // n, uv=[(L / k, V / k), ((L + e) / k, V / k), ((L + e) / k, (V + s) / k), (L / k, (V + s) / k)])
            L += e
        V += s
    if top: flat(m, R[-1][0], R[-1][1], top)

def offset(P, d):
    """an outline (anticlockwise) moved outwards by d, or by d(i) at each corner"""
    n = len(P); o = []
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]; u, v = Vector((b[1] - a[1], a[0] - b[0])).normalized(), Vector((c[1] - b[1], b[0] - c[0])).normalized(); w = (u + v).normalized(); q = (d(i) if callable(d) else d) / max(.55, w.dot(u)); o.append((b[0] + w.x * q, b[1] + w.y * q))
    return o
def finer(P, step):
    """more points along an outline"""
    o = []
    for i in range(len(P)): a, b = P[i], P[(i + 1) % len(P)]; n = max(1, round(math.hypot(b[0] - a[0], b[1] - a[1]) / step)); o += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
    return o

def road(m, P, w, mat='paving', g=None, up=.007, step=.035, ragged=.18, seed=0, k=.3):
    """a way laid over the ground along points, its edges uneven and sloping into the soil"""
    g = g or ground(m); Q = []
    for a, b in zip(P, P[1:]): n = max(1, round(math.hypot(b[0] - a[0], b[1] - a[1]) / step)); Q += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    Q.append(P[-1]); rows = []; L = 0
    for i, p in enumerate(Q):
        a, b = Q[max(0, i - 1)], Q[min(len(Q) - 1, i + 1)]; t = Vector((b[0] - a[0], b[1] - a[1])).normalized(); nx, ny = t.y, -t.x; L += math.hypot(p[0] - Q[i - 1][0], p[1] - Q[i - 1][1]) if i else 0; r = []
        for s, o, dz in ((-1, .62, -.006), (-1, .5, up), (0, 0, up), (1, .5, up), (1, .62, -.006)):
            e = w * o * s * (1 + ragged * (rnd(i + (50 if s > 0 else 0), seed) - .5)); x, y = p[0] + nx * e, p[1] + ny * e; r.append((x, y, g(x, y) + dz))
        rows.append((r, L))
    for (A, la), (B, lb) in zip(rows, rows[1:]):
        for i in range(4): u = [-.62 * w, -.5 * w, 0, .5 * w, .62 * w]; m.face([A[i], A[i + 1], B[i + 1], B[i]], mat, uv=[(u[i] / k, la / k), (u[i + 1] / k, la / k), (u[i + 1] / k, lb / k), (u[i] / k, lb / k)])
    return Q

def hut(m, x, y, z, w, d, h, turn=0, wash='limewash', seed=0, up=None, shade=None, deep=.02, side=True, goods=True, foot='limefield', beam=True):
    """a flat-roofed village house with few faces: stone foot, plaster, a low wall round the roof, beam ends, a dark door under a timber lintel, things drying on the roof"""
    up = rnd(seed, 3) > .55 if up is None else up; q = 1 if seed % 2 else -1
    with m.at(x, y, z, turn):
        m.box(0, 0, -deep, w, d, h + deep, wash, 'roofclay', k=.3); m.box(0, 0, -deep, w * 1.05, d * 1.05, deep + .020, foot, k=.22, taper=.985); a, b, t = w / 2, d / 2, .013
        for s in (-1, 1): m.box(0, s * (b - t / 2 + .002), h - .004, w + .006, t, .020 + .002 * (s > 0), wash, k=.2); m.box(s * (a - t / 2 + .002), 0, h - .004, t, d - t * 1.9, .0188, wash, k=.2)
        m.box(-q * w * .22, -b - .002, 0, .034, .010, .058, DARK, k=.1); m.box(-q * w * .22, -b - .004, .056, .052, .016, .008, 'cedar', k=.1)
        m.box(q * w * .22, -b - .001, h * .52, .020, .006, .024, DARK, k=.1)
        if beam: [m.box(-w * .40 + w * .8 * i / 4, -b - .006, h - .020, .009, .018, .009, 'cedar', k=.1) for i in range(5)]
        if side and seed % 3: m.box(-a - .001, d * .1, h * .52, .006, .020, .024, DARK, k=.1); m.box(a + .001, -d * .1, h * .52, .006, .020, .024, DARK, k=.1)
        if up: m.box(q * w * .17, d * .16, h - .002, w * .52, d * .54, .066, wash, 'roofclay', k=.2, taper=.98); m.box(q * w * .17, d * .16 - d * .27, h, .024, .006, .044, DARK, k=.1); m.box(q * w * .17, d * .16, h + .0635, w * .55, d * .57, .010, wash, 'roofclay', k=.2)
        if shade:
            A, B, Y, X = w * .25, d * .30, -d * .05, -q * w * .2; [m.box(X + p * A * .9, Y + r * B * .9, h, .006, .006, .052, 'cedar', k=.1) for p in (-1, 1) for r in (-1, 1)]; f = lambda u, v: (X - A + 2 * A * u, Y - B + 2 * B * v, h + .056 - .010 * sin(pi * u) + .006 * v); m.mesh(f, 4, 2, shade, k=.19)
        elif goods: m.box(-q * w * .2, -d * .06, h + .001, w * .28, d * .42, .004, ['madder', 'saffron', 'indigo', '#b5532c', 'linen'][seed % 5], k=.14)

def steps(m, x, y, z, w, n, run, rise, turn=0, mat='dressed'):
    """a flight going up away from the viewer (+y), its foot at y"""
    with m.at(x, y, z, turn): [m.box(0, run * (i + .5), -.01, w * (1 - .0015 * i), run, rise * (i + 1) + .01, mat, k=.25) for i in range(n)]

def crop(m, x, y, w, d, mat='wheat', h=.05, turn=0, g=None, seed=0, rows=6, nu=12, k=.13):
    """standing corn: close rows of pointed, leaning clumps, no two alike, over a ragged mat of stalks"""
    g = g or (lambda x, y: 0); c, s = cos(turn), sin(turn); rows = round(rows * 1.5); rd = d / rows
    def pt(X, Y, z): return (x + X * c - Y * s, y + X * s + Y * c, g(x + X * c - Y * s, y + X * s + Y * c) + z)
    for i in range(rows):
        a, b = -w / 2 - .03 * w * rnd(i, seed), w / 2 + .03 * w * rnd(i, seed + 5); y0 = -d / 2 + rd * (i + .5); n = nu * 2; lo, hi, top = [], [], []
        for t in range(n + 1):
            X = a + (b - a) * t / n; q = rnd(t + i * 37, seed); up = t % 2; lo.append(pt(X, y0 - rd * (.62 + .16 * up), -.008)); hi.append(pt(X, y0 + rd * (.62 + .16 * up), -.008)); top.append(pt(X + (q - .5) * .4 * (b - a) / n, y0 + (rnd(t, i + seed) - .5) * rd * .5, h * (.84 + .30 * q if up else .60 + .2 * q) * (.8 if t in (0, n) else 1)))
        for t in range(n): m.face([lo[t], lo[t + 1], top[t + 1], top[t]], mat, k=k); i == rows - 1 and m.face([top[t], top[t + 1], hi[t + 1], hi[t]], mat, k=k); i < rows - 1 and m.face([top[t], top[t + 1], hi[t + 1], hi[t]], mat, k=k)
        m.face([hi[0], lo[0], top[0]], mat, k=k); m.face([lo[n], hi[n], top[n]], mat, k=k)

def sheaf(m, x, y, z, h=.045, turn=0):
    """a bound sheaf standing on its end"""
    m.lathe(x, y, z - .003, [(h * .40, 0), (h * .25, h * .52), (h * .25, h * .60), (h * .42, h * .98), (h * .26, h * 1.16), (0, h * 1.34)], 9, 'wheat', k=.08, plan=lambda a: 1 + .16 * sin(a * 4 + turn)); m.ring(x, y, z + h * .50, h * .24, h * .05, h * .10, 8, '#8a5a2e', .1)

def vine(m, x, y, w, d, rows=5, n=6, turn=0, g=None, r=.022, mat='vine'):
    """a vineyard: bushy rows on bare earth"""
    g = g or (lambda x, y: 0); c, s = cos(turn), sin(turn)
    for i in range(rows):
        for j in range(n): X, Y = -w / 2 + w * (j + .5) / n + .012 * (rnd(j, i) - .5), -d / 2 + d * (i + .5) / rows; X, Y = x + X * c - Y * s, y + X * s + Y * c; m.bush(X, Y, g(X, Y), r * (.85 + .3 * rnd(i, j + 7)), mat, i * 7 + j, seg=5, sq=1.0)

def stonewall(m, P, g=None, h=.026, t=.018, mat='limefield'):
    """a low field wall of gathered stones along points"""
    g = g or (lambda x, y: 0)
    for i, (a, b) in enumerate(zip(P, P[1:])): L = math.hypot(b[0] - a[0], b[1] - a[1]); x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; m.box(x, y, g(x, y) - .008, L + t * .8, t, h * (1 + .25 * rnd(i, 4)) + .008, mat, k=.17, turn=math.atan2(b[1] - a[1], b[0] - a[0]), taper=.9)

def teeth(m, x0, x1, y, z, n, w, h, d, mat, k=.3):
    """the stepped battlements of the Iron Age towns, one piece each"""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; a = w / 2
        with m.at(x, y - d / 2, z): m.slab([(-a, -.003), (a, -.003), (a, h * .5), (a * .5, h * .5), (a * .5, h), (-a * .5, h), (-a * .5, h * .5), (-a, h * .5)], [], d, mat, k=k)

def keep(m, x, y, w, h, d=None, z=0, turn=0, mat='lime', step=.045, mh=.036, slits=1, batter=1.12, talus=.3, band=None, rows=(.5,)):
    """a square tower of the Iron Age: sloping foot, slit windows, a jutting head with stepped battlements"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * batter, d * batter, h * talus, mat, k=.42, taper=1 / batter); m.box(0, 0, h * talus - .002, w, d, h * (1 - talus), mat, 'paving', k=.42, taper=.97); W, D = w * 1.06, d * 1.06
        m.box(0, 0, h - .030, W, D, .030, band or 'dressed', 'paving', k=.25)
        for i in range(4):
            a, b = (W, D) if i % 2 == 0 else (D, W)
            with m.at(0, 0, 0, i * pi / 2):
                n = max(2, round(a / step)); teeth(m, -a / 2, a / 2, -b / 2 + .008, h, n, a / n * .74, mh, .016, mat)
                if slits and i != 2: [m.box(p * a * .22, -b * .466, h * f, .013, .010, .034, DARK, k=.1) for p in ((-1, 1) if a > .12 else (0,)) for f in rows]

def rampart(m, x0, y0, x1, y1, h, t=.05, mat='lime', z=0, step=.05, mh=.026, foot=True):
    """a stretch of Iron Age town wall, outside on the right-hand side going from the first point to the second"""
    L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / step))
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        m.box(0, 0, 0, L + t * .3, t, h, mat, 'paving', k=.42); a = t / 2
        if foot: m.face([(-L / 2, -a * 1.9, 0), (L / 2, -a * 1.9, 0), (L / 2, -a - .001, h * .45), (-L / 2, -a - .001, h * .45)], mat, k=.42)
        [m.box(-L / 2 + L * (i + .5) / n, -a + .008, h - .002, L / n * .64, .016, mh, mat, k=.42) for i in range(n)]

def cart(m, x, y, z, turn=0, k=1, load='jars'):
    """a two-wheeled ox cart with solid wheels"""
    with m.at(x, y, z, turn, k):
        m.box(0, 0, .034, .11, .062, .010, 'cedarpale', k=.12); [m.box(0, s * .030, .042, .11, .006, .024, 'cedar', k=.12) for s in (-1, 1)]; m.box(-.053, 0, .042, .006, .06, .022, 'cedar', k=.12)
        for s in (-1, 1):
            with m.at(0, s * .040, .030, 0, 1, pi / 2): m.lathe(0, 0, -.006, [(0, 0), (.030, 0), (.030, .012), (0, .012)][::1], 12, 'cedarpale', k=.07); m.lathe(0, 0, -.010, [(0, 0), (.007, 0), (.007, .020), (0, .020)], 6, 'cedar', k=.07)
        m.tube([(.05, 0, .038), (.155, 0, .052)], .0045, 'cedar', 5)
        if load == 'jars': [jar(m, -.030 + .030 * i, (-1) ** i * .010, .044, .046) for i in range(3)]
        else: [m.bush(-.034 + .034 * i, 0, .044, .026, 'wheat', i, seg=7) for i in range(3)]

def well(m, x, y, z, r=.045, h=.034, mat='limesmall', water='pool'):
    """the round stone mouth of a cistern, with water standing in it"""
    m.lathe(x, y, z - .01, [(r * 1.12, 0), (r, h + .01), (r * .68, h + .01), (r * .66, h * .35)], 14, mat, k=.15); m.water([(x + cos(i * pi / 6) * r * .70, y + sin(i * pi / 6) * r * .70) for i in range(12)], z + h * .55, water)

def onoval(cx, cy, rx, ry, deg):
    """a place on an oval and the turn that makes a house there look outwards (softened, so that fronts still face the viewer)"""
    a = math.radians(deg); nx, ny = cos(a) / rx, sin(a) / ry; t = math.atan2(ny, nx) + pi / 2; t = (t + pi) % (2 * pi) - pi; return cx + cos(a) * rx, cy + sin(a) * ry, t

def tree(m, x, y, z, h, seed=0, mat='olive', n=6):
    """a light olive or fig: forked trunk and a few clouds of leaves"""
    m.tube([(x, y, z - .01), (x - h * .03, y, z + h * .45)], h * .06, 'cedarpale', 5, r1=h * .035)
    for i in range(n): a = i * 2.4 + seed; q = h * .24 * (i / n) ** .5; m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.66 - .30 * i / n), h * (.20 + .05 * rnd(i, seed)), mat, seed + i, seg=6, sq=.8)

def hanging(m, x, y, z, w, h, mat='madder', turn=0):
    """a long cloth let down over a wall front"""
    with m.at(x, y, z, turn): m.box(0, 0, h - .004, w * 1.16, .012, .010, 'cedar', k=.1); m.face([(-w / 2, -.005, .012), (0, -.005, 0), (w / 2, -.005, .012), (w / 2, -.004, h), (-w / 2, -.004, h)], mat, k=w * 1.0)

def cliff(m, P, h, z=0, beds=4, out=.14, mat='gorge', bench='sand', top='roofclay', seed=0, k=.5, rough=.022, soft=.42, step=.07, pw=1.2, only=None, jag=0):
    """a rock with a level top: hard beds standing upright, soft ones sloping back between them, the same bed at the same height all round. P: the edge of the top, anticlockwise. Gives back the height of the top"""
    P = finer(P, step); n = len(P); R = []; of = lambda j: out * (1 - j / beds) ** pw
    def row(d, zz, j, w): Q = offset(P, lambda i: d + w * rough * (fbm(P[i][0] * 5, P[i][1] * 5, j * .7, seed, 3) * 2 + .3) + w * jag * (rnd(i // 2 + 17 * round(j), seed) - .3)); R.append((Q if w or d else P, zz))
    for j in range(beds):
        zj = z + h * j / beds; dz = h / beds; row(of(j), zj - (.014 if j == 0 else 0), j, 1); row(of(j + 1) + .007, zj + dz * soft, j + 1, 1 if j < beds - 1 else .35)
    R.append((P, z + h)); L = [0]
    for i in range(n): L.append(L[-1] + math.hypot(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]))
    for q, ((A, za), (B, zb)) in enumerate(zip(R, R[1:])):
        b = bench[q // 2 % len(bench)] if isinstance(bench, (list, tuple)) else bench
        for i in range(n):
            j = (i + 1) % n
            if only and not only(P[i]): continue
            m.face([(*A[i], za), (*A[j], za), (*B[j], zb), (*B[i], zb)], mat if q % 2 or not b else b, k=k, sheet=1 + i * 6 // n + 6 * (q % 2 == 0 and bool(b)), uv=[(L[i] / k, za / k), (L[i + 1] / k, za / k), (L[i + 1] / k, zb / k + (.1 if q % 2 == 0 else 0)), (L[i] / k, zb / k + (.1 if q % 2 == 0 else 0))])
    flat(m, P, z + h, top); return z + h

def vault(m, x, y, z, L, w, h, turn=0, mat='roofclay', wall='limerough', seg=7, door=True):
    """a long hall with a rounded stone roof, running along x, an arched opening in each end and a row of light holes"""
    with m.at(x, y, z, turn):
        r = w / 2; pr = [(-r, 0), (-r, h)] + [(-r * cos(pi * i / seg), h + r * .72 * sin(pi * i / seg)) for i in range(1, seg)] + [(r, h), (r, 0)]
        for (y0, z0), (y1, z1) in zip(pr, pr[1:]): m.face([(-L / 2, y0, z0), (L / 2, y0, z0), (L / 2, y1, z1), (-L / 2, y1, z1)][::1], wall if z1 <= h + 1e-6 and z0 <= h + 1e-6 else mat, k=.3)
        for s in (-1, 1):
            f = [(s * L / 2, p, q) for p, q in pr]; m.face(f if s < 0 else f[::-1], wall, k=.3)
            if door: o = [(s * (L / 2 + .002), p, q) for p, q in rarch(w * .5, h * .7, 6)]; m.face(o if s < 0 else o[::-1], DARK, k=.1)
        for i in range(max(2, int(L / .11))): m.box(-L / 2 + L * (i + .5) / max(2, int(L / .11)), 0, h + r * .70, .016, .016, .007, DARK, k=.1)

# ---------- Dhiban ----------
def stele(m, x, y, z, h=.26, turn=0):
    """Mesha's black stone: a tall slab with a round head and a raised rim, its lines of writing worn to marks"""
    w = h * .58; a = w / 2; t = h * .17
    with m.at(x, y, z, turn):
        for i, (W, D, H) in enumerate(((.31, .20, .022), (.25, .150, .044), (.195, .105, .062))): m.box(0, 0, -.015, W, D, H + .015, 'dressed', k=.3, bev=.004)
        with m.at(0, -t / 2, .060):
            head = lambda r, b, n=12: [(-r, b), (r, b)] + [(r * cos(pi * i / n), h - a + r * sin(pi * i / n)) for i in range(n + 1)]; r = a * .84
            m.slab(head(a, 0), [head(r, h * .07)], .010, 'basaltsmooth', k=.3, edge=True)
            with m.at(0, .008, 0): m.slab(head(a * .995, 0), [], t - .008, 'basaltsmooth', k=.3)
            for j in range(11):
                zz = h * .13 + j * h * .068; lim = r * .90 if zz < h - a else .88 * math.sqrt(max(0, r * r - (zz + .004 - h + a) ** 2)); X = -lim
                while X < lim - .008:
                    L = .010 + .026 * rnd(int(X * 999), j); L = min(L, lim - X)
                    if rnd(int(X * 777), j + 3) > .22 + .5 * (abs(X - .02) < .03 and j in (2, 3)) and L > .006: m.face([(X, .0066, zz), (X + L, .0066, zz), (X + L, .0066, zz + h * .016), (X, .0066, zz + h * .016)], '#5b5a60', k=.1)
                    X += L + .005

def dhiban():
    """Mesha's walled town on its terraced hill, about 840 BC, the king's house and tower at the top, and his black stele before the gate"""
    m = Model('dhiban'); e = lambda cy, rx, ry, w=.05: ell(0, cy, rx, ry, 46, w, 3)
    G = [(e(-.05, 1.01, .80, .09), -.012), (e(-.05, .95, .75, .07), .014), (e(.10, .90, .605), .026), (e(.10, .893, .598), .058), (e(.13, .835, .55), .070), (e(.14, .78, .52), .078)]
    rings(m, G, ['stubble', 'stubble', 'limefield', 'spring', 'limefield'], k=.27); z1, z2, z3, z4 = .092, .180, .272, .375
    rings(m, [(e(.14, .78, .52), .078), (e(.14, .775, .515), z1), (e(.21, .626, .406), z1), (e(.21, .620, .40), z2), (e(.265, .476, .296), z2), (e(.265, .47, .29), z3), (e(.335, .346, .196), z3), (e(.335, .34, .19), z4)], ['roofclay', 'roofclay', 'limerough', 'roofclay', 'limerough', 'roofclay', 'lime'], top='paving')
    g = ground(m); road(m, [(.49, -.725), (.36, -.700), (.21, -.655), (.10, -.59), (.06, -.50), (.06, -.36)], .11, 'paving', g); road(m, [(.06, -.36), (.03, -.24), (-.02, -.20)], .07, 'paving', g)
    # the wall, its towers and the gate
    W = e(.14, .775, .515); ix = [0, 4, 8, 12, 16, 19, 23, 27, 30, 33, 37, 40, 43]; C = [W[i] for i in ix]; gx = .06; gy = -.385
    for i in range(len(C)):
        a, b = C[i], C[(i + 1) % len(C)]
        if i == 9: rampart(m, *a, gx - .12, gy, .105, z=.072); rampart(m, gx + .12, gy, *b, .105, z=.072); continue
        rampart(m, *a, *b, .105 if a[1] < .35 else .12, z=.072, foot=a[1] < .3)
    for i, c in enumerate(C):
        if i in (2, 4): continue
        t = math.atan2(c[1] - .14, c[0] * .6) + pi / 2; keep(m, c[0], c[1], .096, .185 if c[1] < .2 else .21, z=.066, turn=t, rows=(.55,))
    for q in (-1, 1): keep(m, gx + q * .098, gy - .012, .102, .245, .13, z=.058, rows=(.45, .68)); hanging(m, gx + q * .098, gy - .012 - .066, .125, .036, .105, 'madder')
    m.box(gx, gy + .012, .06, .10, .10, .175, 'lime', 'paving', k=.3); m.box(gx, gy - .039, .066, .066, .012, .092, 'cedar', k=.10); m.box(gx, gy - .046, .066, .006, .008, .090, DARK, k=.1); [m.box(gx + q * .037, gy - .042, .060, .012, .018, .098, 'dressed', k=.1) for q in (-1, 1)]; m.box(gx, gy - .044, .157, .096, .024, .015, 'cedarpale', k=.1); teeth(m, gx - .045, gx + .045, gy - .032, .234, 2, .034, .034, .016, 'lime')
    # houses, packed up the slope
    wash = ['limewash', 'dressed', 'mudwash', 'limewash', 'dressed', 'limesmall', 'mudwash']; sh = [None, 'madder', None, None, 'indigo', None, 'saffron', None]; n = 0
    for (cy, rx, ry, z), A in (((.175, .695, .452, z1), (186, 205, 223, 239, 255, 287, 302, 318, 336, 355, 14, 166)), ((.237, .548, .345, z2), (188, 210, 231, 250, 288, 309, 331, 353)), ((.297, .410, .238, z3), (196, 226, 252, 292, 318, 346))):
        for d in A:
            x, y, t = onoval(0, cy, rx, ry, d + 2); w, dd, h = .125 + .03 * rnd(n, 1), .105 + .02 * rnd(n, 2), .078 + .026 * rnd(n, 4); hut(m, x, y, z, w, dd, h, t * .55, wash[n % 7], n, shade=sh[n % 8]); n += 1
    # the king's house on the top terrace
    for q in (-1, 1): rampart(m, *((-.30, .215) if q < 0 else (.07, .155)), *((-.07, .155) if q < 0 else (.30, .215)), .035, .022, z=z4 - .004, step=.042, mh=.020, foot=False)
    steps(m, 0, .060, z3, .10, 7, .0145, .0148)
    px, py = .055, .355; m.box(px, py, z4 - .01, .40, .17, .16, 'limebig', 'roofclay', k=.34); m.box(px, py, z4 + .146, .42, .19, .016, 'dressed', 'roofclay', k=.3)
    for q in (-1, 1): teeth(m, px - .205, px + .205, py + q * .087, z4 + .160, 9, .032, .026, .014, 'limebig'); [m.box(px + q * .202, py - .07 + .07 * i, z4 + .160, .014, .034, .024, 'limebig', k=.3) for i in range(3)]
    m.box(px - .06, py + .02, z4 + .158, .20, .11, .085, 'limewash', 'roofclay', k=.3); m.box(px - .06, py + .02, z4 + .240, .22, .13, .012, 'dressed', 'roofclay', k=.3); windows(m, px - .15, px + .03, py - .036, z4 + .182, 3, .022, .034)
    m.box(px, py - .0855, z4, .17, .008, .112, DARK, k=.1); [column(m, px + q * .058, py - .108, z4 - .004, .118, .0125, 'dressed', 'scroll', False, 10) for q in (-1, 1)]; [m.box(px + q * .096, py - .098, z4 - .004, .026, .040, .118, 'limebig', k=.3) for q in (-1, 1)]; m.box(px, py - .104, z4 + .112, .225, .052, .022, 'cedarpale', 'roofclay', k=.14); [hanging(m, px + q * .150, py - .086, z4 + .035, .042, .095, 'madder') for q in (-1, 1)]
    keep(m, -.215, .375, .125, .335, z=z4 - .01, rows=(.42, .68), mh=.042, step=.044)
    # the store pool in the midst of the town, cisterns, and people in the lanes
    well(m, .175, .025, z3, .036, .022); well(m, -.30, -.12, z2, .03, .020); well(m, .40, -.05, z2, .03, .020); person(m, .13, .005, z3, 1, turn=.5, hold='basket'); person(m, .02, .03, z3, 0, turn=.2); person(m, -.04, -.14, z2, 2, turn=-.3); person(m, .175, .205, z4, 3, turn=.1, hold='spear'); person(m, -.10, .205, z4, 0, turn=0, hold='spear')
    # before the gate
    stele(m, -.235, -.585, g(-.235, -.585), .235); person(m, -.065, -.60, g(-.065, -.60), 3, turn=-2.0); person(m, -.095, -.655, g(-.095, -.655), 2, turn=-2.3); person(m, -.41, -.60, g(-.41, -.60), 0, turn=1.9, hold='staff')
    for q in (-1, 1): person(m, gx + q * .062, gy - .105, g(gx + q * .062, gy - .105), 0, hold='spear')
    cart(m, .370, -.703, g(.370, -.703, .006), 2.80, 1.05); ox(m, .235, -.663, g(.235, -.663, .006), 2.80, 1.1); person(m, .20, -.735, g(.20, -.735), 4, turn=-1.9, hold='staff')
    X, Y = .29, -.525; well(m, X, Y, g(X, Y), .050, .036); person(m, X - .068, Y + .01, g(X - .068, Y), 1, turn=1.4, hold='basket'); [jar(m, x, y, g(x, y), q) for x, y, q in ((X - .03, Y - .065, .05), (X + .015, Y - .07, .042))]; beast(m, X + .005, Y + .085, g(X, Y + .085), .15, 1.05, load='#a8322a')
    crop(m, -.655, -.470, .32, .18, 'wheat', .058, -.30, g, 2); stonewall(m, [(-.86, -.43), (-.845, -.535), (-.70, -.60)], g); stonewall(m, [(-.53, -.63), (-.455, -.60), (-.44, -.49)], g); person(m, -.515, -.69, g(-.515, -.69), 1, turn=2.6); [sheaf(m, x, y, g(x, y), .05) for x, y in ((-.57, -.655), (-.63, -.635), (-.61, -.69))]
    vine(m, .60, -.49, .32, .20, 4, 6, .28, g); stonewall(m, [(.40, -.47), (.43, -.645), (.56, -.63), (.69, -.585), (.79, -.53), (.82, -.43)], g)
    for i, (x, y, h) in enumerate(((-.90, .02, .15), (-.93, .17, .13), (.90, -.10, .14), (.925, .10, .15), (-.84, -.20, .13))): tree(m, x, y, g(x, y), h, i)
    return done(m, 1536)

# ---------- the Arnon ----------
def curve(P, n):
    """a smooth line through points of any number of parts"""
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * q + (r_ - p) * t + (2 * p - 5 * q + 4 * r_ - u) * t * t + (3 * q - p - 3 * r_ + u) * t ** 3) for p, q, r_, u in zip(a, b, c, d)))
    return o + [P[-1]]
def oleander(m, x, y, z, r, seed=0):
    """a round leafy bush of the wadis, covered in pink"""
    for i in range(3): a = seed + i * 2.1; m.bush(x + cos(a) * r * .5, y + sin(a) * r * .45, z + r * .1 * i, r * (.78 - .08 * i), 'vine' if i else 'oak', seed + i, seg=7, sq=1.0, k=.14)
    for i in range(11): a = seed + i * 2.4; q = r * .98 * ((i + .6) / 11) ** .5; m.bush(x + cos(a) * q, y + sin(a) * q * .9, z + r * (1.50 - .95 * (q / r) ** 2), r * .20, ['#e58aa0', '#d8607f', '#f2b3c0'][i % 3], i, seg=5, sq=.8)
def milestone(m, x, y, z, h=.16, r=.026, turn=0, lean=0, tilt=0):
    """a round Roman road stone on its square foot, with a worn panel"""
    with m.at(x, y, z, turn, 1, tilt, lean): m.box(0, 0, -.01, r * 2.9, r * 2.9, .030, 'limerough', k=.2, bev=.004); m.lathe(0, 0, .018, [(r * 1.08, 0), (r, h * .12), (r * .92, h * .94), (r * .80, h), (0, h * 1.015)], 14, 'dressed', k=.2); [m.box(0, -r * .97, h * (.62 + .055 * i) + .004, r * (.9 - .25 * (i % 2)), .006, .0045, '#a8916a', k=.2) for i in range(4)]; m.lathe(0, 0, .018, [(r * 1.00, h * .50), (r * 1.005, h * .52), (r * .97, h * .80), (r * .955, h * .82)], 5, 'limewash', k=.2, a0=-2.2, a1=-.94)

def arnon():
    """the King's Highway crossing the Arnon: a Roman bridge of three arches, milestones, an older watchtower on its rock, and a pack train going over"""
    m = Model('arnon'); e = lambda rx, ry, w=.10, y=0: ell(0, y, rx, ry, 44, w, 8); rings(m, [(e(.98, .68), -.012), (e(.91, .62), .012), (e(.80, .54), .018)], ['sand', 'sand'], top='sand')
    C = curve([(.27, .71, .02), (.23, .65, .11), (.15, .52, .17), (.06, .30, .24), (0, .06, .285), (-.01, -.14, .285), (-.05, -.34, .27), (-.11, -.52, .22), (-.16, -.64, .13), (-.18, -.71, .02)], 4)
    edge = lambda f, s0: [(x + s0 * w * f * (1 + .22 * noise3(y * 5, s0 * 3 + f)), y) for x, y, w in C]
    m.water(edge(1, -1) + edge(1, 1)[::-1], .024, 'springwater')
    # the two banks of bedded rock
    R = dict(rough=.034, step=.05, bench=('sand', None, None, None), top='sand')
    cliff(m, [(-.86, -.20), (-.64, -.27), (-.50, -.20), (-.46, -.06), (-.46, .12), (-.42, .30), (-.36, .46), (-.52, .54), (-.80, .48), (-.92, .20)], .185, beds=4, out=.10, seed=1, **R)
    cliff(m, [(.46, -.12), (.56, -.25), (.80, -.22), (.92, -.04), (.90, .25), (.72, .46), (.52, .46), (.44, .30), (.46, .12)], .185, beds=4, out=.10, seed=4, **R)
    cliff(m, [(-.79, .22), (-.60, .17), (-.47, .25), (-.44, .40), (-.57, .48), (-.77, .43)], .13, z=.183, beds=3, out=.055, bench=None, seed=2, step=.05, rough=.028, top='sand')
    cliff(m, [(.56, .25), (.70, .20), (.84, .22), (.86, .30), (.74, .42), (.56, .42), (.50, .34)], .17, z=.183, beds=3, out=.05, bench=None, seed=6, step=.05, rough=.030, top='sand'); cliff(m, [(.62, .31), (.74, .27), (.80, .32), (.72, .39), (.62, .385)], .09, z=.352, beds=2, out=.03, bench=None, seed=7, step=.05, rough=.03, top='sand')
    # the bridge
    X = .58; sl = .20; top = lambda x: .322 - abs(x) * sl; D = .172; arches = [(0, .28, .096), (-.264, .186, .084), (.264, .186, .084)]
    with m.at(0, -D / 2, 0): m.slab([(-X, 0), (X, 0), (X, top(X)), (0, top(0)), (-X, top(X))], [rarch(w, s, 12, 0, x) for x, w, s in arches], D, 'limebig', k=.34)
    for s in (-1, 1): m.face([(0, -D / 2, top(0) + .002), (s * X, -D / 2, top(X) + .002), (s * X, D / 2, top(X) + .002), (0, D / 2, top(0) + .002)][::s], 'paving', k=.26)
    for s in (-1, 1):
        with m.at(0, s * (D / 2 - .006) - .011, 0): m.slab([(-X, top(X) - .012), (0, top(0) - .012), (X, top(X) - .012), (X, top(X) + .026), (0, top(0) + .026), (-X, top(X) + .026)], [], .022, 'dressed', k=.3)
    for x, w, s in arches:
        r0, r1, n = w / 2, w / 2 + .026, 13 if w > .2 else 11
        for q in (-1, 1):
            for i in range(n):
                a, b = pi * i / n, pi * (i + 1) / n; g0 = .03 / n; P = [(r0, a + g0), (r1, a + g0), (r1, b - g0), (r0, b - g0)]; yy = q * (D / 2 + .007); f = [(x - t * cos(u), yy, s + t * sin(u)) for t, u in P]; mt = 'dressed' if i % 2 else 'limewash'; m.face(f[::-1] if q < 0 else f, mt, k=.2); bk = [(p[0], q * D / 2, p[2]) for p in f]
                for u in range(4): v = (u + 1) % 4; fc = [f[v], f[u], bk[u], bk[v]]; m.face(fc[::-1] if q < 0 else fc, mt, k=.2)
    for x in (-.155, .155):
        for q in (-1, 1):
            P = [(x - .034, q * D / 2), (x, q * (D / 2 + .066)), (x + .034, q * D / 2)]; m.prism(P, 0, .112, 'limebig', k=.3); t = (x, q * D / 2, .165); ps = [(*p, .112) for p in P]; fs = [[ps[0], ps[1], t], [ps[1], ps[2], t]]; [m.face(f if q < 0 else f[::-1], 'dressed', k=.3) for f in fs]
            m.water([(x - .050, q * D / 2), (x - .03, q * (D / 2 + .055)), (x, q * (D / 2 + .082)), (x + .03, q * (D / 2 + .055)), (x + .050, q * D / 2)], .0285, 'foam')
    g = ground(m); road(m, [(-.96, .03), (-.80, .00), (-.66, -.01), (-.54, 0)], .15, 'paving', g); road(m, [(.54, 0), (.68, .01), (.82, .06), (.96, .09)], .15, 'paving', g)
    # the watchtower, older than the road
    keep(m, -.615, .335, .17, .36, z=.311, mat='limerough', rows=(.45, .70), turn=.06, step=.055, mh=.044); m.box(-.605, .335 - .092, .311, .040, .014, .070, DARK, k=.1); m.box(-.605, .335 - .096, .379, .064, .020, .011, 'cedar', k=.1); person(m, -.615, .30, .311 + .362, 0, hold='spear'); rampart(m, -.745, .255, -.685, .232, .05, .03, 'limerough', .311, foot=False)
    # the road stones
    for x, y, h, l, t in ((.545, -.165, .175, 0, 0), (.625, -.175, .150, .06, .02), (.705, -.145, .165, -.03, .05)): milestone(m, x, y, g(x, y), h, .028, .1, l, t)
    # the pack train, going east
    up = lambda x: top(x) + .003; a = math.atan(sl)
    for x, f in ((.055, lambda: camel(m, 0, 0, 0, load='madder')), (-.245, lambda: camel(m, 0, 0, 0, load='indigo', c='#b98a55')), (.300, lambda: beast(m, 0, 0, 0, 0, 1.25, load='#e0a030'))):
        with m.at(x, .004, up(x), 0, 1, 0, a if x > .1 else -a if x < -.1 else .02): f()
    person(m, .41, -.02, up(.41), 2, turn=1.5, hold='staff'); person(m, -.105, -.056, up(-.105), 0, turn=1.4, h=.082); person(m, -.44, .01, up(-.44), 1, turn=1.5, hold='staff')
    # oleanders, reeds and boulders by the water
    for i, (x, y, q) in enumerate(((-.37, -.35, .060), (-.43, -.43, .045), (.31, -.38, .060), (.385, -.335, .045), (.31, .44, .058), (-.17, .42, .050), (.25, -.50, .040))): oleander(m, x, y, g(x, y), q, i)
    for i, (x, y, q) in enumerate(((-.335, -.50, .030), (-.30, -.555, .04), (.33, .36, .035), (-.24, .33, .03))): [m.tube([(x + .016 * cos(t * 2.4) * t ** .5, y + .016 * sin(t * 2.4) * t ** .5, g(x, y) - .005), (x + .03 * cos(t * 2.4) * t ** .5, y + .03 * sin(t * 2.4) * t ** .5, g(x, y) + .075 - .006 * t)], .0045, 'reed', 4, r1=.0015) for t in range(8)]
    for i, (x, y, q) in enumerate(((.13, -.56, .035), (.20, -.59, .022), (-.36, -.60, .030), (-.12, -.36, .024), (.12, -.27, .018), (.44, -.50, .034), (.50, -.47, .022), (-.58, -.45, .036), (-.66, -.41, .022), (.17, .22, .026), (-.05, -.55, .02))): boulder(m, x, y, max(.02, g(x, y)) - .004, q, 'chalk' if i % 3 else 'gorge', i)
    person(m, .39, -.43, g(.39, -.43), 3, turn=-1.2); jar(m, .335, -.455, g(.335, -.455), .045)
    for i in range(3): x, y = .66 + .09 * (i - 1), -.38 + .035 * (i % 2); beast(m, x, y, g(x, y), 2.9 + .4 * i, .8, '#3a302a' if i % 2 else '#efe6d2', '#3a302a', horns='goat', neck=.6)
    return done(m, 1024, .80)

# ---------- Karak ----------
def mtower(m, x, y, w, h, d=None, z=0, turn=0, mat='limesmall', head=None, tooth='plain', n=None, slits=((.35, .62)), batter=1.10, k=.36):
    """a square castle tower with a sloping foot, arrow slits and plain or round-headed battlements"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * batter, d * batter, h * .26, mat, k=k, taper=1 / batter); m.box(0, 0, h * .26 - .003, w, d, h * .74 + .003, mat, 'paving', k=k, taper=.985); m.box(0, 0, h - .016, w * 1.05, d * 1.05, .018, head or mat, 'paving', k=k)
        for i in range(4):
            a, b = (w * 1.05, d * 1.05) if i % 2 == 0 else (d * 1.05, w * 1.05)
            with m.at(0, 0, 0, i * pi / 2):
                q = n or max(2, round(a / .052)); q = q if i % 2 == 0 or n is None else max(2, round(a / (w * 1.05 / n))); merlons(m, -a / 2, a / 2, -b / 2 + .009, h, q, a / q * .66, .034 if tooth == 'plain' else .046, .018, mat, k=k, style='block' if tooth == 'plain' else 'round')
                for f in slits: [m.box(p * a * .25, -b * .472, h * f, .010, .010, .038, DARK, k=.1) for p in ((-1, 1) if a > .13 else (0,))]

def karak():
    """the great castle on its ridge: dark rough crusader stone in the north, pale Mamluk blocks in the west and the big keep at the south end, smooth stone slopes below it, upper and lower courts, long vaulted halls, and the town beyond the ditch"""
    m = Model('karak'); th = -.60; H, U = .295, .390; DK, PL = 'flint', 'limesmall'
    R = [(-.62, -.295), (-.20, -.295), (.24, -.240), (.56, -.140), (.64, -.06), (.64, .07), (.55, .135), (.24, .195), (-.20, .245), (-.62, .27)]; T = [(-1.10, -.22), (-.86, -.30), (-.765, -.20), (-.755, .18), (-.74, .40), (-.88, .50), (-1.08, .42), (-1.18, .10)]
    with m.at(.07, -.03, 0, th):
        on = lambda p, e=0: p[0] > (.26 if p[1] < 0 else .02) + e; B = dict(seed=3, rough=.021, soft=.12, step=.045, pw=.95, top='roofclay', jag=.020); rings(m, [(ell(-.13, -.05, 1.12, .78, 48, .05, 5), -.012), (ell(-.13, -.05, 1.05, .71, 48, .05, 5), .012)], ['scrub'], k=.24, top='scrub')
        cliff(m, R, H, beds=7, out=.180, bench=('scrub', 'sand', 'sand', None, 'sand', 'sand', 'sand'), only=lambda p: not on(p, .05), **B); cliff(m, T, .225, beds=5, out=.14, bench=('scrub', 'sand', 'sand', 'sand', 'sand'), **B)
        # the smooth stone slope round the south end
        P = finer(R, .05); n = len(P); lo = offset(P, .225); hi = offset(P, .012); L = 0
        for i in range(n):
            j = (i + 1) % n; e = math.hypot(P[j][0] - P[i][0], P[j][1] - P[i][1]); L += e
            if on(P[i]) and on(P[j]): m.face([(*lo[i], -.012), (*lo[j], -.012), (*hi[j], H + .018), (*hi[i], H + .018)], 'limesmall', uv=[((L - e) / .36, 0), (L / .36, 0), (L / .36, .36 / .36), ((L - e) / .36, .36 / .36)], sheet=1 + i * 5 // n); m.face([(*hi[i], H + .018), (*hi[j], H + .018), (*P[j], H + .018), (*P[i], H + .018)], 'dressed', k=.3)
            elif on(P[i]) != on(P[j]): q = i if on(P[i]) else j; f = [(*lo[q], -.012), (*hi[q], H + .018), (*P[q], H + .018), (*P[q], 0)]; m.face(f[::-1] if q == j else f, 'limesmall', k=.36)
        # the upper court, held up by the old wall
        A = [(-.60, -.075), (.20, -.07), (.50, -.095), (.575, -.05), (.575, .06), (.50, .105), (.22, .165), (-.20, .215), (-.60, .235)]; m.prism(A, H - .005, U - H + .005, DK, 'roofclay', k=.30)
        def wl(a, b, h, z, mat, t=.045): wall(m, *a, *b, h, t, mat, z, batter=1, step=.058, mh=.028)
        # lower court: its outer wall with towers, and a long vaulted hall
        W = [(-.60, -.278), (-.20, -.278), (.22, -.226), (.44, -.160)]
        for a, b in zip(W, W[1:]): wl(a, b, .095, H - .005, PL)
        for (x, y), h in zip(W, (.19, .155, .155, .14)): mtower(m, x, y - .008, .105, h, .09, z=H - .012, mat=PL, turn=0 if x < 0 else .10)
        wl((.44, -.16), (.50, -.10), .095, H - .005, PL); vault(m, -.33, -.155, H, .40, .100, .050, mat='dressed', wall='limerough'); vault(m, .10, -.140, H, .28, .088, .044, turn=.06, mat='dressed', wall='limerough')
        # upper walls: west, south-west, east, and the great north front of dark stone
        wl((-.60, -.072), (.20, -.068), .050, U - .004, DK, .034); wl((.20, -.068), (.46, -.088), .050, U - .004, PL, .034)
        E = [(.50, .112), (.22, .163), (-.18, .212), (-.56, .232)]
        for i, (a, b) in enumerate(zip(E, E[1:])): wl(a, b, .085, U - .004, DK if i else PL)
        for (x, y), q in zip(E[1:-1] + [(.02, .190)], (.10, .05, .08)): mtower(m, x, y + .012, .088, .165, z=U - .01, mat=DK, turn=-q)
        wl((-.605, .24), (-.605, -.08), .135, U - .005, DK, .060)
        mtower(m, -.60, .225, .145, .265, z=U - .07, mat=DK, k=.30); mtower(m, -.60, -.075, .135, .245, z=U - .07, mat=DK, k=.30); m.box(-.565, .075, U - .005, .10, .17, .115, DK, 'paving', k=.30)
        # long halls and the palace of the upper court
        vault(m, -.33, .155, U, .36, .085, .040, turn=-.05, mat='dressed', wall='limerough'); vault(m, -.34, .068, U, .36, .080, .034, turn=-.03, mat='roofclay', wall='limerough')
        px, py = .125, .050; m.box(px, py, U - .004, .25, .165, .072, 'limebig', 'roofclay', k=.34); m.box(px, py, U + .066, .262, .177, .010, 'dressed', 'paving', k=.3)
        for x, w in ((px - .068, .07), (px + .068, .07)): m.box(x, py + .02, U + .074, w, .09, .030, 'limebig', 'roofclay', k=.34)
        m.box(px, py + .045, U + .074, .07, .06, .046, 'limebig', 'roofclay', k=.34); m.dome(px, py + .045, U + .117, .032, .032, 'limewash', 14, 5, bulge=0, k=.2); m.box(px, py - .012, U + .0745, .058, .05, .004, 'mosaictile', k=.12)
        doorway(m, px, py - .083, U - .003, .036, .056, leaf=DARK); [m.box(px + q * .065, py - .084, U + .024, .016, .008, .028, DARK, k=.1) for q in (-1, 1)]
        # the keep
        kx, ky, kh = .505, .005, .345; m.box(kx, ky, H - .01, .190, .240, U - H + .012, 'limebig', k=.36); m.box(kx, ky, U - .002, .178, .228, .092, 'limebig', k=.36, taper=.93); m.box(kx, ky, U + .088, .160, .208, kh - .088, 'limebig', 'paving', k=.36, taper=.985); m.box(kx, ky, U + .175, .166, .214, .012, 'dressed', k=.3); m.box(kx, ky, U + .262, .165, .213, .012, 'dressed', k=.3)
        for i in range(4):
            a, b = (.160, .208) if i % 2 == 0 else (.208, .160)
            with m.at(kx, ky, U, i * pi / 2):
                c = 5 if a < .2 else 6; [m.box(-a / 2 + a * (j + .5) / c, -b / 2 - .006, kh - .048, .012, .022, .020, 'dressed', k=.2) for j in range(c)]; m.box(0, -b / 2 - .004, kh - .029, a + .036, .030, .031, 'limebig', 'paving', k=.36); merlons(m, -a / 2 - .014, a / 2 + .014, -b / 2 - .010, kh, c, a / c * .74, .050, .018, 'limebig', k=.36, style='round')
                for f, hh in ((.115, .040), (.205, .040)): [m.box(p * a * .27, -b * .492, f, .014, .010, hh, DARK, k=.1) for p in ((-1, 0, 1) if a > .2 else (-1, 1))]
        hanging(m, kx, ky - .1105, U + .20, .046, .105, 'saffron'); person(m, kx - .03, ky + .02, U + kh, 0, hold='spear')
        # the town beyond the ditch, and the bridge
        m.box(-.69, .09, .195, .17, .07, .022, 'cedarpale', k=.2); [m.box(-.69, .09 + q * .034, .215, .17, .007, .018, 'cedar', k=.2) for q in (-1, 1)]; m.box(-.69, .09, .02, .03, .05, .176, 'limerough', k=.3)
        wl((-1.09, -.20), (-.89, -.270), .065, .222, PL); roundtower(m, -.855, -.272, .050, .155, .215, PL, seg=14, batter=1.12)
        for i, (x, y) in enumerate(((-.845, -.135), (-.975, -.155), (-1.085, -.085), (-.94, -.015), (-.825, .045), (-1.085, .065), (-.965, .125), (-.84, .205), (-1.075, .225), (-.955, .275), (-.825, .345), (-1.035, .370), (-.915, .425))): hut(m, x, y, .224, .112 + .02 * rnd(i, 1), .095, .076 + .040 * rnd(i, 4), -th * .8 + .2 * (rnd(i, 2) - .5), ['dressed', 'limewash', 'mudwash', 'dressed'][i % 4], i + 2, shade=[None, None, 'indigo', None, None, 'madder', None][i % 7])
        person(m, -.10, -.215, H, 2, turn=.5); person(m, .30, -.13, H, 1, turn=.3, hold='basket'); person(m, -.06, .01, U, 3, turn=.6); person(m, .32, .03, U, 0, turn=.4, hold='spear'); person(m, -.10, -.02, U, 4, turn=.6); jar(m, .30, -.02, U, .045); jar(m, .33, -.03, U, .04)
        g = None
    g = ground(m)
    # a road at the foot of the rock, with travellers
    road(m, [(-1.02, -.02), (-.90, -.18), (-.72, -.34), (-.50, -.50), (-.26, -.66), (-.02, -.80), (.16, -.89)], .085, 'paving', g, seed=3)
    camel(m, -.47, -.525, g(-.47, -.525, .006), 2.55, .95, load='madder'); camel(m, -.29, -.645, g(-.29, -.645, .006), 2.55, .95, load='indigo', c='#b98a55'); beast(m, -.10, -.76, g(-.10, -.76, .006), 2.6, 1.15, load='#e0a030'); person(m, -.61, -.43, g(-.61, -.43), 1, turn=-1.3, hold='staff'); person(m, .01, -.815, g(.01, -.815), 3, turn=-1.3)
    for i, (x, y, h) in enumerate(((-.80, -.44, .14), (-.70, -.52, .12), (.42, -.845, .14), (.53, -.80, .12), (.26, -.84, .10), (-1.0, .22, .13))): tree(m, x, y, g(x, y), h, i, 'olive')
    for i, (x, y, q) in enumerate(((-.36, -.45, .030), (-.28, -.49, .020), (-.62, -.26, .03), (.05, -.70, .024), (-.80, -.10, .025))): boulder(m, x, y, g(x, y), q, 'gorge', i)
    return done(m, 1536, .94)

# ---------- Ataroth ----------
def sheep(m, x, y, z, turn=0, k=1, c='wool', face='#3a2e28', head=0):
    """a fat woolly sheep; head: how far it is bent to the grass"""
    with m.at(x, y, z, turn, k):
        m.tube([(-.040, 0, .046), (-.030, 0, .049), (0, 0, .051), (.026, 0, .050), (.036, 0, .048)], .026, c, 9, k=.12); n = len(m.f)
        for a, r, zz in ((-.030, .025, .026), (-.004, .027, .027), (.022, .024, .027)): m.bush(a, 0, zz, r, c, int(a * 1000), seg=8, sq=.98, k=.12)
        for a in (-.026, .024): [m.box(a, q * .013, 0, .008, .007, .034, face, k=.1) for q in (-1, 1)]
        h = .068 - .040 * head; m.tube([(.034, 0, .056), (.050, 0, h + .002), (.068, 0, h - .012)], .0105, face, 7, k=.1, r1=.006); m.bush(.046, 0, h - .004, .0115, c, 2, seg=6, sq=.8); [m.box(.046, q * .012, h + .002, .006, .012, .004, face, k=.1) for q in (-1, 1)]; m.bush(-.050, 0, .040, .009, c, 1, seg=5)

def ataroth():
    """a small hill town of the Iron Age: a double wall with rooms inside it, a few ochre houses, and at the top the paved court of a shrine with its plain hearth; flocks on the green slope below"""
    m = Model('ataroth'); e = lambda cy, rx, ry, w=.07: ell(0, cy, rx, ry, 42, w, 12); z1 = .180
    rings(m, [(e(-.03, .86, .70, .10), -.012), (e(-.03, .80, .645, .09), .014), (e(.05, .725, .535), .034), (e(.05, .718, .528), .070), (e(.08, .65, .465), .096), (e(.08, .643, .458), .132), (e(.11, .575, .395), .165), (e(.11, .56, .385), z1)], ['spring', 'spring', 'limefield', 'spring', 'limefield', 'spring', 'roofclay'], k=.27, top='roofclay')
    g = ground(m); road(m, [(.13, -.685), (.10, -.60), (.03, -.47), (0, -.33), (0, -.22)], .085, 'paving', g); road(m, [(0, -.22), (0, .0)], .07, 'paving', g)
    # the casemate wall: an outer wall, an inner one, and rooms between, some roofed and some open
    N = 20; J = lambda i: 1 if i % N in (0, N - 1) else 1 + .10 * (rnd(i % N, 6) - .6); A = lambda rx, ry, i: (cos(2 * pi * (i + .5) / N - pi / 2) * rx * J(i), .11 + sin(2 * pi * (i + .5) / N - pi / 2) * ry * J(i))
    for i in range(N):
        o0, o1, q0, q1 = A(.53, .355, i), A(.53, .355, i + 1), A(.435, .265, i), A(.435, .265, i + 1)
        if i != N - 1:
            rampart(m, *o0, *o1, .100, .032, 'limesmall', z1 - .02, step=.045, mh=.022); L = math.hypot(q1[0] - q0[0], q1[1] - q0[1]); m.box((q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2, z1 - .01, L + .018, .024, .072, 'limefield', k=.24, turn=math.atan2(q1[1] - q0[1], q1[0] - q0[0]))
            if i % 3 != 1: f = [(*o0, z1 + .054), (*o1, z1 + .054), (*q1, z1 + .054), (*q0, z1 + .054)]; m.face(f, 'roofclay', k=.3)
            elif i % 2: x, y = [(a + b + c + d) / 4 for a, b, c, d in zip(o0, o1, q0, q1)]; jar(m, x - .012, y, z1, .05); jar(m, x + .014, y + .01, z1, .042)
        m.box((o0[0] + q0[0]) / 2, (o0[1] + q0[1]) / 2, z1 - .01, math.hypot(o0[0] - q0[0], o0[1] - q0[1]), .022, .066, 'limefield', k=.24, turn=math.atan2(o0[1] - q0[1], o0[0] - q0[0]))
    gy = A(.53, .355, 0)[1]
    for q in (-1, 1): keep(m, q * .088, gy - .005, .088, .19, .10, z=z1 - .03, mat='limesmall', rows=(.55,), step=.044)
    m.box(0, gy + .005, z1 + .075, .10, .06, .040, 'limesmall', 'paving', k=.3); m.box(0, gy - .028, z1 + .066, .11, .016, .012, 'cedar', k=.1)
    for i in (4, 15): x, y = A(.53, .355, i); keep(m, x, y, .095, .18, z=z1 - .03, mat='limesmall', turn=.5 if x > 0 else -.5, rows=(.55,), step=.046)
    # the court of the shrine: a stepped platform, a low wall, the hearth, and a pillared room behind
    X, Y = 0, .175; m.box(X, Y, z1 - .005, .35, .28, .075, 'limerough', 'paving', k=.30); m.box(X, Y + .01, z1 + .066, .315, .245, .020, 'dressed', 'paving', k=.30); Z = z1 + .087; steps(m, X, Y - .140 - .058, z1, .11, 5, .0145, .0172)
    for q in (-1, 1): m.box(X + q * .142, Y - .03, Z - .004, .014, .16, .034, 'limefield', k=.2); m.box(X + q * .103, Y - .102, Z - .004, .092, .014, .034, 'limefield', k=.2)
    m.box(X, Y - .045, Z - .002, .098, .082, .012, 'dressed', k=.2); m.box(X, Y - .045, Z + .008, .072, .060, .034, 'limebig', 'slag', k=.2, taper=.94)
    for q in (-1, 1): m.box(X, Y - .045 + q * .024, Z + .040, .068, .009, .010, 'limebig', k=.2); m.box(X + q * .0295, Y - .045, Z + .0402, .009, .039, .010, 'limebig', k=.2)
    for i in range(5): m.bush(X + .012 * cos(i * 2.4), Y - .045 + .010 * sin(i * 2.4), Z + .039, .010, 'ember', i, seg=6, sq=1.0 + .5 * (i == 0))
    bx, by = X, Y + .090; m.box(bx, by, Z - .004, .30, .085, .145, 'ochrewash', 'roofclay', k=.3); m.box(bx, by, Z + .138, .315, .100, .012, 'dressed', 'roofclay', k=.3); teeth(m, bx - .15, bx + .15, by - .040, Z + .148, 7, .030, .026, .014, 'ochrewash'); m.box(bx, by - .0435, Z, .15, .006, .108, DARK, k=.1)
    for q in (-1, 0, 1): column(m, bx + q * .05, by - .054, Z - .002, .114, .0095, 'madder' if 0 else '#b5452f', 'scroll', False, 9)
    m.box(bx, by - .054, Z + .111, .19, .026, .016, 'cedarpale', k=.1); [m.box(bx + q * .112, by - .045, Z + .034, .026, .010, .040, DARK, k=.1) for q in (-1, 1)]
    person(m, X + .085, Y - .055, Z, 1, turn=-1.3); person(m, X - .085, Y - .060, Z, 0, turn=1.3, hold='basket'); [jar(m, X - .118 + .022 * i, Y + .022, Z, .045) for i in range(3)]
    # houses
    for i, (x, y, t, w) in enumerate(((-.305, .03, .25, 'ochrewash'), (-.27, .21, .45, 'mudwash'), (-.165, -.055, .05, 'mudwash'), (.30, .03, -.25, 'mudwash'), (.265, .205, -.45, 'ochrewash'), (.165, -.055, -.05, 'ochrewash'))): hut(m, x, y, z1, .118 + .012 * (i % 3), .100, .076 + .012 * (i % 2), t, w, i, shade=[None, 'madder', None, None, None, 'indigo', None, None][i], up=i in (1, 3, 4))
    person(m, .05, -.03, z1, 2, turn=.3); person(m, -.045, -.285, g(-.045, -.285), 4, hold='spear')
    # the flocks, their fold and trough
    def flock(P):
        for i, (x, y, t, kind) in enumerate(P):
            if kind == 's': sheep(m, x, y, g(x, y) - .002, t, .95, head=(i * 3 % 4) / 3)
            else: beast(m, x, y, g(x, y) - .002, t, 1.0, *(('#2e2723', '#1f1a18') if kind == 'g' else ('#8a5a3a', '#4a3226')), horns='goat', neck=.7)
    flock([(-.60, -.33, .3, 's'), (-.50, -.375, .1, 's'), (-.42, -.47, -.3, 'g'), (-.545, -.46, .5, 's'), (-.40, -.57, .2, 's'), (-.29, -.50, .0, 'g'), (-.27, -.60, -.4, 'b')])
    person(m, -.65, -.42, g(-.65, -.42), 3, turn=1.9, hold='staff'); person(m, -.18, -.56, g(-.18, -.56), 0, turn=-1.5, hold='staff')
    fx, fy = .47, -.435; F = oval(.155, .115, 12, .4, fx, fy); stonewall(m, [F[i] for i in range(-2, 9)], g, .040, .022); flock([(.42, -.44, .6, 's'), (.50, -.395, 2.8, 's'), (.535, -.465, 3.4, 'g'), (.33, -.55, .5, 's')]); m.box(.285, -.47, g(.285, -.47) - .004, .05, .115, .026, 'limebig', k=.2, turn=.3); m.water([(.285 + a * cos(.3) - b * sin(.3), -.47 + a * sin(.3) + b * cos(.3)) for a, b in ((-.017, -.049), (.017, -.049), (.017, .049), (-.017, .049))], g(.285, -.47) + .0265, 'pool')
    for i, (x, y, h) in enumerate(((.70, -.15, .17), (.74, .06, .15), (-.72, -.08, .17), (-.70, .16, .14), (.62, .33, .14))): tree(m, x, y, g(x, y), h, i + 1, 'olive' if i % 2 else 'oak')
    return done(m, 1024, 0.90)

# ---------- Areopolis ----------
def areopolis():
    """Roman Rabba on the wheat plain: a small temple with four columns in front and a niche on each side of its door, and a street of columns paved in pale and dark stone"""
    m = Model('areopolis'); e = lambda rx, ry, w=.09: ell(0, -.02, rx, ry, 44, w, 21); rings(m, [(e(.86, .70), -.012), (e(.80, .645), .012)], ['stubble'], k=.24, top='stubble')
    g = ground(m); court = [(-.60, -.33), (-.30, -.37), (.06, -.34), (.10, -.10), (.08, .36), (-.20, .45), (-.56, .40), (-.63, .05)]; C = finer(court, .06); C = [(x * (1 + .03 * (rnd(i, 3) - .5)), y * (1 + .03 * (rnd(i, 4) - .5))) for i, (x, y) in enumerate(C)]; rings(m, [(offset(C, .018), .006), (C, .022)], ['paving'], top='paving')
    # the street, its patterned paving and its columns
    sx, sy, st, SL = .345, -.03, -.07, 1.06
    with m.at(sx, sy, 0, st):
        m.box(0, 0, 0, .33, SL, .024, 'limefield', k=.24, taper=.96); nx, ny = 4, 20
        for i in range(nx):
            for j in range(ny): a, b = .188 / nx, (SL - .05) / ny; x, y = -.094 + a * (i + .5), -SL / 2 + .025 + b * (j + .5); dk = (i + j) % 2 == 0; z = .0315 + .0010 * rnd(i, j); m.face([(x - a * .48, y - b * .48, z), (x + a * .48, y - b * .48, z), (x + a * .48, y + b * .48, z), (x - a * .48, y + b * .48, z)], '#aaa08c' if dk else 'dressed', k=.3)
        m.box(0, 0, .018, .19, SL - .05, .012, 'limefield', k=.2); [m.box(q * .128, 0, .018, .060, SL - .03, .020, 'dressed', 'paving', k=.3) for q in (-1, 1)]
        ys = [-SL / 2 + .07 + (SL - .14) * i / 6 for i in range(7)]; z = .037
        for q, low in ((-1, (1,)), (1, (3,))):
            for i, y in enumerate(ys):
                if i in low: column(m, q * .128, y, z, .085 if q < 0 else .06, .0165, 'dressed', 'leaf', False, 10)
                else: column(m, q * .128, y, z, .215, .0155, 'dressed', 'leaf', False, 10)
            for i in range(6):
                if (i not in (4, 5) if q < 0 else i not in (0, 1)): continue
                m.box(q * .128, (ys[i] + ys[i + 1]) / 2, z + .2145, .040, ys[1] - ys[0] + .004 * (i % 2), .020, 'dressed', k=.2); m.box(q * .128, (ys[i] + ys[i + 1]) / 2, z + .234, .050, ys[1] - ys[0] + .004 * (i % 2), .012, 'limewash', k=.2)
        with m.at(-.058, ys[1] + .03, .046, .5, 1, pi / 2 - .02): m.lathe(0, 0, -.05, [(0, 0), (.0155, 0), (.0150, .09), (0, .09)], 10, 'dressed', k=.2)
    # the temple
    tx, ty, tz = -.255, .10, .020; W, D, B, H = .44, .47, .080, .315
    with m.at(tx, ty, tz):
        m.box(0, 0, 0, W + .07, D + .05, .020, 'dressed', k=.3); m.box(0, 0, .018, W + .035, D + .02, B - .030, 'limebig', k=.34); m.box(0, 0, B - .014, W + .06, D + .045, .015, 'dressed', 'paving', k=.3)
        for i in range(6): m.box(0, -D / 2 - .020 - (i + .5) * .019, 0, W * .62, .019, B * (6 - i) / 6.6, 'dressed', k=.3)
        for q in (-1, 1): m.box(q * W * .36, -D / 2 - .070, 0, .045, .125, B * .92, 'limebig', 'dressed', k=.3); m.box(q * W * .36, -D / 2 - .112, B * .92 - .001, .034, .034, .034, 'dressed', k=.2); m.lathe(q * W * .36, -D / 2 - .112, B * .92 + .033, [(.008, 0), (.020, .014), (.016, .016), (0, .012)], 10, 'bronze', k=.1)
        cy = -D / 2 + .100; cw = W * .94; nz = .034; holes = [rect(-.046, 0, .046, .185)] + [[(q * .1365 + px, pz) for px, pz in rarch(.078, .138, 8, nz)] for q in (-1, 1)]
        with m.at(0, cy, B): m.slab(rect(-cw / 2, 0, cw / 2, H), holes, .032, 'limebig', k=.34, edge=True)
        m.box(0, cy + .029, B, .094, .012, .188, 'cedar', k=.09); m.box(0, cy + .024, B, .006, .010, .186, DARK, k=.1)
        for q in (-1, 1): x = q * .1365; m.box(x, cy + .030, B + nz - .004, .082, .010, .150, '#c98a52', k=.2); m.box(x, cy - .006, B + nz - .016, .096, .030, .014, 'dressed', k=.2); m.lathe(x, cy + .014, B + nz - .003, [(.021, 0), (.021, .008), (.015, .012), (.015, .030), (.020, .036), (0, .037)], 10, 'limewash', k=.2); [m.box(x + p * .045, cy - .004, B + nz, .010, .014, .106, 'dressed', k=.2) for p in (-1, 1)]; m.face([(x - .058, cy - .013, B + nz + .160), (x + .058, cy - .013, B + nz + .160), (x, cy - .013, B + nz + .190)], 'dressed', k=.2); m.box(x, cy - .005, B + nz + .147, .112, .018, .013, 'dressed', k=.2)
        for q in (-1, 1): m.box(q * .058, cy - .004, B, .018, .016, .196, 'dressed', k=.2)
        m.box(0, cy - .006, B + .192, .15, .024, .016, 'dressed', k=.2)
        m.box(0, (cy + .03 + D / 2) / 2, B, cw - .002, D / 2 - cy - .03, H, 'limebig', k=.34); [m.box(q * (cw / 2 + .001), cy + .06 + .085 * j, B, .010, .026, H, 'dressed', k=.3) for q in (-1, 1) for j in range(4)]
        for x in (-.196, -.070, .070, .196): column(m, x, -D / 2 + .030, B, H, .0185, 'dressed', 'leaf', True, 14)
        for zz, hh, ww in ((0, .020, 0), (.0195, .020, .010), (.039, .014, .036)): m.box(0, 0, B + H + zz, W + ww, D + ww, hh, 'dressed', k=.3)
        roof(m, 0, 0, B + H + .060, W, D, .098, 'redtile', 'limewash', over=.026); [m.bush(x, y, B + H + .058 + z2, .014, 'bronze', 1, seg=6) for x, y, z2 in ((0, -D / 2 - .012, .104), (-W / 2 - .012, -D / 2 - .012, .0), (W / 2 + .012, -D / 2 - .012, .0))]
    zc = .022; person(m, -.25, -.265, zc, 1, turn=.1); person(m, -.36, -.30, zc, 0, turn=.8); person(m, -.12, -.30, zc, 2, turn=-.5, hold='basket')
    with m.at(.19, -.22, 0): awning(m, 0, 0, zc, .13, .11, .10, 'madder')
    person(m, .10, -.255, zc, 4, turn=1.3); jar(m, .255, -.30, .013, .05)
    with m.at(sx, sy, .0325, st): camel(m, .015, -.20, 0, pi / 2, .88, load='saffron'); person(m, .035, -.04, 0, 3, turn=pi, hold='staff'); person(m, -.045, .10, 0, 5, turn=.2); person(m, -.02, -.40, 0, 0, turn=.1, hold='basket')
    # houses of the town, and the wheat
    for i, (x, y, t) in enumerate(((-.68, .22, .35), (-.60, .44, .25), (.60, .26, -.3), (.57, .44, -.2), (.03, .54, .05))): hut(m, x, y, g(x, y), .135, .115, .088 + .012 * (i % 2), t, ['dressed', 'limewash', 'limesmall', 'dressed', 'limewash'][i], i + 1, shade=[None, None, 'indigo', None, 'saffron'][i])
    for i, (x, y, w, d, t, n) in enumerate(((-.47, -.475, .42, .18, .30, 6), (-.07, -.545, .34, .17, .03, 6), (.645, -.34, .19, .30, .14, 7), (.69, .03, .17, .32, -.05, 7), (-.735, -.13, .14, .34, .10, 7), (.20, .43, .17, .20, .0, 5), (-.33, .525, .32, .13, -.05, 4))): crop(m, x, y, w, d, 'wheat', .066, t, g, i, n, 9 if w > .2 else 5)
    for x, y in ((.165, -.60), (.205, -.645), (.135, -.655)): sheaf(m, x, y, g(x, y), .052)
    person(m, .27, -.635, g(.27, -.635), 1, turn=-1.7); person(m, .50, -.45, g(.50, -.45), 3, turn=1.6)
    for i, (x, y, h) in enumerate(((.46, .58, .14), (-.76, .07, .13))): tree(m, x, y, g(x, y), h, i + 3)
    return done(m, 1024, 0.93)

# ---------- Mephaat ----------
def ragged(m, x0, y0, x1, y1, h, t=.04, mat='limebig', z=0, seed=0, vary=.45, step=.05, course=.020, k=.34, holes=(), lo=.22):
    """a broken wall: its top gone in steps, course by course. holes: arched openings [(along, width, spring)...]"""
    L = math.hypot(x1 - x0, y1 - y0); n = max(2, round(L / step)); S = []; c = rnd(seed, 1)
    for i in range(n): c = min(1, max(0, c + (rnd(i, seed + 2) - .5) * .9)); hh = max(h * lo, round(h * (1 - vary * c) / course) * course); S += [(-L / 2 + L * i / n, hh), (-L / 2 + L * (i + 1) / n, hh)]
    T = [(-L / 2, 0)] + [p for i, p in enumerate(S) if not (0 < i < len(S) - 1 and S[i - 1][1] == p[1] == S[i + 1][1])] + [(L / 2, 0)]; T = [p for i, p in enumerate(T) if i == 0 or math.hypot(p[0] - T[i - 1][0], p[1] - T[i - 1][1]) > 1e-5]
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        with m.at(0, -t / 2, 0): m.slab(T, [rarch(w, s, 7, 0, a) for a, w, s in holes], t, mat, k=k)

def rib(m, x, y, z, w, h, t=.026, d=.030, turn=0, mat='dressed', left=9):
    """a lone stone arch still standing in a ruin"""
    r, R = w / 2, w / 2 + t; s = h - R; n = 9; full = left >= n
    with m.at(x, y - 0, z, turn):
        with m.at(0, -d / 2, 0): m.slab([(R, 0)] + [(R * cos(pi * i / n), s + R * sin(pi * i / n)) for i in range(left + 1)] + ([(-R, 0), (-r, 0)] if full else []) + [(r * cos(pi * i / n), s + r * sin(pi * i / n)) for i in range(left + 1)][::-1] + [(r, 0)], [], d, mat, k=.2)
        if not full:
            with m.at(0, -d / 2, 0): m.slab([(-R, 0), (-r, 0), (-r, s * .8), (-R, s * .95)], [], d, mat, k=.2)

def mephaat():
    """Umm ar-Rasas on the edge of the desert: a square Roman fort full of fallen houses and standing arches, a patterned floor under a shelter, and the tall tower without stairs alone in its yard"""
    m = Model('mephaat'); e = lambda rx, ry, w=.10: ell(0, 0, rx, ry, 44, w, 31); e = lambda rx, ry, w=.08: ell(-.02, -.03, rx, ry, 44, w, 31); rings(m, [(e(.93, .76), -.012), (e(.87, .70), .012)], ['sand'], k=.4, top='sand'); g = ground(m); z = .012
    with m.at(-.245, -.045, 0, .10):
        a = .375; m.box(0, 0, 0, a * 2 - .02, a * 2 - .02, z + .006, 'sand', 'earth' if 0 else 'roofclay', k=.4); Z = z + .004
        # the fort wall with its corner and side towers
        GX = .06
        ragged(m, -a, -a, GX - .055, -a, .125, .050, seed=3, vary=.35); ragged(m, GX + .055, -a, a, -a, .125, .050, seed=5, vary=.40); ragged(m, a, -a, a, a, .135, .050, seed=8, vary=.45); ragged(m, a, a, -a, a, .165, .050, seed=11, vary=.35); ragged(m, -a, a, -a, -a, .135, .050, seed=13, vary=.45)
        def tw(x, y, w, h, sd):  # a broken tower: four ragged sides and a floor of rubble
            b = w / 2; [ragged(m, *p, *q, h, .024, 'limebig', 0, sd + i, .42, .04, lo=.4) for i, (p, q) in enumerate((((x - b, y - b), (x + b, y - b)), ((x + b, y - b + .012), (x + b, y + b - .012)), ((x + b, y + b), (x - b, y + b)), ((x - b, y + b - .012), (x - b, y - b + .012))))]; m.box(x, y, 0, w - .02, w - .02, h * .50, 'limefield', k=.25)
        for x, y, h, sd in ((-a, -a, .165, 20), (a, -a, .15, 30), (a, a, .22, 40), (-a, a, .24, 50), (-.15, -a - .012, .15, 60), (a + .012, .0, .17, 70), (-a - .012, .0, .17, 80), (.0, a + .01, .21, 90)): tw(x, y, .115, h, sd)
        for q in (-1, 1): m.box(GX + q * .050, -a - .004, 0, .026, .066, .105, 'dressed', k=.2)
        rib(m, GX, -a - .004, .070, .080, .100, .024, .060)
        # houses without roofs, arches, lanes and fallen stone
        def ruin(x, y, w, d, h, sd, arches=1, door=0):
            m.at(x, y, 0, (rnd(sd, 1) - .5) * .22).__enter__(); x = y = 0; mat = ['limesmall', 'limefield', 'limerough'][sd // 4 % 3]
            b, c = w / 2, d / 2; ragged(m, x - b, y - c, x + b, y - c, h * .62, .020, mat, Z - .004, sd, .6, .035, k=.3, holes=[(door, .036, .030)] if h * .62 * .5 > .050 else ()); ragged(m, x + b, y - c, x + b, y + c, h, .020, mat, Z - .004, sd + 1, .72, .035, k=.3); ragged(m, x + b, y + c, x - b, y + c, h * 1.25, .020, mat, Z - .004, sd + 2, .45, .035, k=.3); ragged(m, x - b, y + c, x - b, y - c, h, .020, mat, Z - .004, sd + 3, .72, .035, k=.3)
            for i in range(arches): rib(m, x, y + d * ((i + 1) / (arches + 1) - .5), Z - .004, w * .62, h * (1.15 + .35 * i), .020, .024, (sd % 3 - 1) * pi * 0, left=(9, 5, 9, 3, 9, 6)[(sd // 4 + i * 2) % 6])
            [m.box(w * (rnd(sd, k_) - .5) * .8, d * (rnd(sd, k_ + 9) - .5) * .8, Z - .004, .030, .024, .016, mat, k=.2, turn=k_, bev=.004) for k_ in range(3)]; m.M.pop()
        for p in ((-.235, -.230, .18, .14, .095, 101, 1), (-.055, -.245, .10, .11, .060, 105, 0), (.240, -.225, .16, .15, .100, 109, 2), (-.255, -.015, .14, .18, .115, 113, 2), (-.075, -.02, .16, .14, .130, 117, 1), (.235, .005, .18, .15, .120, 121, 2), (-.215, .225, .22, .14, .135, 125, 2), (-.005, .225, .14, .17, .145, 129, 2), (.225, .225, .18, .16, .140, 133, 2)): ruin(*p)
        for i in range(26): x, y = (rnd(i, 7) - .5) * .66, (rnd(i, 9) - .5) * .66; q = .010 + .014 * rnd(i, 2); m.box(x, y, Z - .004, q * 1.6, q * 1.2, q, ['limesmall', 'dressed', 'limefield'][i % 3], k=.2, turn=rnd(i, 4) * 3, bev=q * .2)
        person(m, .085, -.13, Z, 1, turn=.2, hold='staff'); person(m, .09, .09, Z, 0, turn=2.5)
        for x, y, h in ((.12, .12, .085), (-.155, -.12, .06)): tree(m, x, y, Z, h * 1.6, 3, 'olive', 5)
    for i in range(16): t = i * .42 + 3.3; q = .010 + .016 * rnd(i, 5); x, y = -.245 + cos(t) * .50, -.045 + sin(t) * .49; m.box(x, y, g(x, y) - .004, q * 1.7, q * 1.3, q, 'limebig', k=.2, turn=i, bev=q * .2)
    # the tower, alone in its low yard
    tx, ty = .50, .33; T = .60; w = .105
    with m.at(tx, ty, z - .004, -.06):
        b = .165
        for i, (p, q) in enumerate((((-b, -b), (-.035, -b)), ((.035, -b), (b, -b)), ((b, -b), (b, b)), ((b, b), (-b, b)), ((-b, b), (-b, -b)))): ragged(m, *p, *q, .062, .024, 'limefield', 0, 140 + i, .5, .04, k=.25)
        m.box(0, 0, 0, w + .050, w + .050, .018, 'limebig', k=.3); m.box(0, 0, .016, w + .024, w + .024, .020, 'dressed', k=.3); m.box(0, 0, .034, w, w, T - .150, 'limebig', k=.36, taper=.955); v = w * .955; zt = .034 + T - .150
        m.box(0, 0, zt - .001, v + .016, v + .016, .010, 'dressed', k=.2); m.box(0, 0, zt + .008, v, v, .086, 'limebig', k=.3); [m.lathe(p * v / 2, q * v / 2, zt + .008, [(.011, 0), (.0085, .008), (.0085, .074), (.0125, .085)], 8, 'dressed', k=.2) for p in (-1, 1) for q in (-1, 1)]
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2): o = [(p, -v / 2 - .0015, q) for p, q in rarch(.034 if i == 0 else .026, .038 if i == 0 else .030, 7, zt + (.0115 if i == 0 else .026))]; o = [(p[0], p[1], p[2] + (zt if p[2] < zt else 0)) for p in o]; m.face(o[::-1], DARK, k=.1)
        m.box(0, 0, zt + .093, v + .030, v + .030, .014, 'dressed', k=.2); m.box(0, 0, zt + .106, v + .008, v + .008, .010, 'limebig', k=.2); [m.box(q * v * .32, p * v * .32, zt + .1155, v * .30, v * .30, .016, 'limebig', k=.2) for q, p in ((-1, 1), (1, 1), (1, -1))]  # the broken top, as it stands today
    person(m, .50, .105, g(.50, .105), 3, turn=.1, hold='staff'); person(m, .43, .09, g(.43, .09), 1, turn=.5)
    # the patterned floor under its shelter
    fx, fy, ft = .515, -.285, -.10
    with m.at(fx, fy, z - .004, ft):
        fw, fd = .40, .31; m.box(0, 0, 0, fw + .03, fd + .03, .018, 'limefield', 'dressed', k=.25); m.box(0, 0, .016, fw - .01, fd - .01, .0055, '#7a3a2a', k=.2); m.box(0, 0, .0195, fw - .03, fd - .03, .0045, 'limewash', k=.3); m.box(0, 0, .0225, fw - .05, fd - .05, .0045, 'mosaictile', k=.235)
        ragged(m, fw / 2 + .012, -.03, fw / 2 + .012, fd / 2 + .01, .062, .022, 'limefield', 0, 150, .5, .04, k=.25); ragged(m, fw / 2 + .01, fd / 2 + .012, -fw / 2 - .01, fd / 2 + .012, .070, .022, 'limefield', 0, 152, .5, .04, k=.25); ragged(m, -fw / 2 - .012, fd / 2 + .01, -fw / 2 - .012, .0, .062, .022, 'limefield', 0, 154, .5, .04, k=.25)
        y0, y1, X = .030, fd / 2 - .004, fw / 2 - .010; hz = lambda y: .158 + (y - y0) * .28
        for x in (-X, 0, X): [m.tube([(x, y, .02), (x, y, hz(y))], .0065, 'cedar', 6) for y in (y0, y1)]
        for y in (y0, y1): m.tube([(-X - .02, y, hz(y)), (X + .02, y, hz(y))], .0060, 'cedar', 6)
        f = lambda u, v: (-X - .035 + (2 * X + .07) * u, y0 - .035 + (y1 - y0 + .07) * v, hz(y0 - .035 + (y1 - y0 + .07) * v) + .010 + .003 * sin(u * 40)); m.mesh(f, 10, 2, 'reed' if 0 else 'cedarpale', k=.14); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .005))(f(1 - u, v)), 4, 1, 'cedarpale', k=.14)
        for i in range(5): u = (i + .5) / 5; p, q = f(u, 0), f(u, 1); m.tube([(p[0], p[1], p[2] + .005), (q[0], q[1], q[2] + .005)], .004, 'cedar', 4)
        person(m, -.10, -.085, .027, 2, turn=.9, h=.078); person(m, .235, -.13, 0, 0, turn=-1.3, hold='basket'); jar(m, -.05, -.12, .027, .034)
    for i, (x, y, t, c) in enumerate(((.02, -.575, .2, '#2e2723'), (.11, -.55, .5, '#efe6d2'), (.19, -.595, -.2, '#8a5a3a'), (.13, -.63, 2.9, '#efe6d2'))): beast(m, x, y, g(x, y), t, .86, c, '#3a302a', horns='goat', neck=.6)
    person(m, .27, -.56, g(.27, -.56), 4, turn=-1.5, hold='staff'); camel(m, -.43, -.60, g(-.43, -.60), .15, .92, load='indigo'); person(m, -.28, -.585, g(-.28, -.585), 1, turn=1.6, hold='staff')
    for i, (x, y, r_) in enumerate(((.74, .02, .030), (.70, .07, .022), (.22, .56, .028), (-.72, .30, .026), (-.66, -.40, .024), (.33, -.03, .020), (.28, .30, .024))): tuft(m, x, y, g(x, y), r_, i)
    return done(m, 1024, 0.86)
