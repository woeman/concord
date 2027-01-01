"""Shapes and paints the land of Israel and Judah from real heights. Needs numpy, scipy, pillow.
  python terrain.py <folder of height tiles> [fast]
Heights: Terrain Tiles on AWS (Mapzen's open mix of SRTM, GMTED and ETOPO1), 'terrarium' pictures named z_x_y.png, zoom 8 and 10.
The rises are drawn about seven times life and each land is brought down to its own edge, its town and its sights.
Writes ../land/: ground.webp (the board's paint), relief.bin (heights, two to a cell), beyond.webp and beyond.bin (the country around), sea.webp (shallows and salt), plants.json."""
import sys, os, json, math, base64, re
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); TILES = sys.argv[1]; FAST = 'fast' in sys.argv; OUT = f'{D}/../land'; os.makedirs(OUT, exist_ok=True)
b = json.load(open(f'{D}/board.json')); seats = json.load(open(f'{D}/seats.json')); raw = base64.b64decode(b['g']); W, H = b['W'], b['H']; P = b['provinces']; A = b['scale']; NAMES = [p['n'] for p in P]; ID = {n: i for i, n in enumerate(NAMES)}
G = np.concatenate([np.full(raw[i + 1], raw[i], 'u1') for i in range(0, len(raw), 2)]).reshape(H, W)
at = lambda lon, lat: ((lon - A[0]) * A[2], (A[1] - lat) * A[3])
lin = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'f')
clamp = lambda v, a=0., c=1.: np.clip(v, a, c)
def step(a, c, v): t = clamp((v - a) / (c - a)); return t * t * (3 - 2 * t)

# ---------- heights ----------
def dem(X, Z):
    """metres above the sea for places in cells"""
    lon, lat = X / A[2] + A[0], A[1] - Z / A[3]; out = None
    for z in (8, 10):
        n = 256 * 2 ** z; px = (lon + 180) / 360 * n - .5; r = np.radians(lat); py = (1 - np.log(np.tan(r) + 1 / np.cos(r)) / math.pi) / 2 * n - .5
        fs = [tuple(map(int, f[:-4].split('_'))) for f in os.listdir(TILES) if f.startswith(f'{z}_') and f.endswith('.png')]; x0, y0 = min(f[1] for f in fs), min(f[2] for f in fs); x1, y1 = max(f[1] for f in fs) + 1, max(f[2] for f in fs) + 1
        big = np.zeros(((y1 - y0) * 256, (x1 - x0) * 256), 'f')
        for _, x, y in fs: a = np.asarray(Image.open(f'{TILES}/{z}_{x}_{y}.png').convert('RGB'), 'f'); big[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
        v = nd.map_coordinates(big, [py - y0 * 256, px - x0 * 256], order=1, mode='nearest')
        if out is None: out = v
        else: ins = np.minimum(np.minimum(px - x0 * 256, x1 * 256 - px), np.minimum(py - y0 * 256, y1 * 256 - py)); k = step(4, 60, ins); out = out * (1 - k) + v * k
    return out

# ---------- noise ----------
def noise(X, Z, s, seed, oct=4):
    o = np.zeros(X.shape, 'f'); amp = 1; tot = 0
    for i in range(oct):
        r = np.random.default_rng(seed * 31 + i).random((256, 256)).astype('f'); k = 2 ** i / s; u, v = (X * k + 11.3 * i) % 256, (Z * k + 7.7 * i) % 256
        iu, iv = u.astype(int), v.astype(int); fu, fv = u - iu, v - iv; iu, iv = iu % 256, iv % 256; fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv); a, c = (iu + 1) % 256, (iv + 1) % 256
        o += amp * ((r[iv, iu] * (1 - fu) + r[iv, a] * fu) * (1 - fv) + (r[c, iu] * (1 - fu) + r[c, a] * fu) * fv); tot += amp; amp *= .5
    return o / tot

def curve(pts, n=14):
    """a smooth line through points"""
    p = np.array([pts[0]] + list(pts) + [pts[-1]], 'f'); o = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, q, c, d = p[i - 1:i + 3]; o.append(.5 * (2 * q + (c - a) * t + (2 * a - 5 * q + 4 * c - d) * t * t + (3 * q - a - 3 * c + d) * t ** 3))
    return np.array(o + [p[-2]])
def near(line, X, Z, far=9.):
    """how far from a line, in cells (only close to it)"""
    d = np.full(X.shape, 99., 'f'); x0, z0, k = X[0, 0], Z[0, 0], 1 / (X[0, 1] - X[0, 0])
    for (ax, az), (cx, cz) in zip(line, line[1:]):
        i0, i1 = int((min(ax, cx) - far - x0) * k), int((max(ax, cx) + far - x0) * k) + 1; j0, j1 = int((min(az, cz) - far - z0) * k), int((max(az, cz) + far - z0) * k) + 1; i0, j0 = max(0, i0), max(0, j0)
        if i1 <= i0 or j1 <= j0: continue
        x, z = X[j0:j1, i0:i1], Z[j0:j1, i0:i1]; dx, dz = cx - ax, cz - az; t = clamp(((x - ax) * dx + (z - az) * dz) / max(1e-6, dx * dx + dz * dz)); d[j0:j1, i0:i1] = np.minimum(d[j0:j1, i0:i1], np.hypot(x - ax - t * dx, z - az - t * dz))
    return d
def wander(line, a, seed):
    r = np.random.default_rng(seed); n = len(line); s = np.cumsum(np.r_[0, np.hypot(*np.diff(line, axis=0).T)]); w = a * (np.sin(s * .9 + seed) * .6 + np.sin(s * 2.1 + seed * 3) * .4); t = np.gradient(line, axis=0); t /= np.maximum(1e-6, np.hypot(*t.T))[:, None]; return line + np.c_[-t[:, 1], t[:, 0]] * (w * np.minimum(1, np.minimum(s, s[-1] - s) / 2))[:, None]

LL = lambda q: [at(*p) for p in q]
RIV = [(.34, wander(curve(LL([[35.61, 33.27], [35.625, 33.1], [35.62, 33.0], [35.615, 32.89]])), .35, 1)), (.44, wander(curve(LL([[35.575, 32.71], [35.56, 32.58], [35.55, 32.4], [35.545, 32.2], [35.54, 32.0], [35.535, 31.87], [35.53, 31.77]])), .62, 2)),
       (.28, wander(curve(LL([[35.33, 32.58], [35.22, 32.62], [35.13, 32.68], [35.07, 32.77], [35.03, 32.82]])), .4, 3)), (.30, wander(curve([(64.2, 98.6), (61, 97.4), (57, 98.4), (53.4, 98.6)]), .35, 4)), (.16, wander(curve(LL([[35.06, 31.77], [34.95, 31.76], [34.85, 31.82], [34.75, 31.87], [34.70, 31.93]])), .35, 5)),
       (.18, wander(curve(LL([[35.42, 32.56], [35.48, 32.5], [35.55, 32.49]])), .2, 6))]
WADI = [(.5, wander(curve(LL(q)), .7, 7 + i)) for i, q in enumerate([[[35.12, 31.2], [34.95, 31.22], [34.78, 31.22], [34.6, 31.26], [34.48, 31.36], [34.42, 31.45]], [[34.78, 30.8], [34.68, 30.95], [34.55, 31.08], [34.5, 31.26]], [[34.9, 30.86], [35.08, 30.88], [35.2, 30.93], [35.36, 30.98]]])]
ROAD = [wander(curve(q), .22, 20 + i) for i, q in enumerate([
    LL([[34.5, 31.52]]) + [(44.5, 141.5), (47, 133), (52, 120), (57.5, 113.8), (59.5, 103.2), (64.5, 91.2), (70, 78), (73.2, 71.4), (81.5, 69.6), (89.6, 63.4), (93.4, 53), (94.2, 47.8), (99.8, 36), (102.6, 31.5), (103, 20)],  # the coast road, through Megiddo to Hazor
    [(49.8, 173.2), (57.5, 172.4), (66, 158), (75.5, 144.8), (82.2, 129), (82.6, 119.6), (79.2, 104.8), (74.8, 95.2), (78.4, 81.8), (74.8, 71.8)],  # the ridge road
    [(83, 119), (88, 121.2), (93.4, 120), (97, 106), (101.5, 88), (99.2, 67.6)], [(50, 173), (46.2, 194), (40, 205)], [(50.6, 173), (62, 172.4), (77.6, 172.2), (76, 193.6)], [(69, 50), (74, 45), (78, 29), (86, 30.5), (93.6, 31.4)]])]

def land_masks(X, Z):
    """which land each point is in (0 none), with edges rounded the way the game rounds them"""
    ix, iz = np.clip(X.astype(int), 0, W - 1), np.clip(Z.astype(int), 0, H - 1); g = G[iz, ix].copy(); g[(X < 0) | (Z < 0) | (X >= W) | (Z >= H)] = 0; return g

# ---------- relief on the board ----------
U = 4; zz, xx = np.mgrid[0:H * U + 1, 0:W * U + 1].astype('f') / U
E = dem(xx, zz); lo = nd.gaussian_filter(nd.minimum_filter(E, int(13 * U)), 6 * U); rel = clamp(E - lo, 0, 2000)
fine = E - nd.gaussian_filter(E, 1.2 * U); sl = np.hypot(*np.gradient(nd.gaussian_filter(E, 2))) * U / 1450  # real slope
rough = noise(xx, zz, 2.1, 5) - .5; ridge = 1 - 2 * np.abs(noise(xx, zz, 3.2, 8, 5) - .5) * 2
y = rel * .0046 + fine * .0075; y += y.clip(0) ** .7 * (rough * 1.0 + (ridge - .5) * .8); y = np.where(y > 2.6, 2.6 + (y - 2.6) * .55, y)
g4 = np.zeros((H * U + 1, W * U + 1), 'u1'); g4[:-1, :-1] = np.kron(G, np.ones((U, U), 'u1'))
edge = np.zeros(g4.shape, 'f')
for i in range(len(P)): m = g4 == i + 1; z0, z1, x0, x1 = [f(a) for a in np.nonzero(m) for f in (min, max)]; s = np.s_[max(0, z0 - 2):z1 + 3, max(0, x0 - 2):x1 + 3]; q = np.pad(m[s], 1); edge[s] = np.maximum(edge[s], nd.distance_transform_edt(q)[1:-1, 1:-1] / U * m[s])
fall = step(.45, 3.0, edge); y = y * fall
WET = {'scale': 1}
CAL = {'Megiddo': .5, 'Jezreel': .28, 'Beth Shean': .4, 'Jericho': .7, 'Jordan Valley': .6, 'Plain of Acco': .4, 'Dor': .5, 'Lower Galilee': 1.1, 'Besor': .6}
for n, k in CAL.items(): y[g4 == ID[n] + 1] *= k
high = {'caves': 1.1, 'samaria': .9, 'masada': .1, 'avdat': .8, 'gibeon': .5, 'oakhamlet': .6, 'terraces': .6, 'negevfort': .5, 'ramatrahel': .5, 'gezer': .4}  # sights that stand on a rise
flat = np.ones(y.shape, 'f'); base = np.zeros(y.shape, 'f')
for i, p in enumerate(P):
    me = g4 == i + 1; r = np.hypot(xx - p['lx'] - .5, zz - p['ly'] - .5); k = step(2.7, 4.6, r); y = np.where(me, y * k, y)
    for s, x, z, R, _ in seats[p['n']]: r = np.hypot(xx - x, zz - z) / R; h = high.get(s, 0); k = step(.96, 1.5, r); y = np.where(me & (r < 1.5), y * k + h * (1 - k) * fall ** .5, y)
for w, L in RIV + WADI: d = near(L, xx, zz, 4); y *= step(w * .7, w * .7 + 1.7, d)
for L in ROAD: d = near(L, xx, zz, 3); y *= .25 + .75 * step(.25, 1.3, d)
for nx, nz, a, c in ((80.4, 130.9, 3.0, 1.0),): k = step(1.0, 1.6, np.hypot((xx - nx) / a, (zz - nz) / c)); y *= k  # level ground for the one name written on the land
for L in seats.values():  # nothing in front of a sight may stand between it and the viewer
    for s, x, z, R, _ in L: d = zz - z; side = step(R * 1.5, R * .9, np.abs(xx - x)); cap = high.get(s, 0) + .25 + .34 * (np.hypot(xx - x, zz - z) - R).clip(0); m = (d > 0) & (d < R + 9); y = np.where(m, y * (1 - side) + np.minimum(y, cap) * side, y)
y = nd.gaussian_filter(y, .45); y[(g4 == 0) | (g4 == 255)] = 0; y = y.clip(0, 10)
rel2 = np.round(y[::2, ::2] * 24).clip(0, 255).astype('u1'); rel2[(edge[::2, ::2] < .55)] = 0; rel2.tofile(f'{OUT}/relief.bin'); print('relief', rel2.shape, rel2.max() / 24, 'squares', int((rel2[:-1, :-1] > 0).sum()))

# ---------- paint ----------
TURF = {'almonds', 'figs', 'flock', 'sheepfold', 'aphek', 'besor', 'dan', 'jericho', 'samaria', 'oakhamlet', 'terraces'}  # sights whose own ground is grass
def paint(X, Z, board):
    """colour for every point, and the climate fields the plants use"""
    k = 1 / (X[0, 1] - X[0, 0]); g = land_masks(X, Z); E = dem(X, Z); lon, lat = X / A[2] + A[0], A[1] - Z / A[3]; n1, n2, n3 = noise(X, Z, 6, 1), noise(X, Z, 1.3, 2), noise(X, Z, .22, 3, 3)
    sm = lambda a, s: nd.gaussian_filter(a, s * k)
    gx, gz = np.gradient(sm(E, .12), 1 / k)[::-1]; slope = np.hypot(gx, gz) / 1450
    # rain: falls off to the south, and into the shadow of the hills to the east
    crest = 35.22 + (32.6 - lat) * -.0; shadow = step(.02, .2, lon - crest) * step(33.0, 32.3, lat + .2) * step(700, 100, E); rain = clamp(.5 + (lat - 31.62) * .62 + E * .00022) * (1 - .78 * shadow); rain = clamp(rain + (n1 - .5) * .26 - step(35.75, 36.3, lon) * .7)
    col = np.zeros(X.shape + (3,), 'f')
    def mix(c, a): nonlocal col; a = np.clip(a, 0, 1)[..., None]; col = col * (1 - a) + (lin(c) if isinstance(c, str) else c) * a
    col[:] = lin('#cda177'); mix('#dfbb8e', n2 * .8); mix('#b07a50', step(.5, .78, n1) * .55)             # dry loess
    mix('#c9ab74', step(.10, .32, rain)); mix('#b9b874', step(.30, .48, rain)); mix('#9fae63', step(.42, .62, rain)); mix('#87a056', step(.58, .85, rain) * .8)  # grass comes in with the rain
    mix('#c6cd84', step(.5, .8, n2) * step(.3, .5, rain) * .6); mix('#748f4c', step(.56, .8, noise(X, Z, 2.6, 12)) * step(.4, .7, rain) * .45)
    stone = step(.50, .68, noise(X, Z, .9, 13, 5) + (n1 - .5) * .5) * step(.28, .45, rain); mix('#e4d8b6', stone * step(.42, .58, n3) * .62); mix('#a9613f', step(.57, .74, noise(X, Z, 1.5, 14)) * step(.3, .5, rain) * .34)  # pale stone breaking through, red earth in the pockets
    chalk = np.exp(-(((lon - 35.36 - (31.6 - lat) * .05) / .085) ** 2)) * step(32.0, 31.85, lat) * step(31.0, 31.2, lat); mix('#dfcfac', chalk * (.62 + .5 * n2)); mix('#c9a67c', chalk * step(.45, .7, n1) * .55); mix('#f2e8d0', chalk * step(.6, .75, noise(X, Z, .7, 15)) * .5)
    desert = step(31.15, 30.95, lat) ; mix('#cfa06c', desert * .55); mix('#ead2a4', desert * step(.5, .72, n2) * .55); mix('#a5765a', desert * step(.56, .74, n1) * .5)  # sand, and dark flint plains
    cra = np.exp(-(((X - 84) / 6.5) ** 2 + ((Z - 187) / 3.0) ** 2) ** 1.5); mix('#b5614a', cra * .55); mix('#d99a4e', cra * step(.45, .6, n2) * .6); mix('#7d5668', cra * step(.6, .7, n2) * .5)  # coloured sands of the craters
    # bare rock on steep ground, and red earth between
    rock = step(.07, .21, slope + (n2 - .5) * .06); mix(np.where((rain > .3)[..., None], lin('#d9cfae'), lin('#dcbb8c')), rock * .55); mix('#9c5336', step(.56, .76, noise(X, Z, 1.9, 21)) * step(.3, .5, rain) * (1 - rock) * .34)
    bas = np.exp(-(((lon - 35.62) / .12) ** 2 + ((lat - 32.9) / .22) ** 2)); mix('#6b6a55', bas * step(.5, .68, n2) * .7)
    town = np.ones(X.shape, 'f'); field = np.zeros(X.shape, 'f')
    if board:
        H4 = nd.map_coordinates(y, [Z * U, X * U], order=1); hs = nd.gaussian_filter(H4, .12 * k); px, pz = np.gradient(hs, 1 / k)[::-1]; sb = np.hypot(px, pz)
        wob = (noise(X, Z, 1.6, 90) - .5) * 2.6
        for p in P: town = np.minimum(town, step(1.5, 3.1, np.hypot(X - p['lx'] - .5, Z - p['ly'] - .5) + wob))
        pad = np.ones(X.shape, 'f')
        for n, L in seats.items():
            for s, x, z, R, _ in L: pad = np.minimum(pad, step(.78, 1.16, (np.hypot(X - x, Z - z) + wob * .55) / R))
        worn = np.maximum(1 - pad, (1 - town) * .8); green = np.zeros(X.shape, 'f')
        for L in seats.values():
            for s, x, z, R, _ in L:
                if s in TURF: green = np.maximum(green, step(1.34, .9, (np.hypot(X - x, Z - z) + wob * .7) / R))
        worn = worn * (1 - green); mix('#93a95c', green * .85); mix('#aebb70', green * step(.5, .7, n2) * .5); mix('#d2b98a', worn * (.30 + .5 * n2)); mix('#b58f62', worn * step(.52, .7, noise(X, Z, .7, 91)) * .4)  # earth trodden bare round a town
        name = lambda *n: np.isin(g, [ID[q] + 1 for q in n])
        # fields: long strips in blocks that follow the lie of each valley
        ang = {'Megiddo': .55, 'Jezreel': .62, 'Beth Shean': .2, 'Plain of Acco': .1, 'Hazor': .08, 'Sharon': -.2, 'Yarkon': -.25, 'Joppa': -.35, 'Sorek': -.5, 'Ashkelon': -.6, 'Besor': -.8, 'Arad': .15, 'Jordan Valley': .05, 'Jericho': .0, 'Lachish': -.3, 'Beersheba': -.1, 'Dothan': .3, 'Lower Galilee': -.2, 'Dor': -.1, 'Gezer': -.4}
        C = {'wet': ['#79a544', '#9cbf55', '#5f8f3b', '#8a4a32', '#a0613f', '#d3bf5c', '#b6cc6a', '#74402c', '#88b24d', '#c9c36a'], 'dry': ['#c9a862', '#a9ad5e', '#b57f4d', '#dcc187', '#93a556', '#a06a48'], 'flax': ['#7f95c9', '#79a544', '#9cbf55', '#8b3f26', '#93a6d8', '#b6cc6a']}
        for n, a in ang.items():
            m = name(n); z0, z1, x0, x1 = [f(q) for q in np.nonzero(m) for f in (min, max)]; s = np.s_[z0:z1 + 1, x0:x1 + 1]; x, z = X[s] + (n1[s] - .5) * 1.6, Z[s] + (n1[s] - .5) * 1.2; ca, sa = math.cos(a), math.sin(a); u, v = x * ca + z * sa, -x * sa + z * ca
            B = np.floor(v / 2.7).astype(int); q = np.random.default_rng(ID[n] + 7).random((4000,)); uu = u / (.62 + .5 * q[(B * 7) % 997]) + q[(B * 13) % 997] * 9; I = np.floor(uu).astype(int); pick = q[(I * 31 + B * 57) % 3989]; fu, fv = np.abs(uu - I - .5) * 2, np.abs(v / 2.7 - B - .5) * 2
            c = C['dry'] if n in ('Besor', 'Arad', 'Beersheba', 'Jericho') else C['flax'] if n == 'Beth Shean' else C['wet']; cc = np.array([lin(q) for q in c])[(pick * len(c)).astype(int)]; cc = cc * (.93 + .14 * (np.sin(v * 21) > 0)[..., None] * (pick[..., None] > .45) + .1 * (n3[s][..., None] - .5))
            a2 = m[s] * town[s] * pad[s] * (1 - step(.17, .34, sb[s])) * step(.24, .36, noise(x, z, 5, 40 + ID[n], 2)) * step(.3, .9, nd.map_coordinates(edge, [Z[s] * U, X[s] * U], order=1)) * .93; field[s] = np.maximum(field[s], a2); col[s] = col[s] * (1 - a2[..., None]) + cc * a2[..., None]
            e = np.maximum(step(.84, .97, fu), step(.93, .985, fv)) * a2 * .55; col[s] = col[s] * (1 - e[..., None]) + lin('#d8cf9c') * e[..., None]
        # terraces: dry-stone walls along the slope, a line of light and a line of shade, red earth held behind
        hill = name('Upper Galilee', 'Lower Galilee', 'Carmel', 'Gilboa', 'Dothan', 'Samaria', 'Tirzah', 'Ephraim', 'Benjamin', 'Judah', 'Shephelah', 'Gezer', 'Lachish', 'Hazor', 'Sorek') * step(.16, .34, sb) * step(.34, .5, noise(X, Z, 3.4, 30, 2)) * town * pad
        t = (hs * 5.2 + (n2 - .5) * .35) % 1; mix('#9a5335', hill * step(.3, .45, t) * (1 - step(.5, .62, t)) * .42); mix('#7d9a48', hill * step(.55, .7, t) * .5); mix('#efe3c2', hill * (1 - step(.06, .13, np.abs(t - .09))) * .92); mix('#4d4a2c', hill * (1 - step(.05, .12, np.abs(t - .24))) * .62)
        n5 = noise(X, Z, .5, 97, 4); face = step(.42, .9, sb) * pad; mix('#cdbb92', face * step(.3, .6, n5) * .55); mix('#8d7650', face * step(.55, .75, 1 - n5) * .45); lap = hs - nd.gaussian_filter(hs, .5 * k); mix('#efe2bf', step(.02, .09, lap) * town * .45); mix('#6f6a40', step(.02, .09, -lap) * town * .32)
        # rock ledges and gullies of the white desert
        white = name('Judean Desert', 'En Gedi'); t = (hs * 3.1 + (n2 - .5) * .5) % 1; mix('#c9a67c', white * (1 - step(.1, .24, np.abs(t - .3))) * step(.1, .5, sb) * .55); mix('#fbf4e2', white * (1 - step(.08, .2, np.abs(t - .62))) * .6)
        zin = name('Zin', 'Negev', 'Arad') * step(.15, .5, sb); t = (hs * 3.4 + (n2 - .5) * .4) % 1; mix('#a9744c', zin * (1 - step(.1, .26, np.abs(t - .3))) * .6); mix('#f0d8aa', zin * (1 - step(.08, .2, np.abs(t - .66))) * .6)
        # dunes along the southern coast
        sea = nd.distance_transform_edt(~((g == 0) & (X < 88 - (Z - 30) * .2))) / k; dune = step(5.5, 1.5, sea) * name('Sharon', 'Yarkon', 'Joppa', 'Sorek', 'Ashkelon', 'Besor') * pad; rip = np.sin(X * 5.2 + Z * 2.4 + n1 * 16); mix('#ecd8a6', dune * .8); mix('#fff0c8', dune * (rip > .3) * .3); mix('#c3a46e', dune * (rip < -.5) * .32); mix('#f3e6c2', step(1.0, .35, sea) * .85)
        salt = nd.distance_transform_edt(~((g == 0) & (Z > 125))) / k; mix('#f6f2ea', step(2.1 + (n2 - .5) * 2.4, .5, salt) * .92); mix('#9fd0c6', step(.7, .2, salt) * .4)
        lake = nd.distance_transform_edt(~((g == 0) & (Z < 60) & (X > 92))) / k; mix('#4f5048', step(.9, .3, lake) * .6); mix('#6fa346', step(2.6, .9, lake) * (1 - step(.9, .3, lake)) * .5)
        oasis = np.exp(-(((X - 101.4) / 5.5) ** 2 + ((Z - 116.6) / 4.6) ** 2)) + 1.1 * np.exp(-(((X - 88.4) / 3.3) ** 2 + ((Z - 152.6) / 2.8) ** 2)); ok = step(.3, .95, oasis + (noise(X, Z, 1.1, 94, 5) - .5) * 1.5); mix('#7c9650', ok * .7); mix('#56783a', ok * step(.45, .62, noise(X, Z, .55, 95)) * .6); mix('#b79a68', ok * step(.58, .7, noise(X, Z, .8, 96)) * .6)
        # wild flowers: scarlet in the south and the Sharon, mustard yellow in the north
        fl = step(.46, .78, noise(X, Z, 2.3, 50, 3)) * step(.55, .66, noise(X, Z, .16, 51, 2)) * town * pad * (1 - field * .8); mix('#d3331f', fl * name('Besor', 'Beersheba', 'Sharon', 'Ashkelon', 'Lachish', 'Sorek') * .8); mix('#e8cf3e', fl * name('Megiddo', 'Lower Galilee', 'Jezreel', 'Hazor', 'Upper Galilee', 'Plain of Acco') * .7); mix('#b58ad0', fl * name('Gilboa', 'Samaria', 'Tirzah') * .55)
    # dry beds, rivers, roads
    for w, L in WADI: d = near(L, X, Z) + (n2 - .5) * .5; d = d + (noise(X, Z, .8, 92) - .5) * .7; mix('#b9a468', step(w * 2.6, w * 1.1, d) * .35 * step(.45, .6, n3)); mix('#efdfba', step(w * 1.1, w * .5, d) * .75); mix('#c9ab7c', step(w * .35, w * .1, np.abs(d - .1)) * .5)
    for L in ROAD if board else []: d = near(L, X, Z) + (n3 - .5) * .1; on = np.ones(X.shape); mix('#8b6b44', step(.50, .34, d) * .45); mix('#ecd9ae', step(.36, .25, d) * .92); mix('#b99a6c', (1 - step(.03, .08, np.abs(d - .13))) * .6)
    for w, L in RIV: d = near(L, X, Z); w = w * .62; mix('#66883f', step(w * 3 + .9, w * 1.2, d + (noise(X, Z, .5, 93) - .5) * 1.3) * .75); mix('#3f6330', step(w + .5, w * .9, d + (n3 - .5) * .8) * .45); mix('#3d8790', step(w * 1.06, w * .82, d)); mix('#79bdb4', step(w * .7, w * .1, d) * .45)
    # light and grain: hollows darker and cooler, crests paler
    hh = (nd.map_coordinates(y, [Z * U, X * U], order=1) * 300 if board else sm(E, .1)); ao = hh - sm(hh, .7); col *= (1 + np.clip(ao / 260, -.22, .16))[..., None]; fx = E - sm(E, .5); col *= (1 + np.clip(fx / 170, -.15, .12))[..., None]; col *= (.90 + .2 * n3)[..., None]; col *= (.95 + .1 * n2)[..., None]
    south = step(172, 184, Z + (n1 - .5) * 8)[..., None]; col = col * (1 + south * np.array([.03, -.055, .20]))  # the Negev is apricot and chalk, not mustard
    grey = col.mean(-1, keepdims=True); col = grey + (col - grey) * 1.06
    return col.clip(0, 255), dict(rain=rain, slope=slope, field=field, town=town, E=E, g=g)

k = 8 if FAST else 18; zz2, xx2 = np.mgrid[0:H * k, 0:W * k].astype('f'); col, F = paint((xx2 + .5) / k, (zz2 + .5) / k, True); del xx2, zz2
def rich(c, grain=False):  # the game's sun is strong: pale stone painted at full strength burns out, so the paint is laid deeper, with the brightest held back most
    v = (np.clip(c[..., :3], 0, 255) / 255) ** 1.42
    if grain:  # tufts and grit for close looks: finer than the fields and softer than noise
        q = np.random.default_rng(5); h, w = v.shape[:2]; f = nd.gaussian_filter(q.standard_normal((h, w)).astype('f'), .55); f /= f.std(); b = nd.gaussian_filter(q.standard_normal((h, w)).astype('f'), 1.3); b /= b.std(); v = v * (1 + .085 * f + .075 * b)[..., None]
        fleck = (nd.gaussian_filter(q.standard_normal((h, w)).astype('f'), .8) * 2.4 > 1.75)[..., None]; v = v * (1 - .16 * fleck * (np.roll(fleck, 2, 0) == 0)) + .07 * np.roll(fleck, -1, 0)
    v = v.clip(0); v = .66 * np.tanh(v / .66); g = v.mean(-1, keepdims=True); v = np.clip(g + (v - g) * .94, 0, 1); w = np.clip(1 - (v.max(-1, keepdims=True) - v.min(-1, keepdims=True)) / .22, 0, 1); return np.clip(v * (1 + w * np.array([.10, 0, -.20])) * np.array([1.03, 1, .96]), 0, 1) * 255  # bare stone is honey, never grey
Image.fromarray(rich(col, True).astype('u1')).save(f'{OUT}/ground.webp', quality=88, method=5); print('ground', col.shape, os.path.getsize(f'{OUT}/ground.webp') // 1024, 'KB')

# ---------- the country around ----------
X0, X1, Z0, Z1 = -90, 230, -75, 305; k = 5; zz3, xx3 = np.mgrid[0:(Z1 - Z0) * k, 0:(X1 - X0) * k].astype('f'); X, Z = (xx3 + .5) / k + X0, (zz3 + .5) / k + Z0
cb, FB = paint(X, Z, False); g = FB['g']; EB = FB['E']; inside = (X >= 0) & (Z >= 0) & (X < W) & (Z < H); lon = X / A[2] + A[0]
wet = np.where(inside, g == 0, (EB <= .3) & (lon < 35.3 + .75 * step(33.0, 33.25, A[1] - Z / A[3]))); wet = nd.binary_opening(wet, iterations=3) | (wet & inside); wet = nd.gaussian_filter(wet.astype('f'), 3.2) + (noise(X, Z, 1.4, 62) - .5) * .25 > .5  # no square corners along the shore
lab, n = nd.label(wet); big = np.bincount(lab.ravel()) > 900; big[0] = False; wet = big[lab]
sh = nd.distance_transform_edt(~wet) / k; west = X < 92 - (Z - 30) * .2; cb = cb * .93 + lin('#c6b596') * .07
def mx(c, a): cb[:] = cb * (1 - a.clip(0, 1)[..., None]) + lin(c) * a.clip(0, 1)[..., None]
mx('#efe0ba', step(1.3, .4, sh) * west * .85); mx('#f4f0e8', step(1.7, .4, sh) * (~west) * (Z > 120) * .9)
alpha = step(-.12, .12, sh - nd.distance_transform_edt(wet) / k); near_board = inside & (g > 0) & (g < 255)
Image.fromarray(np.dstack([rich(cb), alpha * 255]).clip(0, 255).astype('u1')).save(f'{OUT}/beyond.webp', quality=82, method=5)
# heights: flat beside the board, real mountains further off; 2.5 cells to a step
q = np.mgrid[0:int((Z1 - Z0) / 2.5) + 1, 0:int((X1 - X0) / 2.5) + 1].astype('f') * 2.5; XB, ZB = q[1] + X0, q[0] + Z0; e = dem(XB, ZB); inb = nd.zoom(near_board[::5, ::5].astype('f'), 1, order=0); db = nd.distance_transform_edt(~near_board[::5, ::5]); dd = nd.map_coordinates(db, [(ZB - Z0).clip(0, db.shape[0] - 1), (XB - X0).clip(0, db.shape[1] - 1)], order=1); ds = nd.map_coordinates(nd.distance_transform_edt(~wet[::5, ::5]), [(ZB - Z0).clip(0, db.shape[0] - 1), (XB - X0).clip(0, db.shape[1] - 1)], order=1)
lo = nd.gaussian_filter(nd.minimum_filter(e, 9), 4); hb = clamp(e - lo, 0, 1800) * .0062 + clamp(e - nd.gaussian_filter(e, 1.5), -80, 200) * .006; hb = hb.clip(0) * step(1.5, 14, dd) * step(1.2, 5, ds); np.round(hb * 20).clip(0, 255).astype('u1').tofile(f'{OUT}/beyond.bin'); print('beyond', hb.shape, hb.max(), os.path.getsize(f'{OUT}/beyond.webp') // 1024, 'KB')
# ---------- the water: pale shelf, turquoise shallows, a milky salt sea and a blue lake ----------
d = nd.distance_transform_edt(wet) / k; n1, n2 = noise(X, Z, 5, 60), noise(X, Z, 1.1, 61); S = np.zeros(X.shape + (4,), 'f'); dead = (~west) & (Z > 120); kin = (~west) & (Z <= 120)
def sea(c, a, m=1): a = (a * m).clip(0, 1); T = S[..., 3] * (1 - a) + a; S[..., :3] = (S[..., :3] * (S[..., 3] * (1 - a))[..., None] + lin(c) * a[..., None]) / np.maximum(T, 1e-4)[..., None]; S[..., 3] = T
j = d + (n1 - .5) * 3; sea('#1d6f92', step(10, 4, j) * .6, west); sea('#38a6ae', step(4.6, 1.4, j) * .72, west); sea('#9adbcb', step(1.5, .2, d) * .6, west)
sea('#3fa3ad', .9 * np.ones_like(d), dead); sea('#7fd0c8', step(5, 1.5, j) * .85, dead); sea('#bfe9dd', step(2.0, .5, d + (n2 - .5)) * .85, dead); sea('#f8f6f0', step(.75, .25, d + (n2 - .5) * .9) * .95, dead); sea('#eef4ee', step(.66, .74, n2) * step(5, 2.5, d) * .8, dead)
sea('#1f6fa0', .8 * np.ones_like(d), kin); sea('#4fb3b5', step(1.3, .3, d) * .7, kin)
S[..., 3] *= wet | (sh < .6); Image.fromarray(np.dstack([S[..., :3], S[..., 3] * 255]).clip(0, 255).astype('u1')).save(f'{OUT}/sea.webp', quality=82, method=5, exact=True)

# ---------- plants: groves set out by people, woods that grew ----------
rng = np.random.default_rng(3); k = col.shape[1] / W; T = {n: [] for n in ('olive', 'almond', 'oak', 'palm', 'vine', 'flower', 'cypress')}; taken = []
Y = lambda a, x, z: a[min(a.shape[0] - 1, int(z * k)), min(a.shape[1] - 1, int(x * k))]
ed = lambda x, z: edge[int(z * U), int(x * U)]; hy = lambda x, z: y[int(z * U), int(x * U)]
lines = [(w + .55, L) for w, L in RIV] + [(.62, L) for L in ROAD]
def free(x, z, i, r=.3, gap=.55, soft=False):
    if not (1 < x < W - 1 and 1 < z < H - 1) or G[int(z), int(x)] != i + 1 or ed(x, z) < .6 + r: return False
    if math.hypot(x - P[i]['lx'] - .5, z - P[i]['ly'] - .5) < 3.5: return False
    for p in seats[NAMES[i]]:
        if math.hypot(x - p[1], z - p[2]) < p[3] * 1.04 + r: return False
    if any(np.min(np.hypot(L[:, 0] - x, L[:, 1] - z)) < w + r * .4 for w, L in lines): return False
    return not any((x - a) ** 2 + (z - c) ** 2 < gap * gap for a, c in taken[-900:])
def put(kind, x, z, s): T[kind].append([round(x, 2), round(z, 2), round(s, 2), ID_NOW]); taken.append((x, z))
GROVE = {  # land: [(tree, groves, rows, trees in a row)], (wild tree, how many)
 'Upper Galilee': ([('olive', 2, 3, 5)], ('oak', 75)), 'Hazor': ([('olive', 1, 3, 4), ('almond', 1, 2, 4)], ('oak', 16)), 'Plain of Acco': ([('olive', 2, 3, 4)], ('palm', 9)), 'Lower Galilee': ([('olive', 2, 3, 4), ('almond', 1, 2, 4)], ('oak', 24)),
 'Carmel': ([('vine', 2, 5, 7), ('olive', 1, 2, 4)], ('oak', 48)), 'Megiddo': ([('olive', 2, 3, 4), ('almond', 2, 2, 4)], ('oak', 5)), 'Jezreel': ([('olive', 1, 3, 4), ('almond', 1, 2, 5)], ('oak', 5)), 'Beth Shean': ([('palm', 1, 2, 4)], ('palm', 9)), 'Gilboa': ([('almond', 1, 2, 4)], ('oak', 16)),
 'Dor': ([('olive', 1, 2, 4)], ('palm', 8)), 'Sharon': ([('olive', 1, 2, 4)], ('oak', 36)), 'Dothan': ([('almond', 4, 3, 5), ('olive', 1, 2, 4)], ('oak', 4)), 'Samaria': ([('olive', 3, 3, 5), ('vine', 1, 5, 6)], ('cypress', 8)), 'Tirzah': ([('olive', 2, 3, 4), ('almond', 1, 2, 3)], ('oak', 7)),
 'Jordan Valley': ([('palm', 1, 3, 4)], ('oak', 7)), 'Ephraim': ([('olive', 4, 3, 5)], ('oak', 12)), 'Yarkon': ([('olive', 1, 3, 4)], ('oak', 12)), 'Joppa': ([('olive', 1, 2, 4)], ('palm', 9)), 'Gezer': ([('olive', 2, 3, 4), ('vine', 1, 4, 6)], ('cypress', 6)),
 'Benjamin': ([('vine', 3, 5, 7), ('olive', 2, 3, 4)], ('cypress', 6)), 'Jericho': ([('palm', 3, 3, 5)], ('palm', 16)), 'Sorek': ([('olive', 4, 3, 5)], ('oak', 4)), 'Shephelah': ([('olive', 2, 3, 4), ('almond', 1, 2, 3)], ('oak', 14)), 'Judah': ([('vine', 3, 5, 7), ('olive', 1, 3, 4), ('almond', 2, 2, 3)], ('cypress', 6)),
 'Judean Desert': ([], ('palm', 0)), 'En Gedi': ([], ('palm', 14)), 'Lachish': ([('olive', 3, 3, 5), ('vine', 2, 5, 6), ('almond', 1, 2, 4)], ('oak', 6)), 'Ashkelon': ([('palm', 1, 2, 4), ('olive', 1, 2, 4)], ('palm', 10)), 'Besor': ([], ('palm', 7)), 'Beersheba': ([], ('palm', 5)), 'Arad': ([('almond', 1, 2, 3)], ('palm', 2)), 'Zin': ([], ('palm', 4)), 'Negev': ([('vine', 2, 5, 7)], ('palm', 3))}
SP = {'olive': (.95, .95), 'almond': (1.0, .95), 'palm': (1.15, 1.1), 'vine': (.46, .62)}
for n, (groves, (wild, many)) in GROVE.items():
    i = ID_NOW = ID[n]; taken = []; zs, xs = np.nonzero(G == i + 1)
    for kind, count, rows, cols in groves:
        done = 0
        for t in range(260):
            if done >= count: break
            q = rng.integers(len(xs)); cx, cz, a = xs[q] + .5, zs[q] + .5, rng.normal(0, .5); u, v = SP[kind]; spots = []
            for r in range(rows):
                for c in range(cols): dx, dz = (c - (cols - 1) / 2) * u + rng.normal(0, .05), (r - (rows - 1) / 2) * v + rng.normal(0, .05); spots.append((cx + dx * math.cos(a) - dz * math.sin(a), cz + dx * math.sin(a) + dz * math.cos(a)))
            good = [s for s in spots if free(*s, i, .32, .0)]; clash = any((x - p) ** 2 + (z - o) ** 2 < 1.0 for x, z in good for p, o in taken)
            if len(good) < len(spots) * (.82 if t < 150 else .6) or clash: continue
            for x, z in good: put(kind, x, z, rng.uniform(.82, 1.12))
            done += 1
    got = 0
    for t in range(many * 22):
        if got >= many: break
        q = rng.integers(len(xs)); x, z = xs[q] + rng.random(), zs[q] + rng.random()
        if wild == 'palm' and n in ('Besor', 'Beersheba', 'Zin', 'Negev') and min(np.min(np.hypot(L[:, 0] - x, L[:, 1] - z)) for _, L in WADI) > 1.6 and t < many * 16: continue
        if n == 'En Gedi' and math.hypot(x - 88.4, z - 152.6) > 5.6: continue
        if wild in ('oak',) and noise(np.array([[x]], 'f'), np.array([[z]], 'f'), 4, 77, 2)[0, 0] < .47 and t < many * 16: continue
        if not free(x, z, i, .3, .62 if wild != 'oak' else .55): continue
        put(wild, x, z, rng.uniform(.75, 1.2)); got += 1
json.dump(T, open(f'{OUT}/plants.json', 'w'), separators=(',', ':')); print({k: len(v) for k, v in T.items()})
