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
def clump(m, x, y, z, r, mat, seed=0, sq=.8, n=7, rows=4, k=None):  # a knot of leaves
    def f(u, v): a = u * 2 * pi; b = (v - .42) / .58 * pi / 2 if v > .42 else (v - .42) / .42 * 1.25; c = cos(b); q = r * (1.04 + .62 * noise3(cos(a) * c * 1.9, sin(a) * c * 1.9, b * 1.3, seed)); return (x + cos(a) * c * q, y + sin(a) * c * q, z + sin(b) * q * sq)
    e = getattr(m, 'leaf', 0); m.mesh(f, n + e, rows + e // 2, mat, k=k or max(.16, r * 2.2))
def bigoak(m, x, y, z, h, seed=0, n=12, wide=.40, mats=('oak', 'fig', 'oak')):  # an old broad oak: thick trunk, spreading boughs, a heavy broken crown
    a0 = seed * 1.9; f = (x + cos(a0) * h * .03, y + sin(a0) * h * .03, z + h * .30); m.lathe(x, y, z - .02, [(h * .10, 0), (h * .066, h * .09), (h * .058, h * .3)], 7, '#6b4a33', plan=lambda a: 1 + .16 * sin(a * 3 + seed))
    for i in range(n):
        t = (i + .5) / n; a = i * 2.4 + seed; q = h * wide * math.sqrt(1 - (1 - t) ** 2) * (.86 + .25 * rnd(i, seed)); X, Y, Z = x + cos(a) * q, y + sin(a) * q * .95, z + h * (.50 + .36 * (1 - t) + .05 * rnd(i, seed + 2))
        if i % 2: m.tube([f, ((f[0] + X) / 2, (f[1] + Y) / 2, z + h * .42), (X, Y, Z)], h * .03, '#6b4a33', 4, r1=h * .012)
        clump(m, X, Y, Z, h * (.165 + .045 * rnd(i, seed + 1)), mats[i % len(mats)], seed * 7 + i, .78)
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
        m.box(0, 0, 0, w * 1.03, d * 1.03, h * .25, foot, k=.3); a, b, H, t, r = w / 2, d / 2, h + .022, .013, h; o = [(-a, -b), (a, -b), (a, b), (-a, b)]; q = [(-a + t, -b + t), (a - t, -b + t), (a - t, b - t), (-a + t, b - t)]
        for i in range(4): j = (i + 1) % 4; m.face([(*o[i], 0), (*o[j], 0), (*o[j], H), (*o[i], H)], wash, k=.35); m.face([(*o[i], H), (*o[j], H), (*q[j], H), (*q[i], H)], wash, k=.35); m.face([(*q[j], r), (*q[i], r), (*q[i], H), (*q[j], H)], wash, k=.35)
        m.face([(*c, r) for c in q], 'roof' if seed % 3 else 'roofpale', k=.35); dx = (rnd(seed, 1) - .5) * w * .4; dh = min(.07, h * .62); m.face([(dx - .018, -b * 1.03 - .003, .0), (dx + .018, -b * 1.03 - .003, .0), (dx + .018, -b * 1.03 - .003, dh), (dx - .018, -b * 1.03 - .003, dh)], DARK); m.box(dx, -b - .006, dh, .052, .016, .009, 'timber', k=.1) if h > .1 else m.face([(dx - .026, -b - .004, dh), (dx + .026, -b - .004, dh), (dx + .026, -b - .004, dh + .009), (dx - .026, -b - .004, dh + .009)], 'timber')
        for e in range(3): X = -a * .7 + e * a * .7; m.box(X, -b - .005, h - .022, .009, .02, .009, 'timber', k=.1) if w > .16 else m.face([(X - .005, -b - .0015, h - .02), (X + .005, -b - .0015, h - .02), (X + .005, -b - .0015, h - .010), (X - .005, -b - .0015, h - .010)], 'timber')
        for e in (-1, 1): X = e * (a + .0015); v = [(X, -b * .2 - .01, h * .55), (X, -b * .2 + .01, h * .55), (X, -b * .2 + .01, h * .55 + .026), (X, -b * .2 - .01, h * .55 + .026)]; m.face(v if e > 0 else v[::-1], DARK)
        up = rnd(seed, 2) > .6 if upper is None else upper; s = 1 if rnd(seed, 3) > .5 else -1
        if up: cot(m, s * w * .2, d * .16, h, w * .5, d * .55, h * .6, wash, 0, seed + 31, wash, False, False)
        if things:
            g = rnd(seed, 4); X, Y = -s * w * .22, -d * .1
            if g < .3: shade(m, X, Y, h, w * .4, d * .5, .045, ['red', 'linen', 'blue', 'ochre'][int(rnd(seed, 5) * 4)])
            elif g < .55: m.box(X, Y, h + .001, w * .34, d * .4, .006, ['figs', 'flour', 'barley'][int(rnd(seed, 6) * 3)], k=.2)
            elif g < .85: [pot(m, X + (i - .5) * .035, Y, h, .042, ['clay', 'claypale'][i], 5) for i in range(2)]
def town(m, *a): return swapped('house', cot, lambda: packed(m, *a))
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
    for a in (-1, 1): q = [(x, y - d / 2, z + h - .008), (x + a * w / 2, y - d / 2, z + h + .004), (x + a * w / 2, y + d / 2, z + h + .004), (x, y + d / 2, z + h - .008)]; m.face(q if a > 0 else q[::-1], cloth, k=.2)
def person(m, x, y, z, c=0, h=.085, turn=0, load=None):  # the shared townsman in half the faces
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.0155, .036), (.0185, .057), (.006, .067)], 6, CLOTHES[c % 7], k=.1); m.lathe(0, 0, .063, [(.007, 0), (.0115, .011), (.0, .024)], 6, ['#33231b', '#e9dcc0', '#33231b', '#9b3b32'][c % 4], k=.1); m.box(0, -.0085, .068, .012, .006, .011, '#a9744c')
        for q in (-1, 1): m.tube([(q * .016, 0, .057), (q * .022, -.014, .034)], .005, CLOTHES[c % 7], 3)
        if load == 'jar': pot(m, 0, 0, .084, .042, 'clay', 5)
        if load == 'staff': m.tube([(.024, -.014, 0), (.022, -.012, .09)], .0025, 'timber', 3)
def scrub(m, x, y, z, r, seed=0, mats=('oak', 'olive', 'fig')):
    for i in range(3): a = i * 2.1 + seed; clump(m, x + cos(a) * r * .6, y + sin(a) * r * .5, z + r * .25, r * (.55 + .3 * rnd(i, seed)), mats[(i + seed) % len(mats)], seed + i, .75, 6, 3)
def pot(m, x, y, z, h=.05, mat='clay', seg=7): m.lathe(x, y, z, [(h * .12, 0), (h * .33, h * .35), (h * .36, h * .62), (h * .14, h * .86), (h * .2, h), (0, h * .97)], seg, mat, k=.15)
def basket(m, x, y, z, r, what='#5a1f4a', h=None, mat='thatch'):
    h = h or r * 1.1; m.lathe(x, y, z, [(r * .7, 0), (r, h), (r * .88, h), (0, h * .9)], 9, mat, k=.12)
    for i in range(5): a = i * 1.26; clump(m, x + cos(a) * r * .45, y + sin(a) * r * .45, z + h * .95, r * .42, what, i, .7, 5, 3)
def folk(m, x, y, z, h=.16, turn=0, cloth='#9b3b32', hands=((-.2, -.16, .5), (.2, -.16, .5)), head='#3a271c', stride=.08, sash=None, skin='#a9744c', sit=False, bend=0):  # a figure large enough to have legs and arms; faces -y; hands in parts of its height
    with m.at(x, y, z, turn, h):
        for q in (-1, 1): m.tube([(q * .06, 0, .42), (q * .07, -.02 * q, .2), (q * .07, -q * stride, 0)], .042, skin, 5, r1=.032) if not sit else m.tube([(q * .07, 0, .12), (q * .1, -.2, .16), (q * .09, -.28, .02)], .045, skin, 5, r1=.032)
        with m.at(0, 0, -.3 if sit else 0), m.at(0, 0, .4, 0, 1, bend), m.at(0, 0, -.4):
            fl = lambda a: 1 - .28 * abs(sin(a)); m.lathe(0, 0, .26, [(.155, 0), (.115, .28), (.135, .48), (.06, .565)], 8, cloth, k=.5, plan=fl); m.lathe(0, 0, .52, [(.125, 0), (.13, .02), (.12, .045)], 8, sash or '#e9dcc0', k=.5, plan=fl)
            m.lathe(0, -.005, .80, [(.04, 0), (.072, .06), (.074, .12)], 7, skin, k=.5); m.lathe(0, .008, .895, [(.084, 0), (.088, .05), (.05, .1), (0, .115)], 7, head, k=.5)
            for q, (a, b, c) in zip((-1, 1), hands): m.tube([(q * .125, 0, .74), ((q * .17 + a) / 2 + q * .04, b * .35, (.70 + c) / 2 - .03), (a, b, c)], .036, skin, 5, r1=.027)
def sheaf(m, x, y, z, h, lean=0, turn=0):
    with m.at(x, y, z, turn, h, 0, lean): m.lathe(0, 0, 0, [(.26, 0), (.15, .42), (.16, .5), (.30, .92), (0, 1.02)], 8, 'goldthatch', k=.9, plan=lambda a: 1 + .1 * sin(a * 4)); m.lathe(0, 0, -.004, [(.255, 0), (.0, .012)], 8, '#e3c987', inside=True); m.lathe(0, 0, .40, [(.165, 0), (.18, .05), (.165, .1)], 8, '#7a5a2c')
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
    m.mesh(f, 5, 5, mat, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .008, p[1], p[2]))(f(1 - u, v)), 5, 5, mat, k=.3, uv=(1, 1)); m.tube([(x, -w * .55, z1), (x, w * .55, z1)], .012, 'timber', 5)
    for s in (-1, 1): m.tube([(x + .0, s * w * .5, z0), (x - .22, s * w * .22, .17)], .004, '#e9dcc0', 3)
def trader(m, x, y, z, L, turn=0, cloth='red', up=True, horse=True, cargo=True):  # a round-bellied merchantman; built at length 1 and shrunk
    with m.at(x, y, z, turn, L):
        hull, dk = ship(m, 1, .17, .17, side=('timber', '#8d2f2a', '#d8b56a'), n=10, w=3, rise=1.25); m.tube([(0, 0, .03), (0, 0, .82)], .014, 'timber', 6); m.tube([(0, 0, .80), (.48, 0, .28)], .004, '#d8c8a0', 3); m.tube([(0, 0, .80), (-.48, 0, .28)], .004, '#d8c8a0', 3)
        if up: lightsail(m, .018, .30, .74, .56, cloth)
        else: m.tube([(0, -.30, .70), (0, 0, .71), (0, .30, .70)], .010, 'timber', 5); [m.tube([(.015, -.26 + i * .13, .675), (.015, -.13 + i * .13, .675)], .022, 'ochre', 5, r1=.018) for i in range(4)]
        a, b = hull(1, 1, 1), hull(0, 1, 1)
        if horse: m.tube([(a[0] - .03, 0, a[2] - .05), (a[0] + .02, 0, a[2] + .06), (a[0] + .03, 0, a[2] + .14)], .032, 'timber', 6, r1=.024); m.tube([(a[0] + .01, 0, a[2] + .15), (a[0] + .11, 0, a[2] + .10)], .027, 'timber', 6, r1=.014)
        m.tube([(b[0] + .02, 0, b[2] - .03), (b[0] - .02, 0, b[2] + .09), (b[0] + .07, 0, b[2] + .16)], .025, '#d8b56a', 5, r1=.012); m.box(-.33, 0, dk(.17) - .01, .14, .17, .07, 'timberpale', k=.2)
        for s in (-1, 1): m.tube([(-.36, s * .12, .26), (-.44, s * .19, .0)], .012, 'timberpale', 4)
        if cargo:
            for i in range(6): pot(m, -.15 + (i % 3) * .12 + (.04 if i > 2 else 0), -.055 + .11 * (i // 3), dk(.5) - .005, .15, ['clay', 'claypale'][i % 2], 5)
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
    m = Model('oakhamlet'); m.smooth = 80; cx, cy = -.05, .22; rim = rim_of(.98, 1.08, .66, .06, 3)
    B = [(1, -.012, -.012, 'tell'), (.94, .02, .025, 'tell'), (.82, .05, .09, 'turf'), (.805, .125, .10, 'terrace'), (.675, .135, .17, 'redearth'), (.66, .215, .18, 'terrace'), (.545, .225, .25, 'turf'), (.53, .305, .26, 'terrace'), (.30, .315, .315, 'court'), (0, .32, .32, 'court')]
    def w(a): return smooth(-.25, .15, cos(a + pi / 2 - .1) + .18)
    def prof(a, i): t, zt, zs, _ = B[i]; g = w(a); return (t * (1 + (.07 * noise3(cos(a) * 3, sin(a) * 3, 0, 8) if 1 < i < 8 else 0)), zt * g + zs * (1 - g))
    def P(a, i): t, z = prof(a, i); r = rim(a) * t; return (cx + cos(a) * r, cy + sin(a) * r, z + (.02 * noise3(cos(a) * 9, sin(a) * 9, i, 4) * (1 - w(a)) if 0 < i < 8 else 0))
    n = 72
    for i in range(1, len(B)):
        for j in range(n):
            a, b = j * 2 * pi / n, (j + 1) * 2 * pi / n; q = [P(a, i - 1), P(b, i - 1), P(b, i), P(a, i)][:4 if i < len(B) - 1 else 3]; mat = B[i][3]; g = w((a + b) / 2)
            if g < .5 and mat in ('terrace', 'redearth'): mat = 'turf'
            m.face(q, mat, k=.35 if mat == 'terrace' else .6, uv=None if mat == 'terrace' else [(v[0] / .6, (v[1] + v[2]) / .6) for v in q])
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
    for i, (x, y, h) in enumerate(((-.66, .34, .50), (.52, .48, .54), (-.10, .70, .50), (.58, .08, .38), (-.76, -.02, .40))): bigoak(m, x, y, Z(x, y) - .01, h, i + 1, 13 if h > .45 else 11)
    # the terraces: olives, vines and barley on their shelves, and the way up
    climb(m, at(-1.95, .95), (*at(-1.84, .50)[:2], .315), 15, .085, 'honeysmall', .09)
    for i in range(18): x, y, z = at(-1.66 + (i % 9) * .15 + .07 * (i // 9), .775 - .062 * (i // 9)); m.tube([(x, y, z), (x, y, z + .035)], .005, 'timber', 3); clump(m, x, y, z + .045, .037, 'vine', i, .8, 6, 3)
    for i in range(4): x, y, z = at(-1.50 + i * .27, .602); tree3(m, x, y, z, .14, i) if i % 2 == 0 else clump(m, x, y, z + .03, .035, 'fig', i, .8, 6, 3)
    for i in range(10): x, y, z = at(-2.95 + (i % 5) * .17, .775 - .062 * (i // 5)); clump(m, x, y, z + .04, .038, 'vine', i + 20, .8, 6, 3)
    for i in range(8): x, y, z = at(-2.95 + i * .30, .535 + .012); m.hill(x, y, .022, .022, 'limecrag', i, seg=6, rows=2, z=z - .004) if i != 3 else None
    # the threshing yard, on its own round shelf
    X, Y = .58, -.54; m.hill(X, Y, .36, .09, 'tell', 4, seg=22, rows=4, rough=.2, flat=.55, z=-.008); terrace(m, oval(.235, .20, 20, 0, X, Y, .05, 2), .0, .115, 'dust'); m.lathe(X, Y, .117, [(.155, 0), (.15, .012), (.06, .017), (0, .016)], 20, 'goldthatch', k=.25, plan=lambda a: 1 + .05 * sin(a * 5))
    for i in range(15): a = i * 2 * pi / 15 + .2; m.box(X + cos(a) * .20, Y + sin(a) * .168, .115, .04, .024, .018 + .008 * rnd(i), 'limecrag', k=.2, turn=a + pi / 2, taper=.8)
    beast(m, X - .04, Y - .055, .13, 'ox', .15, .82, 0); beast(m, X - .03, Y - .005, .13, 'ox', .15, .82, 1); m.box(X + .03, Y - .03, .185, .012, .10, .008, 'timber', turn=.15); m.box(X - .145, Y - .05, .132, .08, .05, .008, 'timber', turn=.15); person(m, X - .145, Y - .05, .14, 2, .078, 1.7, 'staff')
    m.lathe(X + .08, Y + .07, .13, [(.05, 0), (.03, .03), (0, .046)], 9, 'grain', k=.2); person(m, X + .13, Y + .0, .13, 4, .078, -1.2, 'staff')
    for i in range(5): sheaf(m, X - .15 + i * .035, Y + .125 + .01 * (i % 2), .12, .075, .12 * (i % 3 - 1), i)
    # goats on the left slope, with their herd
    for i in range(7): x, y, z = at(-2.62 + i * .105, [.86, .91, .85, .90, .86, .92, .87][i]); beast(m, x, y, z, 'goat', i * 2.2, 1.25, i)
    x, y, z = at(-2.74, .88); person(m, x, y, z, 5, .08, .8, 'staff')
    for i, (x, y, r) in enumerate(((.92, .0, .06), (-.90, .10, .06), (-.22, -.80, .05), (.30, -.70, .045), (.86, .42, .05), (-.72, .58, .06), (.34, .76, .05))): scrub(m, x, y, Z(x, y), r, i)
    for i, (x, y) in enumerate(((-.44, -.72), (.12, -.80), (.96, .22), (-.94, .36))): rocks(m, x, y, Z(x, y), .06, 3, 'limecrag', i)
    return m, 1024

# ---------- 2 ----------
def hazor():
    """Hazor, the great city of the Canaanites: a mudbrick palace on a foot of black basalt, two huge column bases in its porch, a hall of standing pillars, and the town packed round them"""
    m = Model('hazor'); m.smooth = 32; T = .20
    top = [(-.94, .02), (-.90, -.26), (-.66, -.46), (-.34, -.55), (.02, -.56), (.34, -.53), (.62, -.42), (.82, -.24), (.98, -.02), (1.0, .17), (.84, .28), (.56, .36), (.26, .46), (-.08, .56), (-.46, .57), (-.78, .42), (-.92, .22)]
    W = inset(top, .035); tell(m, top, T, .24, 'tell', 'court', seed=9, n=84, rows=7, steep=1.5)
    n = len(W); G = (.46, -.452); mid = lambda i: ((W[i][0] + W[(i + 1) % n][0]) / 2, (W[i][1] + W[(i + 1) % n][1]) / 2); skip = [i for i in range(n) if math.hypot(mid(i)[0] - G[0], mid(i)[1] - G[1]) < .10]; gt = math.atan2(W[(skip[0] + 1) % n][1] - W[skip[0]][1], W[(skip[0] + 1) % n][0] - W[skip[0]][0])
    wall(m, W, T, .10, .055, 'basalt', 'mudwarm', towers=[i for i in range(0, n, 2) if i not in skip and (i - 1) not in skip], tw=.12, gap=skip, step=.07)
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
    awning(m, px - .27, py - .20, T + .012, .13, .12, .07, 'purple'); awning(m, px + .28, py - .17, T + .012, .10, .10, .065, 'blue'); [jar(m, px + .25 + i * .03, py - .15, T + .012, .045) for i in range(3)]; [palm2(m, px + s * .165, py - .105, T + .01, .18, i + 4, 9) for i, s in enumerate((-1, 1))]
    C.__exit__()
    # ---- the pillared storehouse: two rows of standing stones, its roof left off
    with m.at(.45, .17, T, -.20):
        L, D = .58, .22; m.box(0, 0, 0, L, D, .012, 'dust', k=.3)
        for s in (-1, 1): m.box(0, s * (D / 2), 0, L + .03, .032, .07 if s > 0 else .034, 'field', 'honeysmall', k=.25); m.box(s * (L / 2), 0, 0, .032, D - .03, .06, 'field', 'honeysmall', k=.25)
        for s in (-1, 1):
            for i in range(9): m.box(-L / 2 + .05 + i * (L - .1) / 8, s * .042, .01, .022, .022, .088 + .01 * rnd(i, s + 3), 'marble', k=.2, taper=.88, turn=(rnd(i, s) - .5) * .3)
        for i in range(12): pot(m, -L / 2 + .05 + i * .044, .085, .012, .045, ['clay', 'claypale', 'clay'][i % 3], 5)
        for i in range(4): m.lathe(-.20 + i * .13, -.078, .012, [(.02, 0), (.024, .015), (.012, .03), (0, .032)], 7, ['grain', 'linen'][i % 2], k=.1)
        person(m, .05, .0, .012, 1, .06, 1.4, 'jar'); person(m, -.12, .005, .012, 3, .06, 4)
    # ---- the town
    keep = [(.60, -.10, .035)]; well(m, .60, -.10, T, .025); person(m, .55, -.11, T, 0, .06); beast(m, .55, -.05, T, 'donkey', .4, .65, 0, 'clay')
    with m.at(0, 0, 0): solid = [quad(px, py - .03, .65, .63), quad(G[0] - sin(gt) * .09, G[1] + cos(gt) * .09, .34, .36, gt), quad(.45, .17, .66, .29, -.20)]
    k = town(m, inset(W, .034), T, .082, .008, 8, (.055, .095), ('mudwash', 'mudpale', 'mudwarm', 'lime', 'mudwash', 'mudwarm'), .05, keep, .3, 'basalt', 60, solid); print('hazor houses', k)
    # ---- the foot of the mound
    for i, (x, y) in enumerate(((-1.06, .18), (-.90, .58), (-.16, .76), (.62, .58), (1.14, .22), (.98, -.38), (-1.02, -.42))): tree3(m, x, y, .005, .17, i, 'olive' if i % 3 else 'almond')
    for i in range(3): person(m, [.50, .53, .58][i], [-.58, -.68, -.80][i], [T * .78, T * .46, .03][i], i + 2, .06, i * 2, 'jar' if i == 1 else None)
    beast(m, .60, -.72, T * .3, 'donkey', 1.9, .68, 1, 'claypale')
    return m, 1536

# ---------- 3 ----------
def dan():
    """The gate of Dan about 1750 BC: three mudbrick arches one behind another between two towers, set in an earth rampart, with a stone stair down, by the spring and its great trees"""
    m = Model('dan'); m.smooth = 80; F = .15; gx = -.14; sx, sy = .66, -.60; ry = .16
    def h(x, y):
        d = abs(x - gx); r = .36 * smooth(-.50, -.02, y - ry + .16) * (1 - smooth(.10, .58, y - ry + .0)) + .03; r *= 1 - .12 * abs(x); g = .03 + (F - .045) * smooth(-.62, -.14, y); g -= (g - .05) * smooth(.45, .85, y); g = min(g, .004 + .02 * smooth(-.62, -.72, y)) if d < .15 and y < -.17 else g; s = smooth(.27, .40, d); z = g * (1 - s) + r * s + .016 * noise3(x * 5, y * 5, 0, 2) * s
        w = 1 - smooth(.13, .27, math.hypot(x - sx, (y - sy) * 1.25)); return z * (1 - w) + .004 * w
    Z = land(m, rim_of(1.04, .90, .86, .06, 5), h, lambda x, y, z, s: 'tell' if z > .07 or s > .5 else 'turf', 76, 17, k=.55)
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
    reeds(m, sx - .14, sy + .10, .01, .10, 12, 2, .06); reeds(m, sx + .17, sy - .12, .01, .09, 10, 5, .05)
    for i, (x, y, k) in enumerate(((.90, -.36, .56), (.56, -.33, .46), (.96, -.72, .42), (-.84, -.48, .50), (-.62, .60, .46), (.66, .56, .5))): bigoak(m, x, y, Z(x, y) - .01, k, i + 2, 13, .40, ('fig', 'oak', 'leaf') if i % 2 else ('oak', 'fig', 'oak'))
    # ---- the town inside, people at the gate
    for i, (x, y, t) in enumerate(((-.40, .62, .1), (-.16, .66, -.05), (.08, .64, -.1), (.31, .60, -.2))): cot(m, x, y, max(.02, Z(x, y) - .02), .20, .15, .17, ['mudpale', 'mudwarm', 'mudwash'][i % 3], t, i + 3)
    sz = lambda y: F * min(1, max(0, (y + .62) / .445)) + .008
    for i, (x, y, c, l, t) in enumerate(((gx - .05, -.30, 0, None, .2), (gx + .05, -.44, 2, 'jar', 3.0), (gx - .06, -.52, 3, 'staff', .4), (gx, -.10, 1, 'staff', 0), (gx + .02, .10, 5, None, 1), (gx - .07, -.215, 4, 'staff', 0), (gx + .075, -.215, 4, 'staff', 0))): person(m, x, y, sz(y), c, .075, t, l)
    beast(m, gx + .08, -.72, .045, 'donkey', 2.0, .95, 0, 'claypale'); person(m, gx + .01, -.76, .04, 6, .075, 1.6); beast(m, gx - .10, -.74, .045, 'donkey', 1.2, .95, 1, 'red')
    person(m, sx - .18, sy - .05, .03, 0, .075, 1.3, 'jar'); person(m, sx - .24, sy + .04, .035, 1, .075, 2.0); [beast(m, .22 + .1 * i, -.72 + .05 * (i % 2), .03, 'sheep', .3 + i, 1, i) for i in range(3)]
    for i, (x, y) in enumerate(((-.60, -.36), (-.42, -.52), (.34, -.40), (-.92, .12), (.96, .22), (.10, .86))): scrub(m, x, y, Z(x, y), .05, i)
    for i, (x, y) in enumerate(((-.52, -.64), (.24, -.50), (-.76, -.12))): rocks(m, x, y, Z(x, y), .05, 3, 'limecrag', i)
    return m, 1024

# ---------- 4 ----------
def acco():
    """Acco: a walled harbour town on its point of land, with a stone quay, a breakwater and round-bellied merchant ships"""
    m = Model('acco'); m.smooth = 34; T = .085
    land(m, rim_of(1.10, .90, .40, .05, 7), lambda x, y: .016, 'sea', 52, 3, .06, -.05, .7, .93)
    coast = [(-.94, .30), (-.92, .02), (-.80, -.24), (-.62, -.46), (-.38, -.60), (-.16, -.62), (-.03, -.52), (.02, -.34), (.05, -.16), (.16, -.07), (.40, -.04), (.66, -.04), (.90, .04), (.96, .30), (.84, .58), (.50, .76), (.06, .82), (-.42, .76), (-.78, .58)]
    top = inset(coast, .05); tell(m, top, T, .085, 'kurkar', 'court', seed=3, n=64, rows=4, steep=1.2, rough=.09); shallows(m, coast, -.02, .085, .0178, 'pool', 1, 3, .30); shallows(m, coast, -.01, .030, .0192, '#b5dbd3', 2, 3, .28)
    for i in range(28): a, b = coast[i // 2 % 19], coast[(i // 2 + 1) % 19]; t = .25 + .5 * (i % 2); x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; (i // 2 in (0, 1, 2, 3, 4, 5, 12)) and m.hill(x + (rnd(i) - .5) * .06, y - .03 * rnd(i, 2), .035 + .03 * rnd(i, 4), (.03 + .03 * rnd(i, 3)), 'kurkar', i, seg=6, rows=2, rough=.5, z=.006)
    # the town wall, with a sea gate on the quay
    W = [(-.82, .28), (-.80, .03), (-.69, -.20), (-.52, -.38), (-.33, -.49), (-.17, -.49), (-.10, -.34), (-.07, -.14), (.03, .04), (.26, .09), (.52, .09), (.74, .14), (.78, .34), (.66, .52), (.38, .65), (.02, .70), (-.40, .65), (-.68, .50)]
    wall(m, W, T, .12, .05, 'honey', 'lime', towers=(0, 2, 5, 8, 11, 13, 15, 17), tw=.115, th=1.5, step=.088)
    with m.at(.39, .062, T): m.slab(rect(-.07, 0, .07, .17), [rarch(.07, .06)], .06, 'honeybig', k=.3, back=DARK); merlons(m, -.07, .07, .012, .169, 4, .02, .026, .02, 'honey'); [tower(m, s * .105, .02, 0, .085, .10, .20, 'honey', 'lime') for s in (-1, 1)]
    # the quay, paved, and the two arms of the harbour
    quay(m, (.10, -.12), (.86, -.05), .0, .12, T + .004, 'honeybig'); quay(m, (.03, -.50), (.075, -.16), .0, .10, T + .002, 'honeybig')
    for i in range(5): m.box(.16 + i * .15, -.172 + i * .0138, .01, .022, .02, .10, 'timber', k=.1)
    bw = [(-.02, -.55), (.10, -.69), (.28, -.755), (.47, -.735)]; mole(m, bw, .060, .062, 'honeybig', .0, 2, .16, 18, .25); mole(m, [(.90, -.02), (.96, -.20), (.92, -.38)], .055, .060, 'honeybig', .0, 4, .16, 9, .25)
    for i in range(20): u = i / 19; p = bw[min(2, int(u * 3))]; q = bw[min(2, int(u * 3)) + 1]; t = u * 3 - min(2, int(u * 3)); m.hill(p[0] + (q[0] - p[0]) * t + .03 * (rnd(i) - .5), p[1] + (q[1] - p[1]) * t - .065 - .015 * rnd(i, 2), .024 + .016 * rnd(i, 3), .035, 'kurkar', i, seg=6, rows=2, rough=.5, z=.004)
    tower(m, .475, -.73, .01, .10, .10, .19, 'honeybig', 'lime'); m.lathe(.475, -.73, .20, [(.02, 0), (.028, .02), (.02, .022), (0, .02)], 8, 'bronze', k=.1); m.lathe(.475, -.73, .218, [(.016, 0), (.012, .02), (0, .045)], 6, '#f2a33a')
    # ships
    trader(m, .38, -.45, .010, .40, -2.05, 'red'); trader(m, .66, -.225, .010, .36, .10, 'ochre', False); trader(m, .17, -.34, .010, .30, 1.47, 'blue', False, False); trader(m, .73, -.50, .010, .38, -2.1, 'ochre', True, True, False)
    for i, (x, y, t) in enumerate(((.56, -.52, 1.0), (-.46, -.735, .15))):
        with m.at(x, y, .012, t, .15): ship(m, 1, .17, .16, side=('timber', 'timberpale', 'timber'), n=8, w=2)
    # life on the quay
    for i in range(12): pot(m, .22 + (i % 7) * .032 + (.3 if i > 6 else 0), -.065 + (i % 2) * .028 + (.022 if i > 6 else 0), T + .004, .045, ['clay', 'claypale', 'clay'][i % 3], 5)
    for i in range(5): m.box(.76 + (i % 3) * .03, -.03 + .03 * (i // 3), T + .004, .026, .024, .022, 'timberpale', k=.1, turn=i)
    for i, (x, y, l) in enumerate(((.30, -.13, 'jar'), (.44, -.03, None), (.50, -.10, None), (.66, -.09, 'jar'), (.045, -.28, 'jar'), (.06, -.40, None), (.18, -.08, 'staff'), (.84, -.07, None))): person(m, x, y, T + .004, i, .07, i * 1.3, l)
    shade(m, .71, .015, T + .002, .11, .07, .07, 'red'); shade(m, .17, .0, T + .002, .09, .06, .07, 'blue')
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
        m.box(0, 0, 0, w, d, h, 'basalt', 'timber', k=.3, taper=.98); dx = (rnd(seed) - .5) * w * .4; m.box(dx, -d / 2 - .002, 0, .042, .012, h * .66, '#17110e', k=.1); m.box(dx, -d / 2 - .006, h * .66, .062, .018, .012, 'timberpale', k=.1); m.box(dx + (w * .28 if dx < 0 else -w * .28), -d / 2, h * .5, .024, .008, .026, '#17110e', k=.1)
        if flat: parapet(m, w * .98, d * .98, h - .001, 'basalt', .016, .022); m.box(0, 0, h, w * .9, d * .9, .006, 'roofpale', k=.3); return
        r = d * .46; o = .026; S = lambda a, b, n: [tuple(a[i] + (b[i] - a[i]) * j / n for i in range(3)) for j in range(n + 1)]; W, D = w / 2 + o, d / 2 + o
        for s in (-1, 1):
            f = lambda u, v, s=s: ((u - .5) * 2 * W * (1 - .16 * v) * s, -s * D * (1 - v) , h - .02 + (r + .02) * (1 - (1 - v) ** 1.25) + .008 * noise3(u * 9, v * 5, s, seed)); m.mesh(f, 5, 3, ['goldthatch', 'thatch'][seed % 3 == 1], k=.35)
            m.face([(s * W, -s * D, h - .02), (s * W, s * D, h - .02), (s * W * .84, 0, h + r)], 'goldthatch', k=.35)
        m.face([(-W, D, h - .021), (W, D, h - .021), (W, -D, h - .021), (-W, -D, h - .021)], 'timber'); m.tube([(-W * .86, 0, h + r + .004), (W * .86, 0, h + r + .004)], .012, 'thatch', 5)
def skiff(m, x, y, z, L, turn=0, sailc=None, netted=True, seed=0):  # an open fishing boat, drawn at length 1 and shrunk
    with m.at(x, y, z, turn, L):
        ship(m, 1, .17, .16, side=('timber', 'timberpale', '#c9a468'), n=10, w=4)
        if sailc: m.tube([(0, 0, .03), (0, 0, .78)], .014, 'timber', 5); lightsail(m, .018, .28, .74, .56, sailc)
        for i in (-.24, .06, .28): m.box(i, 0, .125, .05, .27, .02, 'timberpale', k=.2)
        if netted: clump(m, -.10, 0, .13, .13, '#cdb98c', seed, .6, 7, 3); clump(m, -.16, .04, .15, .08, '#a9946a', seed + 1, .6, 6, 3)
        for s in (-1, 1): m.tube([(.10, s * .10, .17), (.02, s * .42, .04)], .012, 'timberpale', 3)
def kinneret():
    """A fishing harbour on the Sea of Galilee: two curved breakwaters of black basalt, boats and their nets, fish on the drying racks, and dark stone houses under thatch"""
    m = Model('kinneret'); m.smooth = 55; T = .07
    land(m, rim_of(1.04, .74, .30, .05, 4), lambda x, y: .016, 'spring', 52, 3, .0, -.20, .7, .93)
    coast = [(-1.0, .16), (-.94, -.08), (-.80, -.20), (-.60, -.16), (-.38, -.05), (-.14, .0), (.12, .01), (.36, -.04), (.58, -.14), (.78, -.20), (.95, -.08), (1.02, .16), (.94, .44), (.66, .64), (.26, .74), (-.20, .74), (-.64, .64), (-.92, .44)]
    tell(m, inset(coast, .11), T, .13, 'tellbare', 'court', seed=6, n=72, rows=4, steep=1.0, rough=.05); shallows(m, coast, -.05, .075, .0178, 'pool', 3, 3, .10); shallows(m, coast, -.06, .006, .0192, '#b5dbd3', 5, 3, .08)
    for i in range(46):  # a beach of black boulders
        k = i / 46 * 10.5; a, b = coast[int(k)], coast[int(k) + 1]; t = k % 1; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        if not (-.30 < x < .30): m.hill(x + .05 * (rnd(i) - .5), y + .05 * (rnd(i, 1) - .3), .022 + .026 * rnd(i, 2), .02 + .03 * rnd(i, 3), 'basalt' if i % 3 else 'darkrock', i, seg=6, rows=2, rough=.5, z=.006)
    # the two arms, curving round to leave a narrow mouth
    def arm(pts, seed):
        mole(m, pts, .070, .066, 'basalt', .0, seed, .5, 24, .24); L = len(pts) - 1
        for i in range(40): u = i / 39 * L * .999; a, b = pts[int(u)], pts[int(u) + 1]; t = u % 1; s = 1 if i % 2 else -1; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy); m.hill(a[0] + dx * t + dy / l * s * .062, a[1] + dy * t - dx / l * s * (.040 + .034 * rnd(i, 9)), .024 + .020 * rnd(i, seed), .045 + .035 * rnd(i, seed + 1), 'darkrock' if i % 3 == 0 else 'basalt', i, seg=6, rows=2, rough=.5, z=.004)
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
            m.tube([(-.115, 0, .12), (.115, 0, .12)], .005, 'timber', 4); net(m, (-.095, 0, .118), (.095, 0, .118), (.10, -.075, .008), (-.10, -.075, .008), 8, 5, ['#e6d6ac', '#c9a06a', '#9db7a8'][i], .012, .0024)
    for r in range(3):
        with m.at(-.66 + r * .0, .04 + r * .055, T - .003, .12):
            for s in (-1, 1): m.tube([(s * .10, 0, -.01), (s * .10, 0, .085 + r * .01)], .005, 'timber', 4)
            m.tube([(-.11, 0, .08 + r * .01), (.11, 0, .08 + r * .01)], .004, 'timber', 4)
            for i in range(9): x = -.088 + i * .022; z = .078 + r * .01; m.both([(x, 0, z), (x + .008, -.003, z - .02), (x, 0, z - .042), (x - .008, .003, z - .02)], '#dfe6e6' if i % 3 else '#a9b9bd', .1)
    # the village
    for i, (x, y, w, d, h, t, fl) in enumerate(((-.64, .31, .22, .17, .12, .42, 0), (-.36, .28, .20, .16, .13, -.06, 0), (-.08, .36, .25, .17, .14, .10, 0), (.20, .29, .19, .16, .12, -.05, 1), (.47, .26, .23, .16, .125, -.24, 0), (.74, .19, .19, .15, .115, -.55, 0), (-.46, .54, .22, .16, .12, .1, 0), (-.18, .57, .21, .16, .12, 0, 1), (.10, .55, .23, .16, .13, -.04, 0), (.38, .49, .20, .16, .12, -.12, 0), (.64, .42, .22, .16, .11, -.28, 0))): rockhouse(m, x, y, T - .004, w, d, h, t, i, fl)
    for i in range(6): basket(m, -.24 + i * .042 + (.34 if i > 2 else 0), .20 - .01 * (i % 2), T, .019, '#c9d4d6')
    for i, (x, y, l) in enumerate(((-.26, .05, None), (-.03, .09, 'jar'), (.06, .16, None), (-.52, .10, None), (.40, .10, 'staff'), (-.48, .21, 'jar'), (.60, .09, None), (.30, .18, None), (-.02, -.08, 'jar'))): person(m, x, y, T if y > 0 else .06, i, .08, i * 1.7, l)
    for i, (x, y) in enumerate(((-.84, .22), (.90, .12), (-.76, .48), (.84, .36), (.24, .66), (-.32, .66))): palm2(m, x, y, T - .01, .26, i, 9) if i % 3 == 0 else tree3(m, x, y, T - .01, .19, i)
    reeds(m, -.86, -.20, .012, .11, 14, 1, .07); reeds(m, .84, -.22, .012, .11, 14, 4, .07)
    return m, 1024

# ---------- 6 ----------
def caves():
    """The caves of Carmel: a tall limestone cliff with three great mouths, people of the Stone Age at a fire below them, and scrub on the ledges"""
    m = Model('caves'); m.smooth = 58; m.leaf = 2
    top = lambda x: max(-.01, (.86 - .16 * (x + .25) ** 2) * (1 - abs(x) ** 3.4) ** .8 + .05 * noise3(x * 5, 1, 0, 3) * (1 - abs(x) ** 4) - .006)
    def Y(x, z):
        led = (z * 6.5 + .5 * noise3(x * 2, 0, 0, 5)) % 1; return .02 + .42 * abs(x) ** 2.6 + .15 * z + .035 * (led ** 3) + .11 * noise3(x * 2.3, z * 2.1, 0, 7) + .05 * noise3(x * 6, z * 5, 0, 2) + .02 * noise3(x * 15, z * 13, 0, 9) - .05 * math.exp(-((x - .2) / .09) ** 2) - .05 * math.exp(-((x + .29) / .07) ** 2)
    def mouth(x, w, spring, rise, seed, lean=0, n=14):
        r = w / 2; P = [(x - r, .035)] + [(x - r * cos(pi * i / n) + lean * sin(pi * i / n), spring + rise * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, .035)]; return [(a + .03 * noise3(a * 9, b * 9, 0, seed) * (b > .05), b + .03 * noise3(a * 9, b * 9, 4, seed) * (b > .05)) for a, b in P]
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
    K = 9
    def B(i, j): x = xs[i]; z = top(x); y0 = Y(x, z); s = j / K; bk = .46 + .30 * (1 - abs(x) ** 2.5) + .05 * noise3(x * 4, 0, 0, 6); return (x * (1 - .04 * s), y0 + (bk - y0 + .15) * s, out[i][1] if j == 0 else -.012 if j == K else max(-.012, (z + .012) * (1 - s ** 2.1) - .012 + .05 * noise3(x * 5, s * 4, 0, 8) * (1 - s) * (1 - x * x)))
    for i in range(N):
        for j in range(K): q = [B(i, j), B(i + 1, j), B(i + 1, j + 1), B(i, j + 1)]; m.face(q, 'tell' if j else 'limecrag', uv=[(p[0] / .6, (p[1] + p[2] * .6) / .6) for p in q])
    # the terrace before the caves
    g = lambda x, y: .036 * smooth(-.60, -.10, y) + .012 + .012 * noise3(x * 5, y * 5, 0, 1); Z = land(m, rim_of(1.0, .66, .42, .08, 8), g, lambda x, y, z, s: 'tellbare' if math.hypot(x * .8, y + .15) < .45 + .1 * noise3(x * 4, y * 4) else 'tell', 60, 11, 0, -.02, .55)
    for i in range(22): x = -.86 + 1.72 * i / 21; y = Y(x, .03) - .05 - .10 * rnd(i, 4); any(abs(x - a) < b for a, b in ((-.02, .2), (-.52, .12), (.46, .17))) or m.hill(x, y, .05 + .05 * rnd(i, 2), .05 + .08 * rnd(i, 3), 'limecrag', i, seg=7, rows=3, rough=.6, z=Z(x, y) - .012)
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
    bigoak(m, .80, -.28, Z(.80, -.28) - .01, .30, 2, 10, .42, ('olive', 'oak', 'oak'))
    return m, 1024

# ---------- 7 ----------
def winepress():
    """A winepress cut in the rock: people treading grapes on the upper floor, juice running by a channel to the settling vat and the deep vat of new wine, with jars and vines beside it"""
    m = Model('winepress'); m.smooth = 70; m.leaf = 1; cap = .11; up = .235
    Z = land(m, rim_of(1.04, .86, .84, .07, 2), lambda x, y: .02 + .006 * noise3(x * 5, y * 5), lambda x, y, z, s: 'redearth' if y > .36 + .1 * noise3(x * 3, 1) or (x > .60 + .06 * noise3(y * 4, 2) and y > -.34) else 'tellbare', 60, 12)
    lo = [(-.66, -.12), (-.60, -.38), (-.34, -.52), (-.02, -.56), (.26, -.52), (.46, -.36), (.50, -.10), (.44, .16), (.0, .30), (-.50, .22)]; T1 = quad(-.26, -.21, .17, .14); T2 = quad(.14, -.28, .40, .29)
    swapped('deck', deck2, lambda: tell(m, lo, cap, .10, 'limecrag', 'limecrag', [T1, T2], 3, 5, .07, 56, 1.2))
    hi = [(-.70, .04), (-.60, -.05), (-.30, -.065), (.02, -.065), (.34, -.05), (.42, .10), (.40, .36), (.22, .50), (-.16, .54), (-.52, .50), (-.70, .30)]; F = [(-.61, .03), (-.29, .03), (-.29, -.035), (-.225, -.035), (-.225, .03), (.33, .03), (.33, .42), (-.61, .42)]
    swapped('deck', deck2, lambda: (tell(m, hi, up, .07, 'limecrag', 'limecrag', [F], 5, 4, .06, 56, 1.3), pit(m, F, up - .001, .05, 'chalk', 'wine', .4)))
    for i in range(90):  # the trodden heap of grapes
        x, y = -.57 + .86 * rnd(i, 1), .06 + .33 * rnd(i, 2); m.lathe(x, y, up - .052, [(.022 + .014 * rnd(i, 3), 0), (.014, .012), (0, .016)], 5, ['#7c2350', '#4b1a4a', '#93345a', '#6a7a34'][i % 4])
    # channel and vats
    m.box(-.2575, -.085, up - .075, .10, .11, .030, 'chalk', k=.3); m.box(-.2575, -.088, up - .046, .046, .115, .004, 'wine', k=.3); [m.box(-.2575 + s * .038, -.085, up - .046, .022, .11, .020, 'chalk', k=.3) for s in (-1, 1)]
    m.tube([(-.2575, -.143, up - .045), (-.2575, -.165, up - .075), (-.2575, -.172, .05)], .011, '#a02a52', 6, r1=.008)
    for q, d, lvl in ((T1, .12, .035), (T2, .17, .042)): pit(m, q, cap - .001, d, 'chalk', 'wine', .4); deck(m, inset(q, .001), cap - lvl, 'wine')
    for (x, y, w, d) in ((-.26, -.21, .17, .14), (.14, -.28, .40, .29)):
        for s in (-1, 1): m.box(x, y + s * (d / 2 + .016), cap - .004, w + .064, .032, .018, 'chalk', k=.3); m.box(x + s * (w / 2 + .016), y, cap - .004, .032, d, .018, 'chalk', k=.3)
    m.box(-.118, -.235, cap - .003, .13, .045, .019, 'chalk', k=.3); m.box(-.118, -.235, cap + .014, .125, .022, .004, 'wine', k=.3)
    for i in range(3): m.box(.305 - i * .0, -.385 + i * .035, cap - .17, .06, .035, .15 - i * .035, 'chalk', k=.3)
    # treaders, holding to a pole on two posts
    for x in (-.60, .32): m.tube([(x, .24, up - .05), (x, .24, up + .235)], .012, 'timber', 5)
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
    for r in range(3):
        for i in range(9):
            x = -.80 + i * .20 + .05 * (r % 2); y = .575 + r * .088
            if (x / 1.0) ** 2 + (y / .84) ** 2 > .86: continue
            m.tube([(x, y, 0), (x, y, .15)], .007, 'timber', 4); clump(m, x, y, .095, .070, 'vine', i + r * 9, .78, 7, 4); clump(m, x + .09, y + .01, .085, .055, 'vine', i + r * 9 + 50, .75, 6, 3); m.hill(x + .02, y - .062, .017, .04, '#4b1a4a', i, seg=5, rows=2, z=.05)
    for i in range(4): x, y = .76 + .07 * (i % 2), -.20 + i * .14; m.tube([(x, y, 0), (x, y, .13)], .007, 'timber', 4); clump(m, x, y, .09, .072, 'vine', i + 80, .78, 7, 4); m.hill(x - .05, y - .045, .018, .04, '#4b1a4a', i, seg=5, rows=2, z=.04)
    fig(m, -.86, .36, .01, .34, 3); rocks(m, -.50, -.62, .012, .08, 5, 'limecrag', 3); rocks(m, .36, -.66, .012, .06, 4, 'limecrag', 8); scrub(m, -.14, -.68, .015, .06, 3)
    return m, 1024

# ---------- 8 ----------
def threshing():
    """A threshing floor at harvest: oxen drawing a sledge round over the barley, winnowers tossing the chaff, stacked sheaves and the heap of clean grain"""
    m = Model('threshing'); m.smooth = 60; X, Y, R = -.06, -.10, .56; H = .20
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
    # barley still standing behind
    for r in range(4):
        y = .555 + r * .06; w = 1.0 * math.sqrt(max(0, 1 - (y / .86) ** 2)) * .88
        for i in range(int(w * 2 / .07)): x = -w + .07 * (i + .5); (x < -.02 or x > .72 or r >= 2) and y + .0 * x > .5 and not (x < -.3 and r == 0) and [m.both([(x + e * .016 - .010, y + .02 * (e % 2), 0), (x + e * .016 + .010, y + .02 * (e % 2), 0), (x + e * .022 + .012 * rnd(i, e), y - .012 + .02 * (e % 2), .12 + .035 * rnd(i * 5 + e, r))], ['#f2d685', '#dcb658', '#f7e3a4', '#cdbd62'][(i + e) % 4]) for e in (-2, -1, 0, 1, 2, 3)]
    return m, 1024
