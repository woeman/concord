"""The north and the Jordan valley: Beth Shean, Tel Rehov's beehives, Gilboa, Dor, Sharon, Dothan, Samaria, Tirzah and the valley's figs."""
from parts import *

# ---------- so that every side bears looking at (set_plain.py borrows these) ----------
class Model(Model):  # sheets with two real sides: the kit's own both() lays two faces on the same corners, and one of them is lost when corners are joined
    flat = False
    def both(s, pts, mat, k=.3):
        if s.flat: return s.leaf(pts, mat, k)
        P = [Vector(p) for p in pts]; n = Vector((0, 0, 0))
        for a, b in zip(P, P[1:] + P[:1]): n += Vector(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
        n = (n.normalized() if n.length else Vector((0, 0, 1))) * (.0009 / max(1e-6, s.M[-1].to_scale().x)); s.face(pts, mat, k=k); s.face([tuple(p - n) for p in P[::-1]], mat, k=k)
    def leaf(s, pts, mat, k=.3):  # one face, turned to the sky
        P = [s.M[-1] @ Vector(p) for p in pts]; s.face(pts if sum(a.x * b.y - b.x * a.y for a, b in zip(P, P[1:] + P[:1])) >= 0 else pts[::-1], mat, k=k)
    def palm(s, *a, **k): s.flat = True; super().palm(*a, **k); s.flat = False
def sheet(m, f, nu, nv, mat, off=(0, .0016, 0), k=.1, uv=None):  # cloth that hangs: the back stands a hair behind the front
    m.mesh(f, nu, nv, mat, k=k, uv=uv); m.mesh(lambda u, v: tuple(a + b for a, b in zip(f(1 - u, v), off)), nu, nv, mat, k=k, uv=uv)
def soft(p, n=1):  # round the corners of a plan
    for _ in range(n): p = [q for a, b in zip(p, p[1:] + p[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return p
def hole(m, w, d, side, u, z, a, h, mat=DARK, out=.002, k=.1):  # a window or door painted dark on one wall of a w by d house. side: 0 front, 1 right, 2 back, 3 left
    X, Y = ((1, 0), (0, 1), (-1, 0), (0, -1))[side]; D = (d if side % 2 == 0 else w) / 2 + out; m.face([(X * (u + q * a / 2) + Y * D, Y * (u + q * a / 2) - X * D, e) for q, e in ((-1, z), (1, z), (1, z + h), (-1, z + h))], mat, k=k)
def hood(m, w, d, side, u, z, a, mat='timber', o=.011, h=.008):  # the beam over a door
    with m.at(0, 0, 0, side * pi / 2): D = -(d if side % 2 == 0 else w) / 2; m.face([(u - a / 2, D - o, z), (u + a / 2, D - o, z), (u + a / 2, D - o, z + h), (u - a / 2, D - o, z + h)], mat, k=.1); m.face([(u - a / 2, D - o, z + h), (u + a / 2, D - o, z + h), (u + a / 2, D + .001, z + h), (u - a / 2, D + .001, z + h)], mat, k=.1)
def rug(m, w, d, side, u, z, a=.05, l=.045, mat='red', t=.012):  # a cloth put out to air over the edge of a roof
    with m.at(0, 0, 0, side * pi / 2): D = -(d if side % 2 == 0 else w) / 2; m.face([(u - a / 2, D - .003, z - l), (u + a / 2, D - .003, z - l), (u + a / 2, D - .003, z + .003), (u - a / 2, D - .003, z + .003)], mat, k=.12); m.face([(u - a / 2, D - .003, z + .003), (u + a / 2, D - .003, z + .003), (u + a / 2, D + t + .002, z + .003), (u - a / 2, D + t + .002, z + .003)], mat, k=.12)
def stubs(m, w, d, side, z, n, l=.02, s=.008, mat='timber'):  # roof beams poking from a wall
    with m.at(0, 0, 0, side * pi / 2):
        W, D = (w, d) if side % 2 == 0 else (d, w)
        for i in range(n):
            x = ((i + .5) / n - .5) * W * .94; y = -D / 2; a = s / 2; P = [(x - a, y - l, z), (x + a, y - l, z), (x + a, y - l, z + s), (x - a, y - l, z + s)]; Q = [(p[0], y + .001, p[2]) for p in P]; m.face(P, '#b98a56', k=.1); m.face([P[3], P[2], Q[2], Q[3]], mat, k=.1); m.face([P[1], Q[1], Q[2], P[2]], mat, k=.1); m.face([Q[0], P[0], P[3], Q[3]], mat, k=.1)
def rungs(m, x, y, z, h, turn=0, lean=.3, w=.045):  # a light ladder, its top away from you
    with m.at(x, y, z, turn):
        for s in (-1, 1): m.tube([(s * w / 2, 0, 0), (s * w * .42, h * lean, h)], w * .09, '#8f6238', 3)
        n = max(3, round(h / .032))
        for i in range(1, n): t = i / n; m.both([(-w * .47, h * lean * t, h * t - .0025), (w * .47, h * lean * t, h * t - .0025), (w * .47, h * lean * t, h * t + .003), (-w * .47, h * lean * t, h * t + .003)], '#b98a56', k=.1)
def line(m, x, y, z, w, h, turn=0, n=3, seed=0, cloths=('#9b3b32', '#ece2cc', '#3f6186', '#c08a3e', '#e6d3ae')):  # washing out to dry between two posts
    with m.at(x, y, z, turn):
        for s in (-1, 1): m.tube([(s * w / 2, 0, -.005), (s * w / 2 * 1.02, 0, h * 1.06)], h * .035, 'timber', 3)
        m.both([(-w / 2, 0, h * .985), (w / 2, 0, h * .985), (w / 2, 0, h), (-w / 2, 0, h)], '#c9b48c', k=.1); u = w * .92 / n
        for i in range(n):
            a = u * (.62 + .26 * rnd(i, seed)); l = h * (.42 + .28 * rnd(i, seed + 1)); X = -w * .46 + u * (i + .5); b = h * .07 * (1 if i % 2 else -1); c = cloths[int(rnd(i, seed + 2) * len(cloths))]; m.both([(X - a / 2, -.001, h), (X, b, h * .98), (X, b * 1.5, h - l * 1.03), (X - a / 2 * .96, -b * .4, h - l)][::-1], c, k=.1); m.both([(X, b, h * .98), (X + a / 2, -.001, h), (X + a / 2 * .97, -b * .5, h - l * .97), (X, b * 1.5, h - l * 1.03)][::-1], c, k=.1)
def keel(m, hull, n=14, mat='timber'):  # the bottom of a hull from ship(), which is left open there
    for i in range(n): m.face([hull(i / n, 0, 1), hull((i + 1) / n, 0, 1), hull((i + 1) / n, 0, -1), hull(i / n, 0, -1)], mat, k=.2)
def brow(m, x, y, r, h, mat, seed=0, seg=20, rows=5, z=0, e=.22, rough=.2, sq=1.0):  # a hill with a rounded crown
    top = math.sqrt(1 + e * e) - e
    def f(u, v): a = u * 2 * pi; t = 1 - v; n = fbm(cos(a) * t * 2 + seed * 3.3, sin(a) * t * 2, v * .7, seed); q = r * t * (1 + n * rough * 1.6 * min(1, v * 2 + .35) * min(1, t * 3)); return x + cos(a) * q, y + sin(a) * q * sq, z + h * (1 - (math.sqrt(t * t + e * e) - e) / top) * (1 + n * rough * .5 * min(1, v * 3))
    m.mesh(f, seg, rows, mat, k=.6); return f
def ledges(m, pts, mat='limecrag', seed=0, k=.3):  # worn rock standing out of a slope: for each (x, y, z, width, depth, height, turn) a low broken shelf with rounded shoulders
    for i, (x, y, z, w, d, h, t) in enumerate(pts):
        with m.at(x, y, z, t):
            n = 7; L = []
            for q, e in ((1.0, -.25), (.96, .45), (.80, .88)): L.append([(cos(j * 2 * pi / n) * w / 2 * q * (1 + .35 * (rnd(j + i * 9, seed) - .5)), sin(j * 2 * pi / n) * d / 2 * q * (1 + .35 * (rnd(j + i * 9, seed + 1) - .5)), h * e * (1 - .3 * rnd(j + i * 5, seed + 2) * (e > .5))) for j in range(n)])
            for A, B in zip(L, L[1:]):
                for j in range(n): q = (j + 1) % n; m.face([A[j], A[q], B[q], B[j]], mat, k=k)
            for j in range(n): q = (j + 1) % n; m.face([L[-1][j], L[-1][q], (0, 0, h)], mat, k=k)
def logs(m, x, y, z, n, l, r, turn=0):  # a stack of cut wood
    with m.at(x, y, z, turn):
        k = i = 0
        while n > 0:
            for q in range(n): m.tube([(-l / 2 + .006 * rnd(i, 1), (q - (n - 1) / 2) * r * 2.05, r + k * r * 1.75), (l / 2 - .006 * rnd(i, 2), (q - (n - 1) / 2) * r * 2.05, r + k * r * 1.75)], r, ['timber', '#7a5433', '#9c7146'][i % 3], 5, k=.1); i += 1
            n -= 1; k += 1
def backs(m, w, d, h, seed, life=.4, door=.3, beams=True):  # what the rear and the sides of a small house show: windows, a back door, beam ends, a rug in the sun, a ladder
    q = rnd(seed, 21); dw = q < door and h > .05
    if dw: u = (rnd(seed, 22) - .5) * w * .5; e = min(.06, h * .58); hole(m, w, d, 2, u, 0, .030, e, out=.0025); hood(m, w, d, 2, u, e, .044); hole(m, w, d, 2, -w * .30 if u > 0 else w * .30, h * .55, .016, .022)
    else: [hole(m, w, d, 2, s * w * .24, h * (.52 + .06 * (s > 0)), .016, .022) for s in (-1, 1)]
    if beams: [hole(m, w, d, 2, ((i + .5) / 4 - .5) * w * .9, h - .032, .008, .008, '#5d3f26', .003) for i in range(4)]
    if rnd(seed, 23) < life: sd = (2, 1, 3, 2)[seed % 4]; W = w if sd == 2 else d; rug(m, w, d, sd, (rnd(seed, 24) - .5) * W * .4, h, min(.055, W * .42), min(.045, h * .45), ['red', 'ochre', 'blue', 'linen', '#9b3b32', '#ece2cc'][int(rnd(seed, 25) * 6)])
    if rnd(seed, 26) < life * .35 and h > .06: rungs(m, -w * .28, d / 2 + h * .32, 0, h * 1.12, pi, .28, .036)
SKIN = ['#a9744c', '#8c5d3b', '#b98258', '#9a6840']; SASH = ['#e9dcc0', '#9b3b32', '#d9b25a', '#5b3626', '#e6d3ae', '#3f6186', '#d9c49a']
def person(m, x, y, z, c=0, h=.085, turn=0, load=None):  # someone at work: a belted robe with shoulders, a headcloth that falls behind, bent arms with hands. load: 'jar' on the head, 'staff' in the hand
    n = 8 if h > .14 else 6
    with m.at(x, y, z, turn, h / .085):
        a = CLOTHES[c % 7]; hd = ['#33231b', '#e9dcc0', '#4a3226', '#9b3b32', '#d9c49a', '#2b1d17'][c % 6]; sk = SKIN[c % 4]; m.lathe(0, 0, 0, [(.0218, 0), (.0158, .034), (.0161, .039), (.0172, .0540), (.0118, .0630), (.0055, .067)], n, a, k=.1, a0=pi / n, a1=2 * pi + pi / n, plan=lambda t: 1 + .14 * cos(2 * t), mats=[a, SASH[c % 7], a, a, sk])
        m.lathe(0, .0005, .0655, [(.0058, 0), (.0102, .007), (.0098, .0150), (.0050, .0208), (0, .0222)], 6, hd, k=.1); F = [(-.0058, -.0097, .0685), (.0058, -.0097, .0685), (.0050, -.0101, .0790), (-.0050, -.0101, .0790)]; m.face(F, sk, k=.1); m.face([F[1], (.0085, -.004, .0685), (.0080, -.004, .0790), F[2]], sk, k=.1); m.face([(-.0085, -.004, .0685), F[0], F[3], (-.0080, -.004, .0790)], sk, k=.1); m.face([F[3], F[2], (.0055, -.003, .0822), (-.0055, -.003, .0822)], hd, k=.1)
        if c % 6 in (1, 3, 4): m.face([(.0080, .0150, .051), (-.0080, .0150, .051), (-.0070, .0098, .079), (.0070, .0098, .079)], hd, k=.1)
        elif c % 2 == 0: m.face([(-.0045, -.0102, .0658), (.0045, -.0102, .0658), (.0056, -.0106, .0715), (-.0056, -.0106, .0715)], '#2b1d17', k=.1)  # a beard
        for q in (-1, 1):
            up = load == 'jar' and q > 0; P = [(q * .0165, 0, .0598), (q * .0265, -.001, .071), (q * .0165, -.002, .0865)] if up else [(q * .0158, .001, .0595), (q * .0208, -.003, .0455), (q * .0185, -.0155, .046 if load == 'staff' and q > 0 else .0405 - .004 * (c % 3))]
            m.tube(P, .0047, a, 4, r1=.0040); e, f = Vector(P[1]), Vector(P[2]); g = (f - e).normalized(); m.tube([tuple(f), tuple(f + g * .0062)], .0030, sk, 3, r1=.0022)
        if load == 'jar': jar(m, 0, 0, .0872, .04)
        if load == 'staff': m.tube([(.020, -.0235, 0), (.0195, -.0205, .096)], .0021, 'timber', 4)

# ---------- pieces used only here ----------
def strew(n, seed, rx, ry, x=0, y=0, bad=()):
    o = []; i = 0
    while len(o) < n and i < n * 30:
        i += 1; a = rnd(i, seed) * 2 * pi; r = math.sqrt(rnd(i, seed + 1)); p = (x + cos(a) * r * rx, y + sin(a) * r * ry)
        if all(math.hypot(p[0] - b[0], p[1] - b[1]) > b[2] for b in bad): o.append(p)
    return o
def land(m, rx, ry, h, mat, seed=0, holes=(), n=60, out=.20, wob=.16, y=0, k=.5):
    """ground that swells up so gently that its edge melts into the board: one unbroken surface, an uneven rim"""
    P = [(lambda a, q: (cos(a) * rx * q, y + sin(a) * ry * q))(i * 2 * pi / n, 1 + wob * fbm(cos(i * 2 * pi / n) * 1.7 + seed * 2.3, sin(i * 2 * pi / n) * 1.7, 0, seed)) for i in range(n)]
    L = [[(x * (1 - out * t / math.hypot(x, y_ - y)), y + (y_ - y) * (1 - out * t / math.hypot(x, y_ - y)), z) for x, y_ in P] for t, z in ((0, -.012), (.35, h * .42), (.68, h * .85), (1, h))]
    for a, b in zip(L, L[1:]):
        for i in range(n): j = (i + 1) % n; m.face([a[i], a[j], b[j], b[i]], mat, k=k)
    deck(m, [q[:2] for q in L[-1]], h, mat, holes, k=k)
def patch(m, x, y, rx, ry, z, mat, seed=0, n=18, k=.35, h=.0045): m.prism([(x + cos(a) * rx * q, y + sin(a) * ry * q) for a, q in ((i * 2 * pi / n, 1 + .30 * noise3(cos(i * 2 * pi / n) * 1.5 + seed, sin(i * 2 * pi / n) * 1.5, 0, seed)) for i in range(n))], z - .004, h + .004, mat, k=k)
def ass(m, x, y, z, k, turn=0, load=None, cloth='red', hide='#8f8072'):
    """a donkey k long, head to +x: short thick neck, long head, tall ears. load: a surface for its packs"""
    with m.at(x, y, z, turn, k):
        R = [[(px, cos(j * 2 * pi / 7) * r, .60 + dz + sin(j * 2 * pi / 7) * r * 1.1) for j in range(7)] for px, r, dz in ((-.50, .09, .02), (-.42, .155, 0), (-.05, .165, -.02), (.28, .15, 0), (.42, .10, .03))]
        for i in range(4):
            for j in range(7): q = (j + 1) % 7; m.face([R[i][j], R[i][q], R[i + 1][q], R[i + 1][j]], hide, k=.3)
        m.face(R[0][::-1], hide); m.tube([(.30, 0, .64), (.54, 0, .90)], .125, hide, 6, r1=.085); m.tube([(.50, 0, .93), (.78, 0, .76)], .088, hide, 6, r1=.055); m.tube([(.76, 0, .775), (.84, 0, .725)], .058, '#e6dccb', 6, r1=.045); m.tube([(-.49, 0, .66), (-.57, 0, .34)], .022, '#4a3f37', 4)
        for a in (-1, 1):
            m.tube([(.50, a * .045, .97), (.47, a * .085, 1.16)], .032, hide, 4, r1=.008)
            for b in (-.34, .32): m.tube([(b, a * .085, .58), (b + .01, a * .085, .02)], .048, '#6f6056', 4, r1=.030)
        m.box(-.04, 0, .755, .42, .30, .03, cloth, k=.3)
        if load: [m.box(-.04, a * .235, .40, .40, .15, .30, load, k=.25, bev=.03) for a in (-1, 1)]
def clump(m, x, y, z, r, mat, seed=0, seg=6, sq=.8):
    m.lathe(x, y, z, [(r * .55, 0), (r, r * .62 * sq), (r * .78, r * 1.25 * sq), (0, r * 1.62 * sq)], seg, mat, k=r * 2.6, plan=lambda a: 1 + .15 * sin(a * 2 + seed * 1.7) + .12 * sin(a * 3 + seed * 3.1))
def sprigs(m, x, y, z, r, mat, n, seed, l=.35):
    """loose leaves that break the outline of a crown"""
    for i in range(n): a = i * 2.4 + seed; e = -.25 + 1.5 * rnd(i, seed); c = Vector((cos(a) * cos(e), sin(a) * cos(e), sin(e) * .8)); s = Vector((-sin(a), cos(a), .4 * (rnd(i, seed + 3) - .5))) * r * l * .42; p = Vector((x, y, z)) + c * r * .8; m.leaf([tuple(p - s), tuple(p + s), tuple(p + c * r * l)], mat, k=r)
def tree(m, x, y, z, h, mat, seed=0, n=8, spread=.25, low=.36, bark='#4a332a', lean=.0, sprig=14, size=.16):
    """a trunk, bare boughs and a crown of many small heads"""
    X, Y = x + h * lean, y; M = mat if isinstance(mat, tuple) else (mat,); mat = M[0]; m.tube([(x, y, z - .01), ((x + X) / 2 + h * .02, y, z + h * .18), (X, Y, z + h * low)], h * .045, bark, 5, r1=h * .03)
    for i in range(n):
        a = i * 2.4 + seed; t = i / max(1, n - 1); q = h * spread * (1 - t ** 2.2) * (.8 + .4 * rnd(i, seed)); p = (X + cos(a) * q, Y + sin(a) * q, z + h * (low + .06 + .36 * t)); m.tube([(X, Y, z + h * low * .85), (p[0], p[1], p[2] + h * .05)], h * .016, bark, 3, r1=h * .007); clump(m, *p, h * (size + .035 * rnd(i, seed + 2)), M[i % len(M)], seed + i)
    sprig and sprigs(m, X, Y, z + h * (low + .28), h * (spread + size) * .95, mat, sprig, seed)
def tuft(m, x, y, z, h, seed=0, mat='grass', head=None, n=4):
    """a tuft of grass, or with head a few flowers"""
    for i in range(n):
        a = i * 1.7 + seed * 2.1; c, s = cos(a), sin(a); l = h * (.7 + .5 * rnd(i, seed)); p = (x + c * h * .35, y + s * h * .35, z + l); m.leaf([(x + c * h * .1 + s * h * .09, y + s * h * .1 - c * h * .09, z), (x + c * h * .1 - s * h * .09, y + s * h * .1 + c * h * .09, z), p], mat, k=.1)
        if head: m.lathe(p[0], p[1], p[2] - h * .06, [(h * .25, 0), (0, h * .09)], 4, head, k=.1, a0=i, a1=i + 2 * pi)
def ewe(m, x, y, z, k, turn=0, seed=0, kind='sheep', down=False, lie=False):
    """a light sheep or goat, k long, head to +x; down: grazing or drinking, lie: resting"""
    g = kind == 'goat'; hide = ['#2f2521', '#6e4630', '#3a2c26', '#cdb58e'][seed % 4] if g else ['#efe6d0', '#e4d5b6', '#f3ecda', '#d9c4a0'][seed % 4]; dark = '#2c211c' if g else ['#4a382d', '#d8c7a6', '#5a4234'][seed % 3]; B = .165 if g else .235; H = .02 if lie else (.44 if g else .33); zc = H + B * .95
    with m.at(x, y, z, turn, k):
        R = [[(px, cos(j * 2 * pi / 7) * B * r, zc + sin(j * 2 * pi / 7) * B * r * .95) for j in range(7)] for px, r in ((-.52, .45), (-.43, .88), (-.1, 1), (.26, .95), (.42, .55))]
        for i in range(4):
            for j in range(7): q = (j + 1) % 7; m.face([R[i][j], R[i][q], R[i + 1][q], R[i + 1][j]], hide, k=.3)
        m.face(R[0][::-1], hide); hx, hz = (.66, .20) if down else (.57, zc + (.34 if g else .24)); m.tube([(.30, 0, zc + .03), (hx, 0, hz)], B * .62, hide, 5, r1=B * .42); m.tube([(hx - .05, 0, hz + .02), (hx + (.08 if down else .20), 0, hz - (.16 if down else .07))], B * .46, dark if not g else hide, 5, r1=B * .25)
        for a in (-1, 1):
            m.both([(hx - .02, a * B * .3, hz + .05), (hx + .06, a * B * .3, hz + .03), (hx - .02, a * (B * .3 + .13), hz - .02)], dark, k=.2)
            if g: m.tube([(hx, a * .035, hz + .05), (hx - .07, a * .08, hz + .20), (hx - .19, a * .11, hz + .24)], .022, '#d8cbb0', 3, r1=.008)
            if not lie:
                for b in (-1, 1): m.tube([(b * .30, a * B * .5, H + .06), (b * .31, a * B * .5, 0)], .045, dark, 3, r1=.032)
        m.tube([(-.49, 0, zc + B * .3), (-.60, 0, zc + (.16 if g else -.16))], .03 if g else .07, hide, 4, r1=.015 if g else .05)
def hound(m, x, y, z, k, turn=0, hide='#b98a56'):
    with m.at(x, y, z, turn, k):
        m.tube([(-.36, 0, .42), (0, 0, .44), (.3, 0, .48)], .12, hide, 6, r1=.15); m.tube([(.28, 0, .5), (.46, 0, .74)], .1, hide, 5, r1=.09); m.tube([(.40, 0, .76), (.68, 0, .68)], .1, hide, 5, r1=.045); m.tube([(-.36, 0, .46), (-.6, 0, .72)], .04, hide, 4, r1=.015)
        for a in (-1, 1): m.both([(.40, a * .03, .82), (.46, a * .09, .80), (.41, a * .08, .96)], '#6d4a2c', k=.2); [m.tube([(b * .28, a * .08, .42), (b * .28 + .02, a * .08, 0)], .045, hide, 3, r1=.032) for b in (-1, 1)]
def pot(m, x, y, z, h=.05, mat='clay', fill=None, seg=7):
    """a simple storage jar"""
    m.lathe(x, y, z, [(h * .18, 0), (h * .38, h * .5), (h * .30, h * .78), (h * .15, h * .88), (h * .20, h)] + ([(0, h * .97)] if fill else [(h * .1, h * .93)]), seg, mat, k=.1, mats=[mat] * 4 + [fill or DARK])
def folk(m, x, y, z, c=0, h=.05, turn=0, load=None):
    """a light figure for the towns"""
    with m.at(x, y, z, turn, h / .085):
        a = CLOTHES[c % 7]; hd = ['#33231b', '#e9dcc0', '#33231b', '#9b3b32'][c % 4]; sk = SKIN[c % 4]; far = h < .056; m.lathe(0, 0, 0, [(.0225, 0), (.0165, .036), (.0195, .054), (.006, .067)], 5 if far else 6, a, k=.1, plan=lambda t: 1 + .14 * cos(2 * t)); m.lathe(0, 0, .064, [(.007, 0), (.0108, .010), (0, .0235)], 4 if far else 5, hd, k=.1, a0=.3, a1=.3 + 2 * pi); m.face([(-.0066, -.0112, .067), (.0066, -.0112, .067), (.0056, -.0116, .079), (-.0056, -.0116, .079)], sk, k=.1)
        for q in (-1, 1)[far and not load:]: up = load and q > 0; m.tube([(q * .0165, 0, .059), ((.018 if up else q * .021), (-.003 if up else -.014), (.087 if up else .038))], .0052, a, 3, r1=.0036)
        if load == 'jar': pot(m, 0, 0, .086, .042, 'clay', None, 5)
def urn(m, x, y, z, h=.04, mat='clay', *_):
    m.lathe(x, y, z, [(h * .2, 0), (h * .38, h * .5), (h * .14, h * .88), (h * .2, h), (0, h * .94)], 5, mat, k=.1, mats=[mat, mat, mat, DARK])
def basket(m, x, y, z, r, fill='#6b3550', seg=8, mat='thatch'):
    m.lathe(x, y, z, [(r * .72, 0), (r, r * .8), (r * .88, r * .82), (0, r * 1.05)], seg, mat, k=.1, mats=[mat, mat, fill])
def dots(m, w, d, z, nx, ny, r, mats, seed=0):
    """fruit laid out in rows"""
    for i in range(nx):
        for j in range(ny): a = rnd(i, seed + j); m.lathe(-w / 2 + w * (i + .5) / nx + (a - .5) * r, -d / 2 + d * (j + .5) / ny + (rnd(j, seed + i) - .5) * r, z, [(r * 1.08, 0), (0, r * .66)], 6, mats[int(a * len(mats))], k=.1)
def mat_of(m, x, y, z, w, d, turn=0, nx=7, ny=4, seed=0, mats=('#5b2c46', '#7a3b4e', '#8c5a3a', '#4b2440')):
    """a reed mat with figs drying on it"""
    with m.at(x, y, z, turn): m.box(0, 0, 0, w, d, .006, '#dcc488', k=.1); [m.box(s * w * .47, 0, .001, w * .05, d * 1.0, .0075, '#9b3b32', k=.1) for s in (-1, 1)]; dots(m, w * .86, d * .9, .008, nx, ny, min(w * .86 / nx, d * .9 / ny) * .40, mats, seed)
def ladder(m, x, y, z, h, turn=0, lean=.35, w=.055):
    """leaning away from the viewer"""
    with m.at(x, y, z, turn):
        for s in (-1, 1): m.tube([(s * w / 2, 0, 0), (s * w * .38, h * lean, h)], .0055, '#8f6238', 3)
        n = max(4, round(h / .035))
        for i in range(1, n): t = i / n; m.tube([(-w * .48, h * lean * t, h * t), (w * .48, h * lean * t, h * t)], .004, '#b98a56', 3)
def gable(m, x, y, z, w, d, h, mat='redtile', end='lime', turn=0, over=.012):
    """a pitched roof, its ridge along x"""
    with m.at(x, y, z, turn):
        a, b = w / 2 + over, d / 2 + over
        m.face([(-a, -b, 0), (a, -b, 0), (a, 0, h), (-a, 0, h)], mat, k=.2); m.face([(a, b, 0), (-a, b, 0), (-a, 0, h), (a, 0, h)], mat, k=.2); m.face([(a, -b, 0), (a, b, 0), (a, 0, h)], end, k=.2); m.face([(-a, b, 0), (-a, -b, 0), (-a, 0, h)], end, k=.2); m.tube([(-a, 0, h), (a, 0, h)], .005, '#b5532f', 4)
def pole(m, x, y, z, h, r, mat='marble', seg=8):
    """a light Roman column"""
    m.box(x, y, z, r * 3, r * 3, r * .8, mat, k=.2); m.lathe(x, y, z + r * .8, [(r, 0), (r * .86, h - r * 3.3), (r * 1.55, h - r * 1.7)], seg, mat, k=.2); m.box(x, y, z + h - r * .9, r * 3.2, r * 3.2, r * .9, mat, k=.2)
def scroll(m, x, y, z, h, r, mat='honeysmall', cap='lime', turn=0):
    """a square pier under the curling stone capital of the kings of Israel"""
    with m.at(x, y, z, turn):
        t = h - r * 3.6; m.box(0, 0, 0, r * 2, r * 1.8, t, mat, k=.2); m.box(0, 0, t, r * 2.5, r * 2.1, r * .4, cap, k=.1); m.slab([(-r * .9, t + r * .4), (r * .9, t + r * .4), (r * 1.9, t + r * 3.1), (-r * 1.9, t + r * 3.1)], [], r * 1.6, cap, k=.1); m.both([(-r * .5, -r * .12, t + r * .7), (r * .5, -r * .12, t + r * .7), (0, -r * .12, t + r * 2.2)], '#a98b5c', k=.1)
        for s in (-1, 1):
            with m.at(s * r * 1.65, r * 1.6, t + r * 1.75, 0, 1, pi / 2): m.lathe(0, 0, 0, [(r * 1.15, 0), (r * 1.15, r * 1.9), (r * .76, r * 1.95), (r * .34, r * 1.75), (0, r * 2.2)], 8, cap, k=.1, mats=[cap, cap, '#a98b5c', cap])
        m.box(0, r * .1, h - r * .55, r * 6, r * 2.4, r * .55, cap, k=.1)
def ledge(m, plan, z0, z1, top, face='terrace', hole=None, rim=.018, batter=.012, k=.35):
    """a step in a hillside held up by a stone wall. hole: where the next step stands"""
    p = plan if area(plan) > 0 else plan[::-1]; q = inset(p, batter); n = len(p); r = inset(q, rim)
    for i in range(n): j = (i + 1) % n; m.face([(*p[i], z0), (*p[j], z0), (*q[j], z1), (*q[i], z1)], face, k=k); m.face([(*q[i], z1), (*q[j], z1), (*r[j], z1 + .001), (*r[i], z1 + .001)], face, k=k)
    deck(m, r, z1, top, [hole] if hole else ())
def theatre(m, x, y, z, R, r, H, n=9, turn=0, seg=24):
    """a Roman theatre: a half round of seats rising away from -y, an arcade round the back, and the stage across the front"""
    with m.at(x, y, z, turn):
        P = [(R, 0), (R, H + .02), (R - .025, H + .02), (R - .025, H)]; u = (R - .025 - r) / n
        for i in range(n): a = R - .025 - u * (i + 1); b = H - (H - .025) * (i + 1) / n; P += [(a, H - (H - .025) * i / n), (a, b)]
        ms = ['honeysmall', 'marble', 'honeysmall'] + [q for i in range(n) for q in ('marble' if i != n // 2 else 'pave', '#b39c74')]; m.lathe(0, 0, 0, P, seg, 'marble', k=.3, a0=0, a1=pi, mats=ms)
        sh = P + [(r, 0)]
        for s in (-1, 1):
            with m.at(0, -.022, .005): m.slab([(s * a, b - .004 * (b < .001)) for a, b in sh], [], .020, 'honeysmall', k=.25)
        for q in range(5):  # the stairways that cut the seats into wedges
            a = pi * (.1 + .2 * q)
            for i in range(n): rr = R - .025 - u * (i + .72); zz = H - (H - .025) * (i + 1) / n; m.box(cos(a) * rr, sin(a) * rr, zz - .002, u * .55, .026, (H - .025) / n * .55, '#f6eeda', k=.1, turn=a)
        m.lathe(0, 0, 0, [(r, .012), (0, .013)], 22, 'mosaic', k=.1, a0=0, a1=pi)
        for i in range(13):  # the arcade round the back
            a = pi * (i + .5) / 13; m.box(cos(a) * (R + .012), sin(a) * (R + .012), 0, .03, .02, H * .97, 'honeybig', k=.2, turn=a); a += pi / 26
            if i < 12:
                with m.at(cos(a) * (R + .003), sin(a) * (R + .003), 0, a + pi / 2): [m.face([(c, -.004, d) for c, d in rarch(R * .125, H * (.5 * g + .25) + .01, 5, H * .5 * g + (.0 if not g else .012))][::-1], DARK, k=.2) for g in (0, 1)]
        w = R * 1.72; m.box(0, -r * .30, 0, w * .82, r * .50, .03, 'timberpale', k=.2); m.box(0, -r * .04, 0, w * .82, .014, .036, 'marble', k=.1)
        for i in range(9): m.box(-w * .37 + w * .74 * i / 8, -r * .04 + .009, .006, .016, .006, .02, DARK, k=.1)
        yb = -r * .62 - .03; hh = H * .62; m.box(0, yb - .02, 0, w, .05, hh, 'honeybig', 'pave', k=.25); m.box(0, yb - .02, hh - .002, w * 1.02, .062, .012, 'marble', k=.1)
        for s in (-1, 1): m.box(s * w * .47, yb + .035, 0, w * .1, .1, hh * 1.14, 'honeybig', 'redtile', k=.25)
        for i in range(9): X = -w * .38 + w * .76 * i / 8; i != 4 and pole(m, X, yb + .03, .03, hh * .72, .0085, ['#b9786a', '#e9dfd0', '#8f8f86'][i % 3], 7)
        for s in (-1, 1): m.box(s * w * .24, yb + .03, .03 + hh * .72, w * .32, .03, .012, 'marble', k=.1)
        for s in (-1, 0, 1): m.box(s * w * .285, yb - .0455, 0, .04, .006, hh * .5, DARK, k=.1); m.box(s * w * .285, yb - .0465, hh * .5, .06, .012, .012, 'marble', k=.1)
def pit_of(m, plan, z, depth, side, fluid, lip=.018, rim='lime', drop=.02):
    """the lined sides, the water and the raised edge of a pool left open by deck()"""
    pit(m, plan, z, depth, side, fluid, k=.3); o = inset(plan, -lip) if area(plan) > 0 else inset(plan[::-1], -lip); p = plan if area(plan) > 0 else plan[::-1]; n = len(p)
    for i in range(n): j = (i + 1) % n; m.face([(*o[i], z), (*o[j], z), (*o[j], z + .012), (*o[i], z + .012)], rim, k=.2); m.face([(*o[i], z + .012), (*o[j], z + .012), (*p[j], z + .012), (*p[i], z + .012)], rim, k=.2); m.face([(*p[j], z), (*p[i], z), (*p[i], z + .012), (*p[j], z + .012)], rim, k=.2)
def spikes(m, x, y, z, r, n, seed, mats=('#6b5638', '#8a7350', '#59603a')):
    """cut thorn, heaped"""
    for i in range(n): a = rnd(i, seed) * 2 * pi; e = .15 + rnd(i, seed + 1) * 1.1; l = r * (.8 + .7 * rnd(i, seed + 2)); c = Vector((cos(a) * cos(e), sin(a) * cos(e), sin(e))) * l; s = Vector((-sin(a), cos(a), 0)) * .0065; b = Vector((x - c.x * .35, y - c.y * .35, z)); m.both([tuple(b - s), tuple(b + s), tuple(b + c)], mats[i % len(mats)], k=.1)
def loom(m, x, y, z, h, turn=0, cloth='red'):
    """an upright loom with the cloth growing from the top and clay weights below"""
    with m.at(x, y, z, turn):
        w = h * .95
        for s in (-1, 1): m.tube([(s * w / 2, 0, 0), (s * w / 2, h * .16, h)], h * .035, 'timber', 4)
        m.tube([(-w * .58, h * .15, h * .95), (w * .58, h * .15, h * .95)], h * .035, 'timber', 4); m.both([(-w * .42, h * .075, h * .5), (w * .42, h * .075, h * .5), (w * .42, h * .145, h * .93), (-w * .42, h * .145, h * .93)], cloth, k=h * 1.2); m.both([(-w * .40, h * .02, h * .14), (w * .40, h * .02, h * .14), (w * .40, h * .075, h * .5), (-w * .40, h * .075, h * .5)], '#e9dcc0', k=h)
        for i in range(5): m.box(-w * .34 + w * .17 * i, h * .02, h * .06, h * .09, h * .08, h * .11, 'clay', k=.1)
def oven(m, x, y, z, r, mat='clay'):
    m.lathe(x, y, z, [(r, 0), (r * .92, r * .7), (r * .5, r * 1.15), (r * .36, r * 1.1), (0, r * .9)], 7, mat, k=.1, mats=[mat, mat, '#6b3a22', '#e07b2a'])
def rows4(m, x, y, z, w, d, h, turn=0, seed=0, wash='mudwash', up=False):
    """a 'four-room' house with its plan open to the sky: a yard between two rows of pillars, and a roofed broad room across the back"""
    with m.at(x, y, z, turn):
        b = d * .30; f = d - b; yy = -b / 2; m.box(0, yy, 0, w - .008, f - .008, .008, ['court', 'dust', 'pave'][seed % 3], k=.3); m.box(0, d / 2 - b / 2, 0, w, b, h * .3, 'field', k=.3); m.box(0, d / 2 - b / 2, h * .3 - .002, w * .985, b * .97, h * .9, wash, 'roof', k=.35)
        with m.at(0, d / 2 - b / 2, 0): parapet(m, w * .97, b * .96, h * 1.2 - .004, wash, .012, .018)
        with m.at(0, d / 2 - b / 2, 0): hole(m, w * .985, b, 0, 0, 0, .034, h * .72); [hole(m, w * .985, b, 0, s * w * .3, h * .55, .018, .024) for s in (-1, 1)]; backs(m, w * .985, b * .97, h * 1.2, seed + 3, .5, .25); [hole(m, w * .985, b, s, 0, h * .66, .016, .022) for s in (1, 3)]
        m.box(0, d / 2 - b - .004, h * 1.1, w * .97, .012, .008, 'timber', k=.1)
        for s in (-1, 1):
            m.box(s * (w / 2 - .011), yy, 0, .022, f, h * .88, 'field', wash, k=.25); m.box(s * (w * .5 + .016) / 2, -d / 2 + .0145, 0, w * .5 - .032, .022, h * .82, 'field', wash, k=.25); rx = s * (w / 2 - w * .27)
            for i in range(3): m.box(rx, -d / 2 + .055 + (f - .08) * i / 2, .006, .017, .017, h * .78, '#dcc9a0', k=.15)
        s = 1 if seed % 2 else -1; m.box(s * (w / 2 - w * .145), yy + .012, h * .80, w * .29, f * .9, .014, ['roof', 'thatch'][seed % 2], k=.09)  # one side still has its roof of reeds
        q = -s * w * .37; [urn(m, q + .012 * (i % 2), -d / 2 + .05 + i * .036, .008, .038, ['clay', 'claypale'][i % 2], None, 5) for i in range(2)]; oven(m, -s * .012, -d / 2 + .25 * d, .007, .020)
        if seed % 3 == 0: loom(m, s * w * .06, yy + f * .26, .008, .062, 0, ['red', 'blue', 'ochre'][seed // 3 % 3])
        if up: m.box(w * .2, d / 2 - b / 2, h * 1.19, w * .5, b * .86, h * .75, wash, 'roofpale', k=.3); m.box(w * .2, d / 2 - b * .93, h * 1.3, .026, .008, h * .45, DARK, k=.1)
        elif seed % 4 == 1: awning(m, -w * .2, d / 2 - b / 2, h * 1.19, w * .4, b * .7, .045, ['red', 'blue', 'linen'][seed % 3])
        elif seed % 4 == 2: m.box(-w * .2, d / 2 - b / 2, h * 1.19, w * .4, b * .6, .006, 'barley', k=.2)
def hut(m, x, y, z, w, d, h, turn=0, seed=0, wash='mudwash', roof='roof', foot='field', wins=2, upper=0, rim=True, life=.4):
    """a light flat-roofed house for where there are many, finished on every side"""
    with m.at(x, y, z, turn):
        a, b = w / 2, d / 2; f = h * .28; t = .012; C = [(-a, -b), (a, -b), (a, b), (-a, b)]; I = [(-a + t, -b + t), (a - t, -b + t), (a - t, b - t), (-a + t, b - t)]; g = h - .016
        for i in range(4):
            j = (i + 1) % 4; A, B, E, F = C[i], C[j], I[i], I[j]; m.face([(*A, -.004), (*B, -.004), (*B, f), (*A, f)], foot, k=.3); m.face([(*A, f), (*B, f), (*B, h), (*A, h)], wash, k=.35)
            if rim: m.face([(*A, h), (*B, h), (*F, h), (*E, h)], wash, k=.3); m.face([(*E, h), (*F, h), (*F, g), (*E, g)], wash, k=.3)
        m.face([(*p, g) for p in I] if rim else [(*p, h) for p in C], roof, k=.35); dx = (rnd(seed, 1) - .5) * w * .5; e = h * .55; hole(m, w, d, 0, dx, 0, .030, e); hood(m, w, d, 0, dx, e, .044)
        for i in range(wins): X = (i - .5) * w * .7; abs(X - dx) > .03 and hole(m, w, d, 0, X, h * .60, .017, .022)
        [hole(m, w, d, 0, ((i + .5) / 4 - .5) * w * .9, h - .030, .008, .008, '#5d3f26', .003) for i in range(4)]; [hole(m, w, d, s, 0, h * .54, .016, .022) for s in (1, 3)]; backs(m, w, d, h, seed, life if rim else 0)
        if upper: hut(m, (w * .2) * (1 if seed % 2 else -1), d * .16, g, w * .56, d * .62, h * .7, 0, seed + 9, wash, roof, wash, 1, life=life)
        elif rim and life:
            k = rnd(seed, 31)
            if k < .22: [urn(m, -w * .26 + i * .026, -d * .22, g, .034, ['clay', 'claypale'][i % 2]) for i in range(2)]
            elif k < .42: m.box(-w * .06, -d * .05, g, w * .5, d * .42, .005, ['figs', 'flour', 'barley'][seed % 3], k=.2)

# ---------- the models ----------
def bethshean():
    """Beth Shean: a high steep mound with the Egyptian governor's house of mudbrick on top, two lotus columns before its door; at its foot Roman Scythopolis, with a half-round theatre, a street of columns, baths and mosaic floors"""
    m = Model('bethshean'); m.smooth = 34; apron(m, 1.10, .86, 'dust', 44, 3, .016, .14, 0, -.06); T = .47; cx, cy = .06, .44
    top = oval(.43, .235, 20, .1, cx, cy, .10, 5); f = tell(m, top, T, .25, 'tell', 'court', seed=9, n=76, rows=8, steep=1.9)
    for i in range(30):  # a stepped path slanting up the face of the mound
        t = i / 29; a = f(.685 + .135 * t, .05 + .93 * t); b = f(.690 + .135 * t, .05 + .93 * t); q = math.atan2(b[1] - a[1], b[0] - a[0]); m.box(a[0], a[1], a[2] - .03, .030, .050, .042, ['honeysmall', 'pave'][i % 2], k=.12, turn=q)
    # the governor's house: a square of brick round a hall, its door towards you between lotus columns
    gx, gy = cx - .06, cy + .01; m.box(gx, gy, T, .36, .30, .012, 'mudpale', k=.3); m.box(gx, gy + .05, T, .31, .19, .115, 'mudbrick', 'roof', k=.2, taper=.97)
    with m.at(gx, gy + .05, T): parapet(m, .298, .182, .112, 'mudpale', .014, .024); m.box(.0, .01, .113, .17, .11, .075, 'mudbrick', 'roofpale', k=.2, taper=.97); crown(m, 0, .01, .186, .165, .105, 'mudpale', .035, .018, .014); windows(m, -.07, .07, -.045, .145, 3, .018, .026); windows(m, -.145, -.05, -.095, .055, 2, .018, .03); windows(m, .05, .145, -.095, .055, 2, .018, .03)
    m.box(gx, gy - .047, T, .06, .012, .085, DARK, k=.1); [m.box(gx + s * .037, gy - .05, T, .016, .018, .098, 'lime', k=.1) for s in (-1, 1)]; m.box(gx, gy - .05, T + .096, .10, .024, .016, 'lime', k=.1); m.box(gx, gy - .060, T + .100, .05, .006, .008, '#3f6186', k=.1)
    for s in (-1, 1):
        x, y = gx + s * .075, gy - .092; m.lathe(x, y, T + .012, [(.024, 0), (.024, .008), (.014, .012), (.0165, .03), (.013, .10), (.015, .104), (.027, .135), (.024, .14), (0, .14)], 10, 'lime', k=.1, mats=['honeybig', 'honeybig', 'lime', 'lime', '#b5532f', '#4f7f6a', '#3f6186', 'honeybig'])
    m.box(gx, gy - .09, T + .15, .21, .034, .016, 'timber', k=.2); m.box(gx, gy - .07, T + .166, .22, .07, .008, 'mudpale', k=.2)
    for s in (-1, 1): m.box(gx + s * .17, gy - .06, T, .016, .18, .05, 'mudbrick', 'mudpale', k=.2); m.box(gx + s * .115, gy - .145, T, .126, .016, .05, 'mudbrick', 'mudpale', k=.2)
    with m.at(gx, gy + .05, T):  # the rear of it: brick piers, high windows, beam ends, a stair to the roof and the kitchen door
        [m.box(x, .0955, 0, .022, .014, .104, 'mudbrick', 'mudpale', k=.2) for x in (-.14, -.047, .047, .14)]; [hole(m, .31, .19, 2, u, .068, .020, .024) for u in (-.094, .094)]; hole(m, .31, .19, 2, .0, 0, .034, .062); hood(m, .31, .19, 2, 0, .062, .052); [hole(m, .31, .19, s, u, .064, .018, .024) for s in (1, 3) for u in (-.045, .045)]; [hole(m, .17, .13, 2, u, .145, .016, .024) for u in (-.05, 0, .05)]
        for i in range(7): m.box(.168, .085 - i * .024, 0, .030, .025, .015 * (i + 1), 'mudbrick', 'mudpale', k=.2)
        rug(m, .31, .19, 2, .094, .135, .05, .034, 'ochre', .014); rug(m, .31, .19, 3, .02, .135, .05, .036, 'red', .014); oven(m, -.02, .125, 0, .016); urn(m, .03, .118, 0, .032); urn(m, .05, .128, 0, .028, 'claypale')
    m.box(gx + .215, gy - .12, T, .034, .014, .07, 'basaltcut', k=.1, taper=.9)  # a pharaoh's record in dark stone
    for i, (x, y, w, d, t) in enumerate(((.33, .46, .10, .09, .1), (.35, .35, .09, .08, -.1), (.245, .57, .11, .08, .05), (-.29, .50, .09, .09, -.1), (-.265, .38, .09, .08, .15), (-.20, .60, .10, .07, .1))): hut(m, x, y, T, w, d, .065 + .012 * (i % 3), t, i, ['mudwash', 'mudwarm', 'mudpale'][i % 3], foot='mudbrick', upper=i % 3 == 0)
    for s, (x, y) in enumerate(((.17, .29), (-.16, .28), (.25, .31))): m.palm(x, y, T, .13, s + 2, 8)
    for i, (x, y) in enumerate(((gx + .01, gy - .19), (gx - .05, gy - .125), (.20, .40))): folk(m, x, y, T, i, .05, i)
    # the far side of the mound: rock breaking through, scrub, goats, and the herders' path
    Pt = [(f(.245 + .10 * t - .0085, .02 + .96 * t), f(.245 + .10 * t + .0085, .02 + .96 * t)) for t in (i / 9 for i in range(10))]
    for (a, b), (c, d) in zip(Pt, Pt[1:]): m.face([(a[0], a[1], a[2] + .006), (b[0], b[1], b[2] + .006), (d[0], d[1], d[2] + .006), (c[0], c[1], c[2] + .006)], 'tellbare', k=.4)
    for i, (u, v, w) in enumerate(((.10, .55, .14), (.13, .30, .18), (.20, .72, .12), (.40, .50, .15), (.43, .22, .20), (.005, .35, .14), (.955, .6, .11), (.52, .55, .12))): a = f(u, v); b = f(u + .01, v); ledges(m, [(a[0], a[1], a[2] - .012, w, w * .55, .040, math.atan2(b[1] - a[1], b[0] - a[0]))], ['limecrag', 'basalt'][i % 3 == 1], i * 3)
    for i, (u, v) in enumerate(((.08, .42), (.17, .5), (.19, .15), (.37, .34), (.39, .75), (.46, .42), (.02, .6))): a = f(u, v); m.bush(a[0], a[1], a[2] - .010, .026 + .012 * rnd(i, 2), ['oak', 'olive', 'vine'][i % 3], i, seg=6, sq=.8)
    for i, (u, v, t) in enumerate(((.20, .72, 2.6),)): a = f(u, v); ewe(m, a[0], a[1] + .012, a[2] + .024, .062, t, i, 'goat', i == 1)
    a = f(.315, .70); folk(m, a[0], a[1], a[2] + .004, 3, .05, 1)
    # the theatre
    theatre(m, -.60, -.36, .014, .375, .135, .185, 9, .42, 24); [folk(m, -.56 + .045 * i, -.40 + .02 * (i % 2), .03, i, .045, i) for i in range(3)]
    # the street of columns, running from the front up to a fountain at the foot of the mound
    with m.at(.20, -.50, .012, -.13):
        L = .70; m.box(0, 0, 0, .135, L, .008, 'pave', k=.16)
        for s in (-1, 1):
            m.box(s * .108, 0, 0, .082, L, .018, 'mosaic', k=.12); m.box(s * .07, 0, 0, .012, L, .02, 'marble', k=.1)
            for i in range(10): pole(m, s * .081, -L / 2 + .03 + (L - .06) * i / 9, .018, .115, .0085, 'marble', 6)
            m.box(s * .081, 0, .132, .024, L, .014, 'marble', k=.15); m.box(s * .185, 0, 0, .085, L * .98, .10, 'honeysmall', 'lime', k=.2); gable(m, s * .185, 0, .10, L * .98, .085, .045, 'redtile', 'lime', pi / 2, .008)
            [hole(m, .455, 1, 1 if s > 0 else 3, -L * .40 + L * .8 * i / 5, [.050, 0][i % 3 == 1], [.016, .032][i % 3 == 1], [.022, .060][i % 3 == 1]) for i in range(6)]; [m.box(s * .229, -L * .48 + L * .96 * i / 3, 0, .010, .024, .094, 'honeybig', k=.2) for i in range(4)]; rug(m, .455, 1, 1 if s > 0 else 3, .08 * s, .098, .05, .04, ['red', 'blue'][s > 0], 0)
            for i in range(8): hole(m, .285, 1, 3 if s > 0 else 1, (-s if s > 0 else 1) * (-L * .43 + L * .86 * i / 7) * (1 if s > 0 else 1), .018, .044, .062); i % 2 == s % 2 and m.both([(s * .139, -L * .43 + L * .86 * i / 7 - .03, .09), (s * .139, -L * .43 + L * .86 * i / 7 + .03, .09), (s * .108, -L * .43 + L * .86 * i / 7 + .03, .074), (s * .108, -L * .43 + L * .86 * i / 7 - .03, .074)], ['red', 'ochre', 'blue'][i % 3], k=.1)
        for i in (0, 1, 3, 4, 5, 7): folk(m, [-.03, .02, .04, -.04, .0, .03, -.02, .035][i], -L * .45 + L * .9 * i / 8, .009, i, .046, i * 1.9, 'jar' if i == 3 else None)
        beast(m, .0, .1, .009, 'donkey', 1.5, .55, 1, 'clay')
        # the fountain
        with m.at(0, L / 2 + .11, 0): m.lathe(0, -.02, 0, [(.15, 0), (.15, .15), (.125, .15), (.125, .0)], 12, 'marble', k=.2, a0=0, a1=pi); [pole(m, cos(a) * .112, -.02 + sin(a) * .112, .0, .125, .0075, '#b9786a', 6) for a in (pi * i / 6 for i in range(7))]; m.box(0, -.035, 0, .30, .014, .03, 'marble', k=.1); m.lathe(0, -.02, 0, [(.125, .022), (0, .023)], 12, 'spring', k=.2, a0=0, a1=pi)
        for s in (-1, 1): m.box(s * .135, L / 2 + .09, 0, .03, .03, .17, 'marble', k=.1)
    # an open square with a patterned floor, between the theatre and the street
    with m.at(-.13, -.47, .012, .12):
        m.box(0, 0, 0, .25, .30, .008, 'marble', k=.15); m.box(0, 0, 0, .215, .265, .010, '#7d3b2c', k=.1); m.box(0, 0, 0, .195, .245, .012, 'mosaic', k=.10); m.lathe(0, 0, .0158, [(.080, 0), (.066, .001), (.050, .0015), (.034, .002), (0, .0025)], 16, 'lime', k=.1, mats=['#7d3b2c', '#efe3c8', '#3f6186', '#e0b460']); [m.box(a * .07, b * .095, .012, .032, .032, .002, '#3f6186', k=.1, turn=pi / 4) for a in (-1, 1) for b in (-1, 1)]
        m.box(.0, .155, 0, .05, .04, .05, 'marble', k=.1); folk(m, 0, .155, .05, 1, .055, 0); [folk(m, x, y, .012, c, .046, c) for x, y, c in ((-.05, -.11, 3), (.06, .07, 0), (.085, .05, 4))]
    # the baths: domed and tiled rooms round a court with a patterned floor and a pool
    with m.at(.70, -.38, .013, -.10):
        m.box(0, -.06, 0, .40, .34, .010, 'pave', k=.25); m.box(0, -.08, 0, .26, .20, .014, 'mosaic', k=.09); m.box(0, -.08, 0, .15, .10, .024, 'marble', k=.1); m.box(0, -.08, 0, .125, .076, .0255, 'spring', k=.2)
        for i in range(6): pole(m, -.155 + .062 * i, .035, .01, .09, .0075, 'marble', 7)
        for i in range(4): [pole(m, s * .155, -.20 + .06 * i, .01, .09, .0075, 'marble', 7) for s in (-1, 1)]
        m.box(0, .035, .099, .34, .022, .012, 'marble', k=.1); [m.box(s * .155, -.095, .099, .022, .24, .012, 'marble', k=.1) for s in (-1, 1)]
        m.box(0, .125, 0, .42, .13, .12, 'honeysmall', 'lime', k=.2); gable(m, -.13, .125, .12, .15, .13, .05, 'redtile', 'lime', 0, .01); m.lathe(.06, .125, .118, [(.06, 0), (.06, .018), (.052, .045), (.03, .066), (0, .074)], 14, 'lime', k=.2); m.lathe(.165, .125, .118, [(.042, 0), (.042, .012), (.034, .034), (0, .05)], 12, 'lime', k=.2); [m.box(-.15 + .1 * i, .058, .01, .034, .008, .07, DARK, k=.1) for i in range(4)]
        for i in range(3): folk(m, -.11 + .1 * i, -.16 - .02 * i, .014, i + 1, .046, i)
        # behind the baths: buttresses, high windows, and the furnace that heats the floors, with its wood
        with m.at(0, .125, 0):
            [m.box(x, .070, 0, .026, .022, .098, 'honeybig', 'lime', k=.2, taper=.94) for x in (-.19, -.065, .052, .115, .19)]; [hole(m, .42, .13, 2, u, .072, .024, .028) for u in (.128, -.155)]; hole(m, .42, .13, 2, 0, 0, .046, .040, '#241a15'); hole(m, .42, .13, 2, 0, .002, .026, .018, '#e07b2a', .004); m.box(0, .068, .040, .066, .016, .014, 'honeybig', k=.1); logs(m, .135, .098, 0, 3, .07, .0085, .15); folk(m, -.04, .105, 0, 0, .048, 0); m.box(.0, .035, .12, .024, .024, .045, 'honeysmall', DARK, k=.1)
        m.cypress(-.235, -.19, 0, .17, 1); m.cypress(-.235, -.07, 0, .15, 2)
    # houses of the lower city with tiled roofs, and trees
    for i, (x, y, w, d, t) in enumerate(((-.90, .12, .17, .11, .25), (-.70, .16, .13, .10, .2), (-.86, .28, .15, .11, .2), (.80, .03, .17, .11, -.2), (.90, .18, .15, .11, -.3), (.56, .02, .12, .10, -.1), (-.24, -.74, .15, .10, .2), (-.17, -.16, .13, .09, -.1), (-.46, -.80, .14, .09, .35))): hut(m, x, y, .014, w, d, .075, t, i, ['lime', 'mudpale', 'rose'][i % 3], foot='honeysmall', rim=False); gable(m, x, y, .084, w, d, .042, 'redtile', 'lime', t, .012)
    for i, (x, y) in enumerate(((-1.0, -.02), (-.98, .30), (.98, -.12), (1.02, .06), (-.66, -.76), (.44, -.80), (.75, .20), (-.06, -.74), (.93, -.62))): tree(m, x, y, .005, .14, 'olive', i, 5, .22, .3, '#6b5644', 0, 4, .2) if i % 3 else m.cypress(x, y, .005, .2, i)
    return m, 1536

def beehives():
    """Tel Rehov's apiary, about 2,900 years ago: three long rows of clay cylinders laid in tiers, each with a small hole for the bees, in a yard of mudbrick, with the keepers and their jars of honey"""
    m = Model('beehives'); m.smooth = 58; F = .03; land(m, 1.14, .98, F, 'dust', 3)
    R, L = .047, .20; tiers = (13, 13, 12)
    for row, (x0, y0, nn) in enumerate(((-.62, .46, 13), (-.56, .06, 12), (-.66, -.34, 9))):
        W = nn * R * 2.06; m.box(x0 + W / 2, y0, F - .004, W + .05, L + .02, .026, 'mudbrick', 'mudwarm', k=.2)
        for t in range(3):
            k = nn - (t == 2) * [2, 0, 3][row]; zz = F + .022 + R + t * R * 2.02; m.box(x0 + k * R * 1.03, y0, zz - R * .55, (k - .9) * R * 2.06, L * .86, R * 1.1, '#8b6a47', k=.2)  # the mud packed between
            for i in range(k):
                x = x0 + R * 1.03 + i * R * 2.06; c = ['#d3a674', '#c6935f', '#ddb98a', '#b98354'][int(rnd(i, row * 7 + t) * 4)]; j = (rnd(i, row + t * 3) - .5) * .014
                with m.at(x, y0 + L / 2 + j, zz, 0, 1, pi / 2): m.lathe(0, 0, 0, [(0, .004), (R * .97, 0), (R * .98, L), (R * .80, L + .004), (R * .24, L - .005), (0, L - .006)], 8, c, k=.14, mats=['#b58a5c' if (i + t) % 3 else '#cba273', 'claypale', '#8a5f3c', c, DARK])
                h_ = R * .34; Y = y0 + L / 2 + j; m.face([(x + h_, Y + .011, zz - R * .10), (x - h_, Y + .011, zz - R * .10), (x - h_ * .8, Y + .012, zz + R * .12), (x + h_ * .8, Y + .012, zz + R * .12)], '#8d6340', k=.1); m.face([(x + h_ * .8, Y + .012, zz + R * .12), (x - h_ * .8, Y + .012, zz + R * .12), (x - h_, Y - .001, zz + R * .2), (x + h_, Y - .001, zz + R * .2)], '#a87a50', k=.1)  # the lid the keeper lifts off behind, by its handle
                i % 4 == row and t == 1 and m.both([(x - R * .2, y0 - L / 2 - .006 + j, zz - R * .3), (x + R * .2, y0 - L / 2 - .006 + j, zz - R * .3), (x, y0 - L / 2 - .007 + j, zz - R * .75)], '#e8b02e', k=.1)
        for i in range(nn // 3): x = x0 + R * (3 + 6 * i); k = nn - [2, 0, 3][row]; x < x0 + k * R * 2 and m.box(x, y0 + .02, F + .022 + R * 6.0, .07, .10, .012, ['#cdb88e', 'fieldbig', '#a98b5c'][i % 3], k=.1, turn=.2 * i)
    # the yard wall of mudbrick at the back and left, and the honey store in the corner
    for i in range(7): x = -.66 + .20 * i; m.box(x, .745 - .05 * abs(i - 2.5) ** 1.6 * .32, F - .01, .215, .05, .15 + .008 * (i % 2), 'mudbrick', 'mudpale', k=.22, turn=(2.5 - i) * .05)
    for i in range(4): m.box(-.845 - .01 * i * (3 - i), .52 - i * .19, F - .01, .05, .215, .14 + .008 * (i % 2), 'mudbrick', 'mudpale', k=.22, turn=.06 - .04 * i)
    with m.at(.73, .42, F, -.20):
        hut(m, 0, 0, 0, .28, .30, .25, 0, 4, 'mudwash', 'roof', 'field', 2); [pot(m, -.07 + .06 * i, -.03 + .05 * (i % 2), .25, .07, ['clay', 'claypale'][i % 2]) for i in range(3)]; ladder(m, -.16, -.16, 0, .28, 0, .2, .07)
    # where the honey is pressed out and sealed: an awning, a bench, combs in a basin, jars in a row
    with m.at(.57, -.26, F, -.18):
        awning(m, 0, .06, 0, .50, .28, .27, 'ochre'); m.box(0, .06, 0, .40, .11, .07, 'mudpale', 'timberpale', k=.2)
        for i in range(3): m.box(-.14 + .065 * i, .05, .07, .048, .06, .014, '#e3a02c', k=.1, turn=.3 * i); m.box(-.14 + .065 * i, .05, .084, .036, .045, .006, '#f2cf72', k=.1, turn=.3 * i)
        pot(m, .08, .06, .07, .075, 'claypale', '#d98a1c', 9); pot(m, .15, .07, .07, .06, 'clay', '#d98a1c', 9); person(m, .02, .17, 0, 1, .17, .1); person(m, -.20, -.08, 0, 4, .165, 1.2)
        for i in range(8): pot(m, -.06 + (i % 4) * .075, -.10 - (i // 4) * .07, 0, .085, ['clay', 'claypale', 'clay'][i % 3], ['#e9dcc0', '#d98a1c', '#9b3b32'][i % 3], 8)
        m.lathe(-.20, -.20, 0, [(.045, 0), (.062, .03), (.052, .032), (0, .024)], 10, 'claypale', k=.1, mats=['claypale', 'claypale', '#e3a02c'])
    # the keepers, in pale cloaks: one smokes a hive, one draws out a comb, one carries a jar
    person(m, -.28, -.53, F, 0, .18, pi); pot(m, -.235, -.475, F + .085, .035, 'clay', '#e07b2a'); clump(m, -.235, -.475, F + .118, .012, '#cfc8ba', 1); person(m, .30, -.52, F, 3, .175, -.6, 'jar'); person(m, -.755, -.05, F, 2, .175, 1.4); basket(m, -.76, -.17, F, .045, '#e3a02c'); basket(m, .22, -.56, F, .036, '#e3a02c'); basket(m, .14, -.48, F, .045, '#e3a02c'); basket(m, .0, -.50, F, .04, '#f2cf72')
    # flowers for the bees
    for i, (x, y) in enumerate(strew(26, 5, .98, .30, 0, -.70, [(.5, -.42, .30), (-.28, -.5, .10), (.05, -.48, .12)])): abs(x) ** 2 + (y / .88) ** 2 < .86 and tuft(m, x, y, F - .004, .055, i, 'grass', ['#c8321f', '#e8b02e', '#f3ecda', '#8f6fc0'][i % 4], 4)
    for c, (x, y) in enumerate(((-.84, -.40), (-.70, -.58), (-.94, -.12), (.94, -.14), (.90, .10), (.22, -.76), (-.12, -.78), (.62, -.66), (-.44, -.72))):  # thick beds, one colour each
        for q in range(7): a = q * 2.4; r = .032 * math.sqrt(q); tuft(m, x + cos(a) * r * 1.4, y + sin(a) * r, F - .012, .06, q + c, 'grass', ['#7f8fe0', '#d22f1e', '#e8b02e', '#f3ecda'][c % 4], 3)
    tree(m, -.80, .72, F - .02, .40, 'almond', 3); tree(m, .93, .68, 0, .36, 'almond', 5)
    # behind the wall and along the lanes: a keeper taking the lid from a hive, empty tubes and clay waiting, wild flowers, a water jar
    person(m, -.20, .69, F, 4, .17, 0); basket(m, -.10, .665, F, .036, '#e3a02c'); person(m, .28, .25, F, 2, .17, 2.9)
    for i, (x, q) in enumerate(((.10, 0), (.20, 0), (.15, 1))):
        with m.at(x, .97, F + R * (.9 + 1.7 * q) - .004, .06 * i, .92, pi / 2): m.lathe(0, 0, 0, [(R * .8, .004), (R * .97, 0), (R * .98, L), (R * .8, L - .004)], 8, '#c6935f', k=.14); m.lathe(0, 0, 0, [(R * .8, .004), (0, .03)], 8, DARK, k=.1, inside=True); m.lathe(0, 0, 0, [(R * .8, L - .004), (0, L - .03)], 8, DARK, k=.1)
    m.bush(.36, .86, F - .006, .055, '#9a7048', 2, seg=7, sq=.5); pot(m, .46, .83, F, .07); pot(m, -.36, .83, F - .004, .075, 'claypale')
    for i, (x, y) in enumerate(((-.62, .84), (-.48, .88), (.58, .86), (.70, .78), (-1.0, .24), (-1.0, .05), (.98, .40))): [tuft(m, x + .03 * cos(q * 2.4) * q * .5, y + .02 * sin(q * 2.4) * q * .5, F - .014, .055, q + i, 'grass', ['#7f8fe0', '#d22f1e', '#e8b02e', '#f3ecda'][i % 4], 3) for q in range(4)]
    return m, 1024

def sheepfold():
    """a round fold of dry stone on Gilboa, its wall topped with cut thorn, the flock inside, the shepherd and the dog at its one narrow gap, and a stone hut"""
    m = Model('sheepfold'); m.smooth = 58; F = .05; land(m, 1.16, 1.0, F, 'turf', 6, y=.02); cx, cy, R = -.10, .05, .52
    m.lathe(cx, cy, F + .002, [(R + .02, 0), (0, .004)], 26, 'dust', k=.35); g = .17; a0, a1 = -pi / 2 + .25 + g, -pi / 2 + .25 - g + 2 * pi; hw = .17
    wob = lambda a: 1 + .035 * sin(a * 3 + 1) + .02 * sin(a * 7); m.lathe(cx, cy, F - .01, [(R + .085, 0), (R + .07, hw * .6), (R + .055, hw), (R - .025, hw), (R - .035, 0)], 44, 'fieldbig', k=.36, plan=wob, a0=a0, a1=a1)
    N = 62  # the top course, stone by stone, and the thorn held down between
    for i in range(N):
        a = a0 + (a1 - a0) * (i + .5) / N; r = (R + .015 + (rnd(i, 1) - .5) * .03) * wob(a); m.box(cx + cos(a) * r, cy + sin(a) * r, F + hw - .016, .05 + .035 * rnd(i, 2), .045 + .02 * rnd(i, 4), .020 + .026 * rnd(i, 3), ['#d6c8a4', '#bba880', '#cdb88e', '#e2d6b8', '#a8977a'][int(rnd(i, 5) * 5)], k=.1, turn=a + (rnd(i, 6) - .5) * .6, taper=.8); spikes(m, cx + cos(a) * r, cy + sin(a) * r, F + hw + .010, .075, 9, i)
    for a in (a0, a1): m.box(cx + cos(a) * (R + .02) * wob(a), cy + sin(a) * (R + .02) * wob(a), F - .01, .15, .08, .235, 'fieldbig', '#d6c8a4', k=.3, turn=a, taper=.86)
    # courses that stand out of the wall face here and there
    for i in range(46): a = a0 + (a1 - a0) * rnd(i, 11); r = (R + .072 - .02 * rnd(i, 12)) * wob(a); m.box(cx + cos(a) * r, cy + sin(a) * r, F + .006 + hw * .72 * rnd(i, 12), .030, .05 + .03 * rnd(i, 13), .028, ['#d6c8a4', '#bba880', '#9c8a68'][i % 3], k=.1, turn=a, taper=.85)
    P = strew(140, 21, R * .80, R * .80, cx, cy); K = []
    for p in P:
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > .112 for q in K) and len(K) < 31: K.append(p)
    for i, p in enumerate(K): ewe(m, *p, F + .004, .128 if i % 6 else .085, rnd(i, 4) * 6.28, i, 'goat' if i % 7 == 3 else 'sheep', i % 4 == 1, i % 5 == 2)
    gx, gy = cx + cos(-pi / 2 + .25) * (R + .1), cy + sin(-pi / 2 + .25) * (R + .1); patch(m, gx + .01, gy - .06, .17, .20, F, 'dust', 4, 26, h=.0016); hound(m, gx - .01, gy - .01, F, .15, -.5); person(m, gx + .20, gy - .04, F, 0, .22, .3, 'staff'); person(m, gx - .26, gy - .12, F, 2, .20, -.5, 'staff')
    for i, (x, y, t) in enumerate(((.10, -.17, 1.8), (-.05, -.24, 1.3), (.22, -.24, 2.1))): ewe(m, gx + x, gy + y, F, .128, t, i + 1, 'sheep', i == 2)
    # the hut: round, its roof closed with laid stones, a door and a wisp of brush on top
    with m.at(.70, .24, F, -.35):
        m.lathe(0, 0, -.01, [(.20, 0), (.195, .13), (.175, .135), (.165, .19), (.14, .195), (.125, .245), (.09, .25), (.07, .28), (0, .29)], 16, 'fieldbig', k=.3, plan=lambda a: 1 + .03 * sin(a * 5)); m.box(0, -.19, 0, .085, .03, .13, DARK, k=.1); [m.box(s * .055, -.195, 0, .03, .045, .135, '#d6c8a4', k=.1) for s in (-1, 1)]; m.box(0, -.195, .133, .16, .05, .03, '#e2d6b8', k=.1)
        m.box(-.20, -.16, 0, .09, .07, .035, '#cdb88e', k=.1, turn=.4); pot(m, .14, -.20, 0, .07); pot(m, .19, -.17, 0, .055, 'claypale'); m.lathe(.05, -.34, .0, [(.05, 0), (.045, .022), (.03, .016), (0, .016)], 8, '#9c8a68', k=.1, mats=['#9c8a68', '#9c8a68', '#3a2a22']); m.lathe(.05, -.34, .016, [(.018, 0), (.02, .012), (0, .05)], 5, '#e98a2c', k=.1)
    # round the back: stones set as steps over the wall, a heap of cut thorn for mending it, fleeces airing, a herd boy and his goats in the scrub
    a = 1.75; [m.box(cx + cos(a + .0) * (R + .155 - .018 * i) - sin(a) * (.10 - .055 * i), cy + sin(a) * (R + .155 - .018 * i) + cos(a) * (.10 - .055 * i), F - .01, .07, .085, .045 + .040 * i, 'fieldbig', '#cdb88e', k=.22, turn=a + .15 * (i % 2), taper=.86) for i in range(4)]
    spikes(m, -.36, .80, F + .02, .11, 26, 3); spikes(m, -.27, .77, F + .01, .08, 14, 5)
    for i, (b, c) in enumerate(((2.25, '#efe6d0'), (2.45, '#d9c4a0'), (1.28, '#f3ecda'))): r = (R + .060) * wob(b); rr = (R - .0) * wob(b); X = lambda q, o: (cx + cos(b + q * .075) * o, cy + sin(b + q * .075) * o); m.face([(*X(1, r + .030), F + .055), (*X(-1, r + .026), F + .065), (*X(-.9, r + .022), F + hw + .024), (*X(.9, r + .022), F + hw + .024)][::-1], c, k=.1); m.face([(*X(.9, r + .022), F + hw + .024), (*X(-.9, r + .022), F + hw + .024), (*X(-.9, rr - .02), F + hw + .028), (*X(.9, rr - .02), F + hw + .028)][::-1], c, k=.1)
    person(m, .12, .84, F - .004, 1, .17, 2.6, 'staff'); ewe(m, -.10, .82, F - .003, .12, 2.2, 0, 'goat', True); ewe(m, .26, .74, F - .002, .12, -2.6, 3, 'goat'); m.bush(-.17, .88, F - .02, .07, 'oak', 3, seg=7)
    m.box(.63, -.44, F - .01, .20, .075, .05, 'honeybig', k=.2, turn=.25); m.box(.63, -.44, F + .038, .165, .045, .0035, 'pool', k=.2, turn=.25); ewe(m, .62, -.56, F, .125, 1.7, 2, 'sheep', True); ewe(m, .78, -.44, F, .12, 2.9, 1, 'goat', True)
    for i, (x, y, r) in enumerate(((-.80, -.30, .14), (.90, .0, .08), (-.68, -.56, .09), (.34, .66, .13), (-.84, .30, .11))): rocks(m, x, y, F - .01, r, 5, 'limecrag', i)
    tree(m, -.86, .06, F - .02, .36, 'oak', 2, 8, .24, .30, '#6b5644'); tree(m, .52, .62, F - .02, .42, 'oak', 5, 9, .25, .30, '#6b5644'); tree(m, -.62, .66, F - .03, .34, 'oak', 7, 8, .25, .28, '#6b5644')
    for i, (x, y) in enumerate(strew(44, 9, .96, .80, 0, 0, [(cx, cy, R + .13), (.70, .24, .24), (gx, gy - .1, .14)])): tuft(m, x, y, F - .004, .045, i, 'grass', '#c8321f' if i % 4 == 0 else None, 4)
    return m, 1024

def dor():
    """Dor on its rocky headland: the walled harbour town, a ship drawn up its slipway, and below the town the dye works with purple vats, heaps of murex shell and cloth drying in the wind"""
    m = Model('dor'); m.smooth = 34; F = .055
    sea = [(-1.10, -.30), (-1.02, -.58), (-.80, -.78), (-.50, -.90), (-.16, -.88), (.02, -.74), (.0, -.45), (-.5, -.1), (-.92, .02), (-1.08, -.10)]; sea = soft(sea, 1); c = (-.5, -.45); I = [(c[0] + (x - c[0]) * .93, c[1] + (y - c[1]) * .93) for x, y in sea]; n = len(sea)
    for i in range(n): j = (i + 1) % n; m.face([(*sea[i], -.012), (*sea[j], -.012), (*I[j], .012), (*I[i], .012)], 'sea', k=.5)
    deck(m, I, .012, 'sea', k=.45)
    bite = lambda a: 1 - .46 * math.exp(-((((a + 2.28) + pi) % (2 * pi) - pi) / .46) ** 2); land = [(cos(a) * .98 * bite(a) * (1 + .09 * (rnd(i, 3) - .5)), .02 + sin(a) * .80 * bite(a) * (1 + .09 * (rnd(i, 3) - .5))) for i, a in ((i, -pi + i * 2 * pi / 40) for i in range(40))]
    tell(m, land, F, .055, 'kurkar', 'dust', seed=5, n=64, rows=3, rough=.012, steep=2.4)
    for i in range(9): a = -2.28 + (i - 4) * .17; r = bite(a) + .09; x, y = cos(a) * .98 * r, .02 + sin(a) * .80 * r; abs(i - 4) > 1 and ledges(m, [(x, y, .004, .11, .07, .045, a)], 'kurkar', i)
    for i in range(26):  # surf along the rocks
        A = [-2.28 + (i + e - 13) * .062 for e in (0, 1)]; q = lambda a, o: (cos(a) * (.98 * bite(a) + o), .02 + sin(a) * (.80 * bite(a) + o), .0135); o = [.085 + .03 * sin(e * 2.3) + .012 * sin(e * 5.1) for e in (i, i + 1)]; abs(i - 12.5) > 3.2 and m.face([q(A[0], .0), q(A[0], o[0]), q(A[1], o[1]), q(A[1], .0)][::-1], '#a9d8d8', k=.1)
    # the headland and its town
    hx, hy, T = -.02, .34, .215; top = oval(.66, .33, 22, .1, hx, hy, .12, 6); 
    with m.at(0, 0, F - .004): tell(m, top, T - F + .004, .12, 'kurkar', 'court', seed=12, n=64, rows=5, rough=.07, steep=2.6)
    W = inset(top, .03); g = min(range(22), key=lambda i: abs((W[i][0] + W[(i + 1) % 22][0]) / 2 - .16) + (W[i][1] > hy) * 9); wall(m, W, T, .075, .036, 'kurkar', 'lime', True, [i for i in range(1, 22, 5) if i not in (g, g + 1)], .085, step=.10, gap=(g,))
    a, b = W[g], W[(g + 1) % 22]; gx, gy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; [tower(m, gx + s * .075, gy, T - .02, .07, .08, .135, 'kurkar', 'lime') for s in (-1, 1)]; m.box(gx, gy, T + .06, .09, .05, .03, 'lime', 'roof', k=.2)
    st = 9; [m.box(gx, gy - .035 - i * .030, F - .01, .085, .032, (T - F) * (1 - i / st) + .012, 'honeysmall', k=.15) for i in range(st)]
    solid = [quad(-.36, .36, .21, .19)]; packed_light(m, inset(W, .03), T, .115, .014, 4, (.055, .09), solid, [(gx, gy + .03, .06)])
    with m.at(-.36, .36, T): hut(m, 0, 0, 0, .19, .16, .12, 0, 3, 'lime', 'roofpale', 'honeybig', 2, 1); [m.palm(-.075 + .15 * i, -.10, 0, .13, i, 8) for i in range(2)]
    for i, (x, y, w, dd) in enumerate(((-.53, .33, .09, .09), (-.50, .46, .11, .09), (-.24, .20, .11, .08), (-.36, .52, .12, .09), (.38, .22, .11, .08), (-.46, .215, .10, .08), (.50, .31, .09, .10))): hut(m, x, y, T, w, dd, .06 + .012 * (i % 3), .1 * (i % 3 - 1), i, ['mudpale', 'lime', 'mudwash', 'rose'][i % 4], upper=i % 3 == 1)
    # the slipway cut in the rock, and the ship drawn up on it
    d = Vector((-.62, -.78)).normalized(); t = math.atan2(d.y, d.x); px, py = -.34, -.30
    with m.at(px, py, 0, t):
        Z = lambda x: .075 - .135 * (x + .30) / .62
        for s in (-1, 1): m.prism([(-.32, s * .125 - .022), (.34, s * .125 - .022), (.34, s * .125 + .022), (-.32, s * .125 + .022)], -.01, .095, 'honeybig', 'pave', k=.25); [m.box(-.24 + .13 * i, s * .125, .084, .022, .022, .035, 'timber', k=.1) for i in range(5)]
        m.face([(-.32, -.105, Z(-.32)), (.34, -.105, Z(.34)), (.34, .105, Z(.34)), (-.32, .105, Z(-.32))], 'pave', k=.25); [m.tube([(-.28 + .075 * i, -.10, Z(-.28 + .075 * i) + .004), (-.28 + .075 * i, .10, Z(-.28 + .075 * i) + .004)], .009, 'timber', 5) for i in range(7)]
        with m.at(-.02, 0, Z(-.02) + .012, 0, 1, 0, .20):
            hull, dk = ship(m, .54, .068, .095, side=('timber', 'purple', '#d0a552'), prow=None, n=14, w=4); keel(m, hull); e = hull(0, 1, 1); m.tube([(e[0] + .035, 0, e[2] - .05), (e[0] - .012, 0, e[2] + .03), (e[0] + .002, 0, e[2] + .085), (e[0] + .045, 0, e[2] + .105), (e[0] + .072, 0, e[2] + .085), (e[0] + .058, 0, e[2] + .066)], .017, 'timber', 6, r1=.007); [m.tube([(e[0] - .008, q * .013, e[2] - .0), (e[0] - .014, q * .012, e[2] + .04)], .006, '#d0a552', 4) for q in (-1, 1)]; m.tube([(0, 0, .05), (0, 0, .36)], .008, 'timber', 6, r1=.005); m.tube([(-.02, -.17, .29), (0, 0, .305), (.02, .17, .29)], .006, 'timber', 5); m.tube([(-.018, -.155, .278), (.003, 0, .288), (.018, .155, .278)], .016, 'linen', 7)
            for q in ((.27, 0, .13), (-.25, 0, .15), (0, .06, .1), (0, -.06, .1)): m.tube([(0, 0, .35), q], .0022, '#c9b48c', 3)
    for i, (x, y) in enumerate(((-.50, -.15), (-.16, -.33), (-.17, -.18))): folk(m, x, y, F, i, .075, i * 2)
    boat(m, -.80, -.38, .006, .24, .5, None, False); boat(m, -.30, -.76, .006, .20, -.3, None)
    # the dye works
    with m.at(.45, -.355, F, .10):
        m.prism(soft(quad(0, 0, .66, .33), 1), -.01, .022, 'pave', 'pave', k=.25, taper=.985); D = ['#5d1a66', '#8b2a78', '#3a3f96', '#a02a5c', '#6a1f80', '#45208a', '#8b2a78', '#5d1a66']
        for i in range(8): X, Y = -.25 + (i % 4) * .125, -.075 + (i // 4) * .135; m.lathe(X, Y, .01, [(.054, 0), (.053, .035), (.043, .036), (.042, .026), (0, .027)], 13, 'honeysmall', k=.15, mats=['honeysmall', 'lime', 'lime', D[i]]); i % 3 == 0 and m.tube([(X + .01, Y, .03), (X + .05, Y + .03, .10)], .003, 'timber', 3)
        m.box(-.06, -.008, .011, .5, .014, .007, '#7d2f86', k=.1); [folk(m, x, y, .012, c, .075, q) for x, y, c, q in ((-.185, .055, 1, 2), (.19, -.11, 3, 1.2), (.01, -.14, 5, 3.0), (.065, .02, 6, .4))]
        # cloth on lines
        for r, (y0, x0) in enumerate(((.005, .215), (.085, .215), (-.085, .215))):
            m.tube([(x0, y0, .01), (x0, y0, .135)], .005, 'timber', 4); m.tube([(x0 + .20, y0, -.02), (x0 + .20, y0, .135)], .005, 'timber', 4); m.tube([(x0, y0, .13), (x0 + .20, y0, .13)], .0025, '#c9b48c', 3)
            for q in range(2):
                f = lambda u, v, q=q: (x0 + .010 + .092 * q + .086 * u, y0 - .009 * sin(u * 9 + q) * v - .018 * v, .131 - .088 * v); sheet(m, f, 5, 2, [['#7b2487', '#a13a8e'], ['#4a3aa0', '#7b2487'], ['#a8325f', '#6a1f80']][r][q])
    for i, (x, y, r, h) in enumerate(((.28, -.615, .105, .066), (.445, -.635, .085, .052), (.125, -.545, .065, .040))):  # heaps of murex shell, each shell a little turned spire with a dark mouth
        brow(m, x, y, r, h, '#b79a9c', i, 12, 4, F - .006, .35, .25)
        for q in range(42): a = q * 2.4; u = math.sqrt((q + .5) / 42); X, Y = x + cos(a) * r * u * 1.02, y + sin(a) * r * u * 1.02; g = .0078 + .004 * rnd(q, i); t = a * 3; Z = F - .004 + h * (1 - u) * (1 + .6 * u); C = ['#f3e7dc', '#dcc3b8', '#b99aa6', '#f6efe4'][q % 4]; A = [(X + cos(t + e) * g * l, Y + sin(t + e) * g * l, Z + g * zz) for e, l, zz in ((0, 1.9, .5), (2.0, .9, .35), (-2.0, .9, .35), (pi, .25, 1.25))]; m.face([A[0], A[1], A[3]], C, k=.1); m.face([A[2], A[0], A[3]], C, k=.1); m.face([A[1], A[2], A[3]], '#7d3f74' if q % 2 else C, k=.1)
    for i in range(3): basket(m, [.205, .56, .37][i], [-.545, -.585, -.57][i], F, .024, '#e6d0cc')
    folk(m, .36, -.535, F, 2, .075, 2.6); ass(m, .665, -.535, F, .115, 2.8, 'purple', 'red')
    # the land side of the headland: rock shelves, scrub in the cracks, nets on a rail, a boat under repair, goats, and a stair to the back gate
    for i, (x, y, w, t) in enumerate(((-.50, .70, .20, .3), (-.20, .76, .24, 0), (.16, .76, .20, -.1), (.46, .66, .22, -.5), (-.76, .50, .18, .9), (.70, .44, .18, -1.0))): ledges(m, [(x, y, F - .006, w, .10, .055, t), (x + .05, y - .065, F + .03, w * .7, .08, .05, t)], 'kurkar', i * 4)
    for i, (x, y, z) in enumerate(((-.36, .74, 0), (.02, .74, 0), (.31, .74, 0), (.60, .57, 0), (-.68, .60, 0), (-.06, .70, .05), (.37, .66, .05), (-.60, .63, .05))): m.bush(x, y, F - .012 + z, .030 + .012 * rnd(i, 3), ['oak', 'vine', 'olive'][i % 3], i, seg=6)
    with m.at(-.33, .775, F - .002, .15):
        for s in (-1, 1): m.tube([(s * .10, 0, -.01), (s * .10, 0, .085)], .005, 'timber', 4)
        m.tube([(-.115, 0, .08), (.115, 0, .08)], .004, 'timber', 4); sheet(m, lambda u, v: (-.09 + .18 * u, .012 * sin(u * 7) * v, .081 - .060 * v), 5, 2, '#8f7f63'); folk(m, .05, .05, 0, 2, .075, 0)
    boat(m, .26, .80, F - .006, .17, .4, None, False); folk(m, .15, .78, F - .002, 0, .075, 1.2); [ewe(m, x, y, F - .002, .085, t, i, 'goat', i == 1) for i, (x, y, t) in enumerate(((.66, .60, 2.2), (.55, .70, .6)))]
    for i, (x, y, w, dd, t2) in enumerate(((.70, -.10, .13, .10, -.1), (.86, -.04, .11, .10, -.2), (.52, -.11, .11, .09, .05), (-.74, .02, .12, .09, .3))): hut(m, x, y, F, w, dd, .08, t2, i, ['lime', 'mudpale', 'mudwash'][i % 3], 'roof', 'kurkar', 2, i == 1)
    for i, (x, y) in enumerate(((.90, .18), (.86, -.26), (-.86, .22), (.78, .42), (.34, -.16))): m.palm(x, y, F - .01, .21, i, 9)
    return m, 1024

def packed_light(m, plan, z, size, gap, seed, h, solid=(), keep=(), washes=('lime', 'mudpale', 'mudwash', 'mudpale', 'rose'), most=60, foot='field'):
    """houses fitted close inside a plan, from the light kind"""
    xs = [p[0] for p in plan]; ys = [p[1] for p in plan]; v = min(ys); n = r = 0
    while v < max(ys):
        d = size * (.85 + .25 * rnd(r, seed)); u = min(xs) + rnd(r, seed + 1) * size * .5
        while u < max(xs):
            w = size * (.8 + .5 * rnd(int(u * 97), r + seed)); c = quad(u + w / 2, v + d / 2, w, d); ok = all(inside(plan, *p) for p in c) and not any(inside(q, *p) for q in solid for p in c + [(u + w / 2, v + d / 2)]) and all(math.hypot(u + w / 2 - a, v + d / 2 - b) > k + w * .5 for a, b, k in keep)
            if ok and n < most: hut(m, u + w / 2, v + d / 2, z, w * .95, d * .95, h[0] + (h[1] - h[0]) * rnd(n, seed + 5), (rnd(n, seed + 7) - .5) * .08, n + seed, washes[n % len(washes)], foot=foot, upper=rnd(n, seed + 2) > .62); n += 1; u += w + gap * (3 if n % 4 == 0 else 1)
            else: u += size * .2
        v += d + gap * (3.2 if r % 2 else 1.2); r += 1

def flock():
    """shepherds on the plain of Sharon watering a big mixed flock of sheep and goats at a stone trough beside the well, with a low black tent behind"""
    m = Model('flock'); m.smooth = 58; F = .035; land(m, 1.17, .98, F, 'turf', 14)
    patch(m, .06, -.15, .56, .33, F, 'dust', 2, 30, h=.0016); patch(m, -.36, .24, .30, .12, F, 'dust', 5, 26, h=.0016)
    # the well, its mouth worn by ropes, a forked post and someone drawing
    wx, wy = .46, .02; m.lathe(wx, wy, F - .006, [(.20, 0), (.19, .025), (.125, .027), (.12, .095), (.078, .10), (.074, .03), (0, .03)], 16, 'honeysmall', k=.15, mats=['fieldbig', 'pave', 'honeysmall', 'lime', 'fieldbig', DARK]); [m.tube([(wx + s * .13, wy + .02, F), (wx + s * .115, wy + .01, F + .24)], .010, 'timber', 5) for s in (-1, 1)]; m.tube([(wx - .15, wy + .01, F + .235), (wx + .15, wy + .01, F + .235)], .009, 'timber', 5); m.tube([(wx, wy + .01, F + .23), (wx, wy + .01, F + .11)], .003, '#dcc9a0', 3); m.lathe(wx, wy + .01, F + .085, [(.014, 0), (.024, .03), (0, .03)], 7, '#6b4a34', k=.1); m.tube([(wx, wy + .01, F + .235), (wx - .02, wy - .16, F + .12)], .003, '#dcc9a0', 3); person(m, wx - .02, wy - .19, F + .018, 0, .19, pi)
    # two long troughs
    for x, y, L, t in ((.0, -.10, .60, .10), (.05, -.36, .44, -.06)):
        with m.at(x, y, F, t): m.box(0, 0, -.005, L, .10, .058, 'honeybig', 'lime', k=.2); m.box(0, 0, .05, L - .035, .066, .0045, '#7d6747', k=.1); m.box(0, 0, .053, L - .045, .056, .0045, 'pool', k=.25); [m.box(s * L * .5, 0, -.004, .03, .12, .066, 'lime', k=.1) for s in (-1, 1)]
    K = []
    for s, x, y, L, t in ((1, .0, -.10, .60, .10), (-1, .0, -.10, .60, .10), (1, .05, -.36, .44, -.06), (-1, .05, -.36, .44, -.06)):
        for i in range(int(L / .088)): u = -L / 2 + .045 + i * .088; rnd(i, s * 3 + y * 9) > .16 and K.append((x + cos(t) * u - sin(t) * s * .135, y + sin(t) * u + cos(t) * s * .135, -s * pi / 2 + t + (rnd(i, s) - .5) * .35, True))
    for p in strew(200, 31, .88, .70, 0, -.02, [(wx, wy, .26), (-.42, .48, .36), (.03, -.10, .32), (.06, -.36, .28), (-.30, -.10, .15), (.30, -.10, .15), (.72, .50, .18), (-.72, -.20, .10)]):
        if len(K) < 44 and all(math.hypot(p[0] - q[0], p[1] - q[1]) > .135 for q in K): K.append((*p, rnd(len(K), 3) * 6.3, len(K) % 3 == 0))
    for i, (x, y, t, d) in enumerate(K): ewe(m, x, y, F, .125 if i % 9 else .085, t, i, 'goat' if i % 5 in (1, 3) else 'sheep', d, not d and i % 6 == 4)
    # the black tent
    with m.at(-.42, .50, F, .12):
        tent(m, 0, 0, 0, .74, .32, .22); m.box(.05, -.02, .006, .20, .12, .012, 'ochre', k=.2); m.box(-.2, .02, .006, .15, .10, .012, 'blue', k=.2); [pot(m, .24 + .05 * i, -.08, 0, .065, ['clay', 'claypale'][i % 2]) for i in range(2)]; person(m, -.06, -.11, .006, 5, .15, .3)
        m.lathe(.08, -.28, 0, [(.045, 0), (.042, .02), (.028, .014), (0, .014)], 8, '#9c8a68', k=.1, mats=['#9c8a68', '#9c8a68', '#3a2a22']); m.lathe(.08, -.28, .014, [(.016, 0), (.02, .012), (0, .05)], 5, '#e98a2c', k=.1); person(m, .20, -.28, 0, 1, .17, -1.4); person(m, -.04, -.30, 0, 3, .17, 1.6)
    with m.at(-.42, .50, F, .12):  # behind the tent: ropes to their pegs, bedding and sacks piled, water skins on a pole, a kid at the ropes
        for i in range(4): X = (i / 3 - .5) * .70; m.tube([(X, .155, .068), (X * 1.06, .265, -.006)], .0022, '#c9b48c', 3); m.tube([(X * 1.06, .262, -.012), (X * 1.05, .270, .018)], .0045, 'timber', 3)
        m.bush(-.12, .215, -.004, .050, '#8a6b48', 2, seg=7, sq=.62); m.bush(-.045, .225, -.004, .042, '#b79a70', 3, seg=7, sq=.6); m.box(.07, .215, -.004, .12, .060, .030, 'red', k=.1, turn=.1); m.box(.07, .215, .026, .11, .055, .022, 'ochre', k=.1, turn=.05)
        [m.tube([(x, .225, -.01), (x, .225, .15)], .0055, 'timber', 4) for x in (.19, .33)]; m.tube([(.175, .225, .145), (.345, .225, .145)], .005, 'timber', 4); [m.bush(x, .225, .072, .024, '#5b3d2a', i, seg=6, sq=1.3) for i, x in enumerate((.225, .285))]; ewe(m, -.24, .215, -.006, .085, .6, 1, 'goat')
    person(m, -.72, -.20, F, 2, .20, 1.2, 'staff'); person(m, -.36, -.16, F + .003, 3, .19, 1.5, 'staff'); person(m, .44, -.44, F, 4, .19, -1.2, 'staff'); person(m, .30, .18, F, 5, .18, .4, 'jar'); hound(m, -.62, -.34, F, .14, .7); hound(m, .60, -.36, F, .14, 2.4, '#4a3a30')
    ass(m, .72, .48, F, .17, 2.5, 'ochre')
    tree(m, .44, .62, F - .02, .46, 'oak', 4, 10, .27, .32, '#6b5644'); tree(m, .92, .26, F - .03, .34, 'oak', 8, 8, .25, .30, '#6b5644')
    for i, (x, y) in enumerate(strew(60, 41, .98, .80, 0, 0, [(.05, -.2, .42), (-.42, .48, .36), (wx, wy, .2)])): tuft(m, x, y, F - .004, .04, i, 'grass', '#d22f1e' if i % 3 < 2 else '#f3ecda', 4 if i % 3 else 3)
    rocks(m, -.88, .18, F - .01, .08, 4, 'limecrag', 2); rocks(m, .84, -.28, F - .01, .07, 4, 'limecrag', 5)
    return m, 1024

def almonds():
    """an almond orchard in flower near Dothan, in rows on stone terraces, with a rock-cut cistern under a stone mouth, and pickers with poles, cloths and baskets"""
    m = Model('almonds'); m.smooth = 58; F = .04; lev = [(oval(.98, .80, 34, 0, 0, 0, .10, 3), F), (oval(.84, .52, 30, 0, -.02, .22, .08, 5), .125), (oval(.70, .36, 28, 0, .02, .35, .08, 7), .21), (oval(.50, .20, 24, 0, .0, .48, .08, 9), .295)]
    land(m, 1.16, .98, F, 'turf', 7, [inset(lev[1][0], .03)]); patch(m, -.16, -.47, .60, .18, F, 'earth', 6, 26)
    for i in range(1, 4): ledge(m, lev[i][0], lev[i - 1][1] - .005, lev[i][1], 'earth', 'terrace', inset(lev[i + 1][0], .03) if i < 3 else None)
    # low grass in bands between the tree rows
    for y0, z, w in ((-.43, F, 1.45), (-.60, F, 1.1), (-.20, .125, 1.0), (.075, .21, .78), (.37, .295, .60)):
        for i in range(int(w / .15)): x = -w / 2 + .15 * (i + .5); z > F and [tuft(m, x + .05 * q - .05, y0 + .02 * (q % 2), z, .035, i + q, 'grass', '#e8b02e' if (i + q) % 4 == 0 else None, 3) for q in range(3)]
    T = []; T += [(-.74 + .235 * i, -.30 + .03 * (i % 2) + .06 * abs(i - 2), F, .30) for i in range(5)]; T += [(-.62 + .23 * i, -.14 + .07 * abs(i - 2.6) ** 1.3 * .5, .125, .29) for i in range(6)]; T += [(-.48 + .20 * i, .135 + .03 * abs(i - 2.5), .21, .28) for i in range(6)]; T += [(-.34 + .17 * i, .42 + .05 * (i % 2), .295, .28) for i in range(5)]; T += [(-.64, .64, F, .28), (-.20, .83, F - .006, .29), (.34, .81, F - .006, .28), (-.15, .59, .295, .26), (.19, .60, .295, .27)]  # the last five: round the back
    for i, (x, y, z, h) in enumerate(T): tree(m, x, y, z, h * (.92 + .2 * rnd(i, 4)), 'almond', i, 6, .27, .34, '#45302a', .04 * (i % 3 - 1), 6, .155)
    for i, (x, y, z, h) in enumerate(T):  # fallen petals
        for q in range(7): a = q * 2.4 + i; r = h * (.15 + .35 * rnd(q, i)); X, Y = x + cos(a) * r, y - abs(sin(a)) * r; m.face([(X - .0095, Y - .006, z + .0062), (X + .008, Y - .008, z + .0062), (X + .001, Y + .0095, z + .0062)], ['#fff3f2', '#f4cfd8'][q % 2], k=.1)
    # the cistern: a hump of living rock with steps cut in it, a raised stone mouth, a trough
    with m.at(.50, -.47, F, -.15):
        m.hill(0, 0, .27, .085, 'limecrag', 4, 20, 5, .8, .22, .55, z=-.01); z = .073; m.lathe(0, .0, z, [(.085, 0), (.082, .05), (.050, .055), (.048, .0), (0, .0)], 14, 'honeysmall', k=.15, mats=['honeysmall', 'lime', 'fieldbig', DARK]); m.lathe(.115, -.055, z, [(.05, 0), (.05, .014), (0, .016)], 12, 'honeybig', k=.1); [m.box(-.13 - i * .035, -.11 - i * .018, -.005, .05, .09, .075 - i * .020, 'honeysmall', k=.12, turn=.45) for i in range(4)]
        for s in (-1, 1): m.tube([(s * .10, .03, z), (s * .02, .01, z + .19)], .007, 'timber', 4)
        m.tube([(0, .01, z + .185), (0, .01, z + .03)], .0028, '#dcc9a0', 3); m.tube([(0, .01, z + .185), (-.06, -.09, z + .10)], .0028, '#dcc9a0', 3); person(m, -.075, -.11, z, 2, .165, 2.6); pot(m, .05, -.12, z, .06, 'clay'); pot(m, .01, -.135, z, .055, 'claypale'); person(m, -.30, -.12, 0, 0, .165, -.9, 'jar')
        m.box(.16, -.21, -.01, .22, .07, .045, 'honeybig', k=.2, turn=.1); m.box(.16, -.21, .032, .19, .045, .004, 'pool', k=.2, turn=.1)
    # pickers
    with m.at(-.30, -.52, F + .005, .1):
        m.box(0, 0, 0, .30, .19, .006, 'linen', k=.3); dots(m, .24, .14, .007, 7, 4, .0095, ['#b98a56', '#8f6238', '#cba36a'], 3); person(m, -.20, .0, 0, 0, .17, 1.3); person(m, .19, .05, 0, 4, .17, -1.0); m.tube([(.165, .03, .09), (.06, .26, .30)], .0045, '#b98a56', 4); basket(m, .05, -.14, 0, .038, '#b98a56'); basket(m, -.05, -.15, 0, .034, '#cba36a')
    ladder(m, -.585, -.335, F, .22, .1, .30, .06); person(m, -.68, -.48, F, 3, .165, .3); basket(m, -.60, -.50, F, .036, '#b98a56'); person(m, -.02, -.19, .125, 1, .16, .4); basket(m, .05, -.20, .125, .034, '#b98a56'); person(m, .30, .09, .21, 0, .155, -.3, 'jar'); person(m, -.20, .10, .21, 5, .155, .5)
    ass(m, .06, -.68, F + .003, .165, .2, 'thatch')
    # steps between the terraces
    for x, y, z0, h in ((.14, -.325, F, .085), (-.12, -.035, .125, .085), (.10, .262, .21, .085)): [m.box(x + .034 * i, y - .012, z0, .036, .05, h * (i + 1) / 5, 'honeysmall', k=.12) for i in range(5)]
    # round the back: steps let into the high wall, a fallen stretch, a picker, sheep let in to graze under the trees
    [m.box(.66 - .050 * i, .625 + .022 * i, F - .01, .052, .075, .030 + .032 * i, 'honeysmall', k=.12, turn=-.42) for i in range(6)]; ledges(m, [(-.43, .735, F - .01, .13, .09, .05, .3), (-.50, .715, F - .01, .09, .07, .035, 1), (-.38, .79, F - .012, .07, .06, .03, 2)], 'limecrag', 3)
    person(m, .10, .84, F - .008, 4, .16, 2.8); basket(m, .18, .87, F - .010, .036, '#b98a56'); [ewe(m, x, y, F - .006, .115, t, i, 'sheep', i != 1) for i, (x, y, t) in enumerate(((-.04, .88, .5), (.60, .80, 2.4), (-.78, .50, 1.0)))]
    for i, (x, y) in enumerate(((-.30, .90), (.48, .88), (.74, .60), (-.72, .74), (.02, .78), (-.88, .36))): [tuft(m, x + .05 * q - .05, y + .02 * (q % 2), F - .012, .04, i + q, 'grass', ['#c8321f', '#e8b02e', '#f3ecda'][i % 3], 3) for q in range(3)]
    rocks(m, .86, -.16, F - .01, .09, 5, 'limecrag', 3); rocks(m, -.88, -.06, F - .01, .08, 4, 'limecrag', 6)
    for i, (x, y) in enumerate(strew(40, 17, .96, .78, 0, -.05, [(-.1, .4, .62), (.5, -.47, .30), (-.3, -.52, .2)])): y < -.2 and tuft(m, x, y, F - .003, .04, i, 'grass', ['#c8321f', '#f3ecda', '#e8b02e'][i % 3], 4)
    return m, 1024

def samaria():
    """Samaria, the hill Omri bought and Ahab built on: terraced slopes, a casemate wall of fine cut stone round the summit, and the ivory-trimmed palace about its courts, with curling capitals and a long pool"""
    m = Model('samaria'); m.smooth = 32; T = .36; Q = lambda g: [(cos(a) * (.84 + g) * e, .07 + sin(a) * (.60 + g * .95) * e) for a, e in ((i * 2 * pi / 36 + .04, (1 + .05 * (rnd(i, 4) - .5)) * (abs(cos(i * 2 * pi / 36 + .04)) ** 3 + abs(sin(i * 2 * pi / 36 + .04)) ** 3) ** (-1 / 3)) for i in range(36))]
    tell(m, Q(.16), .085, .16, 'turf', 'turf', [inset(Q(.08), .03)], seed=8, n=72, rows=4, rough=.015); ledge(m, Q(.08), .08, .165, 'tellbare', 'terrace', inset(Q(-.01), .03)); ledge(m, Q(-.01), .16, .25, 'turf', 'terrace', inset(Q(-.09), .03))
    w, d, cx, cy = 1.24, .84, .0, .09; S = lambda o: quad(cx, cy, w - 2 * o, d - 2 * o); pool = quad(-.20, -.075, .58, .10)
    ledge(m, Q(-.09), .245, T - .04, 'court', 'limecrag', S(.10))
    p = S(-.02); q = S(0)
    for i in range(4): j = (i + 1) % 4; m.face([(*p[i], T - .125), (*p[j], T - .125), (*q[j], T), (*q[i], T)], 'honey', k=.22)
    deck(m, S(0), T, 'pave', [pool], k=.24)
    # the casemate wall: two walls with rooms between, some roofed, some open to the sky
    t, g = .024, .085; gate = .36
    def run(L, x0, skip=(), h=.10):
        N = max(2, round(L / .105)); u = L / N
        for (a, b) in ([(-L / 2, L / 2)] if not skip else [(-L / 2, skip[0]), (skip[1], L / 2)]): m.box((a + b) / 2, t / 2, 0, b - a, t, h * 1.12, 'honey', 'lime', k=.22); m.box((a + b) / 2, g, 0, b - a, t * .8, h * .9, 'honeysmall', 'lime', k=.25); merlons(m, a, b, .008, h * 1.118, max(1, round((b - a) / .085)), .048, .022, .014, 'lime')
        for i in range(N + 1):
            x = -L / 2 + u * i
            if skip and skip[0] + .01 < x < skip[1] - .01: continue
            m.box(x, t + (g - t) / 2 - .004, 0, .015, g - t - .008, h * .88, 'honeysmall', 'lime', k=.2)
            if i < N and i % 2 == 0 and not (skip and skip[0] - u < x < skip[1]): m.box(x + u / 2, t + (g - t) / 2 - .004, h * .78, u - .02, g - t - .012, .012, 'roof', k=.25)
    with m.at(cx, cy - d / 2, T): run(w - .1, 0, (gate - .09, gate + .09), .08)
    with m.at(cx, cy + d / 2, T, pi): run(w - .1, 0)
    with m.at(cx + w / 2, cy, T, pi / 2): run(d - .1, 0)
    with m.at(cx - w / 2, cy, T, -pi / 2): run(d - .1, 0)
    # outside: shallow piers, slit windows to the store rooms, spouts for the rain with their stains, and a small back gate
    for X, Y, L, t_ in ((cx, cy + d / 2, w, pi), (cx + w / 2, cy, d, pi / 2), (cx - w / 2, cy, d, -pi / 2)):
        with m.at(X, Y, T, t_):
            n = 5 if L > 1 else 3
            for i in range(n): u = ((i + .5) / n - .5) * (L - .22); m.box(u, -.004, -.118, .055, .030, .222, 'honeysmall', 'lime', k=.22)
            for i in range(n - 1 - (t_ == pi)): u = ((i + 1) / n - .5) * (L - .22); hole(m, 1, 0, 0, u + .03, .038, .009, .034); hole(m, 1, 0, 0, u - .03, .038, .009, .034); m.box(u, -.014, .004, .014, .034, .010, 'lime', k=.1)
    with m.at(cx - .30, cy + d / 2, T, pi): hole(m, 1, 0, 0, 0, -.045, .046, .074, out=.016); m.box(0, -.012, .030, .075, .018, .013, 'lime', k=.1); [m.box(s_ * .030, -.010, -.05, .013, .018, .082, 'lime', k=.1) for s_ in (-1, 1)]; [m.box(0, -.030 - .024 * i, -.16, .064, .026, .112 - .018 * i, 'honeysmall', k=.15) for i in range(4)]; folk(m, .012, -.13, -.113, 4, .05, pi, 'jar')
    for a in (-1, 1):
        for b in (-1, 1): m.box(cx + a * (w / 2 - .045), cy + b * (d / 2 - .045), T - .03, .12, .12, .19, 'honey', 'roofpale', k=.25, taper=.97); m.box(cx + a * (w / 2 - .045), cy + b * (d / 2 - .045), T + .155, .124, .124, .010, 'lime', k=.1); crown(m, cx + a * (w / 2 - .045), cy + b * (d / 2 - .045), T + .164, .118, .118, 'lime', .055, .022, .014)
    # the gate, its jambs under curling capitals
    G = cx + gate; Y = cy - d / 2
    for s in (-1, 1): m.box(G + s * .088, Y + .035, T - .05, .062, .115, .21, 'honeybig', 'roofpale', k=.25, taper=.97); crown(m, G + s * .088, Y + .035, T + .158, .06, .11, 'lime', .03, .02, .012); scroll(m, G + s * .045, Y - .026, T, .105, .0095)
    m.box(G, Y - .012, T + .105, .15, .05, .018, 'lime', k=.15); m.box(G, Y + .05, T + .10, .10, .06, .04, 'honeysmall', 'roofpale', k=.2); m.box(G, Y + .03, T, .075, .008, .10, DARK, k=.1)
    for i in range(12): m.box(G + .0 + .004 * i, Y - .05 - i * .034, 0, .12 + .003 * i, .036, max(.02, T + .005 - i * .0265), 'honeysmall', k=.15)
    # the palace
    def block(x, y, w, d, h, wins=3, up=0, wash='honeybig', roof='roofpale'):
        with m.at(x, y, T): m.box(0, 0, 0, w, d, h, wash, roof, k=.25); m.box(0, 0, h * .97, w * 1.0 + .012, d + .012, .010, 'lime', k=.1); parapet(m, w + .006, d + .006, h + .004, 'lime', .012, .018); wins and windows(m, -w * .46, w * .46, -d / 2 - .001, h * .52, wins, .016, .030)
    X0, Y0 = -.24, .235; block(X0, Y0 + .115, .56, .11, .175, 0); [windows(m, X0 + s * .113 - .07, X0 + s * .113 + .07, Y0 + .059, T + .126, 3, .016, .028) for s in (-1, 1)]; block(X0 - .235, Y0 - .03, .09, .18, .115, 2); block(X0 + .235, Y0 - .03, .09, .18, .115, 2); block(X0, Y0 - .02, .07, .16, .105, 0); m.box(X0 - .17, Y0 + .125, T + .18, .20, .085, .075, 'lime', 'roof', k=.2); windows(m, X0 - .26, X0 - .08, Y0 + .082, T + .205, 4, .016, .028); m.box(X0 - .17, Y0 + .125, T + .253, .215, .10, .009, 'honeysmall', k=.1)
    for s in (-1, 1):
        x = X0 + s * .113; m.box(x, Y0 - .03, T, .155, .175, .006, 'lime', k=.2); m.box(x, Y0 - .045, T, .10, .09, .0085, 'mosaic' if s > 0 else 'pave', k=.1)
        for i in range(3): scroll(m, x - .052 + .052 * i, Y0 + .035, T + .004, .105, .0092)
        m.box(x, Y0 + .047, T + .108, .156, .04, .012, 'timber', 'roof', k=.2); m.box(x, Y0 + .0585, T, .034, .006, .085, '#6b1f2c', k=.1)
        m.box(x - .05, Y0 - .118, T, .055, .016, .05, 'honeysmall', 'lime', k=.2); m.box(x + .05, Y0 - .118, T, .055, .016, .05, 'honeysmall', 'lime', k=.2)
    m.palm(X0 - .15, Y0 - .09, T, .12, 1, 8); m.palm(X0 + .155, Y0 - .09, T, .12, 3, 8); folk(m, X0 + .1, Y0 - .05, T + .007, 0, .05, 1); folk(m, X0 - .1, Y0 - .03, T + .007, 1, .05, 2)
    # the house of the ivories, and the store where the oil and wine came in with their written sherds
    block(.20, .385, .22, .12, .135, 4); m.box(.20, .405, T + .14, .12, .07, .06, 'lime', 'roofpale', k=.2); windows(m, .15, .25, .369, T + .157, 2, .016, .026)
    for i in range(4): scroll(m, .125 + .05 * i, .300, T, .085, .0080)
    m.box(.20, .303, T + .085, .21, .04, .010, 'lime', 'roof', k=.15)
    with m.at(.43, .25, T):
        m.box(0, .02, 0, .15, .30, .006, 'court', k=.2)
        for i in range(4): m.box(.0, -.12 + i * .093, 0, .16, .016, .075, 'honeysmall', 'lime', k=.2)
        m.box(.075, .02, 0, .016, .28, .08, 'honeysmall', 'lime', k=.2); [urn(m, -.05 + .032 * i, -.095 + .093 * r, .006, .05, ['clay', 'claypale', 'clay'][(i + r) % 3], None, 5) for i in range(4) for r in range(3)]; [0 and urn(m, -.05 + .032 * i, -.065 + .093 * r, .006, .05, ['claypale', 'clay'][(i + r) % 2], None, 5) for i in range(4) for r in range(3)]
    # the pool
    pit_of(m, pool, T, .05, 'honeysmall', 'pool', .016, 'lime'); [m.palm(-.53, -.10 + .07 * i, T, .12, i + 4, 8) for i in range(2)]; [folk(m, x, y, T, c, .05, c) for x, y, c in ((-.20, -.155, 2), (.14, -.10, 3), (.16, .03, 0), (.30, -.08, 5), (.36, -.20, 1))]; beast(m, .24, -.15, T, 'donkey', .6, .55, 1, 'clay'); awning(m, .22, .08, T, .11, .08, .05, 'red')
    # houses and trees on the steps of the hill
    def on(a, g): e = (abs(cos(a)) ** 3 + abs(sin(a)) ** 3) ** (-1 / 3); return cos(a) * (.84 + g) * e, .07 + sin(a) * (.60 + g * .95) * e
    for i, a in enumerate([-pi + .12 + i * (pi - .24) / 8 for i in range(9)] + [.34, .78, 1.28, 1.62, 2.12, 2.72]):
        x, y = on(a, .020); x1, y1 = on(a + .05, .020); abs(x - G) > .13 and hut(m, x, y, .165, .10, .062, .055 + .01 * (i % 3), math.atan2(y1 - y, x1 - x), i, ['mudwash', 'mudpale', 'mudwarm'][i % 3], upper=i % 4 == 1)
    for i in range(20):
        a = -pi - .1 + i * 2 * pi / 20; p = on(a, -.058); (i % 2 or a > .1) and abs(p[0] - G) > .11 * (a < 0) and clump(m, *p, .25, .026, ['vine', 'oak'][i % 5 == 0], i, 5); q = on(a + .05, .118 + .05 * (i % 2)); (abs(q[0] - G - .03) > .14 or a > 0) and (a < .1 or i % 4 != 2) and tree(m, *q, .083 - .012 * (i % 2), .125, 'olive', i, 4, .2, .3, '#6b5644', 0, 0, .23)
    for i, (a, g_) in enumerate(((1.05, .028), (1.45, .028), (1.9, .028), (2.45, .03))): folk(m, *on(a, g_), .167, i + 2, .05, i * 2.1, 'jar' if i == 2 else None)
    line(m, *on(1.44, .034), .166, .11, .055, 0, 3, 2); [ewe(m, *on(a, .20), .070, .060, i * 2, i, 'goat' if i % 2 else 'sheep', i == 1) for i, a in enumerate((1.5, 1.58, 1.72))]
    for i in range(3): folk(m, G + .03 + .02 * i, Y - .16 - .11 * i, T + .005 - .0265 * (3.3 + 3.25 * i) + .012, i, .05, i * 2, 'jar' if i == 1 else None)
    return m, 1536

def tirzah():
    """Tirzah, the first royal town of the north: 'four-room' houses in rows inside a wall on a low hill, their pillared yards open to view, with ovens, looms and a potter's kiln"""
    m = Model('tirzah'); m.smooth = 32; T = .20; top = oval(.86, .62, 22, .08, 0, .03, .09, 2); f = tell(m, soft(top, 2), T, .22, 'tell', 'court', seed=17, n=72, rows=6, steep=1.6); W = inset(top, .03); gx = .10; g = min(range(22), key=lambda i: abs((W[i][0] + W[(i + 1) % 22][0]) / 2 - gx) + (W[i][1] > 0) * 9)
    wall(m, W, T, .085, .046, 'fieldbig', 'mudwash', True, [i for i in range(0, 22, 5) if i not in (g, g + 1)], .11, step=.11, gap=(g,)); a, b = W[g], W[(g + 1) % 22]; gx, gy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    for s in (-1, 1): tower(m, gx + s * .10, gy - .01, T - .05, .10, .13, .22, 'fieldbig', 'mudwash'); m.box(gx + s * .10, gy + .085, T, .10, .07, .085, 'field', 'roof', k=.25)
    m.box(gx, gy - .01, T + .095, .11, .07, .035, 'mudwash', 'roof', k=.2); m.box(gx, gy - .03, T, .10, .01, .095, DARK, k=.1)
    R = [(gx - .055, gy - .06, T + .002), (gx + .055, gy - .06, T + .002), (gx + .16, gy - .36, .0), (gx + .02, gy - .37, .0)]; m.face([R[3], R[2], R[1], R[0]], 'pave', k=.2); m.face([R[0], (gx - .12, gy - .05, 0), R[3]], 'terrace', k=.3); m.face([R[1], R[2], (gx + .14, gy - .05, 0)], 'terrace', k=.3)
    # the slope behind: a low terrace wall with vines, rock, scrub, a few sheep, and a path worn to the back wall
    for i, (u, v, w_) in enumerate(((.20, .35, .15), (.33, .55, .13), (.44, .30, .16), (.10, .45, .12), (.52, .5, .12), (.92, .4, .13))): a = f(u, v); b = f(u + .01, v); ledges(m, [(a[0], a[1], a[2] - .008, w_, w_ * .55, .030, math.atan2(b[1] - a[1], b[0] - a[0]))], 'limecrag', i * 3)
    for i in range(13): a = f(.215 + .0085 * i, .52); b = f(.215 + .0085 * i + .004, .52); m.box(a[0], a[1], a[2] - .022, .050, .022, .034 + .006 * rnd(i, 2), 'terrace', 'honeysmall', k=.25, turn=math.atan2(b[1] - a[1], b[0] - a[0]), taper=.9); c = f(.215 + .0085 * i, .68); i % 2 and clump(m, c[0], c[1], c[2] - .006, .024, 'vine', i, 5)
    for i, (u, v) in enumerate(((.28, .2), (.38, .36), (.48, .62), (.15, .25), (.41, .7))): a = f(u, v); clump(m, a[0], a[1], a[2] - .010, .036, ['oak', 'olive'][i % 2], i, 6, .7)
    for i, (u, v, t) in enumerate(((.345, .12, .5), (.365, .2, 2.2))): a = f(u, v); ewe(m, a[0], a[1], a[2], .066, t, i, 'goat' if i == 1 else 'sheep', i == 0)
    a = f(.385, .10); folk(m, *a, 1, .068, 2.6)
    # three rows, with lanes between them
    H = [(-.52, -.26, .19, .22, .10), (-.30, -.305, .20, .22, .05), (.36, -.275, .21, .22, -.07), (-.63, .03, .18, .22, .05), (-.43, .015, .19, .22, .0), (-.22, .01, .20, .22, .0), (.18, .01, .20, .22, .0), (.39, .015, .19, .22, .0), (.60, .03, .18, .22, -.05), (-.46, .335, .20, .22, -.05), (-.245, .36, .20, .22, .0), (-.03, .37, .20, .22, .0), (.19, .36, .20, .22, .0), (.41, .33, .20, .22, .05)]
    for i, (x, y, w, d, t) in enumerate(H): rows4(m, x * 1.04, y * 1.02, T, w - .022, d - .005, .072 + .008 * (i % 3), t, i, ['mudwash', 'mudpale', 'mudwarm', 'mudpale', 'rose'][i % 5], up=i in (1, 6, 8, 10))
    for x, y, w, d, t in ((-.02, .30 - .27, .15, .006, 0), (-.0, .18, 1.1, .05, 0), (.0, -.145, 1.0, .05, 0), (gx, -.28, .07, .25, 0)): m.box(x, y, T - .003, w, d, .006, 'pave', k=.2)
    # the open place inside the gate: looms at work, a big oven, the potter's kiln
    for i, (x, y) in enumerate(((-.06, .03), (.03, .06))): loom(m, x, y, T, .10, .1 - .3 * i, ['red', 'blue'][i]); folk(m, x - .01, y - .045, T, i, .07, pi)
    oven(m, -.10, -.06, T, .030); folk(m, -.055, -.075, T, 3, .07, 1.2); oven(m, .24, -.20, T, .026); folk(m, .22, -.25, T, 1, .068, .4)
    with m.at(.60, -.19, T, -.3, .74): m.lathe(0, 0, 0, [(.066, 0), (.064, .05), (.05, .085), (.026, .10), (.022, .09), (0, .08)], 12, 'mudred', k=.12, mats=['mudred', 'mudred', 'clay', '#3a2a22', '#e07b2a']); m.box(0, -.064, 0, .034, .02, .03, '#e07b2a', k=.1); m.box(0, -.072, .03, .05, .03, .01, 'mudred', k=.1); [urn(m, -.10 + .034 * i, -.10 - .015 * (i % 2), 0, .045, ['clay', 'claypale', 'mudred'][i % 3]) for i in range(6)]; folk(m, .09, -.05, 0, 2, .07, -1)
    # a washing line of dyed yarn, people in the lanes
    for i, (x, y, l) in enumerate(((gx, -.36, 0), (gx + .02, -.16, 'jar'), (-.13, -.16, 0), (-.40, .175, 'jar'), (.05, .19, 0), (.30, -.135, 0), (.28, .185, 0), (-.56, -.12, 0), (gx + .05, gy - .17, 'jar'), (gx + .07, gy - .27, 0))): folk(m, x, y, T if i < 8 else [T * .58, T * .26][i - 8], i, .066, i * 1.4, l or None)
    beast(m, .0, -.155, T + .003, 'donkey', .1, .78, 1, 'clay'); [ewe(m, .46 + .07 * i, -.12 + .01 * i, T, .065, i * 2, i, 'goat' if i % 2 else 'sheep') for i in range(3)]
    # the spring below the hill, olives and vines on the slope
    with m.at(-.64, -.66, 0, -.3): land(m, .27, .20, .010, 'tell', 5, n=28, out=.35, wob=.25); m.prism(oval(.15, .075, 12, 0, 0, 0, .3, 3), -.0, .0135, 'pool', 'pool', k=.3); rocks(m, .02, .09, 0, .10, 5, 'limecrag', 3); reeds(m, -.13, .02, 0, .09, 9, 2, .04); folk(m, .13, -.07, .0, 1, .068, 1, 'jar')
    for i, (x, y) in enumerate(((-.98, -.18), (-1.0, .10), (-.90, .40), (.96, .22), (1.0, -.10), (.86, -.42), (.58, -.66), (-.24, -.76), (.62, .66))): tree(m, x, y, -.0, .15, ['olive', 'olive', 'fig'][i % 3], i, 5, .22, .3, '#6b5644', 0, 10, .21)
    return m, 1024

def figs():
    """a fig farm in the Jordan valley: fruit drying on mats on the flat roofs and the threshing floor, ladders in the spreading trees, and a donkey laden with baskets"""
    m = Model('figs'); m.smooth = 58; F = .035; land(m, 1.16, .97, F, 'turf', 21); patch(m, -.05, -.06, .66, .60, F, 'dust', 8, 30)
    # the farmstead: two roofs at two heights, a walled yard, a shade of branches
    with m.at(-.18, .20, F, .06):
        def roofed(x, y, w, d, h, wash, seed): hut(m, x, y, 0, w, d, h, 0, seed, wash, 'roofpale', 'field', 2); [m.box(x - w * .43 + w * .86 * i / 7, y - d / 2 - .006, h - .035, .012, .03, .012, 'timber', k=.1) for i in range(8)]
        roofed(-.26, .10, .42, .34, .17, 'mudpale', 3); roofed(.19, .15, .46, .28, .24, 'mudwash', 6); [m.box(.05 + .11 * i, .008, .125, .034, .01, .045, DARK, k=.1) for i in range(4)]
        mat_of(m, -.35, .17, .17, .17, .14, .04, 5, 4, 1); mat_of(m, -.16, .17, .17, .16, .14, -.03, 6, 5, 2, ('#8c5a3a', '#a8713f', '#7a3b4e')); mat_of(m, -.31, .01, .17, .22, .10, .02, 8, 3, 3); mat_of(m, .07, .17, .24, .17, .19, .03, 6, 6, 4); mat_of(m, .28, .18, .24, .19, .18, -.05, 7, 6, 5, ('#8c5a3a', '#a8713f', '#7a3b4e', '#5b2c46')); person(m, -.13, .015, .17, 1, .135, .5); basket(m, -.18, .05, .17, .03); person(m, .175, .09, .24, 0, .135, -.4); basket(m, .38, .06, .24, .032)
        # the back of the house: beam ends, a shutter propped open, a store of firewood, jars in the shade, a hen run of sticks, washing
        with m.at(-.26, .10, 0): stubs(m, .42, .34, 2, .134, 6, .022, .010); stubs(m, .42, .34, 3, .134, 5, .022, .010)
        with m.at(.19, .15, 0): stubs(m, .46, .28, 2, .204, 7, .022, .010); stubs(m, .46, .28, 1, .204, 4, .022, .010); hole(m, .46, .28, 2, -.13, .12, .034, .040, out=.003); m.both([(.115, .143, .160), (.147, .143, .160), (.147, .170, .125), (.115, .170, .125)], 'timberpale', k=.1); hole(m, .46, .28, 2, .10, 0, .050, .105, out=.003); hood(m, .46, .28, 2, .10, .105, .074, o=.014)
        logs(m, .33, .325, 0, 4, .15, .0125); [pot(m, .0 - .055 * i, .325 + .012 * (i % 2), 0, .075 - .008 * i, ['clay', 'claypale'][i % 2]) for i in range(3)]; line(m, -.30, .36, 0, .30, .135, .05, 4, 5); person(m, -.13, .40, 0, 5, .145, 2.2)
        for i in range(5): m.box(-.04 + .044 * i, .292, .118 + .004 * (i % 2), .012, .010, .05, ['#5b2c46', '#7a3b4e', '#8c5a3a'][i % 3], k=.1, taper=.6)  # strings of figs under the eaves
        ladder(m, -.10, -.13, 0, .21, .0, .22, .07); ladder(m, .345, -.06, 0, .28, 0, .18, .07)
        for a, b, w, d in ((-.475, -.17, .03, .24), (-.35, -.29, .28, .03), (.06, -.29, .24, .03)): m.box(a, b, 0, w, d, .075, 'field', 'terrace', k=.25)
        m.box(-.30, -.13, 0, .01, .01, .12, 'timber'); [m.tube([(x, y, 0), (x, y, .15)], .007, 'timber', 4) for x, y in ((-.44, -.24), (-.44, -.09), (-.24, -.24), (-.24, -.09))]; m.box(-.34, -.165, .148, .24, .19, .010, 'thatch', k=.15); sprigs(m, -.34, -.165, .14, .12, 'fig', 12, 2, .5); [pot(m, -.41 + .05 * i, -.14 - .03 * (i % 2), 0, .07, ['clay', 'claypale'][i % 2]) for i in range(4)]; oven(m, -.03, -.20, 0, .038)
    # the floor in front, mats laid edge to edge
    m.prism(oval(.46, .225, 22, 0, .06, -.40, .08, 3), F - .006, .018, 'honeysmall', 'pave', k=.25); z = F + .013
    for i, (x, y, w, d, t) in enumerate(((-.17, -.35, .19, .14, .1), (.06, -.33, .20, .14, -.04), (.29, -.35, .19, .14, .05), (-.10, -.52, .20, .13, -.06), (.14, -.51, .20, .13, .08))): mat_of(m, x, y, z, w, d, t, 7, 5, i + 9, [('#5b2c46', '#7a3b4e', '#4b2440'), ('#8c5a3a', '#a8713f', '#7a3b4e'), ('#7f8f45', '#6b7a3a', '#5b2c46')][i % 3])
    person(m, -.045, -.43, z, 4, .15, 2.4); person(m, .31, -.49, z, 0, .15, -1.0); person(m, .40, -.24, z, 2, .15, -.5, 'jar'); [basket(m, x, y, F + .006 if abs(x) > .4 else z, .038) for x, y in ((.37, -.53), (-.33, -.44), (-.05, -.22), (.47, -.42))]
    # the orchard
    Tt = [(-.74, -.06, .36), (-.80, -.36, .34), (-.58, -.58, .33), (.60, .10, .36), (.82, -.10, .34), (.66, -.30, .33), (.80, .32, .34), (-.78, .30, .35), (-.58, .58, .33), (-.24, .65, .32), (.12, .66, .33), (.46, .56, .34)]
    for i, (x, y, h) in enumerate(Tt):
        patch(m, x, y, .12, .095, F, 'earth', i, 14, h=.0016)
        for q in range(2): a = i + q * 2.5; m.tube([(x, y, F), (x + cos(a) * h * .14, y + sin(a) * h * .14, F + h * .34)], h * .04, '#a59684', 5, r1=h * .022)
        tree(m, x, y, F, h, 'fig', i, 6, .28, .26, '#a59684', 0, 20, .165)
        for q in range(9): a = q * 2.4 + i; m.lathe(x + cos(a) * h * .34, y + sin(a) * h * .34, F + h * (.36 + .16 * rnd(q, i)), [(0, 0), (.011, .010), (0, .024)], 5, ['#5b2c46', '#7f8f45'][q % 2], k=.1)
    ladder(m, -.70, -.22, F, .24, -.25, .28, .065); person(m, -.60, -.26, F, 3, .15, 1.2); basket(m, -.64, -.35, F, .038); ladder(m, .60, -.44, F, .24, .1, .26, .065); person(m, .70, -.50, F, 1, .15, .2); basket(m, .58, -.54, F, .036)
    # the donkey with its panniers of figs, led by a child
    with m.at(-.22, -.685, F, .12):
        ass(m, 0, 0, 0, .18)
        for s in (-1, 1): basket(m, -.005, s * .056, .078, .044)
        person(m, .17, -.02, 0, 2, .14, 1.3); m.tube([(.135, 0, .135), (.155, -.02, .09)], .003, '#dcc9a0', 3)
    well(m, .33, -.02, F, .055); pot(m, .41, -.05, F, .065); pot(m, .43, .0, F, .06, 'claypale')
    for i, (x, y) in enumerate(strew(40, 51, .95, .77, 0, 0, [(-.15, .18, .50), (.06, -.40, .42), (.33, -.02, .1)])): tuft(m, x, y, F - .003, .042, i, 'grass', '#e8b02e' if i % 4 == 0 else None, 4)
    return m, 1024
