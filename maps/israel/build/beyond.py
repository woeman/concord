"""The country round the board: real mountains, gorges, woods and villages on every side of it. Needs numpy, scipy, pillow.
  python beyond.py <folder of height tiles>        (the tiles terrain.py uses; about three minutes)
Run it after terrain.py and finish.py, because it takes the colour of the board's own edge from land/ground.webp. It changes nothing on the board.
Writes ../land/: beyond.webp (paint), beyond-lie.webp (which way the ground leans, and its hollows), beyond.bin (the shape, as a mesh that is fine
beside the board and coarse far off), beyond-sea.webp (shallows and salt), beyond-grain.webp (rock, for steep ground), beyond-life.json (trees, villages, tents)."""
import sys, os, json, math, base64, ast, heapq
import numpy as np
from scipy import ndimage as nd
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); TILES = sys.argv[1]; OUT = f'{D}/../land'; Image.MAX_IMAGE_PIXELS = None
b = json.load(open(f'{D}/board.json')); raw = base64.b64decode(b['g']); W, H = b['W'], b['H']; P = b['provinces']; A = b['scale']; NAMES = [p['n'] for p in P]; ID = {n: i for i, n in enumerate(NAMES)}
G = np.concatenate([np.full(raw[i + 1], raw[i], 'u1') for i in range(0, len(raw), 2)]).reshape(H, W)
# the helpers and the lines of the rivers are terrain.py's own: they are read out of it, and the rest of it is not run
for n in ast.parse(open(f'{D}/terrain.py').read()).body:
    names = [n.name] if isinstance(n, ast.FunctionDef) else [t.id for t in n.targets if isinstance(t, ast.Name)] if isinstance(n, ast.Assign) else []
    if set(names) & {'at', 'lin', 'clamp', 'step', 'dem', 'noise', 'curve', 'near', 'wander', 'LL', 'RIV', 'WADI', 'land_masks', 'paint', 'rich'}: exec(compile(ast.Module([n], []), 'terrain.py', 'exec'))
rng = np.random.default_rng(11); say = lambda *a: print(*a, flush=True)

# ---------- the sheet: 512 cells square, and the finer part of it round the board ----------
SX, SZ, S = -160, -140, 512
class Grid:
    def __init__(s, x0, z0, w, h, k): s.x0, s.z0, s.k = x0, z0, k; s.Z, s.X = (np.mgrid[0:int(h * k), 0:int(w * k)].astype('f') + .5) / k; s.X += x0; s.Z += z0
    def get(s, a, X, Z, order=1): return nd.map_coordinates(a, [(Z - s.z0) * s.k - .5, (X - s.x0) * s.k - .5], order=order, mode='nearest')
C = Grid(SX - 20, SZ - 20, S + 40, S + 40, 2)          # slow things: how far to the board, how far to the shore, the floor of the land
NG, FG = Grid(-45, -45, 212, 318, 8), Grid(SX, SZ, S, S, 3)
ix, iz = np.floor(C.X).astype(int), np.floor(C.Z).astype(int); inside = (ix >= 0) & (iz >= 0) & (ix < W) & (iz < H); g = np.where(inside, G[iz.clip(0, H - 1), ix.clip(0, W - 1)], 255)
E0 = dem(C.X, C.Z); EC = nd.gaussian_filter(E0, .8); fold = nd.gaussian_filter(E0, 1.3); lon, lat = C.X / A[2] + A[0], A[1] - C.Z / A[3]
play = inside & (g > 0) & (g < 255)
wet = np.where(inside & (g < 255), g == 0, (EC <= .3) & (lon < 35.3 + .75 * step(33.0, 33.25, lat)) & ((lon < 34.6 + .5 * step(31.5, 33, lat)) | (lat > 33)) ); wet |= (lat > 34.2) & (lon < 35.2); gulf = (lat < 29.56) & (EC <= .5) & (lon > 34.3) & (lon < 35.05); wet |= gulf
wet = nd.binary_opening(wet, iterations=2) | (wet & inside & (g == 0)); lab, n = nd.label(wet); big = np.bincount(lab.ravel()) > 120; big[0] = False; wet = big[lab]
soft = nd.gaussian_filter(wet.astype('f'), 1.7) + (noise(C.X, C.Z, 1.6, 62) - .5) * .22 * (nd.distance_transform_edt(~play) > 3); smooth = nd.gaussian_filter(wet.astype('f'), 11); far_w = step(-15, -40, C.X) * (lat > 30.6); wet = soft * (1 - far_w) + smooth * far_w > .5  # the lagoons of the Delta are drawn as one plain shore
ds = nd.gaussian_filter(nd.distance_transform_edt(~wet) - nd.distance_transform_edt(wet), 1.2) / 2; db = nd.distance_transform_edt(~play) / 2; deep = nd.distance_transform_edt(play) / 2
lo = nd.minimum_filter(EC, 26); lo = nd.gaussian_filter(np.minimum(lo, 150), 12); mid = nd.gaussian_filter(EC, 2.6)
north = step(34, 4, C.Z); cone = .45 + .42 * north; LF = (mid - lo).clip(0) * (.0062 + .0016 * step(30, 90, db) + .0012 * north)
cap = cone * db + .0; LF = LF * cap / np.maximum(1e-3, (LF ** 3 + cap ** 3) ** (1 / 3)); LF = nd.gaussian_filter(LF, 1.0)
# the gorges of the Yarmuk, the Jabbok, the Arnon and the Zered, found by following the lowest ground between two places
def gorge(a, c, k=4):
    (ax, az), (cx, cz) = at(*a), at(*c); q = Grid(min(ax, cx) - 6, min(az, cz) - 9, abs(ax - cx) + 12, abs(az - cz) + 18, k); e = dem(q.X, q.Z); r = e - nd.gaussian_filter(e, 2.2 * k); cost = .06 + np.exp(r.clip(-250, 250) / 55); h, w = e.shape
    s, t = [(int((z - q.z0) * k), int((x - q.x0) * k)) for x, z in ((ax, az), (cx, cz))]; best = np.full((h, w), 1e18); best[s] = 0; frm = {}; heap = [(0., s)]
    while heap:
        d, (j, i) = heapq.heappop(heap)
        if (j, i) == t: break
        if d > best[j, i]: continue
        for dj in (-1, 0, 1):
            for di in (-1, 0, 1):
                u, v = j + dj, i + di
                if (dj or di) and 0 <= u < h and 0 <= v < w: nd_ = d + cost[u, v] * math.hypot(dj, di)
                else: continue
                if nd_ < best[u, v]: best[u, v] = nd_; frm[u, v] = (j, i); heapq.heappush(heap, (nd_, (u, v)))
    p = [t]
    while p[-1] != s: p.append(frm[p[-1]])
    p = np.array(p[::-1], 'f')[::3]; p = nd.gaussian_filter1d(p, 1.2, axis=0, mode='nearest'); return np.c_[p[:, 1] / k + q.x0, p[:, 0] / k + q.z0]
GORGE = [(1.5, gorge((35.585, 32.645), (36.08, 32.72))), (1.25, gorge((35.56, 32.10), (35.98, 32.19))), (1.7, gorge((35.58, 31.465), (35.93, 31.43))), (1.3, gorge((35.50, 31.03), (35.84, 30.95))), (.9, gorge((35.60, 31.72), (35.82, 31.72))), (1.0, gorge((35.57, 32.43), (35.85, 32.45)))]
say('gorges', [len(l) for _, l in GORGE])

BED = [-2.6, -1.6, 0, .6, 2, 5], [-.9, .02, .07, .20, .62, 1.1]  # from the sea floor over the beach to level ground
def height(X, Z, pads=()):
    """how high the ground is drawn, for any places"""
    E = dem(X, Z); q = lambda a: C.get(a, X, Z); d, s, m = q(db), q(ds), q(mid); fo = q(fold); hf = (fo - m) + (E - fo) * .62; rocky = np.minimum(1, np.abs(hf) / 90 + .15)
    far = step(1.2, 9, d) * step(.6, 5, s); hf = np.where(hf < 0, hf * .0052, hf * .0060) * (1 + .35 * step(40, 90, d)) * (1 - .38 * q(north) * step(40, 22, d))
    rid = 1 - 2 * np.abs(noise(X, Z, 2.6, 71, 5) - .5) * 2; y = q(LF) + (hf + (rid - .45) * .42 * rocky) * far
    for w, L in GORGE: k = near(L, X, Z, 5); y = y - w * np.exp(-(k / .95) ** 1.5) * step(2.5, 8, d) * np.minimum(1, y.clip(0) / 2.5)
    y = np.where(y < .25, .25 * np.exp((y - .25).clip(-9, 0) / .25 * .6), y) - .25 * np.exp(-.6)  # valley floors are level, not pits
    y = y.clip(0) * step(.4, 4, s) + .035 * (noise(X, Z, 3, 72) - .5) * far
    for x, z, r in pads: k = step(r, r * 2.1, np.hypot(X - x, Z - z)); h0 = pads[(x, z, r)]; y = y * k + h0 * (1 - k)
    bed = np.interp(s, *BED); return (bed + y).astype('f')

# ---------- places to live ----------
V = [(35.76, 32.33), (35.86, 32.52), (35.92, 32.03), (35.74, 31.98), (36.10, 32.66), (36.24, 32.88), (35.97, 32.86), (36.0, 31.83), (35.80, 31.70), (35.72, 31.24), (35.78, 31.55), (35.30, 33.33), (35.43, 33.58), (35.72, 33.24), (36.02, 33.42), (35.62, 30.72), (33.86, 31.13), (35.69, 32.62), (36.35, 32.55), (33.62, 31.06)]
TENT = [(35.33, 30.55), (34.62, 30.42), (36.12, 31.38), (36.45, 32.18), (33.88, 30.72), (35.98, 30.9), (34.15, 30.95)]
def settle(lon, lat, r):
    x, z = at(lon, lat); dz, dx = np.mgrid[-4:4.1:.5, -4:4.1:.5]; X, Z = (x + dx).astype('f'), (z + dz).astype('f'); y = height(X, Z); rough = nd.maximum_filter(y, 5) - nd.minimum_filter(y, 5) + .05 * np.hypot(dx, dz) + 9 * (C.get(db, X, Z) < 5.5) + 9 * (C.get(ds, X, Z) < 2.2)
    for w, L in GORGE: rough += 3 * (near(L, X, Z, 5) < 1.2)
    j = np.unravel_index(rough.argmin(), rough.shape); c = np.s_[max(0, j[0] - 2):j[0] + 3, max(0, j[1] - 2):j[1] + 3]; return (round(float(X[j]), 2), round(float(Z[j]), 2), r), float((y - np.interp(C.get(ds, X, Z), *BED))[c].mean())
towns = [settle(*p, 1.5) for p in V]; camps = [settle(*p, 1.2) for p in TENT]; PADS = {k: h for k, h in towns + camps}

# ---------- the mesh: triangles halve where the land needs it, most of all beside the board ----------
M = 1024; zz, xx = np.mgrid[0:M + 1, 0:M + 1].astype('f') * (S / M); xx += SX; zz += SZ
Y = height(xx, zz, PADS); say('heights', Y.min(), Y.max()); cg = lambda a: C.get(a, xx, zz); d0, s0 = cg(db), cg(ds); in0 = cg(deep); other = cg(nd.distance_transform_edt(play | wet) / 2); hole = (in0 > 1.7) | (s0 < -2.4) | (other > 1.9)  # along the board's own shores there is nothing of ours
edge = np.minimum(np.minimum(xx - SX, SX + S - xx), np.minimum(zz - SZ, SZ + S - zz)); Y = np.where(s0 > 2, 1.1 + (Y - 1.1) * step(0, 26, edge), Y)
weight = 1 / np.interp(d0, [0, 6, 20, 40, 90, 200, 400], [.055, .07, .10, .17, .36, .75, 1.3]) * (1 + 2 * step(2, .8, np.abs(s0)) * step(120, 50, d0)); err = np.zeros_like(Y); s = 1
def level(kind, s):
    if kind == 'D': j, i = np.mgrid[s:M:2 * s, s:M:2 * s]; m = (((i - s) + (j - s)) // (2 * s)) % 2 == 0; sg = np.where(m, 1, -1); return j, i, j - s, i - s * sg, j + s, i + s * sg
    a = np.mgrid[0:M + 1:2 * s, s:M:2 * s]; c = np.mgrid[s:M:2 * s, 0:M + 1:2 * s]; j, i = [np.r_[a[q].ravel(), c[q].ravel()] for q in (0, 1)]; n = a[0].size; h = np.r_[np.ones(n, int), np.zeros(c[0].size, int)]; return j, i, j - s * (1 - h), i - s * h, j + s * (1 - h), i + s * h
def up(j, i, lst):
    o = np.zeros(j.shape, 'f')
    for dj, di in lst: u, v = j + dj, i + di; ok = (u >= 0) & (v >= 0) & (u <= M) & (v <= M); o = np.maximum(o, np.where(ok, err[u.clip(0, M), v.clip(0, M)], 0))
    return o
while s < M:
    for kind in (('A', 'D') if s > 0 else ()):
        j, i, aj, ai, cj, ci = level(kind, s); e = np.abs(Y[j, i] - (Y[aj, ai] + Y[cj, ci]) / 2) * weight[j, i]; h = hole[j, i]; e = np.where(h & hole[aj, ai] & hole[cj, ci], 0, e); e = np.maximum(e, np.where((h != hole[aj, ai]) | (h != hole[cj, ci]), 2. * (s > 1), 0))
        kids = [(0, s), (0, -s), (s, 0), (-s, 0)] if kind == 'D' else [(s // 2 * a, s // 2 * c) for a in (-1, 1) for c in (-1, 1)] if s > 1 else []
        err[j, i] = np.maximum(e, up(j, i, kids))
    s *= 2
def build(t):
    bits, order, seen, out = [], [], {}, []
    def vert(x, y):
        k = y * (M + 1) + x
        if k not in seen: seen[k] = len(order); order.append(k)
        return seen[k]
    for c in ((0, 0), (M, M), (M, 0), (0, M)): vert(*c)
    st = [(M, M, 0, 0, 0, M), (0, 0, M, M, M, 0)]
    while st:
        ax, ay, bx, by, cx, cy = st.pop(); mx, my = (ax + bx) // 2, (ay + by) // 2
        if abs(ax - cx) + abs(ay - cy) > 1:
            if err[my, mx] > t: bits.append(1); vert(mx, my); st += [(bx, by, cx, cy, mx, my), (cx, cy, ax, ay, mx, my)]; continue
            bits.append(0)
        out.append((vert(ax, ay), vert(bx, by), vert(cx, cy)))
    return bits, np.array(order), np.array(out)
t = 1.; T0 = 42000
for _ in range(7):
    bits, order, tri = build(t); hv = hole.ravel()[order]; seen = (~hv[tri]).any(1).sum(); say('mesh', round(t, 3), 'triangles', seen, 'corners', len(order))
    if abs(seen - T0) < 1500: break
    t *= (seen / T0) ** 1.1
code = np.round((Y.ravel()[order].clip(-1, 30) + 1) * 1000).astype('u2') | (hv.astype('u2') << 15); pack = np.packbits(np.array(bits, 'u1'), bitorder='little')
open(f'{OUT}/beyond.bin', 'wb').write(np.array([0x49535242, M, len(order), len(bits)], '<u4').tobytes() + code.astype('<u2').tobytes() + pack.tobytes())
# the ground as the mesh really lies, so that nothing floats over it
split = np.zeros(Y.shape, bool); split.ravel()[order] = True; YM = Y.copy(); s = M // 2
while s >= 1:
    for kind in 'DA': j, i, aj, ai, cj, ci = level(kind, s); YM[j, i] = np.where(split[j, i], Y[j, i], (YM[aj, ai] + YM[cj, ci]) / 2)
    s //= 2
ym = lambda X, Z: nd.map_coordinates(YM, [(np.asarray(Z, 'f') - SZ) * M / S, (np.asarray(X, 'f') - SX) * M / S], order=1)

# ---------- paint ----------
def fields(X, Z, seed, cols, lot=2.3):
    """long strips of sown and fallow ground"""
    w = noise(X, Z, 9, seed, 2); a = .5 + .9 * (np.floor(noise(X, Z, 34, seed + 1, 1) * 6) / 6 - .5); x, z = X + (w - .5) * 2, Z + (w - .5) * 2; u, v = x * np.cos(a) + z * np.sin(a), -x * np.sin(a) + z * np.cos(a); B = np.floor(v / lot).astype(int); q = np.random.default_rng(seed).random(4001)
    uu = u / (.7 + .6 * q[(B * 7) % 997]) + q[(B * 13) % 997] * 9; I = np.floor(uu).astype(int); pick = q[(I * 31 + B * 57) % 3989]; rim = np.maximum(step(.86, .97, np.abs(uu - I - .5) * 2), step(.93, .985, np.abs(v / lot - B - .5) * 2)); c = np.array([lin(h) for h in cols])[(pick * len(cols)).astype(int)]; return c * (1 - .35 * rim[..., None]) + lin('#d8cf9c') * .35 * rim[..., None]
TREES = []
def colour(g, fine):
    X, Z, k = g.X, g.Z, g.k; c, F = paint(X, Z, False); E, rain, slope = F['E'], F['rain'], F['slope']; lon, lat = X / A[2] + A[0], A[1] - Z / A[3]; c /= 1 + step(172, 184, Z + (noise(X, Z, 6, 1) - .5) * 8)[..., None] * np.array([.03, -.055, .20]); d, s = C.get(db, X, Z), C.get(ds, X, Z); y = height(X, Z, PADS); gz, gx = np.gradient(y, 1 / k); sl = np.hypot(gx, gz); n1, n2, n3 = noise(X, Z, 5, 101), noise(X, Z, 1.2, 102), noise(X, Z, .35, 103, 3)
    def mx(h, a): a = a.clip(0, 1)[..., None]; c[:] = c * (1 - a) + (lin(h) if isinstance(h, str) else h) * a
    # the wet uplands east of the river, the corn plains of Bashan, then steppe, black lava and desert
    up_ = step(35.56, 35.66, lon) * step(36.55, 36.0, lon + (n1 - .5) * .3) * step(31.15, 31.7, lat + (n1 - .5) * .2) * step(33.6, 33.1, lat); mx('#a8bd68', up_ * .6); mx('#82a350', up_ * step(.35, .7, n2) * step(31.7, 32.2, lat) * .7); mx('#c9b878', up_ * step(.55, .75, n1) * .35)
    steppe = step(35.95, 36.5, lon + (n1 - .5) * .35) * (1 - step(33.2, 34.4, lat) * .5); mx('#d3ab79', steppe * .85); mx('#e3c296', steppe * step(.45, .7, n2) * .55); mx('#b98a60', steppe * step(.52, .74, n1) * .4)
    lava = np.exp(-(((lon - 37.2) / .62) ** 2 + ((lat - 32.45) / .62) ** 2) ** 1.4) * step(.35, .62, n1 * .6 + n2 * .4); mx('#5d5148', lava * .8); golan = np.exp(-(((lon - 35.82) / .17) ** 2 + ((lat - 33.0) / .3) ** 2)); mx('#8f9a55', golan * .45); mx('#6a6450', golan * step(.52, .68, noise(X, Z, .8, 104)) * .7)
    west_ = 35.06 + (lat - 29.5) * .225 + (n1 - .5) * .07; edom = step(0, .09, lon - west_) * step(36.15, 35.7, lon + (n1 - .5) * .3) * step(31.05, 30.75, lat + (n2 - .5) * .15); red = edom * step(.12, .6, sl); mx('#b06a48', edom * .45); mx('#9a4f3b', red * .6); mx('#d59a68', edom * step(.5, .7, n2) * .5); mx('#7a4a44', red * step(.56, .7, n3) * .5)
    moab = step(35.52, 35.58, lon) * step(35.85, 35.68, lon) * step(31.0, 31.1, lat) * step(31.95, 31.8, lat); mx('#c4906c', moab * step(5.5, 2.2, y) * step(.2, .7, sl) * .6); mx('#c9a679', moab * step(.5, .7, n2) * .4)
    dune = step(34.3, 33.9, lon + (n1 - .5) * .4) * step(31.15, 30.9, lat + (lon - 34) * .1 + (n1 - .5) * .15) * step(29.9, 30.3, lat); rip = np.sin(X * 1.9 + Z * 2.3 + n1 * 30 + n2 * 2); mx('#e4c48c', dune * .8); br = dune * step(.35, .6, noise(X, Z, 8, 106)); mx('#f3dcae', br * step(.1, .8, rip) * .3); mx('#c79f67', br * step(-.3, -.9, rip) * .25)
    strip = ((s > 0) & (s < 30)) * step(3.2, 1.2, s) * (lon < 35.35); mx('#ecd9ab', strip * .85)
    # sown land: where the ground is level and the rain enough
    sown = step(.30, .10, sl) * step(.42, .56, noise(X, Z, 7, 105, 2)) * step(2.5, 5, s); bashan = np.exp(-(((lon - 36.18) / .3) ** 2 + ((lat - 32.78) / .36) ** 2)); valley = step(35.55, 35.57, lon) * step(35.68, 35.62, lon) * step(31.8, 31.9, lat) * step(32.75, 32.6, lat); phil = step(34.2, 34.35, lon) * (lon < 34.9) * step(31.1, 31.25, lat) * step(31.6, 31.4, lat); syr = step(35.3, 35.4, lon) * (s < 7) * (lat > 33.1); beqa = np.exp(-(((lon - 36.02 - (lat - 33.9) * .65) / .1) ** 2)) * step(33.5, 33.7, lat) * step(34.8, 34.4, lat); ghuta = np.exp(-(((lon - 36.35) / .2) ** 2 + ((lat - 33.5) / .13) ** 2))
    mx('#7f9a4c', ghuta * .85); mx('#56783a', ghuta * step(.5, .7, n3) * .5); a = sown * np.maximum.reduce([bashan, valley * .95, phil * .7, syr, beqa, ghuta * .8, up_ * .55]); f = fields(X, Z, 9, ['#9fb058', '#b9bf68', '#87a04c', '#96593e', '#a9714c', '#d0bd66', '#bcc574', '#c9b56c']); mx(f, a.clip(0, 1) * .8)
    # woods, seen as dark nap on the hills
    wood = step(.46, .60, noise(X, Z, 3.4, 110, 4) + .10 * step(.1, .5, sl)) * np.maximum.reduce([up_ * step(31.85, 32.05, lat) * step(32.75, 32.6, lat) * step(36.05, 35.9, lon), .9 * step(33.0, 33.25, lat) * step(1950, 1500, E) * step(36.5, 36.1, lon - (lat - 33.5) * .6) * step(150, 400, E), golan * .5]); nap = noise(X, Z, .55, 111, 3); mx('#66793f', wood * .6); mx('#42582e', wood * step(.42, .62, nap) * .75)
    # bare rock where it is steep: pale limestone, in beds
    rock = step(.55, 1.15, sl + (n2 - .5) * .5) * (1 - edom) * (1 - .6 * moab); mx('#cdbb92', rock * .5); mx('#8f7a56', rock * step(.5, .72, noise(X, Z, .9, 112)) * .5)
    bush = step(.60, .72, noise(X, Z, .42, 130, 2)) * step(.40, .55, noise(X, Z, 3, 131, 3)) * step(1.5, 3, s); mx('#56703a', bush * step(.22, .4, rain + up_ * .3) * (1 - wood) * .6); mx('#8d7350', bush * step(.4, .22, rain + up_ * .3) * .45); chip = step(.63, .73, noise(X, Z, .5, 132, 3)) * step(.25, .7, sl) * (1 - edom); mx('#efe3c2', chip * .6)
    for w, L in GORGE: q = near(L, X, Z, 5); on = step(1.5, 4, d) * step(1, 9, np.hypot(X - L[-1, 0], Z - L[-1, 1])) * .8; mx('#6f9144', step(.75, .25, q + (n3 - .5) * .5) * .8 * on); mx('#48662f', step(.5, .15, q + (n3 - .5) * .6) * .5 * on); mx('#4c8f93', step(.17, .09, q) * .9 * on)
    jv = step(7.5, 4.5, d + (n1 - .5) * 2) * (Z > 50) * step(131, 124, Z) * (X > 100) * step(3.3, 2.1, y); mx('#e0cfa4', jv * .75); jor = jv * step(4.6, 1.6, d + (n2 - .5) * 2.4); mx('#a3bd62', jor * .95); mx('#7fa34c', jor * step(.42, .62, n2 * .5 + n3 * .5) * .8)
    for (x, z, r), h in towns: q = np.hypot(X - x, Z - z) + (n2 - .5) * 1.3; mx('#cfb58a', step(2.3, 1.2, q) * .8)
    for (x, z, r), h in camps: q = np.hypot(X - x, Z - z) + (n2 - .5) * 1.1; mx('#c9a877', step(1.9, .9, q) * .6)
    salt = (X > 84) & (Z > 118) & (Z < 200); mx('#f4efe4', step(2.3 + (n2 - .5) * 2.2, .5, s) * salt * .9); mx('#f3e6c4', step(2.4, .8, s + (n2 - .5) * 1.2) * (~salt) * .9); mx('#cdb184', step(.45, .05, s) * .6)
    bx = lambda a, r: nd.uniform_filter(a, max(3, int(r * k) | 1)); ao = y - bx(bx(y, 1.6), 1.6); ao2 = y - bx(bx(y, 5), 5); hol = (1 + (ao * .55).clip(-.34, .16)) * (1 + (ao2 * .10).clip(-.22, .10)); c[:] = c * (1 + .5 * (hol - 1))[..., None] * (.92 + .16 * n2 * (.6 + .8 * n3))[..., None]
    c = rich(c); bch = step(2.3, .6, s + (n2 - .5) * 1.4)[..., None]; c = np.where(salt[..., None], c * (1 - bch * .75) + np.array([196, 190, 176.]) * bch * .75, c * (1 - bch * .8) + np.array([222, 196, 148.]) * (1 - .22 * step(.4, .05, s))[..., None] * bch * .8)
    # snow on Hermon and Lebanon
    sn = step(1750, 2150, E + (n2 - .5) * 420 + (n3 - .5) * 260 + gz * -90) * (lat > 33.15); rk = step(1.7, 2.6, sl + (n3 - .5) * 1.2); c[:] = c * (1 - (sn * (1 - .55 * rk))[..., None]) + np.array([188, 197, 210.]) * (sn * (1 - .55 * rk))[..., None]
    if fine:  # what stands on the ground darkens the ground at its foot, and the board's own paint runs on past its edge
        gd = np.asarray(Image.open(f'{OUT}/ground.webp').convert('RGB').resize((W * 8, H * 8), Image.LANCZOS)).astype('f'); z0, x0 = int(-g.z0 * k), int(-g.x0 * k); big = nd.zoom(nd.uniform_filter(gd, (25, 25, 1))[::8, ::8], (8, 8, 1), order=1)
        full = np.zeros_like(c); wt = np.zeros(c.shape[:2], 'f'); full[z0:z0 + H * 8, x0:x0 + W * 8] = gd; rim = np.minimum(np.minimum(X, W - X), np.minimum(Z, H - Z)); wt = step(0, 3, rim) * step(6.5 - 5.4 * jor, .8 - .8 * jor, d + (n2 - .5) * 3 * (1 - .8 * jor)); c = c * (1 - wt[..., None]) + full * wt[..., None]
        i = nd.distance_transform_edt(d > 1.5, return_distances=False, return_indices=True); sm = np.zeros_like(c); sm[z0:z0 + H * 8, x0:x0 + W * 8] = big[:H * 8, :W * 8]; e = np.stack([nd.uniform_filter(sm[i[0].clip(z0, z0 + H * 8 - 1), i[1].clip(x0, x0 + W * 8 - 1)][..., q], 17) for q in range(3)], -1); wt = .6 * step(8, 1, d) * (1 - wt) * (1 - jor) * step(0, 1.5, s); lum = lambda a: a.mean(-1, keepdims=True) + 1; c = c * (1 - wt[..., None]) + e * (.5 + .5 * lum(c) / lum(nd.uniform_filter(c, (17, 17, 1)))) * wt[..., None]
        for x, z, r in TREES:
            dark = .42 if r > .36 else .26; m = np.s_[int((z - g.z0 - r * 2) * k):int((z - g.z0 + r * 2) * k) + 1, int((x - g.x0 - r * 2) * k):int((x - g.x0 + r * 2) * k) + 1]
            if m[0].start < 0 or m[1].start < 0 or not c[m].size: continue
            c[m] *= (1 - dark * step(r * 1.25, r * .3, np.hypot(X[m] - x + r * .3, Z[m] - z + r * .1)))[..., None]
    fl = .4 + .6 * step(1, 5, s); gx, gz = gx * fl, gz * fl; l = np.sqrt(1 + gx ** 2 + gz ** 2); cv = (128 + 220 * (hol - 1)).clip(0, 255); return c.clip(0, 255), np.dstack([127.5 - 127.5 * gx / l, 127.5 - 127.5 * gz / l, cv])

# ---------- woods, groves and desert trees ----------
lonlat = lambda x, z: (x / A[2] + A[0], A[1] - z / A[3]); LIFE = {k: [] for k in ('oak', 'oakfar', 'acacia', 'cypress', 'olive', 'palm', 'tamarisk')}; taken = {}
def plantable(x, z, gap):
    p = np.array([[x]], 'f'), np.array([[z]], 'f'); d, s = float(C.get(db, *p)[0, 0]), float(C.get(ds, *p)[0, 0])
    if d < 1.15 or s < 1.5: return None
    for (a, c, r) in PADS:
        if math.hypot(x - a, z - c) < r * .95: return None
    for dj in (-1, 0, 1):
        for di in (-1, 0, 1):
            for a, c in taken.get((int(x // 2) + di, int(z // 2) + dj), ()):
                if math.hypot(x - a, z - c) < gap: return None
    return d, s
def strew(kind, n, box, want, gap=.7, size=(.8, 1.2)):
    got = 0; (x0, z1), (x1, z0) = at(box[0], box[2]), at(box[1], box[3])
    for _ in range(n * 60):
        if got >= n: return
        x, z = rng.uniform(x0, x1), rng.uniform(z0, z1); q = plantable(x, z, gap)
        if not q: continue
        y0 = ym([x, x + .4, x, x - .4, x], [z, z, z + .4, z, z - .4]); steep = float(np.ptp(y0))
        if steep > .85 or rng.random() > want(x, z, q[0], float(y0[0]), steep): continue
        LIFE[kind + 'far' if kind == 'oak' and q[0] > 15 else kind].append([round(x, 2), round(z, 2), round(float(y0.min()), 2), round(float(rng.uniform(*size) * np.interp(q[0], [0, 12, 60], [1, .9, .72])), 2)]); taken.setdefault((int(x // 2), int(z // 2)), []).append((x, z)); got += 1
    say('  only', got, 'of', n, kind)
clump = lambda x, z, s=3.4, seed=110: float(step(.44, .58, noise(np.array([[x]], 'f'), np.array([[z]], 'f'), s, seed, 4)[0, 0])); fade = lambda d, a=6, c=60: float(np.interp(d, [a, c], [1, .12]))
strew('oak', 330, (35.58, 36.05, 31.9, 32.68), lambda x, z, d, y, s: clump(x, z) * fade(d)); strew('oak', 70, (35.6, 36.0, 32.7, 33.25), lambda x, z, d, y, s: clump(x, z) * .6)
strew('oak', 90, (35.2, 36.0, 33.05, 33.8), lambda x, z, d, y, s: clump(x, z) * fade(d, 8, 70) * (y < 9)); strew('cypress', 150, (35.35, 36.15, 33.2, 34.0), lambda x, z, d, y, s: clump(x, z, 4, 120) * fade(d, 10, 90) * (2.5 < y < 11), .6)
strew('palm', 75, (35.56, 35.66, 31.72, 32.62), lambda x, z, d, y, s: clump(x, z, 2.2, 121) * (y < 1.7), .7, (.85, 1.15)); strew('palm', 16, (35.5, 35.66, 31.2, 31.75), lambda x, z, d, y, s: (y < 1.8) * .7); strew('palm', 26, (33.7, 34.3, 31.0, 31.33), lambda x, z, d, y, s: clump(x, z, 2.5, 122), .7)
strew('tamarisk', 120, (35.555, 35.64, 31.75, 32.68), lambda x, z, d, y, s: (y < 1.6) * clump(x, z, 1.8, 123), .45, (.9, 1.5)); strew('tamarisk', 70, (34.9, 35.5, 30.2, 31.0), lambda x, z, d, y, s: clump(x, z, 2.4, 124) * fade(d, 5, 50), .5, (.8, 1.3)); strew('tamarisk', 60, (33.7, 34.9, 30.3, 31.1), lambda x, z, d, y, s: clump(x, z, 2.4, 125) * fade(d, 5, 50), .5, (.7, 1.1))
strew('acacia', 75, (35.1, 35.48, 30.1, 31.0), lambda x, z, d, y, s: (y < 2.2) * fade(d, 6, 60), 1.2); strew('acacia', 30, (34.3, 35.1, 30.2, 30.75), lambda x, z, d, y, s: (s < .3) * fade(d, 5, 40), 1.3)
houses, tents = [], []
for (x, z, r), h in towns:
    n = int(rng.integers(4, 8)); ring = []
    for t in range(200):
        if len(ring) >= n: break
        a, q = rng.uniform(0, 6.28), r * .95 * rng.uniform(0, 1.05) ** .7; p = (x + math.cos(a) * q, z + math.sin(a) * q * .8)
        if all(math.hypot(p[0] - u[0], p[1] - u[1]) > .66 for u in ring): ring.append(p)
    for p in ring: houses.append([round(p[0], 2), round(p[1], 2), round(float(ym([p[0]], [p[1]])[0]), 2), round(float(rng.uniform(.68, .92)), 2), round(float(rng.integers(4) * 1.5708 + rng.normal(0, .25)), 2)])
    lo_, la_ = lonlat(x, z)
    if la_ > 31.3: strew('olive', 9, (lo_ - .055, lo_ + .055, la_ - .045, la_ + .045), lambda x, z, d, y, s: s < .5, .7, (.8, 1.05))
for (x, z, r), h in camps:
    for a in range(3): t = a * 2.1 + x; p = (x + math.cos(t) * 1.15, z + math.sin(t) * .95); tents.append([round(p[0], 2), round(p[1], 2), round(float(ym([p[0]], [p[1]])[0]), 2), round(float(rng.uniform(.62, .8)), 2), round(.3 + x % 1 + a * .25, 2)])
TREES = [(x, z, {'palm': .34, 'tamarisk': .26, 'cypress': .26}.get(k, .42) * s * 1.25) for k, l in LIFE.items() for x, z, _, s in l] + [(x, z, .62 * s) for x, z, _, s, _ in houses] + [(x, z, .42) for x, z, *_ in tents]
json.dump({**LIFE, 'house': houses, 'tent': tents}, open(f'{OUT}/beyond-life.json', 'w'), separators=(',', ':')); say({k: len(v) for k, v in LIFE.items()}, 'houses', len(houses), 'tents', len(tents))
if 'shape' in sys.argv: sys.exit()

# ---------- one picture for all of it: eight dots to a cell round the board, three far off. beyond.js knows the same bends ----------
BX, BZ = [(-160, 3), (-12, 8), (166, 3), (352, 0)], [(-140, 3), (-34, 8), (262, 3), (372, 0)]
def bend(B): x = np.concatenate([a + (np.arange((c - a) * k) + .5) / k for (a, k), (c, _) in zip(B, B[1:])]); return x.astype('f')
px, pz = bend(BX), bend(BZ); XX, ZZ = np.meshgrid(px, pz); say('picture', XX.shape)
fc, fl = colour(FG, False); say('far painted'); nc, nl = colour(NG, True); say('near painted')
mixn = step(0, 8, np.minimum(np.minimum(XX - NG.x0, NG.x0 + 212 - XX), np.minimum(ZZ - NG.z0, NG.z0 + 318 - ZZ)))[..., None]; out = []
for f, n in ((fc, nc), (fl, nl)): out.append(np.dstack([FG.get(f[..., q].astype('f'), XX, ZZ) for q in range(3)]) * (1 - mixn) + np.dstack([NG.get(n[..., q].astype('f'), XX, ZZ) for q in range(3)]) * mixn)
dd, sd, ind = [C.get(a, XX, ZZ) for a in (db, ds, deep)]; blank = ((ind > 2.6) | (sd < -3))[..., None]; col, lie = np.where(blank, np.array([92, 80, 52.]), out[0]), np.where(blank, np.array([127.5, 127.5, 128]), out[1])
shore = 255 * (.65 + .35 * np.minimum(sd / 1.5, .9 - ind).clip(-1, 1))  # the alpha is how near the water is, and how far in under the board: beyond.js cuts along .65
Image.fromarray(np.dstack([col, shore]).astype('u1')).save(f'{OUT}/beyond.webp', quality=86, method=6, exact=True); im = Image.fromarray(lie.clip(0, 255).astype('u1')); im = im.resize((im.width * 3 // 4, im.height * 3 // 4), Image.LANCZOS); im.save(f'{OUT}/beyond-lie.webp', quality=88, method=6)

# ---------- the water: what terrain.py laid, with the shelf following this coast and fading out at the sheet's edge ----------
X0, X1, Z0, Z1, k = -90, 230, -75, 305, 5; Q = Grid(X0, Z0, X1 - X0, Z1 - Z0, k); X, Z = Q.X, Q.Z; d = -C.get(ds, X, Z); n1, n2 = noise(X, Z, 5, 60), noise(X, Z, 1.1, 61); SS = np.zeros(X.shape + (4,), 'f'); west = X < 92 - (Z - 30) * .2; dead = (~west) & (Z > 118) & (Z < 200); kin = (~west) & (Z <= 118); west = ~(dead | kin)
def sea(c, a, m=1): a = (a * m).clip(0, 1); t = SS[..., 3] * (1 - a) + a; SS[..., :3] = (SS[..., :3] * (SS[..., 3] * (1 - a))[..., None] + lin(c) * a[..., None]) / np.maximum(t, 1e-4)[..., None]; SS[..., 3] = t
j = d + (n1 - .5) * 3; sea('#1d6f92', step(10, 4, j) * .6, west); sea('#38a6ae', step(4.6, 1.4, j) * .72, west); sea('#9adbcb', step(1.5, .2, d) * .6, west)
sea('#3fa3ad', .9 * np.ones_like(d), dead); sea('#7fd0c8', step(5, 1.5, j) * .85, dead); sea('#bfe9dd', step(2.0, .5, d + (n2 - .5)) * .85, dead); sea('#f8f6f0', step(.75, .25, d + (n2 - .5) * .9) * .95, dead); sea('#eef4ee', step(.66, .74, n2) * step(5, 2.5, d) * .8, dead)
sea('#1f6fa0', .8 * np.ones_like(d), kin); sea('#4fb3b5', step(1.3, .3, d) * .7, kin); wave = noise(X, Z, 2.2, 140, 3); sea('#f4f7f0', step(.42, .12, np.abs(d - .1 - .25 * wave)) * step(.38, .6, wave) * .8 + step(.3, .1, np.abs(d - 1.3 - .7 * wave)) * step(.5, .7, wave) * .45, west & ~((X > 20) & (X < 84) & (Z > 2) & (Z < 168))); SS[..., 3] *= (d > -1.2) * step(0, 22, np.minimum(np.minimum(X - X0, X1 - X), np.minimum(Z - Z0, Z1 - Z)) - .3); Image.fromarray(np.dstack([SS[..., :3], SS[..., 3] * 255]).clip(0, 255).astype('u1')).save(f'{OUT}/beyond-sea.webp', quality=82, method=5, exact=True)

# ---------- rock for steep ground, a square that repeats: beds and cracks ----------
n = 512; r = np.random.default_rng(3); blur = lambda a, s: nd.gaussian_filter(a, s, mode='wrap'); u = lambda a: (a - a.mean()) / a.std(); w = r.standard_normal((n, n)).astype('f'); beds = u(blur(w, (3.5, 60))) * .8 + u(blur(r.standard_normal((n, n)), (1.6, 26))) * .55; warp = u(blur(r.standard_normal((n, n)), 34)) * 9; gy, gx = np.mgrid[0:n, 0:n]; beds = nd.map_coordinates(beds, [gy + warp, gx], order=1, mode='grid-wrap')
crack = -np.exp(-np.abs(u(blur(r.standard_normal((n, n)), (22, 5)))) * 7) * 1.5; grit = u(blur(r.standard_normal((n, n)), 1.1)) * .35 + u(blur(r.standard_normal((n, n)), 5)) * .4; Image.fromarray((128 + 34 * u(beds + crack + grit)).clip(0, 255).astype('u1')).convert('RGB').save(f'{OUT}/beyond-grain.webp', quality=80, method=6)
for f in sorted(os.listdir(OUT)):
    if f.startswith('beyond'): say(f, os.path.getsize(f'{OUT}/{f}') // 1024, 'KB')
