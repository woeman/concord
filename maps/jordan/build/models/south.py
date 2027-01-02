"""The south of Jordan: Petra, the copper works of Feynan, Montreal on its chalk hill, the camp at Rum, Humayma, the port of Ayla, the sanctuary of Tannur, Busayra, Maan and Zoar."""
from parts import *
import paint
from PIL import ImageDraw

_house = house
def house(m, x, y, z, w, d, h, turn=0, wash='limewash', seed=0, floors=1, room=None, stairs=None, foot='limefield', dome=False, shade=None):
    """the shared house, with its roof shade in broad straight stripes"""
    _house(m, x, y, z, w, d, h, turn, wash, seed, floors, room, stairs, foot, dome, None)
    if shade:
        with m.at(x, y, z, turn):
            A, B = w * .46, d * .34; Y = -d * .14; [m.tube([(p * A * .92, Y + r * B * .95, h - .004), (p * A * .92, Y + r * B * .95, h + .058)], .0042, 'cedar', 4) for p in (-1, 1) for r in (-1, 1)]; n = 4
            for i in range(n):
                u0, u1 = i / n, (i + 1) / n; f = lambda u, v, o=0: (-A + 2 * A * u, Y - B * 1.1 + 2.2 * B * v, h + .064 - .012 * sin(pi * u) - o); uv = [(u0, 0), (u1, 0), (u1, .98), (u0, .98)]; m.face([f(u0, 0), f(u1, 0), f(u1, 1), f(u0, 1)], shade, uv=uv)
                m.face([f(u0, 1, .004), f(u1, 1, .004), f(u1, 0, .004), f(u0, 0, .004)], shade, uv=uv)

# ---------- surfaces of my own, drawn once beside the shared ones ----------
def own(name, f):
    """a surface picture that only the south uses"""
    p = os.path.join(TEX, name + '.png')
    if not os.path.exists(p): os.makedirs(TEX, exist_ok=True); f().save(p)
    return name
def _carved(): return own('s_carved3', lambda: paint.strata(512, [('#ffc692', 1.8), ('#fbab7a', .8), ('#ffd3a2', 1.6), ('#f09a70', .45), ('#ffbd88', 1.5), ('#ffdcb0', .7)], 807, .05, .06, .10))
def _wildrose(): return own('s_wildrose', lambda: paint.strata(512, [('#c9684f', 1.5), ('#a9503c', .8), ('#d98562', 1.3), ('#efbd92', .5), ('#bf583f', 1.3), ('#8d4a48', .3), ('#d67f5e', 1.2), ('#a34a38', .6), ('#e3a078', .6)], 802, .09, .12, .3))

def _stripes(bands, seed):
    """a cloth in a few broad stripes, which still read when the cloth is small"""
    a = np.zeros((512, 512, 3)); T = sum(b[1] for b in bands) * 2; e = 0
    for c, w in bands * 2: a[round(e / T * 512):round((e + w) / T * 512)] = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; e += w
    a *= (.95 + .05 * np.sin(np.arange(512) * math.pi / 3))[None, :, None]; return paint._tint(Image.fromarray(a.astype('uint8')), seed, .16)
RED = own('s_red', lambda: _stripes([('#c03a2e', 5), ('#f4e4c0', 1), ('#2f2a2a', 1), ('#eeb040', 1.2)], 1)); BLUE = own('s_blue', lambda: _stripes([('#3b5f9c', 5), ('#f6e8c8', 1.4), ('#c03a2e', 1), ('#f6e8c8', .8)], 2)); GOLD = own('s_gold', lambda: _stripes([('#eeb040', 5), ('#a8322a', 1.4), ('#f6e8c8', 1)], 3)); KIL = own('s_kil', lambda: _stripes([('#a8322a', 3), ('#3b5f9c', 2), ('#eeb040', 1), ('#f6e8c8', 1)], 4))
def frond(k=None): return own('s_frond', lambda: paint.leaves(512, '#86ad45', '#cfe07c', '#55802f', 806))

# ---------- small pieces ----------
def fire(k=None): return own('s_fire', lambda: paint.rock(512, '#ff9a2e', '#ffe08a', '#e2481a', 805))
def col(m, x, y, z, h, r, mat, seg=8, cap=True):
    """a slender carved column: base, tapering shaft, spreading leaf capital and its slab"""
    m.lathe(x, y, z, [(r * 1.45, 0), (r * 1.35, r * .7), (r, r * 1.0), (r * .86, h - r * 2.6), (r * 1.0, h - r * 2.3), (r * 1.6, h - r * .7)] if cap else [(r * 1.3, 0), (r, r), (r * .9, h), (0, h * .96)], seg, mat, k=.25)
    if cap: m.box(x, y, z + h - r * .75, r * 3.3, r * 3.3, r * .75, mat, k=.2)
def tri(m, x0, x1, xt, z, h, y, d, mat, lip=None):
    """a gable or half gable carved in the round, its point over xt, with a raised lip along the slopes"""
    with m.at(0, y, 0): m.slab([(x0, z), (x1, z), (xt, z + h)], [], d, mat, k=.3, edge=False)
    t = h * .16
    for a, b in ((x0, xt), (xt, x1)):
        if abs(a - b) < 1e-4: continue
        za, zb = (z + h if a == xt else z), (z + h if b == xt else z); y0 = y - .012; m.face([(a, y0, za), (b, y0, zb), (b, y0, zb + t), (a, y0, za + t)], lip or mat, k=.2); m.face([(a, y0, za + t), (b, y0, zb + t), (b, y + d, zb + t), (a, y + d, za + t)], lip or mat, k=.2); m.face([(a, y, za), (b, y, zb), (b, y0, zb), (a, y0, za)], lip or mat, k=.2)
        for p, zz, s in ((a, za, 1), (b, zb, -1)):
            if p == xt and x0 < xt < x1: continue
            q = [(p, y + d, zz), (p, y0, zz), (p, y0, zz + t), (p, y + d, zz + t)]; m.face(q if s > 0 else q[::-1], lip or mat, k=.2)
def curve(pts):
    """a smooth line through points (any number of values each), from 0 to 1 by length"""
    P = [np.array(p, float) for p in pts]; L = [0]
    for a, b in zip(P, P[1:]): L.append(L[-1] + np.linalg.norm((b - a)[:2]))
    def f(u):
        s = min(max(u, 0), 1) * L[-1]; i = min(max(0, next((j for j in range(len(L) - 1) if s <= L[j + 1] + 1e-9), len(L) - 2)), len(L) - 2); t = (s - L[i]) / (L[i + 1] - L[i]); a, b = P[i], P[i + 1]; p = P[i - 1] if i else 2 * a - b; n = P[i + 2] if i + 2 < len(P) else 2 * b - a
        return .5 * ((2 * a) + (b - p) * t + (2 * p - 5 * a + 4 * b - n) * t * t + (3 * a - p - 3 * b + n) * t ** 3)
    f.length = L[-1]; return f

def bent(m, path, rad, mat, seg=8, k=.15):
    """a round limb along points (x, z) in the plane y = 0, each with its own thickness: it never twists"""
    P = [Vector((a, 0, b)) for a, b in path]; G = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(0, i - 1)]).normalized(); w = Vector((-t.z, 0, t.x)); G.append([p + (Vector((0, 1, 0)) * cos(2 * pi * j / seg) + w * sin(2 * pi * j / seg)) * rad[i] for j in range(seg)])
    for i in range(len(P) - 1):
        for j in range(seg): q = (j + 1) % seg; m.face([G[i][j], G[i][q], G[i + 1][q], G[i + 1][j]], mat, k=k)
    m.face(G[0][::-1], mat, k=k); m.face(G[-1], mat, k=k)
BODY = [(-.080, .106, .005, .007, .007), (-.071, .105, .019, .021, .023), (-.050, .103, .026, .029, .028), (-.030, .103, .029, .042, .030), (-.018, .102, .030, .061, .031), (-.004, .102, .030, .067, .032), (.009, .101, .029, .055, .033), (.022, .101, .028, .036, .034), (.034, .100, .026, .030, .034), (.053, .102, .019, .024, .027), (.066, .104, .007, .010, .012)]
def dromedary(m, x, y, z, turn=0, k=1, load=None, rider=None, c='#c79a62', sit=False, saddle=None, head=1.0):
    """a camel in one smooth skin, about .18 tall, looking along +x. load: the cloth of its packs; saddle: a riding cloth; rider: a clothes number; sit: lying with its legs under it"""
    dk = '#8a6540'; N = 10
    with m.at(x, y, z - (.060 if sit else 0) * k, turn, k):
        def pt(i, t, o=0): a, zc, ry, up, dn = BODY[i]; sn = sin(t); return (a, (ry + o) * cos(t) * (1 - .42 * max(0, sn) * (up > .035)), zc + (up + o if sn > 0 else dn + o) * sn)
        T = [2 * pi * j / N for j in range(N)]
        for i in range(len(BODY) - 1):
            for j in range(N): a, b = T[j], T[(j + 1) % N]; m.face([pt(i, a), pt(i, b), pt(i + 1, b), pt(i + 1, a)], c, k=.2)
        m.face([pt(0, t) for t in T[::-1]], c, k=.2); m.face([pt(len(BODY) - 1, t) for t in T], c, k=.2); h = head
        bent(m, [(.044, .104), (.070, .094), (.090, .102), (.101, .110 + .018 * h), (.106, .110 + .042 * h), (.110, .112 + .062 * h)], [.021, .0185, .0155, .0130, .0108, .0100], c); q0 = .114 + .060 * h
        bent(m, [(.099, q0 + .001), (.110, q0 + .002), (.128, q0 - .002), (.146, q0 - .012), (.152, q0 - .016)], [.006, .0122, .0098, .0088, .004], c); [m.tube([(.104, q * .006, q0 + .006), (.099, q * .011, q0 + .017)], .0036, dk, 4, r1=.0015) for q in (-1, 1)]
        if sit: 
            for q in (-1, 1):
                with m.at(0, q * .019, 0): bent(m, [(-.078, .070), (-.070, .073), (-.050, .078), (-.028, .072), (-.016, .068)], [.003, .010, .015, .011, .003], c, 6); bent(m, [(.018, .067), (.028, .070), (.046, .075), (.060, .070), (.066, .067)], [.003, .009, .013, .009, .003], c, 6)
        else:
            for q in (-1, 1): m.tube([(.044, q * .015, .088), (.046, q * .016, .045), (.045, q * .016, .0)], .0105, c, 6, k=.15, r1=.0058); m.tube([(-.052, q * .015, .096), (-.062, q * .017, .048), (-.053, q * .017, .0)], .0135, c, 6, k=.15, r1=.0058)
        m.tube([(-.076, 0, .110), (-.086, 0, .088), (-.084, 0, .064)], .0035, dk, 4)
        cl = load or saddle
        if cl:
            S = [pi * (-.10 + 1.20 * j / 7) for j in range(8)]
            for i in (3, 4, 5):
                [m.face([pt(i, a, .004), pt(i, b, .004), pt(i + 1, b, .004), pt(i + 1, a, .004)], cl, uv=[(a, i * .3), (b, i * .3), (b, i * .3 + .3), (a, i * .3 + .3)]) for a, b in zip(S, S[1:])]
        if load:
            for q in (-1, 1):
                with m.at(-.040, q * .044, .098, 0, 1, 0, pi / 2): m.lathe(0, 0, 0, [(0, 0), (.014, .002), (.0185, .012), (.0185, .056), (.014, .066), (0, .068)], 8, load, k=.13)
        if rider is not None: person(m, -.004, 0, .150, rider, .075, pi / 2)
def date(m, x, y, z, h, seed=0, n=11, fruit=True):
    """a date palm with a full head: an upright crown, a spreading middle and a drooping skirt of dry fronds"""
    a = seed * 2.4; b = h * .07; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * .80 * t) for t in (0, .5, 1)]; m.tube(P, h * .042, 'wood', 6, r1=h * .030, k=.06); c = P[-1]; m.bush(c[0], c[1], c[2] - h * .05, h * .05, '#8a6a3a', seed, seg=6)
    for i in range(n):
        q = i * 2.399 + seed; lift = (1.10, .62, .20)[i % 3]; L = h * (.42, .54, .48)[i % 3]; W = h * .100; o = []
        for t in (0, .35, .7, 1): r = L * t * (1 - .12 * lift); o.append((c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (lift * t - (.80 + .1 * lift) * t * t), W * (.35, 1, .80, .05)[int(t * 3 + .5)]))
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for sd in (-1, 1): nx, ny = -sin(q) * sd, cos(q) * sd; f = [(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .55), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .55)]; m.both(f, frond() if i % 3 else 'vine', k=h * .3)
    if fruit: [m.bush(c[0] + cos(seed + i * 2.1) * h * .075, c[1] + sin(seed + i * 2.1) * h * .075, c[2] - h * .09, h * .035, '#b5651f', i, seg=5) for i in range(3)]

CLIFF = [(0, 0), (.015, .11), (.03, .22), (.045, .34), (.055, .46), (.07, .57), (.085, .68), (.11, .78), (.15, .87), (.21, .94), (.30, .985), (.40, 1), (.51, 1), (.62, .97), (.72, .90), (.80, .78), (.87, .60), (.94, .32), (1, 0)]
def cliff(m, line, n, mat, seed=0, carve=(), rough=.03, k=.42, prof=CLIFF, ends=(.04, .04), cleft=.05, low=.62, ledge=.010, knobs=(.10, .20), big=(), endmat=None):
    """a wall of weathered sandstone. line: [(x, y, x behind, y behind, height)...] from west to east with the face on the near side: upright below, parted by clefts, rounded into knobs of many sizes on top, its beds level all through.
    carve: [(x, y, turn, width, z0, z1, depth)...] are places where the rock is cut back to a flat wall for a front. big: [(x, y, radius, height 0-1)...] are knobs I place myself"""
    f = curve(line); G = []; nv = len(prof) - 1; D = list(big); LAST = {}
    for q, a in enumerate((.26, .66)):
        s, i = .03 + .07 * q, 0
        while s < f.length:
            r = knobs[0] + (knobs[1] - knobs[0]) * rnd(i, seed + q * 7) ** 1.5; x0, y0, x1, y1, H = f((s + r * .8) / f.length); D.append((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, r * 1.12, .55 + .45 * rnd(i, seed + 3 + q))); s += r * 1.5; i += 1
    def knob(x, y): return max([0] + [hh * max(0, 1 - ((x - a) ** 2 + (y - b) ** 2) / r ** 2) ** .5 for a, b, r, hh in D])
    def crack(x, y): c = abs(fbm(x * 3.2, y * 2.2, 1, seed + 11, 2)); c2 = abs(fbm(x * 2.4 + 5, y * 4.0, 2, seed + 12, 2)); return .030 * max(0, 1 - c / .16) + .022 * max(0, 1 - c2 / .16)
    for i in range(n + 1):
        u = i / n; x0, y0, x1, y1, H = f(u); s = u * f.length; e = (min(1, u / ends[0]) if ends[0] else 1) ** .4 * (min(1, (1 - u) / ends[1]) if ends[1] else 1) ** .4; W = math.hypot(x1 - x0, y1 - y0); nx, ny = (x1 - x0) / W, (y1 - y0) / W; row = []; b = knob(x0 + nx * W * .13, y0 + ny * W * .13)
        for j, (a, t) in enumerate(prof):
            front = max(0, 1 - a / .5); back = max(0, (a - .5) / .5); d = a * W; kk = b * max(0, 1 - a / .16) + knob(x0 + nx * d, y0 + ny * d) * min(1, a / .16); z = H * e * t * (low + (1 - low) * kk) * (1 + .07 * fbm(s * 3.1, d * 3, 0, seed)) - crack(x0 + nx * d, y0 + ny * d) * min(1, a / .1) * (a < .93)
            d += front * (cleft * max(0, 1 - b * 1.3) ** 1.5 * (.25 + .75 * t) + rough * fbm(s * 4, z * 3.0, 0, seed) + ledge * (((z / .085 + .3 * fbm(s * 1.5, 3, 0, seed)) % 1) ** 2 - .5)) - back * rough * 1.3 * fbm(s * 3, z * 3, 4, seed)
            row.append([x0 + nx * d, y0 + ny * d, z if j not in (0, nv) else -.012, s])
        for cx, cy, ct, cw, z0, z1, cd in carve:
            inn = []; loc = lambda p: ((p[0] - cx) * cos(ct) + (p[1] - cy) * sin(ct), -(p[0] - cx) * sin(ct) + (p[1] - cy) * cos(ct)); mid = next((q for q in row if q[2] >= (z0 + z1) / 2), None)
            if mid is None or abs(loc(mid)[0]) >= cw / 2 or not -.35 < loc(mid)[1] < cd + .05: continue
            inn = [(j, *loc(q)) for j, q in enumerate(row) if z0 - .02 <= q[2] and -.35 < loc(q)[1] < cd]
            below = [q for q in inn if row[q[0]][2] < z1]
            if not below: continue
            e = LAST.setdefault((cx, z0), below[-1][0]); top_ = max(row[e][2], .01); first = below[0][0]
            for j in range(first, e + 1):
                lx, ly = loc(row[j]); row[j][0], row[j][1] = cx + lx * cos(ct) - cd * sin(ct), cy + lx * sin(ct) + cd * cos(ct)
                if j and z0 < .05: row[j][2] *= (z1 - .004) / top_
            row[e][2] = z1 - .004
            for j in range(e + 1, min(e + 5, nv - 5)): row[j][2] = max(row[j][2], z1 + .012 * (j - e))
            if z0 > .05: row[first][2] = z0
        G.append(row)
    Z = [[q[2] for q in r] for r in G]
    for i in range(2, n - 1):
        for j in range(8, nv): G[i][j][2] = Z[i][j] if any(abs(G[i][j][0] - c[0]) + abs(G[i][j][1] - c[1]) < c[3] * .75 and Z[i][j] < c[5] + .06 for c in carve) else .25 * Z[i - 1][j] + .5 * Z[i][j] + .25 * Z[i + 1][j]
    for i in range(n):
        for j in range(nv):
            q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; uv = [(p[3] / k, (p[2] + .04 * fbm(p[0] * 1.3, p[1] * 1.3, 0, seed)) / k) for p in q]; mt = endmat[1] if endmat and endmat[0] * (i + .5) / n > endmat[0] * endmat[2] else mat
            m.face([q[0][:3], q[1][:3], q[2][:3]], mt, uv=uv[:3]); m.face([q[0][:3], q[2][:3], q[3][:3]], mt, uv=[uv[0], uv[2], uv[3]])
    return G

# ---------- Petra ----------
def treasury(m, x, y, z, w, h, turn=0, mat=None, lit='#ffd8a6'):
    """the Khazneh: six columns under a gable, above them a broken gable round a small round temple crowned with an urn. Its columns stand at y; the wall is .085 behind them, the rock .15"""
    mat = mat or _carved(); a = w / 2; D = .15; Y = .085
    with m.at(x, y, z, turn):
        m.box(0, D / 2 - .02, 0, w * 1.03, D + .05, h * .022, mat, k=.3); m.box(0, -.06, 0, w * .44, .035, h * .012, mat, k=.3)
        z0 = h * .022; C = h * .335; r = w * .026
        with m.at(0, Y, z0): m.slab(rect(-a, 0, a, C), [rect(-w * .075, 0, w * .075, C * .74), rect(-w * .255, 0, -w * .155, C * .55), rect(w * .155, 0, w * .255, C * .55)], .05, mat, k=.3, back=DARK, edge=False)
        for q in (-1, 1):  # the door frame and the solid ends of the porch
            m.box(q * w * .09, Y - .008, z0, w * .025, .02, C * .78, lit, k=.2); m.box(q * w * .405, Y * .62, z0, w * .19, Y * .80, C, mat, k=.3); m.box(q * w * .405, Y * .19, z0 + C * .18, w * .085, .010, C * .56, '#ea9f78', k=.2); m.box(q * w * .405, Y * .17, z0 + C * .74, w * .12, .018, C * .035, lit, k=.2)
        m.box(0, Y - .010, z0 + C * .76, w * .24, .024, C * .05, lit, k=.2)
        for p in (-.465, -.345, -.18, .18, .345, .465): col(m, p * w, .004, z0, C, r, lit, 10)
        for p in (-.06, .06): pass
        z1 = z0 + C; m.box(0, D / 2 - .012, z1, w * 1.0, D + .008, h * .026, mat, k=.25); m.box(0, D / 2 - .016, z1 + h * .025, w * 1.035, D + .03, h * .016, lit, k=.2)
        z2 = z1 + h * .041; m.box(0, D * .62, z2, w, D * .76, h * .092, mat, k=.3); m.box(0, D * .58, z2 + h * .092, w * 1.02, D * .84, h * .014, lit, k=.2)
        tri(m, -w * .40, w * .40, 0, z2, h * .078, -.004, .06, mat, lit)
        # upper storey
        z3 = z2 + h * .106; T = h * .235; m.box(0, D - .012, z3, w * .98, .04, h * .33, mat, k=.3); r2 = w * .021; Yc = D * .56
        R = w * .115; pr = [(R * 1.16, 0), (R * 1.16, T * .05), (R * .80, T * .06), (R * .80, T * .985), (R * 1.14, T), (R * 1.20, T * 1.03), (R * 1.20, T * 1.10), (R * 1.28, T * 1.12), (R * 1.28, T * 1.16), (R * 1.0, T * 1.24), (R * .62, T * 1.40), (R * .30, T * 1.52), (R * .22, T * 1.55), (R * .34, T * 1.60), (R * .20, T * 1.63), (R * .40, T * 1.74), (R * .42, T * 1.80), (R * .22, T * 1.88), (R * .26, T * 1.92), (0, T * 2.0)]
        m.lathe(0, Yc, z3, pr, 16, mat, k=.3, a0=-pi * 1.06, a1=pi * .06, mats=[lit] * 2 + [mat] * 2 + [lit] * 5 + [mat] * 3 + [lit] * 8)
        for s in (-2.72, -2.14, -1.0, -.42): col(m, cos(s) * R * 1.0, Yc + sin(s) * R * 1.0, z3 + T * .05, T * .95, r2 * .9, lit, 8)
        m.box(0, Yc - R * .81, z3 + T * .16, R * .5, .01, T * .58, '#ea9f78', k=.2)
        for q in (-1, 1):
            X = q * w * .345; m.box(X, D * .66, z3, w * .27, D * .68, T, mat, k=.3); m.box(X, D * .31, z3 + T * .16, w * .085, .010, T * .56, '#ea9f78', k=.2)
            for p in (.232, .458): col(m, q * w * p, D * .20, z3, T, r2, lit, 8)
            m.box(X, D * .56, z3 + T, w * .305, D * .98, h * .024, mat, k=.25); m.box(X, D * .54, z3 + T + h * .023, w * .325, D * 1.06, h * .014, lit, k=.2); zz = z3 + T + h * .037
            tri(m, min(q * w * .505, q * w * .19), max(q * w * .505, q * w * .19), q * w * .19, zz, h * .075, D * .06, D * .8, mat, lit)
            m.face([(q * w * .19, D * .06, zz), (q * w * .19, D * .85, zz), (q * w * .19, D * .85, zz + h * .08), (q * w * .19, D * .06, zz + h * .08)][::-1 if q > 0 else 1], mat, k=.3)
def steptomb(m, x, y, z, w, h, turn=0, mat=None, lit='#ffd8a6', rows=5, twin=True, door=.34):
    """the plain front with two flights of steps climbing away from the middle, or a row of small ones"""
    mat = mat or _carved(); a = w / 2
    with m.at(x, y, z, turn):
        m.slab([(-a * 1.04, 0), (a * 1.04, 0), (a * .97, h * .78), (-a * .97, h * .78)], [rect(-w * .12, 0, w * .12, h * door)], .05, mat, k=.3, back=DARK, edge=False); m.box(0, .02, h * .78, w * .97, .06, h * .22, mat, k=.3) if not twin else None
        for q in (-1, 1): m.box(q * a * .90, -.006, 0, w * .11, .016, h * .60, lit, k=.2)
        m.box(0, -.008, h * .595, w * 1.02, .03, h * .035, lit, k=.2); m.box(0, -.010, h * .745, w * 1.06, .04, h * .035, lit, k=.2); m.box(0, -.014, h * .775, w * 1.12, .05, h * .018, lit, k=.2); m.box(0, -.008, h * door, w * .36, .022, h * .03, lit, k=.2); tri(m, -w * .17, w * .17, 0, h * (door + .03), h * .07, -.012, .02, mat, lit)
        if twin:
            for q in (-1, 1): [m.box(q * (w * .03 + w * .47 * (j + .5) / rows), .012, h * .79, w * .47 / rows, .05, h * .21 * (j + 1) / rows, mat, k=.3) for j in range(rows)]
        else: [m.box(-a + w * (j + .5) / 5, -.006, h * .81, w * .12, .02, h * .05, lit, k=.2) or m.box(-a + w * (j + .5) / 5, -.006, h * .86, w * .06, .02, h * .05, lit, k=.2) for j in range(5)]
def urntomb(m, x, y, z, w, h, turn=0, mat=None, lit='#ffd8a6'):
    """the Urn Tomb: two storeys of vaults carry a court, and behind it four tall half-columns bear a gable with an urn"""
    mat = mat or _carved(); a = w / 2; b = h * .30
    with m.at(x, y, z, turn):
        for f, (d, n) in enumerate(((.15, 5), (.11, 6))):
            zz = f * b * .5; bw = w * 1.16 / n
            with m.at(0, -d, zz): m.slab(rect(-w * .58, 0, w * .58, b * .5), [rarch(bw * .62, b * .22, 6, 0, -w * .58 + bw * (i + .5)) for i in range(n)], .045, mat, k=.3, back=DARK, edge=False)
            m.box(0, -d + .07, zz + b * .30, w * 1.16, .14 if not f else .16, b * .2, mat, 'rosesand', k=.3); m.box(0, -d - .002, zz + b * .46, w * 1.18, .014, b * .045, lit, k=.2)
            for q in (-1, 1): m.box(q * w * .575, -d + .07, zz, w * .012, .139, b * .5, mat, k=.3)
        H = h - b
        with m.at(0, 0, b):
            m.slab(rect(-a, 0, a, H * .66), [rect(-w * .085, 0, w * .085, H * .33)], .05, mat, k=.3, back=DARK, edge=False); [m.box(q * w * .245, -.003, H * .36, w * .07, .01, H * .11, DARK, k=.2) for q in (-1, 1)]; m.box(0, -.003, H * .40, w * .07, .01, H * .11, DARK, k=.2)
            for p in (-.45, -.17, .17, .45): col(m, p * w, -.004, 0, H * .62, w * .034, lit, 8)
            m.box(0, 0, H * .62, w * 1.02, .04, H * .05, mat, k=.2); m.box(0, -.002, H * .67, w * 1.06, .06, H * .025, lit, k=.2); m.box(0, .012, H * .69, w * .98, .05, H * .075, mat, k=.3); tri(m, -w * .52, w * .52, 0, H * .765, H * .14, -.012, .07, mat, lit); m.lathe(0, .015, H * .91, [(w * .03, 0), (w * .05, H * .03), (w * .05, H * .05), (w * .02, H * .08), (0, H * .10)], 8, lit, k=.2)
def palacetomb(m, x, y, z, w, h, turn=0, mat=None, lit='#ffd8a6'):
    """the Palace Tomb: a broad front with four doors below and two rows of little columns above, its top worn away"""
    mat = mat or _carved(); a = w / 2
    with m.at(x, y, z, turn):
        m.box(0, -.02, 0, w * 1.04, .08, h * .04, mat, k=.3); D = [-.375, -.125, .125, .375]
        m.slab(rect(-a, 0, a, h * .44), [rect(p * w - w * .035, h * .05, p * w + w * .035, h * .25) for p in D], .05, mat, k=.3, back=DARK, edge=False)
        for i, p in enumerate(D):
            [col(m, (p + q * .085) * w, -.004, h * .04, h * .33, w * .017, lit, 7) for q in (-1, 1)]; m.box(p * w, -.006, h * .36, w * .22, .03, h * .03, lit, k=.2); tri(m, (p - .11) * w, (p + .11) * w, p * w, h * .39, h * .06, -.014, .03, mat, lit)
        m.box(0, -.008, h * .455, w * 1.04, .05, h * .035, lit, k=.2); m.box(0, .02, h * .49, w * .99, .05, h * .20, mat, k=.3); n = 10
        for i in range(n): col(m, -w * .46 + w * .92 * i / (n - 1), -.002, h * .49, h * .19, w * .016, lit, 5, cap=False)
        m.box(0, -.004, h * .68, w * 1.03, .046, h * .03, lit, k=.2)
        m.box(-w * .06, .025, h * .71, w * .84, .05, h * .17, mat, k=.3); [col(m, -w * .46 + w * .92 * i / (n - 1), .002, h * .71, h * (.165 if i < 8 else .09), w * .016, lit, 5, cap=False) for i in range(n)]; m.box(-w * .10, 0, h * .875, w * .80, .044, h * .03, lit, k=.2); m.box(-w * .16, .025, h * .90, w * .56, .04, h * .07, mat, k=.3, taper=.94)
def rocktheatre(m, x, y, r, turn=0, rows=8, rise=.13, mat='rosecut', inner=.30):
    """seats cut out of the living rock, open to the south"""
    with m.at(x, y, 0, turn):
        q = r * (1 - inner) / rows; pr = []
        for i in range(rows): R = r * inner + q * i; pr += [(R, rise * i / rows + .012), (R, rise * (i + 1) / rows + .012)]
        pr += [(r, rise + .012), (r, rise + .05), (r + .05, rise + .07), (r + .09, 0)]; m.lathe(0, 0, 0, pr[::-1], 28, mat, k=.3, a0=.0, a1=pi, inside=False)
        for s in (0, pi):
            c = [(p[0] * cos(s), 0, p[1]) for p in pr] + [(r * inner * cos(s), 0, 0)]
            for i in range(rows): A, B, zz = (r * inner + q * i) * cos(s), (r * inner + q * (i + 1)) * cos(s), rise * (i + 1) / rows + .012; f = [(A, 0, 0), (B, 0, 0), (B, 0, zz), (A, 0, zz)]; m.face(f if s == 0 else f[::-1], mat, k=.3)
            A, B, C = r * cos(s), (r + .05) * cos(s), (r + .09) * cos(s); f = [(A, 0, 0), (C, 0, 0), (B, 0, rise + .07), (A, 0, rise + .05)]; m.face(f if s == 0 else f[::-1], mat, k=.3)
        for j in range(3):
            s = pi * (j + .5) / 3
            for i in range(rows): R = r * inner + q * (i + .25); m.box(R * cos(s), R * sin(s), rise * i / rows + .012, .020, q * .55, rise / rows * .55, '#f0b48a', k=.2, turn=s - pi / 2)
        m.prism([(r * inner * .99 * cos(pi * i / 14), r * inner * .99 * sin(pi * i / 14)) for i in range(15)], 0, .018, '#eab08a', k=.3)
        m.box(0, -r * .20, 0, r * 1.25, r * .13, .030, '#eab08a', k=.3); m.box(0, -r * .28, 0, r * 1.3, .018, .052, mat, k=.3); [m.box(p * r * .6, -r * .28, .05, .022, .024, .02 + .012 * (i % 2), mat, k=.3) for i, p in enumerate((-1, -.45, .45, 1))]

def gate(m, x, y, z, w, h, d, turn, mat, lit, attic=True):
    """a small monumental gate: one high arch between two low ones, four columns before it"""
    with m.at(x, y, z, turn):
        with m.at(0, -d / 2, 0): m.slab(rect(-w / 2, 0, w / 2, h * .74), [rarch(w * .27, h * .40, 8)] + [rarch(w * .14, h * .25, 6, 0, q * w * .31) for q in (-1, 1)], d, mat, k=.3)
        m.box(0, 0, h * .74, w * 1.06, d * 1.5, h * .05, lit, k=.2); m.box(0, 0, h * .79, w * .98, d, h * .16, mat, k=.3) if attic else None; m.box(0, 0, h * .95, w * 1.04, d * 1.2, h * .05, lit, k=.2) if attic else None
        [col(m, p * w, -d * .5 - w * .035, 0, h * .74, w * .026, lit, 7) for p in (-.44, -.19, .19, .44)]
def row(m, a, b, n, h, r, z, mat, lit, broken=(), seg=6):
    """a street's line of columns, some with the beam still on them"""
    t = math.atan2(b[1] - a[1], b[0] - a[0]); P = [(a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)) for i in range(n)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) / (n - 1)
    for i, p in enumerate(P): col(m, *p, z, h * (.55 if i in broken else 1), r, lit, seg, cap=i not in broken)
    for i in range(n - 1):
        if i not in broken and i + 1 not in broken: m.box((P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2, z + h - .001, L + r * .4, r * 2.6, r * 1.9, mat, k=.2, turn=t)

def camels(m, path, n, loads=(RED, BLUE, GOLD, KIL), k=.8, leader=True, z=.012):
    """a string of loaded camels along a line, a man leading"""
    f = curve(path)
    for i in range(n):
        u = (i + .5) / n; a, b = f(u), f(min(1, u + .02)); a2 = f(u - .02); t = math.atan2(b[1] - a2[1], b[0] - a2[0]); dromedary(m, a[0], a[1], z, t, k, load=loads[i % len(loads)] if i % 3 != 1 else None, saddle=BLUE, rider=i if i % 3 == 1 else None, c=['#c79a62', '#b98852', '#d6b07c'][i % 3])
    if leader: a = f(1); person(m, a[0], a[1], z, 1, turn=0, hold='staff')

def petra():
    """Petra: the city inside the rose cliffs, with the Treasury, the royal tombs, the theatre and the Siq"""
    m = Model('petra'); wr, cv = _wildrose(), _carved(); M = m.at(0, -.06, 0, 0, .93); M.__enter__(); gr = own('s_valley', lambda: paint.plaster(512, '#dfa878', 803, .34, 500)); g = .012
    ground(m, .98, .70, gr, '#d5a271', '#cfa06c', y=-.12, seed=3, rough=.12)
    TX, TY, TW, TH = -.05, .53, .48, .71
    fronts = [(TX, TY, 0, TW * 1.05, 0, TH * 1.02, .145), (-.415, .42, .50, .17, 0, .325, .045), (-.53, .42, .55, .13, .36, .57, .045), (.515, .46, -.24, .30, 0, .475, .045), (.785, .215, -.86, .36, 0, .40, .045)]
    L = [(-.97, -.46, -1.06, -.44, .26), (-.90, -.26, -1.14, -.14, .46), (-.87, -.02, -1.14, .18, .56), (-.77, .17, -1.03, .52, .66), (-.62, .25, -.84, .74, .74), (-.46, .36, -.60, .88, .80), (-.30, .46, -.38, .95, .86), (-.05, .46, -.05, .98, .97), (.14, .46, .19, .97, .93), (.235, .49, .42, .94, .84)]
    R = [(.295, .49, .50, .93, .80), (.42, .42, .62, .88, .82), (.60, .36, .84, .74, .74), (.74, .22, 1.04, .50, .64), (.84, .04, 1.13, .22, .52), (.90, -.16, 1.13, -.02, .40), (.96, -.36, 1.05, -.30, .22)]
    cliff(m, L, 82, wr, 5, fronts, ends=(.10, .010), big=[(TX + .04, .72, .34, 1.0), (.18, .70, .16, .75), (-.33, .66, .2, .8), (-.60, .50, .24, .8)], endmat=(1, 'rosedark', .985)); cliff(m, R, 58, wr, 9, fronts, ends=(.012, .12), big=[(.56, .62, .26, .95), (.86, .30, .2, .9)], endmat=(-1, 'rosedark', .02))
    treasury(m, TX, TY, .002, TW, TH + .01)
    steptomb(m, -.415, .42, .002, .155, .30, .50); steptomb(m, -.53, .42, .36, .115, .20, .55, twin=False)
    urntomb(m, .515, .46, .002, .27, .45, -.24); palacetomb(m, .785, .215, .002, .34, .37, -.86)
    rocktheatre(m, -.60, -.08, .25, .42)
    # the street climbs from the temple gate towards the royal tombs
    st = .46; X = lambda s, o=0: (-.27 + s * cos(st) - o * sin(st), -.56 + s * sin(st) + o * cos(st)); li = '#ffd8a6'
    with m.at(*X(.36), g, st): m.box(0, 0, 0, .78, .11, .008, 'paving', k=.5)
    row(m, X(.03, .068), X(.72, .068), 9, .135, .0095, g, cv, li, (4,)); row(m, X(.06, -.068), X(.72, -.068), 9, .11, .0095, g, cv, li, (2, 3, 7))
    gate(m, *X(-.05), g, .24, .20, .05, -.72, cv, li)
    # the free-standing temple of the city
    with m.at(-.63, -.47, g, .18):
        m.box(0, 0, 0, .25, .25, .035, 'rosecut', k=.3, bev=.006); [m.box(0, -.125 - .012 * (3 - i), 0, .17, .024 * (3 - i) + .002, .010 * (i + 1), cv, k=.3) for i in range(3)]
        m.box(0, .035, .034, .21, .165, .165, cv, k=.35); m.box(0, -.0495, .034, .07, .006, .10, DARK, k=.2); [m.box(q * .0935, -.065, .034, .024, .05, .165, cv, k=.3) for q in (-1, 1)]; [col(m, p * .058, -.082, .034, .165, .0095, '#ffd8a6') for p in (-1, -.34, .34, 1)]
        m.box(0, .014, .198, .225, .222, .022, cv, k=.3); m.box(0, .012, .219, .24, .236, .009, '#ffd8a6', k=.3); roof(m, 0, .012, .228, .215, .215, .045, 'roofclay', cv, over=.008)
    with m.at(-.60, -.72, g, .18): person(m, .08, .01, 0, 1)
    # the garden pool with its island
    with m.at(.47, -.53, g, .12):
        m.box(0, .0, .0, .40, .25, .006, 'spring', k=.3); pool(m, rect(-.15, -.085, .15, .085), .004, cv, 'springwater', .022, .026); m.box(0, 0, .004, .075, .055, .03, cv, k=.3); m.box(0, 0, .033, .05, .034, .045, DARK, k=.3); [m.box(p * .026, q * .018, .033, .012, .012, .045, '#ffd8a6', k=.3) for p in (-1, 1) for q in (-1, 1)]; m.box(0, 0, .077, .072, .054, .008, cv, k=.3); m.box(0, 0, .085, .05, .036, .012, 'roofclay', k=.3, taper=.3)
        for i, (x, y, h) in enumerate(((-.19, .10, .19), (.19, .10, .21), (-.19, -.09, .15), (.20, -.07, .16))): date(m, x, y, 0, h * 1.15, i, 9)
        [m.bush(-.14 + .070 * i, .112, .004, .020, 'oleander' if i % 2 else 'vine', i, seg=6) for i in range(5)]
    camels(m, [(.245, .34), (.12, .20), (.00, .06), (-.10, -.12), (-.13, -.32)], 4, k=.95)
    # a few houses of the living city, and people
    for i, (x, y, t, h) in enumerate(((.60, -.06, -.5, .10), (.42, .06, -.3, .085), (.74, -.20, -.75, .09))): house(m, x, y, g, .15, .12, h, t, ['rosewash', 'rosesand', 'mudwash'][i], i, 1, foot='rosecut', shade=[None, RED, None][i])
    for x, y, c, hd in ((-.02, .33, 0, None), (.08, .36, 2, 'staff'), (-.20, .33, 3, 'basket'), (.30, -.74, 3, 'basket')): person(m, x, y, g, c, hold=hd)
    M.__exit__(); return m, 1536

def ground(m, rx, ry, mat, mid=None, out='#c9a474', x=0, y=0, seed=0, n=60, rough=.20, h=.012):
    """the worn floor of a place, which runs out raggedly through a middle tone into the land's own dust"""
    def pt(i, q, w): a = 2 * pi * i / n; r = q * (1 + rough * fbm(cos(a) * 1.6, sin(a) * 1.6, 0, seed) + w * fbm(cos(a) * 7, sin(a) * 7, q * 3, seed + 5)); return (x + cos(a) * rx * r, y + sin(a) * ry * r)
    A, B, C = [[pt(i, q, w) for i in range(n)] for q, w in ((.84, .06), (.93, .06), (1.04, .05))]
    for i in range(n):
        j = (i + 1) % n; m.face([(*C[i], -.010), (*C[j], -.010), (*B[j], h * .62), (*B[i], h * .62)], out, k=.4); m.face([(*B[i], h * .62), (*B[j], h * .62), (*A[j], h), (*A[i], h)], mid or out, k=.4)
    flat(m, A, h, mat); return h
# ---------- ground that rises ----------
def mound(m, x, y, rx, ry, prof, mat, top=None, seg=44, seed=0, rough=.14, k=.4, freq=1.6, mats=None, gully=0, planar=False):
    """a hill from a profile [(fraction of the radius, height)...], outside first; the last pair is the edge of its level top. Gives back a function for the ground's height anywhere on it"""
    n = len(prof); wob = lambda a, q: 1 + rough * (.35 + .65 * q) * fbm(cos(a) * freq, sin(a) * freq, q * .8, seed); hh = prof[-1][1]
    def pt(i, a):
        q, z = prof[i]; r = q * wob(a, q) * (1 - gully * sin(pi * min(1, i / (n - 1))) * (1 - abs(sin(a * 6.5 + 2.2 * fbm(cos(a) * 1.5, sin(a) * 1.5, 1, seed))) ** .6)); d = 0 if i in (0, n - 1) else hh * rough * .35 * fbm(cos(a) * q * 4, sin(a) * q * 4, 3, seed); return (x + cos(a) * rx * r, y + sin(a) * ry * r, z + d)
    G = [[pt(i, 2 * pi * j / seg) for j in range(seg)] for i in range(n)]; U = [0]
    for j in range(seg): a, b = G[0][j], G[0][(j + 1) % seg]; U.append(U[-1] + math.hypot(a[0] - b[0], a[1] - b[1]))
    V = [0]
    for i in range(1, n): V.append(V[-1] + math.hypot((prof[i][0] - prof[i - 1][0]) * (rx + ry) / 2 * .55, prof[i][1] - prof[i - 1][1]))
    for i in range(n - 1):
        for j in range(seg):
            b = (j + 1) % seg; q = [G[i][j], G[i][b], G[i + 1][b], G[i + 1][j]]; uv = [(U[j] / k, V[i] / k), (U[j + 1] / k, V[i] / k), (U[j + 1] / k, V[i + 1] / k), (U[j] / k, V[i + 1] / k)]; mt = mats[i] if mats else mat; m.face(q[:3], mt, uv=None if planar else uv[:3], k=k); m.face([q[0], q[2], q[3]], mt, uv=None if planar else [uv[0], uv[2], uv[3]], k=k)
    flat(m, [(p[0], p[1]) for p in G[-1]], hh, top or mat)
    def Z(px, py):
        a = math.atan2((py - y) / ry, (px - x) / rx); r = math.hypot((px - x) / rx, (py - y) / ry)
        for i in range(n - 1, 0, -1):
            a0, a1 = prof[i][0] * wob(a, prof[i][0]), prof[i - 1][0] * wob(a, prof[i - 1][0])
            if r <= a0: return pt(i, a)[2]
            if r <= a1: t = (r - a0) / max(1e-6, a1 - a0); return pt(i, a)[2] * (1 - t) + pt(i - 1, a)[2] * t
        return 0
    return Z
def slopewall(m, pts, Z, h, t, mat, style='block', gaps=(), closed=True, sink=.05, step=.055, mh=.030, ruin=(), both=False, batter=1.25):
    """a wall along points on rising ground: every stretch stands level, its foot sunk in the slope. gaps: stretches left out; ruin: stretches broken down to a ragged half"""
    n = len(pts)
    for i in range(n if closed else n - 1):
        if i in gaps: continue
        a, b = pts[i], pts[(i + 1) % n]; za, zb = Z(*a), Z(*b); lo, hi = min(za, zb) - sink, max(za, zb)
        if i in ruin:
            q = 5
            for j in range(q): f0, f1 = j / q, (j + 1) / q; c = [a[0] + (b[0] - a[0]) * (f0 + f1) / 2, a[1] + (b[1] - a[1]) * (f0 + f1) / 2]; zc = Z(*c); m.box(c[0], c[1], zc - sink, math.hypot(b[0] - a[0], b[1] - a[1]) / q * 1.02, t, sink + h * (.25 + .6 * rnd(i * 7 + j, 3)), mat, k=.3, turn=math.atan2(b[1] - a[1], b[0] - a[0]))
        else: wall(m, *a, *b, hi + h - lo, t, mat, lo, style, batter, step, both, mh)

# ---------- Feynan ----------
def _ore(): return own('s_ore2', lambda: paint.strata(512, [('#a97c58', 1.3), ('#7c5a4a', .6), ('#6d9a80', .26), ('#b98f64', 1.1), ('#8f6148', .9), ('#5c937e', .20), ('#b08560', 1.1), ('#6b4c42', .5), ('#8a7f62', .5), ('#7fa98c', .14)], 813, .22, .2, .5))
def furnace(m, x, y, z, h=.13, turn=0, seed=0, man=True, bellow=True):
    """a clay smelting furnace: a leaning chimney of smoked clay, fire in its mouth and at its top, glowing slag running out, and two skin bellows with a man working them"""
    with m.at(x, y, z, turn, h / .13):
        for i in range(5): a = pi * (.12 + .84 * i / 4); boulder(m, cos(a) * .070, sin(a) * .062, 0, .020 + .006 * rnd(i, seed), ['slag', 'basaltrough'][i % 2], i + seed)
        m.lathe(0, 0, -.01, [(.064, 0), (.060, .035), (.050, .075), (.040, .115), (.041, .138), (.030, .140), (.027, .122), (0, .120)], 14, 'terracotta', k=.15, mats=['mudred', 'mudred', 'terracotta', 'slag', 'slag', fire(), fire()]) ; [m.ring(0, 0, zz, rr, .004, .010, 14, 'mudred', .1) for zz, rr in ((.030, .058), (.068, .050))]
        with m.at(0, -.066, 0): m.slab([(-.036, 0), (.036, 0), (.030, .062), (-.030, .062)], [rarch(.044, .026, 6)], .012, 'slag', k=.1, back=fire())
        if bellow:
            for q in (-1, 1):
                with m.at(.100 + .004 * q, -.012 + q * .024, 0): m.lathe(0, 0, 0, [(.019, 0), (.021, .010), (.017, .016), (.019, .022), (.013, .028 + .008 * (q > 0)), (0, .034 + .010 * (q > 0))], 9, '#6b4029', k=.1); m.tube([(-.015, 0, .008), (-.052, -q * .016, .014)], .005, 'mudred', 5)
            if man: person(m, .100, .026, .030, seed, turn=-pi / 2 + .4)
def ingots(m, x, y, z, rows=4, turn=0):
    """four-horned copper ingots laid crosswise on beams"""
    with m.at(x, y, z, turn):
        for q in (-1, 1): m.box(0, q * .024, 0, .11, .012, .012, 'cedar', k=.1)
        for j in range(rows):
            with m.at(0, 0, .011 + .0125 * j, (pi / 2 if j % 2 else 0) + .05 * (rnd(j, 2) - .5)):
                w, d = .046, .030; m.prism([(-w, -d), (-w * .55, -d * .62), (w * .55, -d * .62), (w, -d), (w * .80, 0), (w, d), (w * .55, d * .62), (-w * .55, d * .62), (-w, d), (-w * .80, 0)], 0, .0115, 'copper', k=.12)
def heap(m, x, y, rx, ry, h, mat, seed=0, seg=18, k=.25, sharp=1.0):
    """a tipped heap"""
    return mound(m, x, y, rx, ry, [(1.05, -.012), (.92, h * .10), (.70, h * .38), (.45, h * .70), (.22, h * .94), (.08, h)], mat, seg=seg, seed=seed, rough=.34, k=k, planar=True, gully=.06, freq=2.4)
def minemouth(m, x, y, z, w, h, turn=0):
    """a mine mouth: a timbered opening into the dark"""
    with m.at(x, y, z, turn):
        m.box(0, .03, 0, w * .8, .058, .012, '#120d0c'); m.slab(rect(-w * .62, 0, w * .62, h * 1.18), [rect(-w * .42, 0, w * .42, h)], .06, _ore(), k=.3, back='#120d0c', edge=False)
        for q in (-1, 1): m.box(q * w * .47, -.010, 0, w * .13, .022, h, 'cedarpale', k=.1)
        m.box(0, -.012, h * .98, w * 1.35, .028, h * .13, 'cedarpale', k=.1)

def feynan():
    """Feynan: copper furnaces glowing on a windy ridge, black slag, mine mouths in green-veined rock and stacks of ingots"""
    m = Model('feynan'); ore = _ore(); gr = own('s_cinder', lambda: paint.plaster(512, '#94765a', 812, .5, 500)); M = m.at(0, -.02, 0, 0, .96); M.__enter__()
    ground(m, .84, .54, gr, '#a98562', x=.02, y=.03, seed=6); g = .012
    MM = [(.28, .27, -.05), (.53, .18, -.45)]
    cliff(m, [(.02, .30, -.02, .44, .16), (.10, .28, .06, .52, .33), (.28, .24, .28, .60, .47), (.46, .19, .56, .54, .44), (.62, .08, .78, .36, .32), (.70, -.06, .86, .06, .16)], 46, ore, 3, [(a, b, t, .125, 0, .165, .05) for a, b, t in MM], ends=(.10, .12), knobs=(.08, .15), k=.38, cleft=.06, rough=.04)
    for a, b, t in MM: minemouth(m, a, b, .002, .085, .115, t)
    [boulder(m, *p, .030 + .012 * (i % 3), ['greenore', 'verdigris', 'greenore'][i % 3], i) for i, p in enumerate(((.40, .17, g), (.43, .145, g), (.415, .155, .035), (.17, .22, g), (.60, .03, g)))]
    # the ridge with its row of furnaces
    rg = own('s_scorch', lambda: paint.rock(512, '#8d6c52', '#a98763', '#4a3a33', 814)); Z = mound(m, -.28, .15, .52, .27, [(1.06, -.012), (.97, .025), (.84, .09), (.74, .145), (.67, .175), (.62, .185)], rg, rg, seg=40, seed=4, rough=.16, k=.5, gully=.05)
    for i, (x, y, h) in enumerate(((-.56, .06, .135), (-.42, .13, .15), (-.27, .155, .16), (-.12, .15, .15), (.02, .10, .135))):
        furnace(m, x, y, .180, h, (-.25, -.12, 0, .10, .25)[i], i, man=i in (0, 2, 4))
        tw = (-.25, -.12, 0, .10, .25)[i]; D = Vector((sin(tw), -cos(tw), 0)); S = Vector((cos(tw), sin(tw), 0)); T = []
        for q in range(8): r = .062 + .026 * q; c = Vector((x, y, 0)) + D * r + S * (.010 * sin(q * 1.3 + i) * (q > 1)); T.append((c, max(.184 if q < 2 else 0, Z(c.x, c.y)) + .006, .010 + .0022 * q if q < 7 else .006))
        for (a, za, w), (b, zb, w2) in zip(T, T[1:]): up = Vector((0, 0, 1)); m.face([a - S * w + up * za, b - S * w2 + up * zb, b + up * (zb + .009), a + up * (za + .009)], fire(), k=.15); m.face([a + up * (za + .009), b + up * (zb + .009), b + S * w2 + up * zb, a + S * w + up * za], fire(), k=.15)
    # black heaps of slag roll down the front
    for i, (x, y, rx, ry, h) in enumerate(((-.60, -.16, .17, .14, .115), (-.33, -.21, .23, .16, .15), (-.05, -.15, .16, .12, .10))): heap(m, x, y, rx, ry, h, 'slag', i + 2, seg=22)
    for i in range(14): a = rnd(i, 4) * 6.28; r = .13 + .16 * rnd(i, 5); boulder(m, -.36 + cos(a) * r * 1.6, -.24 + sin(a) * r * .65, g, .013 + .014 * rnd(i, 6), 'slag', i)
    # the yard: ingots, charcoal, ore sorting, donkeys
    ingots(m, .17, -.24, g, 5, .15); ingots(m, .33, -.28, g, 4, -.12); ingots(m, .25, -.38, g, 3, .05)
    heap(m, .30, .02, .085, .07, .06, 'greenore', 7, 14); heap(m, .13, .05, .06, .05, .045, '#2a2422', 8, 12)
    for x, y, c, t, hd in ((.18, -.02, 3, .6, 'basket'), (.39, -.02, 1, -1.2, None), (.24, -.17, 0, 0, None), (-.14, -.34, 2, .4, 'basket'), (.34, .15, 4, .5, 'staff'), (-.45, -.33, 1, -.3, None)): person(m, x, y, g, c, turn=t, hold=hd)
    donkey(m, .50, -.14, g, 2.7, 1.1, 'greenore'); acacia(m, .66, -.20, g, .20, 2)
    with m.at(-.02, -.36, g, .1): m.box(0, 0, 0, .11, .06, .028, 'cedarpale', k=.1); [jar(m, -.03 + .03 * i, 0, .028, .04) for i in range(3)]
    M.__exit__(); return m, 1024

# ---------- Shobak ----------
def _chalkhill(): return own('s_chalkhill2', lambda: paint.strata(512, [('#f1e4c4', 2.0), ('#dcc79b', .5), ('#ecdcb8', 1.6), ('#cdb588', .35), ('#f4e9cf', 1.5), ('#d9c296', .6)], 822, .09, .10, .22))
def beds(m, x, y, w, d, crop, rows=6, h=.030, seed=0, z=0, turn=0, wall_=None, soil='earth', n=7):
    """garden beds: long rows of leaves, each row one bumpy ridge, inside a low wall"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .010, soil, k=.4); q = w / rows
        for i in range(rows):
            X = -w / 2 + q * (i + .5); c = crop if isinstance(crop, str) else crop[i % len(crop)]
            def f(u, v): t = pi * v; e = min(1, 6 * u, 6 * (1 - u)); b = .62 + .38 * abs(sin(u * n * pi + i * 1.3)); return (X - cos(t) * q * .40 * (.7 + .3 * b) * max(.25, e), (u - .5) * d * .96, .006 + sin(t) * h * b * e)
            m.mesh(lambda u, v: f(1 - u, v), n * 2, 4, c, k=.12)
        if wall_:
            for i in range(4):
                a, b = (w, d) if i % 2 == 0 else (d, w)
                with m.at(0, 0, 0, i * pi / 2): m.box(0, -b / 2 - .012, 0, a + .05, .02, .026, wall_, k=.2)
def teeth(m, x, y, z, w, d, mat, n=(3, 3), h=.03, t=.016, turn=0):
    """stepped battlements round a roof: bold and few"""
    with m.at(x, y, z, turn):
        for s in range(4):
            a, b = (w, d) if s % 2 == 0 else (d, w); k = n[s % 2]; p = a / k
            with m.at(0, 0, 0, s * pi / 2):
                m.box(0, -b / 2 + t / 2, 0, a - (.001 if s % 2 else 0), t, h * .34, mat, k=.3)
                for i in range(k): X = -a / 2 + p * (i + .5); m.box(X, -b / 2 + t / 2, h * .33, p * .62, t * .96, h * .34, mat, k=.3); m.box(X, -b / 2 + t / 2, h * .66, p * .28, t * .92, h * .36, mat, k=.3)
def redwall(m, pts, z, h, t, mat, top, gaps=()):
    """a thick wall on level ground with a spreading foot and broad stepped teeth"""
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        if i in gaps: continue
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        with m.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, math.atan2(b[1] - a[1], b[0] - a[0])):
            m.box(0, 0, -.03, L + t * .4, t * 1.5, h * .4 + .03, mat, k=.3, taper=.9); m.box(0, 0, h * .38, L + t * .4, t, h * .62, mat, top, k=.3); k = max(2, round(L / .075)); [m.box(-L / 2 + L * (j + .5) / k, -t * .33, h - .001, L / k * .6, t * .34, .016, mat, k=.3) or m.box(-L / 2 + L * (j + .5) / k, -t * .33, h + .014, L / k * .28, t * .32, .013, mat, k=.3) for j in range(k)]
def pom(k=None):
    def draw():
        im = paint.leaves(512, '#6f9c40', '#a4c25a', '#456a2b', 824).convert('RGB'); d = ImageDraw.Draw(im); [d.ellipse([x - 21, y - 21, x + 21, y + 21], fill='#c8321f', outline='#7c1c14') for x, y in ((rnd(i, 1) * 512, rnd(i, 2) * 512) for i in range(34))]; return im
    return own('s_pomegranate', draw)
def blossom(k=None): return own('s_blossom', lambda: paint.leaves(512, '#f0c4c0', '#fff0ea', '#b98a78', 823))
def fruit(m, x, y, z, h, mat='pomegranate', seed=0):
    """a small round orchard tree"""
    m.tube([(x, y, z - .01), (x, y, z + h * .5)], h * .05, 'cedar', 5)
    for i in range(3): a = i * 2.1 + seed; q = h * .15; m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.30, .40, .48)[i], h * (.31, .30, .26)[i], mat, seed + i, seg=5)

def shobak():
    """Shobak: the castle of Montreal, rings of broken walls and towers on a lone cone of white chalk, an orchard at its foot"""
    m = Model('shobak'); ch = _chalkhill(); M = m.at(0, .02, 0, 0, .92); M.__enter__()
    Z = mound(m, 0, .06, .86, .74, [(.99, -.012), (.94, .012), (.87, .060), (.80, .135), (.73, .215), (.685, .245), (.61, .258), (.55, .300), (.495, .385), (.46, .41), (.43, .418)], ch, 'limerough', seg=60, seed=2, rough=.10, k=.42, gully=.045)
    E = lambda q, d, w=0: (cos(math.radians(d)) * .86 * q, .06 + sin(math.radians(d)) * .74 * q)
    # the outer ring
    A = [-90, -62, -34, -6, 22, 50, 78, 106, 134, 162, 190, 218, 244]; O = [E(.615, d) for d in A]; slopewall(m, O, Z, .085, .042, 'lime', gaps=(12,), ruin=(2, 5, 9), sink=.06)
    for i, d in enumerate(A):
        x, y = E(.625, d); z = Z(x, y) - .05; t = math.radians(d) + pi / 2
        if i in (1, 4, 7, 10): roundtower(m, x, y, .055, .20 + .03 * (i in (1, 10)), z, 'limesmall', seg=14)
        elif i == 2 or i == 9: m.box(x, y, z, .10, .09, .12, 'lime', 'limerough', k=.3, turn=t); m.box(x - .02, y + .02, z + .118, .05, .07, .035, 'lime', 'limerough', k=.3, turn=t)
        elif i not in (0, 12): tower(m, x, y, .095, .19, z=z, turn=t)
    a, b = E(.625, -90), E(.625, 244); gt = math.atan2(a[1] - b[1], a[0] - b[0]); gatehouse(m, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, .30, .20, Z(*a) - .045, gt, 'lime', tw=.095, depth=.11)
    # the inner ring and the keep on the summit
    B = [-80, -40, 0, 40, 80, 120, 160, 200, 240]; I = [E(.40, d) for d in B]; top = .416; slopewall(m, I, lambda x, y: top, .085, .038, 'limesmall', ruin=(1, 3, 7), sink=.04)
    for i, d in enumerate(B):
        x, y = E(.405, d)
        if i in (0, 8): tower(m, x, y, .10, .20, z=top - .03, turn=math.radians(d) + pi / 2)
        elif i in (2, 5): roundtower(m, x, y, .052, .21, top - .03, 'lime', seg=14)
        elif i in (1, 6): tower(m, x, y, .088, .15, z=top - .03, turn=math.radians(d) + pi / 2)
    tower(m, .02, .18, .17, .25, .15, z=top - .005, turn=.06, mat='limebig')
    with m.at(-.16, .07, top, .05):  # a roofless vaulted hall
        for q in (-1, 1): m.box(0, q * .055, 0, .17, .016, .085, 'limesmall', k=.3)
        m.box(-.085, 0, 0, .016, .125, .11, 'limesmall', k=.3); [m.tube([(-.05 + .05 * i, -.055 * cos(pi * j / 8), .08 + .045 * sin(pi * j / 8)) for j in range(9)], .007, 'dressed', 4) for i in range(3)]
    house(m, .17, .02, top, .11, .09, .07, .1, 'limewash', 4, room=False, stairs=False); m.lathe(.05, -.03, top, [(.026, 0), (.026, .020), (.018, .020), (.018, .004), (0, .004)], 10, 'dressed', k=.2, mats=['dressed'] * 3 + [DARK]); person(m, .09, -.06, top, 0, hold='basket')
    # the road winds up; the orchard below
    P = curve([(.46, -.70), (.22, -.63), (-.05, -.60), (-.22, -.53), (-.16, -.42)]); n = 22
    for i in range(n):
        a, b = P(i / n), P((i + 1) / n); t = (b - a) / np.linalg.norm(b - a); o = np.array([-t[1], t[0]]) * .030; q = [a - o, b - o, b + o, a + o]; m.face([(p[0], p[1], max(.006, Z(p[0], p[1])) + .012) for p in q], 'paving', k=.4)
    for i in range(17):
        x = -.62 + .085 * (i % 7) + .03 * (i // 7) + (0 if i < 14 else .0); y = -.66 + .085 * (i // 7) - .30 * (x + .35) ** 2 * (1 if x > -.35 else .2)
        if Z(x, y) < .10: fruit(m, x, y, max(0, Z(x, y)), .105 + .02 * rnd(i, 3), [blossom(), 'spring', 'vine', blossom(), 'spring'][i % 5], i)
    for i in range(7): x = .30 + .085 * (i % 4) + .04 * (i // 4); y = -.60 + .085 * (i // 4) + .5 * max(0, x - .35) ** 1.0 * .6; fruit(m, x, y, max(0, Z(x, y)), .11, ['spring', blossom(), 'vine'][i % 3], i)
    for i in range(9): a = rnd(i, 8) * 6.28; q = .80 + .12 * rnd(i, 9); x, y = cos(a) * .86 * q, .06 + sin(a) * .74 * q; (boulder(m, x, y, Z(x, y) - .004, .022 + .012 * rnd(i, 2), ch, i) if i % 2 else tuft(m, x, y, Z(x, y) - .004, .022, i)) if y > -.42 else None
    donkey(m, .12, -.625, .045, 2.9, 1.1, 'wheat'); person(m, .03, -.635, .045, 3, hold='staff')
    M.__exit__(); return m, 1024

# ---------- Rum ----------
def _rockart():
    def draw():
        """camels and ibex pecked pale into the dark skin of the rock"""
        S = 768; im = paint.rock(S, '#8d4334', '#a8553f', '#6d3330', 831).convert('RGB'); d = ImageDraw.Draw(im); c = '#f2c9a0'
        def leg(x, y, h, w=9): d.line([x, y, x, y + h], fill=c, width=w)
        def camel_(x, y, s, f=1):
            d.ellipse([x - 62 * s, y - 20 * s, x + 62 * s, y + 20 * s], fill=c); d.pieslice([x - 36 * s, y - 62 * s, x + 36 * s, y + 22 * s], 180, 360, fill=c); d.line([x + 52 * f * s, y, x + 88 * f * s, y - 8 * s, x + 98 * f * s, y - 62 * s], fill=c, width=int(15 * s), joint='curve'); d.line([x + 92 * f * s, y - 62 * s, x + 128 * f * s, y - 52 * s], fill=c, width=int(15 * s)); [leg(x + o * s, y + 8 * s, 62 * s, int(10 * s)) for o in (-50, -36, 36, 50)]; d.line([x - 60 * f * s, y - 6 * s, x - 74 * f * s, y + 26 * s], fill=c, width=int(7 * s))
        def ibex(x, y, s, f=1):
            d.ellipse([x - 46 * s, y - 17 * s, x + 46 * s, y + 17 * s], fill=c); d.line([x + 38 * f * s, y - 4 * s, x + 56 * f * s, y - 38 * s, x + 78 * f * s, y - 30 * s], fill=c, width=int(12 * s), joint='curve'); [leg(x + o * s, y + 6 * s, 46 * s, int(8 * s)) for o in (-38, -26, 26, 38)]
            X, Y = x + (8 if f > 0 else -8) * s, y - 46 * s; d.arc([X - 52 * s, Y - 46 * s, X + 52 * s, Y + 58 * s], 180 if f > 0 else 235, 305 if f > 0 else 360, fill=c, width=int(9 * s))
        camel_(200, 210, 1.25); camel_(520, 190, .95); ibex(600, 400, 1.35, -1); ibex(330, 430, 1.15, -1); camel_(190, 610, 1.0); ibex(440, 620, 1.3, 1); ibex(655, 640, .8, 1)
        for x, y in ((90, 400), (150, 430), (700, 90)): d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=c)
        return im.filter(paint_blur())
    return own('s_rockart', draw)
def paint_blur(r=.8): from PIL import ImageFilter; return ImageFilter.GaussianBlur(r)
def fig(m, x, y, z, h, seed=0):
    """a wild fig: many low crooked stems and broad bright leaves"""
    for i in range(4): a = seed + i * 1.6; m.tube([(x, y, z), (x + cos(a) * h * .12, y + sin(a) * h * .10, z + h * .25), (x + cos(a) * h * .26, y + sin(a) * h * .22, z + h * .55)], h * .035, 'cedarpale', 5, r1=h * .018)
    for i in range(10): a = seed + i * 2.4; q = h * .36 * ((i + .5) / 10) ** .55; m.bush(x + cos(a) * q, y + sin(a) * q * .85, z + h * (.66 - .30 * (q / h) / .36 + .08 * rnd(i, seed)), h * .17, 'vine' if i % 3 else 'leaf', i + seed, seg=7, sq=.75)
def hearth(m, x, y, z):
    """a ring of stones with embers and a coffee pot"""
    for i in range(7): a = i * .9; boulder(m, x + cos(a) * .036, y + sin(a) * .036, z, .011, 'basaltrough', i)
    m.lathe(x, y, z, [(.028, 0), (.020, .010), (0, .014)], 8, fire(), k=.1); m.lathe(x + .004, y, z + .010, [(.008, 0), (.013, .010), (.006, .022), (.008, .028), (0, .034)], 8, 'bronze', k=.1); m.tube([(x + .012, y, z + .024), (x + .026, y, z + .036)], .0022, 'bronze', 4)
def blacktent(m, x, y, z, w=.6, d=.30, h=.17, turn=0, inside=RED, seed=0, poles=5):
    """a long black tent of goat hair, its high front open to the south: the roof sags between the poles and runs down to the ground behind; a bright dividing cloth, rugs and cushions inside"""
    gh = own('s_tent', lambda: _stripes([('#2c2523', 3), ('#40342c', 2), ('#2c2523', 2), ('#e9d8b4', .55), ('#2c2523', 1.2), ('#a23a2c', .7), ('#352b27', 3)], 7))
    with m.at(x, y, z, turn):
        n = (poles - 1) * 4; pk = lambda u: 1 - .26 * (1 - cos(u * (poles - 1) * 2 * pi)) / 2
        def f(u, v):  # from the front edge over the ridge to the ground behind
            X = (u - .5) * w; t = v; e = 1 + .05 * sin(pi * v)
            if t < .35: q = t / .35; return (X * e, -d * .5 + d * .38 * q, h * (.76 * (.80 + .20 * pk(u)) + .24 * pk(u) * q ** .8) * (1 - .10 * (2 * u - 1) ** 2))
            q = (t - .35) / .65; return (X * e, -d * .12 + d * .66 * q, h * pk(u) * (1 - .10 * (2 * u - 1) ** 2) * (1 - q) + .004 - h * .16 * sin(pi * q) * (1 - .3 * q))
        m.mesh(f, n, 9, gh, k=.3, uv=(1, .98)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .006))(f(1 - u, v)), n, 6, gh, k=.3, uv=(1, .98))
        m.mesh(lambda u, v: (lambda p: (p[0], p[1] - .003 - .004 * v, p[2] + .004 - .034 * v))(f(1 - u, 0)), n, 1, inside, uv=(w / .5, .45))
        for s in (-1, 1):
            E = [f(0 if s < 0 else 1, v) for v in (0, .2, .35, .55, .75, 1)]; q = [(p[0] * 1.0, p[1], p[2] - .002) for p in E]
            for a, b in zip(q, q[1:]): m.both([(a[0] * 1.03, a[1], 0), (b[0] * 1.03, b[1], 0), b, a][:4] if b[2] > .012 else [(a[0] * 1.03, a[1], 0), b, a], gh, k=.3)
        D = [(w * .10, -d * .46, 0), (w * .10, d * .36, 0), (w * .10, d * .28, h * .30), (w * .10, -d * .10, h * .88), (w * .10, -d * .46, h * .64)]; m.both(D, inside, k=.16)
        for i in range(poles): X = (i / (poles - 1) - .5) * w * .97; m.tube([(X, -d * .49, 0), (X, -d * .49, h * .80)], .0062, 'cedarpale', 5); m.tube([(X, -d * .49, h * .78), (X * 1.04, -d * .84, 0)], .0030, '#e2cfa4', 3); m.box(X * 1.04, -d * .84, 0, .012, .012, .016, 'cedar', k=.1)
        m.box(-w * .20, -d * .12, 0, w * .52, d * .62, .007, inside, k=.18); m.box(w * .30, -d * .12, 0, w * .34, d * .6, .007, BLUE if inside != BLUE else GOLD, k=.16)
        for i in range(4): m.box(-w * .38 + i * w * .12, d * .04, .006, w * .10, .036, .026, [GOLD, RED, 'linen', BLUE][(i + seed) % 4], k=.1, bev=.006)
        for i in range(2): m.bush(w * (.24 + .12 * i), d * .02, .006, .020, ['linen', 'wool'][i], i, seg=7)

def rum():
    """Rum: a camp of two long black tents below the red towers, with camels, a spring under a wild fig, and animals drawn on the rock"""
    m = Model('rum'); wr = own('s_redtower', lambda: paint.strata(512, [('#b5523c', 1.8), ('#8f3d30', .8), ('#c96a4b', 1.3), ('#7a3f42', .4), ('#bd5a42', 1.5), ('#dd9a70', .5), ('#a1483a', 1.1)], 832, .07, .18, .35)); sd = own('s_redsand', lambda: paint.plaster(512, '#d98f62', 833, .34, 500)); g = .012; M = m.at(0, -.06, 0, 0, .96); M.__enter__()
    ground(m, .90, .60, sd, '#d39a6b', '#cda06e', y=-.04, seed=8, rough=.16)
    # the foot of the towers, low and broad: one face smooth and dark with drawings on it, one cleft with the spring
    L = [(-.80, .10, -.84, .24, .12), (-.68, .23, -.70, .48, .30), (-.46, .31, -.46, .58, .44), (-.20, .34, -.18, .62, .38), (.00, .35, .06, .60, .26), (.20, .37, .26, .58, .33), (.42, .32, .50, .54, .28), (.60, .22, .68, .36, .12)]
    cliff(m, L, 74, wr, 21, [(-.40, .315, .06, .30, .015, .285, .030)], ends=(.10, .12), knobs=(.07, .15), low=.55, cleft=.075, rough=.04, k=.45, big=[(-.46, .46, .17, 1.0), (.22, .48, .13, .95)])
    with m.at(-.40, .327, 0, .06): m.face([(-.148, 0, .010), (.148, 0, .010), (.148, .012, .280), (-.148, .012, .280)], _rockart(), uv=[(0, 0), (1, 0), (1, .92), (0, .92)])
    # the spring
    pool(m, [(x, y) for x, y in oval(.105, .060, 12, 0, .06, .245, .25, 3)], g, 'rosecut', 'springwater', .026, .026); m.mesh(lambda u, v: (.045 + .030 * u, .325 - .03 * v, .17 - .14 * v), 2, 3, 'foam', k=.2); fig(m, .205, .275, g, .22, 1)
    [tuft(m, *p, .022, i, 'reed') for i, p in enumerate(((-.05, .265, g), (-.06, .225, g), (.05, .175, g), (.14, .185, g), (-.01, .30, g)))]
    # the camp
    blacktent(m, -.37, -.03, g, .70, .33, .215, .10, RED, 0); blacktent(m, .42, .00, g, .56, .31, .20, -.16, GOLD, 1, 4)
    hearth(m, .03, -.16, g); person(m, -.04, -.14, g, 1, turn=.9); person(m, .09, -.13, g, 0, turn=-.8); person(m, .02, -.085, g, 2)
    dromedary(m, -.55, -.37, g, .25, 1.15, saddle=RED, c='#d6b07c'); dromedary(m, -.25, -.40, g, -.12, 1.15, load=BLUE); dromedary(m, .16, -.36, g, .35, 1.15, sit=True, saddle=GOLD, c='#b98852'); dromedary(m, .42, -.34, g, 2.9, 1.15, sit=True, c='#dcbb8c'); dromedary(m, .63, -.24, g, 2.5, 1.15, c='#a87a4a', saddle=KIL)
    person(m, -.39, -.36, g, 3, hold='staff'); goat(m, .29, .20, g, 2.9, .95); goat(m, .40, .225, g, .4, .9); sheep(m, -.25, .225, g, .2, .95); person(m, -.115, .215, g, 1, hold='basket')
    with m.at(.70, -.10, g, -.3): [m.bush(.030 * i, 0, 0, .020, ['linen', KIL, 'wool'][i], i, seg=7) for i in range(3)]; jar(m, -.03, -.03, 0, .05); jar(m, .01, -.045, 0, .04)
    M.__exit__(); return m, 1024

# ---------- Humayma ----------
def channel(m, P, w, h, mat, water='springwater', legs=None, z=0):
    """an open stone water channel along points (x, y, height of its floor)"""
    for (x0, y0, z0), (x1, y1, z1) in zip(P, P[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = math.atan2(y1 - y0, x1 - x0); c = lambda s, o, zz: (x0 + cos(t) * s - sin(t) * o, y0 + sin(t) * s + cos(t) * o, zz)
        def bar(o0, o1, dz0, dz1, mt, tp):
            a, b = -w * .12, L + w * .12; lo = [c(a, o0, z), c(b, o0, z), c(b, o1, z), c(a, o1, z)] if dz0 is None else [c(a, o0, z0 + dz0), c(b, o0, z1 + dz0), c(b, o1, z1 + dz0), c(a, o1, z0 + dz0)]; hi = [c(a, o0, z0 + dz1), c(b, o0, z1 + dz1), c(b, o1, z1 + dz1), c(a, o1, z0 + dz1)]
            for i in range(4): j = (i + 1) % 4; m.face([lo[i], lo[j], hi[j], hi[i]], mt, k=.3)
            m.face(hi, tp, k=.3)
        bar(-w / 2, -w * .26, None, h, mat, mat); bar(w * .26, w / 2, None, h * 1.03, mat, mat); m.face([c(0, -w * .27, z0 + h * .55), c(L, -w * .27, z1 + h * .55), c(L, w * .27, z1 + h * .55), c(0, w * .27, z0 + h * .55)], water, k=.3)

def humayma():
    """Humayma: a plastered manor round its court, and the long channel that brings water across the desert to a square reservoir and a garden"""
    m = Model('humayma'); mw = own('s_ochremud', lambda: paint.plaster(512, '#e3b878', 841, .26, 700)); g = .012; M = m.at(0, .0, 0, 0, .95); M.__enter__()
    ground(m, .92, .62, 'sand', '#d6b07c', '#c9a474', y=-.04, seed=12, rough=.15)
    # the manor: four ranges of rooms round a court, a tall gate in the south range
    with m.at(-.34, .16, g, .07):
        W, D, h, t = .62, .50, .155, .125; rf = 'roofclay'
        rng = [(0, D / 2 - t / 2, W, t, h * 1.25), (-W / 2 + t / 2, -.02, t, D - t, h), (W / 2 - t / 2, -.02, t, D - t, h)]
        for x, y, w, d, hh in rng: m.box(x, y, 0, w * 1.02, d * 1.02, .022, 'limefield', k=.22); m.box(x, y, .018, w, d, hh - .018, mw, rf, k=.35, taper=.985)
        for q in (-1, 1): x = q * (W / 4 + .032); w = W / 2 - .06; m.box(x, -D / 2 + .05, 0, w * 1.02, .102, .022, 'limefield', k=.22); m.box(x, -D / 2 + .05, .018, w, .10, h * .82, mw, rf, k=.35, taper=.985)
        for x, y, w, d, hh in rng + [(q * (W / 4 + .032), -D / 2 + .05, W / 2 - .06, .10, h * .82 + .018) for q in (-1, 1)]:
            for s in (-1, 1): m.box(x, y + s * (d / 2 * .985 - .006), hh - .003, w * .985, .012, .020, mw, k=.3); m.box(x + s * (w / 2 * .985 - .006), y, hh - .003, .012, d * .96, .019, mw, k=.3)
        m.box(0, -D / 2 + .045, 0, .135, .125, .215, mw, rf, k=.35, taper=.97); doorway(m, 0, -D / 2 - .0165, 0, .066, .125, leaf='cedar'); crown(m, 0, -D / 2 + .045, .213, .135, .125, mw, .045, .024, .014, style='step')
        m.prism(rect(-W / 2 + t, -D / 2 + .1, W / 2 - t, D / 2 - t), 0, .010, 'paving', k=.35)
        for i in range(6): x = -W / 2 + t + .03 + (W - 2 * t - .06) * i / 5; col(m, x, D / 2 - t - .045, .008, .105, .0085, 'dressed', 7)
        m.box(0, D / 2 - t - .045, .112, W - 2 * t, .026, .014, 'cedar', k=.2); m.box(0, D / 2 - t - .022, .126, W - 2 * t + .01, .065, .010, rf, k=.3)
        [m.box(-W / 2 + t + .03 + (W - 2 * t - .06) * (i + .5) / 5, D / 2 - t - .003, .01, .028, .008, .068, 'cedar' if i % 2 else DARK, k=.1) for i in range(5)]
        windows(m, -W * .46, -.09, -D / 2 - .002, .075, 3, .018, .032); windows(m, .09, W * .46, -D / 2 - .002, .075, 3, .018, .032)
        for s in (-1, 1): [m.box(s * (W / 2 - t - .001), -.10 + .11 * i, .01, .008, .030, .066, 'cedar', k=.1) for i in range(3)]
        m.box(-W / 2 + .07, D / 2 - .065, h * 1.25 - .004, .11, .10, .095, mw, rf, k=.3, taper=.97); m.box(-W / 2 + .07, D / 2 - .117, h * 1.25, .026, .008, .045, 'cedar', k=.1)
        fruit(m, -.07, .0, .008, .12, pom(), 2); fruit(m, .09, .03, .008, .11, 'vine', 4); pool(m, rect(-.022, -.085, .062, -.035), .008, 'dressed', 'springwater', .014, .018); person(m, .12, -.07, .01, 0); person(m, -.12, -.06, .01, 1, hold='basket')
        awn = m.at(W / 2 - t / 2, -.05, h, pi / 2); awn.__enter__(); m.mesh(lambda u, v: (-.09 + .18 * u, -.045 + .09 * v, .068 - .012 * sin(pi * u)), 5, 2, BLUE, k=.15); [m.tube([(p * .085, r * .04, 0), (p * .085, r * .04, .068)], .004, 'cedar', 4) for p in (-1, 1) for r in (-1, 1)]; awn.__exit__()
    # the channel comes in from the hills on low walls, turns, and pours into the reservoir
    Pz = [(.80, .46, .105), (.62, .34, .095), (.46, .22, .085), (.36, .08, .075), (.335, -.06, .068)]; channel(m, Pz, .058, .022, 'limerough')
    mound(m, .86, .50, .14, .11, [(1.05, -.012), (.9, .04), (.6, .10), (.35, .135), (.2, .145)], 'gorge', seg=22, seed=5, rough=.3, k=.3)
    for i in range(7):
        a = [(.74, .44), (.66, .33), (.55, .31), (.45, .17), (.41, .22), (.31, .03), (.40, .0)][i]; boulder(m, *a, g, .016 + .007 * rnd(i, 3), 'limerough', i)
    with m.at(.30, -.27, g, .07):
        s = .19; wl = .052
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2): m.box(0, -s - .018, 0, 2 * s + .072, .036, .074, 'limesmall', 'limewash', k=.3); m.face([(-s, -s, .073), (-s + .03, -s + .03, .026), (s - .03, -s + .03, .026), (s, -s, .073)][::-1], 'limewash', k=.3)
        m.water(rect(-s + .016, -s + .016, s - .016, s - .016), wl, 'pool')
        for j in range(5): m.box(-s + .030 + .0, -s + .03 + .020 * j, .01, .055, .020, .062 - .011 * j, 'dressed', k=.2)
        for j in range(3): m.box(-s * .5, -s - .046 - .016 * (2 - j), 0, .09, .018 * (2 * (2 - j) + 1) * .5 + .01, .024 * (j + 1), 'dressed', k=.2)
        m.mesh(lambda u, v: (.0 + .030 * u - .005, s + .006 - .045 * v ** .7, .090 - .037 * v), 2, 3, 'foam', k=.2); person(m, -.12, -.27, 0, 2); jar(m, -.05, -.25, 0, .05); jar(m, -.02, -.262, 0, .045); donkey(m, .11, -.27, 0, 2.9, 1.1, 'terracotta')
    # the garden and the last houses
    channel(m, [(.10, -.25, .020), (-.02, -.255, .016), (-.14, -.26, .012)], .030, .012, 'dressed', z=.004)
    beds(m, -.30, -.37, .30, .17, ('spring', 'vine'), 6, .034, 1, g, .04, mw); beds(m, -.60, -.30, .22, .16, ('leaf', 'spring'), 5, .034, 2, g, -.12, mw)
    for i, (x, y, h) in enumerate(((-.10, -.37, .24), (-.48, -.42, .22), (-.74, -.22, .25), (.60, -.14, .27), (.64, -.33, .23))): date(m, x, y, g, h * 1.12, i, 10)
    for i, (x, y, t) in enumerate(((.56, .06, -.25), (.10, .36, .1))): house(m, x, y, g, .16, .13, .09, t, 'mudwash', i * 2 + 4, 1, room=i == 0, stairs=True, shade=[RED, None][i])
    dromedary(m, -.10, -.175, g, 3.0, 1.0, load=RED); person(m, -.235, -.17, g, 3, hold='staff'); goat(m, .68, -.05, g, 2.5); goat(m, .74, .0, g, .5)
    M.__exit__(); return m, 1024

# ---------- Ezion-Geber ----------
def _coral(): return own('s_coralwall3', lambda: paint.fieldstone(512, '#ffe9c2', '#e3c79a', 13, 855, .14, 10))
def storehouse(m, x, y, z, w, d, h, n=3, turn=0, mat=None):
    """a row of long barrel-vaulted storerooms with wide doors to the quay"""
    mat = mat or _coral(); b = w / n
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h, mat, 'limewash', k=.3)
        for i in range(n):
            X = -w / 2 + b * (i + .5); r = b * .46; A = [(cos(pi * j / 8) * r, sin(pi * j / 8) * r * .8) for j in range(9)]
            for (p, q), (s, t) in zip(A, A[1:]): m.face([(X + p, -d / 2, h + q), (X + p, d / 2, h + q), (X + s, d / 2, h + t), (X + s, -d / 2, h + t)], 'limewash', k=.3)
            for yy, o in ((-d / 2, 1), (d / 2, -1)): m.face([(X + p, yy, h + q) for p, q in A][::o], mat, k=.3)
            doorway(m, X, -d / 2 - .001, 0, b * .46, h * .84, leaf='cedar' if i % 2 else DARK, depth=.014)
def pot(m, x, y, z, h=.045, mat='terracotta', turn=0): m.lathe(x, y, z, [(h * .16, 0), (h * .34, h * .30), (h * .36, h * .58), (h * .16, h * .86), (h * .21, h), (0, h * .97)], 7, mat, k=.1, a0=turn, a1=turn + 2 * pi)
def lugsail(m, x, z0, z1, w, mat, belly, turn):
    """a square sail full of wind on its yard, seen from both sides"""
    with m.at(x, 0, 0, turn):
        f = lambda u, v: (belly * sin(pi * min(1, v * .95 + .03)) ** .8 * (1 - .35 * (2 * u - 1) ** 2), (u - .5) * w * (1 - .06 * sin(pi * v)), z1 - (z1 - z0) * v); m.mesh(lambda u, v: f(1 - u, v), 9, 7, mat, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .006, p[1], p[2]))(f(u, v)), 9, 7, mat, k=.3, uv=(1, 1)); m.tube([(0, -w * .54, z1 - .01), (0, 0, z1 + .015), (0, w * .54, z1 - .01)], .011, 'cedar', 6)
def coral(m, x, y, z, r, seed=0):
    """a coral head seen through the shallows"""
    c = ['#e88f7e', '#f2c6a0', '#c9679a', '#7fd0c4'][seed % 4]
    for i in range(3): a = i * 1.9 + seed; m.bush(x + cos(a) * r * .8, y + sin(a) * r * .7, z - r * .2, r * (.75 - .1 * i), c, i + seed, seg=5, sq=.5)
def oneboat(m, x, y, z, turn=0, k=1):
    """a small open boat with two rowers"""
    with m.at(x, y, z, turn, k): h, dk = ship(m, .24, .036, .045, side=('cedarpale', 'cedarpale', 'madder'), n=12, w=4); person(m, .0, 0, .016, 1, .075); [m.tube([(.0, s * .034, .050), (-.02, s * .115, .008)], .0035, 'cedar', 4) for s in (-1, 1)]

def eziongeber():
    """Ezion-Geber: the Red Sea port of Ayla, a walled harbour with a great trading ship and a small boat at the quay, storehouses, jars and palms"""
    m = Model('eziongeber'); cw = _coral(); M = m.at(0, -.02, 0, 0, .95); M.__enter__(); sh = own('s_shallow', lambda: paint.water(512, '#4fb7c0', '#b9ece2', 852)); dp = own('s_gulfdeep', lambda: paint.water(512, '#1b6f9e', '#3fa6bf', 853))
    # the sea: deep at the outer side, pale over the coral, its edge uneven
    n = 64; O = lambda q, i, w=1: (-.10 + cos(2 * pi * i / n) * .88 * q * (1 + .16 * w * fbm(cos(2 * pi * i / n) * 1.8, sin(2 * pi * i / n) * 1.8, 0, 31)), -.12 + sin(2 * pi * i / n) * .60 * q * (1 + .16 * w * fbm(cos(2 * pi * i / n) * 1.8, sin(2 * pi * i / n) * 1.8, 0, 31)))
    for i in range(n): a, b, c, d = O(1.03, i), O(1.03, i + 1), O(.97, i + 1), O(.97, i); m.face([(*a, -.012), (*b, -.012), (*c, .010), (*d, .010)], 'springwater', k=.5); e, f = O(.86, i), O(.86, i + 1); m.face([(*d, .010), (*c, .010), (*f, .0105), (*e, .0105)], sh, k=.5)
    flat(m, [O(.86, i) for i in range(n)], .0105, dp, k=.6)
    # the land: a coral shelf with the quay along its southern and western sides
    K = [(-.30, -.20), (.10, -.215), (.52, -.20), (.72, -.13), (.84, .04), (.80, .26), (.66, .42), (.40, .50), (.06, .50), (-.20, .46), (-.33, .36), (-.34, .10)]
    S = []
    for i in range(len(K)):
        a, b = K[i], K[(i + 1) % len(K)]; [S.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)) for t in (0, .33, .66)]
    cx, cy = .24, .14; N = len(S); off = lambda p, q, i: (cx + (p[0] - cx) * (q + .03 * fbm(i * .7, 2, 0, 4)), cy + (p[1] - cy) * (q + .03 * fbm(i * .7, 5, 0, 4))); lo, md = [off(p, 1.15, i) for i, p in enumerate(S)], [off(p, 1.06, i) for i, p in enumerate(S)]
    for i in range(N): j = (i + 1) % N; m.face([(*lo[i], .0118), (*lo[j], .0118), (*md[j], .016), (*md[i], .016)], sh if i < 9 or i > 29 else 'sand', k=.4); m.face([(*md[i], .016), (*md[j], .016), (*S[j], .036), (*S[i], .036)], 'springwater' if i < 9 or i > 29 else 'sand', k=.4)
    flat(m, S, .036, 'sand'); z = .036
    for (x0, y0), (x1, y1) in (((-.34, .30), (-.30, -.22)), ((-.30, -.22), (.54, -.222))): L = math.hypot(x1 - x0, y1 - y0); t = math.atan2(y1 - y0, x1 - x0); m.box((x0 + x1) / 2, (y0 + y1) / 2, -.005, L + .05, .085, .058, 'limebig', 'paving', k=.35, turn=t)
    q = .053
    for i in range(6): m.lathe(-.24 + .145 * i, -.240, q, [(.011, 0), (.009, .018), (.014, .024), (0, .030)], 7, 'dressed', k=.1)
    # the town wall: low to the sea, with half-round towers and an arched sea gate
    wl = [(-.215, .33), (-.20, -.085), (.47, -.085), (.66, .09), (.62, .33), (.38, .43), (.02, .43)]; G = (.10, .215)
    m_ = lambda a, b, h: wall(m, *a, *b, h, .040, cw, z, 'block', 1.2, .080, False, .026)
    m_(wl[0], wl[1], .085); m_(wl[1], (G[0] - .05, -.085), .078); m_((G[1] + .05, -.085), wl[2], .078); m_(wl[2], wl[3], .085); m_(wl[3], wl[4], .10); m_(wl[4], wl[5], .11); m_(wl[5], wl[6], .11); m_(wl[6], wl[0], .11)
    for i, (x, y) in enumerate(wl):
        if i != 5: roundtower(m, x, y, .046, (.16, .135, .135, .145, .17, .18, .18)[i], z, cw, 'block', seg=12, mh=.026, slits=i in (1, 2))
    gatehouse(m, sum(G) / 2, -.085, .235, .155, z, 0, cw, 'block', tw=.072, depth=.09, arch=.52)
    # inside: storehouses, houses, palms
    storehouse(m, -.055, .09, z, .22, .13, .085, 3, .0); storehouse(m, .36, .05, z, .20, .13, .08, 3, .0)
    for i, (x, y, t) in enumerate(((-.07, .30, .05), (.20, .31, -.05), (.44, .26, -.15))): house(m, x, y, z, .16, .13, (.13, .17, .12, .14)[i], t, ['limewash', 'mudwash', 'limewash', 'dressed'][i], i + 1, 2 if i in (0, 1) else 1, stairs=False, shade=[RED, None, BLUE, GOLD][i])
    for i, (x, y, h) in enumerate(((.16, .13, .29), (.76, .17, .31), (.78, .03, .27), (-.275, .27, .27))): date(m, x, y, z, h, i, 9)
    # cargo on the quay
    for i in range(9): pot(m, -.17 + .034 * (i % 5) + .014 * (i // 5), -.148 - .030 * (i // 5), q, .050, ['terracotta', 'mudred', 'ochrewash'][i % 3], i)
    sacks(m, .33, -.165, q, 5, 2); [m.box(.405 + .036 * (i % 2), -.160, q + .030 * (i // 2), .034, .034, .029, 'cedarpale', k=.1, turn=.1 * i) for i in range(3)]; ingots(m, .05, -.165, q, 3, .1)
    for x, y, c, t, hd in ((.0, -.20, 1, 0, 'basket'), (.16, -.155, 0, .3, None), (-.285, .02, 2, -1.2, None), (.50, -.20, 2, .2, 'basket')): person(m, x, y, q, c, turn=t, hold=hd)
    dromedary(m, .635, -.085, z, 2.7, .95, load=BLUE)
    # the great ship lies along the quay, bow to the west
    with m.at(-.30, -.405, -.012, pi + .10):
        H, D = ship(m, .74, .100, .105, side=('cedar', 'madder', 'saffron'), prow=None, n=22, w=6); m.tube([(.03, 0, .05), (.03, 0, .60)], .0125, 'cedar', 7, r1=.007); lugsail(m, .035, .19, .56, .44, 'sail', .11, .80)
        for a in (-.27, .30): m.tube([(.03, 0, .585), (a, 0, .13)], .0028, '#e2cfa4', 3)
        m.box(-.20, 0, D(.24) - .002, .11, .12, .055, 'cedarpale', RED, k=.15); [pot(m, .09 + .034 * (i % 4), -.02 + .036 * (i // 4), D(.6), .046) for i in range(6)]; person(m, -.09, .03, D(.4), 1); person(m, .22, 0, D(.75), 0); [m.tube([(-.30, s * .06, .15), (-.37, s * .09, .0)], .006, 'cedar', 4) for s in (-1, 1)]
    m.box(-.02, -.29, .052, .034, .13, .006, 'cedarpale', k=.1, turn=.12)
    oneboat(m, .34, -.42, .0, .25, 1.0)
    for i, (x, y) in enumerate(((.55, -.33), (.63, -.27), (.20, -.58), (-.62, .12), (-.52, .20), (-.70, .02)  )): coral(m, x, y, .010, .026, i)
    M.__exit__(); return m, 1024

# ---------- Tannur ----------
def _darkhill(): return own('s_darkhill', lambda: paint.strata(512, [('#5e4f49', 1.6), ('#4a3f3d', .7), ('#6d5a50', 1.3), ('#7e6858', .35), ('#54464a', 1.2), ('#40383a', .5), ('#665349', 1.0)], 861, .12, .2, .45))
def _vine():
    def draw():
        """a running vine with leaves and grapes between rows of wheat ears, cut in relief"""
        S = 512; im = Image.new('RGB', (S, S), '#e3b98c'); d = ImageDraw.Draw(im); dk, lt = '#7d4c30', '#ffeccb'
        for o, c in ((5, dk), (0, lt)):
            d.line([(x, S * .30 + math.sin(x * 2 * math.pi / 128) * 52 + o) for x in range(0, S + 8, 6)], fill=c, width=15, joint='curve')
            for i in range(8):
                x = i * 64 + 32; up = -1 if i % 2 else 1; y = S * .30 + up * 20 + o
                if i % 2: [d.ellipse([x + a * 15 - 10, y + b * 15 - 10, x + a * 15 + 10, y + b * 15 + 10], fill=c) for a, b in ((-1, 0), (0, 0), (1, 0), (-.5, 1), (.5, 1), (0, 2))]
                else: [d.ellipse([x + math.cos(t) * 20 - 14, y - 10 + math.sin(t) * 20 - 14, x + math.cos(t) * 20 + 14, y - 10 + math.sin(t) * 20 + 14], fill=c) for t in (0, 1.25, 2.5, 3.75, 5)]
            for i in range(16):
                x = i * 32 + 16; d.line([x, S * .98 + o, x, S * .70 + o], fill=c, width=6)
                for j in range(5): [d.ellipse([x + s * 7 - 6, S * (.68 + j * .035) + o - 9, x + s * 7 + 6, S * (.68 + j * .035) + o + 9], fill=c) for s in (-1, 1)]
            d.rectangle([0, 6 + o, S, 20 + o], fill=c); d.rectangle([0, S * .605 + o, S, S * .605 + 12 + o], fill=c)
        return im
    return own('s_vine2', draw)
def rosette(m, x, y, z, r, mat='#f6dcb4', core='#b56a3a', n=8):
    """a carved flower standing out of a wall that faces south"""
    with m.at(x, y, z, 0, 1, pi / 2): m.lathe(0, 0, 0, [(r, 0), (r, r * .18), (r * .72, r * .34), (r * .34, r * .22)], n * 2, mat, k=.1, plan=lambda a: 1 - .26 * abs(sin(a * n / 2)) ** 3); m.lathe(0, 0, 0, [(r * .36, r * .10), (r * .30, r * .42), (0, r * .52)], 8, core, k=.1)

def tannur():
    """Tannur: a Nabataean sanctuary in ruin on a dark cone of a hill, its paved court, broken colonnades and square altar building carved with flowers, vines and grain"""
    m = Model('tannur'); dk = _darkhill(); st = own('s_tanstone', lambda: paint.ashlar(512, '#ecc797', '#a97a52', 9, .2, 862)); lt = '#f6dcb4'; vn = _vine(); M = m.at(0, .03, 0, 0, .94); M.__enter__(); top = .32
    Z = mound(m, 0, .0, .80, .70, [(.99, -.012), (.93, .012), (.855, .075), (.785, .155), (.72, .235), (.67, .285), (.635, .308), (.615, top)], dk, 'paving', seg=60, seed=14, rough=.12, k=.36, gully=.07)
    for i in range(20): a = rnd(i, 2) * 6.28; q = .68 + .26 * rnd(i, 3); x, y = cos(a) * .82 * q, sin(a) * .72 * q; (boulder(m, x, y, Z(x, y) - .006, .018 + .020 * rnd(i, 4), dk, i) if i % 3 else tuft(m, x, y, Z(x, y) - .004, .024, i)) if abs(x) > .14 or y > 0 else None
    m.prism(rect(-.36, -.33, .36, .33), top - .06, .068, st, 'paving', k=.4); g = top + .008
    # the stair up the front
    n = 17; zt = 0
    for i in range(n):
        y = -.70 + .375 * i / (n - 1); zt = min(g + .002, max(zt + .004, .016 + (g - .016) * i / (n - 1) * .9, max(Z(px, py) for px in (-.11, 0, .11) for py in (y, y + .012)) + .008)); m.box(0, y, max(-.008, zt - .09), .19 - .03 * i / n, .0245, min(zt + .008, .09), 'limebig', 'dressed', k=.3)
        if i % 3 == 1 and i < n - 2:
            for q in (-1, 1): m.box(q * (.108 - .012 * i / n), y + .022, max(-.008, zt - .07), .028, .074, .118, st, lt, k=.3)
    for q in (-1, 1): m.box(q * .125, -.318, g - .002, .050, .050, .125, st, k=.3); m.box(q * .125, -.318, g + .122, .064, .064, .014, lt, k=.2); m.box(q * .245, -.318, g - .002, .185, .030, .040 + .02 * (q > 0), st, k=.3)
    # the side colonnades, half fallen
    for q in (-1, 1):
        H = .17; r = .0125; Y = [-.23 + .078 * i for i in range(6)]; br = {(-1): (0, 1), 1: (2, 3)}[q]
        m.box(q * .285, -.035, g - .002, .135, .47, .012, 'limebig', 'paving', k=.3); [col(m, q * .235, y, g + .008, H * ((.35, .6)[i % 2] if i in br else 1), r, lt, 8, cap=i not in br) for i, y in enumerate(Y)]
        for i in range(5):
            if i not in br and i + 1 not in br: m.box(q * .235, (Y[i] + Y[i + 1]) / 2, g + .008 + H - .001, .032, .082, .024, st, k=.3)
        for i in range(6): m.box(q * .345, -.23 + .078 * i, g - .002, .026, .079, (.05, .09, .075, .13, .15, .165)[i] * (1 if q < 0 else .8 + .05 * i), st, k=.3)
    with m.at(.17, -.13, g + .014, .5): m.lathe(0, 0, 0, [(0, -.001), (.013, 0)], 8, lt) ; m.tube([(-.05, 0, .010), (.05, 0, .010)], .0125, lt, 8); m.tube([(.065, .012, .010), (.10, .03, .010)], .0125, lt, 8)
    # the inner court with its carved front, and the altar building
    with m.at(0, .185, g):
        w, h = .40, .205
        with m.at(0, -.11, 0): m.slab([(-w / 2, 0), (w / 2, 0), (w / 2, h * .82), (w * .40, h * .82), (w * .40, h), (-w * .5, h)], [rect(-.040, 0, .040, .125)], .035, st, k=.3, back=None)
        for p in (-.185, -.115, .115, .185): col(m, p, -.118, 0, h * .84, .0135, lt, 8)
        m.box(0, -.116, .125, .115, .018, .014, lt, k=.2); m.face([(-w / 2 + .002, -.1125, h * .80), (w * .40, -.1125, h * .80), (w * .40, -.1125, h * .99), (-w / 2 + .002, -.1125, h * .99)], vn, uv=[(0, .41), (1.5, .41), (1.5, .97), (0, .97)])
        [rosette(m, x, -.112, .125, .022) for x in (-.15, .15)]; [m.face([(x - .030, -.1125, .020), (x + .030, -.1125, .020), (x + .030, -.1125, .094), (x - .030, -.1125, .094)], vn, uv=[(0, .01), (.32, .01), (.32, .42), (0, .42)]) for x in (-.15, .15)]
        for q in (-1, 1): m.box(q * (w / 2 - .0165), .030, 0, .033, .212, h * (.72 if q > 0 else .9), st, k=.3)
        m.box(0, .135, 0, w, .032, h * .95, st, k=.3)
        # the square altar, standing higher than all
        a, H = .175, .285; m.box(0, .035, 0, a * 1.16, a * 1.16, .022, lt, k=.3); m.box(0, .035, .020, a, a, H, st, k=.3)
        for s in range(4):
            with m.at(0, .035, .020, s * pi / 2):
                if s != 2: m.face([(-a * .36, -a / 2 - .002, H * .30), (a * .36, -a / 2 - .002, H * .30), (a * .36, -a / 2 - .002, H * .96), (-a * .36, -a / 2 - .002, H * .96)], vn, uv=[(0, 0), (.75, 0), (.75, 1), (0, 1)])
                [m.box(q * a * .43, -a / 2 - .004, 0, a * .15, .014, H * .93, lt, k=.2) for q in (-1, 1)]
        m.box(0, .035, H + .018, a * 1.16, a * 1.16, .014, lt, k=.2); m.box(0, .035, H + .031, a * 1.28, a * 1.28, .012, lt, k=.2); [m.box(sx * a * .5, .035 + sy * a * .5, H + .042, .034, .034, .034, lt, k=.2, taper=.35) for sx in (-1, 1) for sy in (-1, 1)]; m.box(0, .035, H + .042, a * .62, a * .62, .020, st, k=.3); m.lathe(0, .035, H + .060, [(.036, 0), (.030, .010), (0, .016)], 9, fire(), k=.1)
        rosette(m, 0, -.056, .235, .034)
    for i, (x, y, h) in enumerate(((-.60, -.16, .15), (.58, -.22, .17), (.66, .05, .14), (-.66, .06, .16))): oak(m, x, y, Z(x, y) - .01, h, i, 'acacia')
    # fallen blocks, two travellers and a shepherd
    for i, (x, y) in enumerate(((-.16, -.20), (-.12, -.06), (.11, -.24), (-.18, -.02), (.16, .01))): m.box(x, y, g - .001, .040, .028, .024, st, lt, k=.3, turn=i * 1.1)
    with m.at(-.07, -.14, g, .2): m.box(0, 0, 0, .075, .075, .020, st, lt, k=.3); m.box(0, 0, .018, .05, .05, .045, st, lt, k=.3); m.box(0, 0, .062, .062, .062, .010, lt, k=.2)
    person(m, .04, -.20, g, 0, hold='basket'); person(m, .01, -.615, .135, 2, hold='staff'); person(m, -.03, -.47, .275, 3, hold='basket'); donkey(m, .30, -.56, Z(.30, -.56), 2.6, 1.1, 'wheat'); person(m, .20, -.60, Z(.20, -.60), 1, turn=.5); person(m, .06, -.06, g, 1); goat(m, -.40, -.42, Z(-.40, -.42), .4, .95); goat(m, -.30, -.49, Z(-.30, -.49), 2.6, .9); person(m, -.46, -.34, Z(-.46, -.34) - .004, 4, hold='staff')
    M.__exit__(); return m, 1024

# ---------- Bozrah ----------
def _edom(): return own('s_edomstone', lambda: paint.fieldstone(512, '#b0694a', '#6e4030', 11, 871, .30, 16))
def _edombrick(): return own('s_edombrick', lambda: paint.ashlar(512, '#b5714f', '#7c4a36', 14, .24, 872))

def bozrah():
    """Bozrah: Busayra, capital of Edom, a red-brown palace with a broad stair on a spur with cliffs on three sides, gardens in the valley below"""
    m = Model('bozrah'); es, eb = _edom(), _edombrick(); bd = own('s_spur', lambda: paint.strata(512, [('#c9a173', 1.5), ('#a5724f', .6), ('#dcc092', 1.3), ('#7e5646', .35), ('#bf9268', 1.3), ('#95644a', .5), ('#e0c9a0', .7)], 873, .06, .16, .3)); rf = own('s_edomroof', lambda: paint.plaster(512, '#cfa27a', 874, .28, 500)); M = m.at(0, .06, 0, 0, .95); M.__enter__()
    H = .31; ground(m, .80, .28, own('s_wadi', lambda: paint.rock(512, '#a99a62', '#b9b070', '#b08a5c', 875)), '#bd9c66', '#c9a474', x=.0, y=-.45, seed=33, rough=.10, h=.006)
    top = crag(m, [(px * 1.10, .15 + (py - .15) * 1.12) for px, py in [(-.58, .52), (-.60, .22), (-.54, -.02), (-.42, -.19), (-.16, -.27), (.12, -.28), (.37, -.20), (.52, -.03), (.58, .22), (.56, .52), (.20, .60), (-.22, .60)]], H, bd, rf, 5, .22, 4, sub=3, rough=.10, k=.42, notch=.5); g = top
    [boulder(m, cos(a) * .78, .12 + sin(a) * .62, .0, .026 + .016 * rnd(i, 5), bd, i) for i, a in enumerate((-2.75, -2.5, -2.2, -.95, -.72, -.4, -.15))]
    # the town wall on the brow
    W = [(-.53, .46), (-.55, .20), (-.49, -.02), (-.385, -.155), (-.15, -.225), (.15, -.23), (.335, -.165), (.47, -.02), (.53, .21), (.51, .46)]; redwall(m, W, g - .03, .085, .040, es, rf, gaps=(4,))
    for i in (1, 3, 4, 5, 6, 8):
        with m.at(*W[i], g - .03, (0, 1.35, 0, -.55, -.1, .1, .5, 0, -1.4)[i]): big = i in (4, 5); q = .092 if big else .078; hh = .150 if big else .125; m.box(0, 0, 0, q * 1.22, q * 1.22, hh * .35, es, k=.3, taper=.85); m.box(0, 0, hh * .34, q, q, hh * .66, es, rf, k=.3, taper=.97); teeth(m, 0, 0, hh - .002, q * 1.04, q * 1.04, es, (2, 2), .030, .016)
    for i in range(15): m.box(0, -.305 - .0135 * i, -.008, .17, .0142, max(.018, g + .012 - .0205 * i), 'limesmall', 'dressed', k=.3)
    for q in (-1, 1): [m.box(q * .096, -.318 - .0405 * i, -.008, .026, .0415, g + .034 - .0615 * i, es, 'dressed', k=.3) for i in range(5)]
    # the palace on its platform, the wide stair in front
    with m.at(.02, .20, g - .004, 0):
        P = .065; m.box(0, 0, 0, .70, .50, P, es, rf, k=.35, taper=.965); z = P
        for i in range(6): m.box(0, -.235 - .021 * (6 - i), 0, .27, .0225, (P + .002) * (i + 1) / 6.4, 'limesmall', 'dressed', k=.3)
        for q in (-1, 1): m.box(q * .155, -.305, 0, .036, .130, P + .018, eb, 'dressed', k=.3); m.lathe(q * .155, -.345, P + .017, [(.016, 0), (.020, .012), (.012, .020), (.019, .030), (0, .028)], 8, 'bronze', k=.1)
        def block_(x, y, w, d, h, win=0, st='step'):
            m.box(x, y, z - .002, w, d, h, eb, rf, k=.35, taper=.975); m.box(x, y, z + h * .80, w * .992, d * .992, .012, 'dressed', k=.2)
            teeth(m, x, y, z + h - .004, w * .975, d * .975, eb, (max(2, round(w / .065)), max(2, round(d / .085))), .036, .017)
            for i in range(win): X = x - w * .36 + w * .72 * (i + .5) / win; m.box(X, y - d / 2 * .985, z + h * .44, .020, .008, .034, DARK, k=.1); m.box(X, y - d / 2 * .985 - .002, z + h * .44 + .034, .032, .012, .007, 'dressed', k=.1)
        block_(-.255, -.02, .155, .40, .125, 2); block_(.255, -.02, .155, .40, .125, 2); block_(0, .165, .36, .14, .185, 4)
        block_(-.145, .185, .11, .11, .25, 1); block_(.145, .185, .11, .11, .25, 1)
        m.box(0, -.06, z, .33, .31, .006, 'paving', k=.35); doorway(m, 0, .094, z, .070, .125, leaf='cedar'); [col(m, q * .062, .062, z + .004, .150, .0125, '#e9c79c', 8) for q in (-1, 1)]; m.box(0, .070, z + .152, .17, .060, .014, 'cedar', k=.2)
        for q in (-1, 1): block_(q * .105, -.205, .115, .050, .105, 1)
        for q in (-1, 1): [m.box(q * .177, -.11 + .085 * i, z + .004, .006, .032, .070, 'cedar', k=.1) for i in range(3)]; m.lathe(q * .055, -.222, z, [(.018, 0), (.018, .010), (.013, .014), (.013, .020), (0, .020)], 9, 'dressed', k=.2)
        person(m, 0, -.10, z + .005, 0); person(m, -.07, -.02, z + .005, 1, hold='basket')
    # houses between the palace and the wall
    for i, (x, y, t) in enumerate(((-.42, .08, .25), (-.28, -.13, .35), (.33, -.09, -.3), (.43, .10, -.2))): house(m, x, y, g, .13, .11, .075, t, [eb, 'mudwash', rf, 'mudwash'][i], i + 3, 1, room=i % 2 == 0, stairs=False, foot=es, shade=[None, RED, None, BLUE][i])
    person(m, .03, -.20, g, 3, hold='basket'); donkey(m, .25, -.145, g, .2, 1.05, 'wheat'); None
    # market gardens on terraces below the cliff
    for i, (x, y, w, t, c) in enumerate(((-.40, -.57, .26, .16, 'spring'), (-.10, -.63, .28, .03, 'vine'), (.20, -.62, .24, -.07, 'wheat'), (.47, -.52, .24, -.30, 'spring'))): beds(m, x, y + .035, w, .125, c, 7, .030, i, .006, turn=-t, wall_='limefield')
    for i, (x, y) in enumerate(((-.62, -.47), (-.245, -.515), (.185, -.515), (.335, -.475), (.64, -.37), (.70, -.24))): fruit(m, x, y, .0, .125 + .02 * (i % 2), [pom(), 'olive', 'vine'][i % 3], i)
    person(m, -.26, -.67, .0, 0, hold='basket'); person(m, .335, -.64, 0, 1)
    M.__exit__(); return m, 1024

# ---------- Maan ----------
def oasiswall(m, pts, h, t, mat, gate=(), z=0, seed=0):
    """a mud wall with a rounded, wind-worn crest and small towers at its turns; gate: stretches with a gateway"""
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1]); ag = math.atan2(b[1] - a[1], b[0] - a[0])
        with m.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, ag):
            if i in gate:
                w = .085
                for q in (-1, 1): l = (L - w) / 2; m.box(q * (w / 2 + l / 2), 0, 0, l + .01, t, h, mat, k=.35, taper=.96, bev=.004); m.box(q * (w / 2 + .022), -.006, 0, .046, t * 1.6, h * 1.45, mat, k=.3, taper=.90, bev=.005)
                m.box(0, 0, h * .98, w * 1.02, t * 1.1, h * .30, mat, k=.3, taper=.97); doorway(m, 0, -t * .45, 0, .056, h * .92, depth=.012, leaf=DARK, frame=mat)
            else:
                m.box(0, 0, 0, L + t * .5, t * 1.25, h * .5, mat, k=.35, taper=.96); k = max(2, round(L / .085)); [m.box(-L / 2 + L * (j + .5) / k, 0, h * .46, L / k * .99, t, h * (.56 - .07 * rnd(i * 9 + j, seed)), mat, k=.3, taper=.94) for j in range(k)]
    for i, p in enumerate(pts): m.lathe(p[0], p[1], z, [(t * 1.15, 0), (t * .95, h * 1.0), (t * 1.02, h * 1.28), (t * .7, h * 1.36), (0, h * 1.36)], 8, mat, k=.3)

def maan():
    """Maan: the halt of the caravans, a mud-walled oasis town of two rings with palms, pomegranates and running water, and camels resting among their bales"""
    m = Model('maan'); mw = own('s_maanmud', lambda: paint.plaster(512, '#c9925f', 881, .34, 900)); ml = own('s_maanpale', lambda: paint.plaster(512, '#e0b583', 882, .28, 800)); g = .012; M = m.at(0, .02, 0, 0, .95); M.__enter__()
    ground(m, .92, .62, 'sand', '#d6b07c', '#c9a474', y=.03, seed=17, rough=.10)
    # the greater ring with the tall house of its sheikh, the lesser with more gardens
    R1 = [(-.36 + cos(a) * .42, .22 + sin(a) * .315) for a in [-pi / 2 - .42 + i * 2 * pi / 11 for i in range(11)]]; R2 = [(.46 + cos(a) * .36, .17 + sin(a) * .275) for a in [-pi / 2 - .40 + i * 2 * pi / 9 for i in range(9)]]
    for C, rx, ry, cx, cy, s in ((R1, .40, .295, -.36, .22, 1), (R2, .34, .255, .46, .17, 2)): m.prism([(cx + cos(a * pi / 10) * rx, cy + sin(a * pi / 10) * ry) for a in range(20)], g - .004, .010, own('s_oasis', lambda: paint.rock(512, '#a98f58', '#8fa04e', '#c9a46c', 883)), k=.5)
    oasiswall(m, R1, .085, .036, mw, (0,), g, 1); oasiswall(m, R2, .078, .034, mw, (0,), g, 2); z = g + .006
    H = [(-.50, .36, .10, .15, .12, .12), (-.30, .385, -.06, .16, .12, .105), (-.57, .20, .30, .14, .12, .09), (-.20, .11, -.25, .12, .11, .075)]
    for i, (x, y, t, w, d, h) in enumerate(H): house(m, x, y, z, w, d, h, t, [ml, mw, ml, 'mudwash', ml][i], i + 2, 1, room=i == 0, stairs=i == 2, foot=mw, shade=[None, RED, None, None, GOLD][i])
    with m.at(-.385, .235, z, .05):  # the tower house
        m.box(0, 0, 0, .15, .14, .20, ml, 'roofclay', k=.35, taper=.90); crown(m, 0, 0, .198, .135, .126, ml, .045, .028, .016, style='step'); doorway(m, 0, -.0685, 0, .040, .066, leaf='cedar'); windows(m, -.055, .055, -.0655, .105, 2, .018, .030); windows(m, -.055, .055, -.0635, .155, 3, .012, .016)
    for i, (x, y, t) in enumerate(((.34, .24, .1), (.55, .22, -.2))): house(m, x, y, z, .14, .12, .09 + .02 * i, t, [mw, ml][i], i + 8, 1, room=i == 1, stairs=False, foot=mw, shade=[BLUE, None][i])
    # water: from a round spring house in the lesser ring, out through both gates
    pool(m, oval(.052, .040, 9, 0, .43, .10), z, 'limerough', 'springwater', .020, .022); channel(m, [(.40, .065, .020), (.36, -.02, .018), (.345, -.12, .014), (.10, -.175, .012), (-.16, -.16, .010), (-.34, -.20, .008)], .034, .012, 'limerough', z=.0)
    channel(m, [(-.45, .03, .020), (-.44, .13, .020), (-.52, .12, .020)], .028, .010, 'limerough', z=.0)
    for i, (x, y, h) in enumerate(((-.66, .28, .27), (-.02, .27, .29), (-.265, .24, .27), (-.52, .06, .23), (.72, .17, .30), (.62, .04, .25), (.46, .34, .30), (.07, -.02, .27))): date(m, x, y, z if i < 8 else g, h, i, 9, fruit=i % 2 == 0)
    for i, (x, y) in enumerate(((.31, .09), (.55, .13), (-.24, .03), (-.64, .13))): fruit(m, x, y, z - .003, .105, pom() if i % 3 else 'vine', i)
    # the caravan at rest
    for i, (x, y, t, sit, ld) in enumerate(((-.42, -.33, .2, 1, None), (-.17, -.41, -.25, 1, None), (.10, -.34, 2.9, 1, None), (.44, -.27, 2.8, 0, RED), (.64, -.20, 2.6, 0, BLUE) )): dromedary(m, x, y, g, t, 1.08, sit=bool(sit), load=ld, saddle=[None, GOLD, None, None, None, KIL][i], c=['#c79a62', '#d6b07c', '#b98852'][i % 3])
    for x, y, t in ((-.27, -.30, .1), (.27, -.40, -.1), (-.04, -.27, .3)):
        with m.at(x, y, g, t): [m.box(-.036 + .037 * (i % 3) + .018 * (i // 3), .012 * (i // 3), .027 * (i // 3), .034, .050, .027, [RED, 'linen', BLUE, GOLD, 'wool'][(i + int(t * 10)) % 5], k=.09, bev=.006) for i in range(5)]
    hearth(m, -.05, -.37, g) if 0 else None
    for x, y, c, t, hd in ((-.29, -.38, 0, .5, None), (.02, -.25, 1, -.6, None), (.33, -.33, 2, 1.2, 'staff'), (-.34, -.10, 3, 0, 'basket')): person(m, x, y, g, c, turn=t, hold=hd)
    M.__exit__(); return m, 1024

# ---------- Zoar ----------
def canes(m, x, y, w, d, h=.10, turn=0, seed=0, z=0, rows=5):
    """a field of sugar cane: tall close leaves in rows, with plumes here and there"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .010, 'earth', k=.4); n = max(3, round(w / .036))
        for j in range(rows):
            for i in range(n):
                X, Y = -w / 2 + w * (i + .5) / n + .010 * (rnd(i * 7 + j, seed) - .5), -d / 2 + d * (j + .5) / rows; hh = h * (.82 + .3 * rnd(i + j * 13, seed + 1)); m.lathe(X, Y, .006, [(.007, 0), (.011, hh * .35), (.021, hh * .72), (.016, hh * .90), (0, hh * 1.12)], 5, 'sugar' if (i + j) % 3 else 'reed', k=.12, plan=lambda a: 1 + .35 * cos(a * 2.5 + i))

def zoar():
    """Zoar: the green oasis at the foot of the Dead Sea, with date palms, sugar cane, a stone mill under its water chute, indigo vats, and white salt at the water's edge"""
    m = Model('zoar'); g = .012; M = m.at(0, .0, 0, 0, .95); M.__enter__(); gs = own('s_oasisgreen', lambda: paint.rock(512, '#8f9a4e', '#aab860', '#a98b56', 891)); sl = own('s_saltcrust', lambda: paint.rock(512, '#f6f0e6', '#ffffff', '#d9d3cc', 892))
    ground(m, .88, .58, gs, '#b7a566', '#c9a474', x=.06, y=.03, seed=23, rough=.13)
    # the salt at the edge of the sea: a white crust, ridged round pools of brine
    n = 40; T = lambda i: 2 * pi * i / n; edge = lambda q, i, w=.10: (-.66 + cos(T(i)) * .30 * q * (1 + .20 * fbm(cos(T(i)) * 1.5, sin(T(i)) * 1.5, 0, 41) + w * fbm(cos(T(i)) * 6, sin(T(i)) * 6, q, 42)), -.10 + sin(T(i)) * .44 * q * (1 + .20 * fbm(cos(T(i)) * 1.5, sin(T(i)) * 1.5, 0, 41) + w * fbm(cos(T(i)) * 6, sin(T(i)) * 6, q, 42)))
    for i in range(n): m.face([(*edge(1.03, i), -.010), (*edge(1.03, i + 1), -.010), (*edge(.93, i + 1), .018), (*edge(.93, i), .018)], sl, k=.4)
    flat(m, [edge(.93, i) for i in range(n)], .018, sl)
    for j, (x, y, rx, ry, a) in enumerate(((-.70, .10, .115, .085, .3), (-.60, -.09, .110, .065, -.2), (-.80, -.12, .060, .075, .1), (-.67, -.31, .135, .080, .2))):
        P = [(x + cos(a + T(i * 2)) * rx * (1 + .22 * fbm(cos(T(i * 2)) * 1.6, sin(T(i * 2)) * 1.6, j, 43)), y + sin(a + T(i * 2)) * ry * (1 + .22 * fbm(cos(T(i * 2)) * 1.6, sin(T(i * 2)) * 1.6, j, 43))) for i in range(20)]; flat(m, P, .0205, 'deadsea', k=.45)
        for i in range(20): (a0, b0), (a1, b1) = P[i], P[(i + 1) % 20]; o = lambda p, q, e: (x + (p - x) * e, y + (q - y) * e); hh = .028 + .010 * rnd(i, j); m.face([(*o(a0, b0, 1.20), .017), (*o(a1, b1, 1.20), .017), (*o(a1, b1, 1.07), .030), (*o(a0, b0, 1.07), .030)], sl, k=.3); m.face([(*o(a0, b0, 1.07), .030), (*o(a1, b1, 1.07), .030), (*o(a1, b1, .96), .020), (*o(a0, b0, .96), .020)], sl, k=.3)
    for i in range(12): a = rnd(i, 7) * 6.28; q = .55 + .36 * rnd(i, 8); boulder(m, -.66 + cos(a) * .30 * q, -.10 + sin(a) * .44 * q, .016, .014 + .016 * rnd(i, 9), sl, i, .75)
    # the sugar mill: a vaulted house, the chute falling into it from a tall stone tower, the channel behind on arches
    with m.at(.04, .22, g, .06, 1.28):
        mt = 'limesmall'; m.box(.0, 0, 0, .30, .20, .125, mt, 'roofclay', k=.35, taper=.98); doorway(m, -.07, -.1005, 0, .064, .090, leaf=DARK); m.box(.0, 0, .110, .305, .205, .012, 'dressed', k=.2); m.dome(-.055, .0, .122, .078, .055, 'limewash', 14, 5, bulge=0, k=.3)
        with m.at(.062, -.099, 0): m.slab([(-.05, 0), (.05, 0), (.05, .075), (-.05, .075)], [rarch(.060, .022)], .03, 'dressed', k=.2, back=DARK) if 0 else doorway(m, 0, 0, 0, .060, .052, leaf='springwater', depth=.016)
        m.mesh(lambda u, v: (.062 - .026 + .052 * u, -.108 - .075 * v, .028 - .020 * v ** .6), 2, 3, 'springwater', k=.2)
        m.box(.205, .03, 0, .105, .125, .285, 'lime', 'dressed', k=.35, taper=.90); m.box(.205, .03, .283, .112, .130, .012, 'dressed', k=.2); m.water([(.172, -.010), (.238, -.010), (.238, .070), (.172, .070)], .297, 'springwater'); [m.box(*b, .012, 'dressed', k=.2) for b in ((.205, -.026, .295, .10, .018), (.205, .086, .295, .10, .018), (.160, .03, .295, .016, .10))]
        a, b = (.160, .288), (.045, .150); m.slab([(.045, .10), (.165, .10), (.165, .292), (.045, .155)], [], .070, 'lime', k=.3) if 0 else None
        for y0, y1, dz, mtt in ((-.012, .006, .020, 'dressed'), (.054, .072, .020, 'dressed'), (.006, .054, .006, 'springwater')): m.face([(b[0], y0, b[1] + dz), (a[0], y0, a[1] + dz), (a[0], y1, a[1] + dz), (b[0], y1, b[1] + dz)], mtt, k=.2)
        m.face([(b[0], -.012, .11), (a[0], -.012, .11), (a[0], -.012, a[1] + .020), (b[0], -.012, b[1] + .020)], 'lime', k=.3); m.face([(a[0], .072, .11), (b[0], .072, .11), (b[0], .072, b[1] + .020), (a[0], .072, a[1] + .020)], 'lime', k=.3); m.face([(b[0], .072, .11), (b[0], -.012, .11), (b[0], -.012, b[1] + .020), (b[0], .072, b[1] + .020)], 'lime', k=.3)
        for i in range(3):  # the channel on arches from the hills
            with m.at(.262 + .11 * i, .005, 0): m.slab(rect(-.003, 0, .111, .285 - .004 * i), [rarch(.078, .19, 8, 0, .054)], .05, 'lime', k=.3)
        m.box(.425, .030, .280, .345, .052, .008, 'dressed', k=.2); [m.box(.425, .030 + q * .021, .287, .345, .010, .014, 'dressed', k=.2) for q in (-1, 1)]; m.box(.425, .030, .287, .340, .034, .006, 'springwater', k=.2)
    mound(m, .80, .30, .17, .14, [(1.02, -.012), (.97, .05), (.88, .15), (.80, .25), (.68, .315), (.52, .345), (.35, .352)], 'gorge', seg=26, seed=9, rough=.16, k=.35)
    # fields of cane on both sides, one being cut
    canes(m, -.30, .30, .24, .24, .125, .08, 1, g, 5); canes(m, .55, -.12, .30, .22, .12, -.10, 2, g, 5); canes(m, .18, -.36, .26, .13, .11, .04, 3, g, 3)
    with m.at(.37, -.34, g, .3): [m.tube([(-.05, .012 * i - .02, .010 + .012 * (i % 2)), (.05, .012 * i - .018, .010 + .012 * (i % 2))], .0085, 'sugar', 5) for i in range(5)]
    # indigo vats
    with m.at(-.18, .0, g, -.05, 1.08):
        for i in range(6):
            x, y = -.10 + .085 * (i % 3), -.045 + .085 * (i // 3); m.lathe(x, y, 0, [(.040, 0), (.038, .034), (.028, .034), (.027, .022)], 12, 'limewash', k=.2); m.lathe(x, y, .024, [(.0285, 0), (0, .001)], 12, ['#20335f', '#2f4a7a', '#4b6ba0', '#2f4a7a', '#1d2c52', '#3b5a8e'][i], k=.1)
        for q in (-1, 1): m.tube([(.155, q * .07, 0), (.155, q * .07, .095)], .005, 'cedar', 5)
        m.tube([(.155, -.078, .092), (.155, .078, .092)], .0045, 'cedar', 5); m.mesh(lambda u, v: (.150 - .004 * sin(pi * v), -.055 + .110 * v, .092 - .072 * (1 - u)), 2, 4, '#2f4a7a', k=.1); m.mesh(lambda u, v: (.160 + .004 * sin(pi * v), .055 - .110 * v, .092 - .072 * (1 - u)), 2, 4, '#3b5a8e', k=.1)
    for i, (x, y, h) in enumerate(((-.47, .30, .30), (-.40, .10, .31), (-.13, .42, .30), (.42, .06, .29), (.76, .05, .31), (.78, -.22, .28), (-.02, -.34, .28), (-.32, -.26, .32), (-.19, -.38, .26))): date(m, x, y, g, h, i, 9)
    for x, y, c, t, hd in ((-.33, -.09, 2, .5, None), (-.07, -.08, 0, -.5, None), (.40, -.25, 1, .4, 'basket'), (.10, .03, 3, 0, 'basket'), (-.42, -.30, 4, -.6, 'staff'), (.33, -.24, 0, 1.0, None)): person(m, x, y, g, c, turn=t, hold=hd)
    donkey(m, .22, -.07, g, 2.8, 1.1, 'sugar'); [pot(m, .22 + .03 * (i % 3), .075 - .028 * (i // 3), g, .044, 'terracotta', i) for i in range(5)]; beds(m, .05, -.17, .20, .12, ('spring', 'leaf'), 5, .032, 3, g, .05)
    M.__exit__(); return m, 1024
