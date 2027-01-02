"""python3 maps/palmyra/build/terrain.py [preview.jpg]
Makes the land of the Syria board: land/ground.webp (the painted ground, 15 dots a cell) and land/relief.bin (heights at half cells, value/24).
Reads board.json and seats.json. Needs numpy, scipy, opencv, numba and pillow. All hills are a design idea that follows the real lie of the land:
the Palmyrene folds run south-west to north-east, the coast range stands over the sea, the south is young lava, the Euphrates runs in a cut trench."""
import base64, glob, gzip, io, json, os, struct, sys
import cv2, numba as nb, numpy as np
from scipy import ndimage as nd
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); out = f'{here}/../land'
B = json.load(open(f'{here}/board.json')); S = json.load(open(f'{here}/seats.json')); L = json.load(open(f'{here}/lines.json'))
W, H = B['W'], B['H']; raw = base64.b64decode(B['g']); G = np.concatenate([np.full(raw[i + 1], raw[i]) for i in range(0, len(raw), 2)]).reshape(H, W).astype(int)
P = B['provinces']; ID = {p['n']: i + 1 for i, p in enumerate(P)}
K, F = 6, int(os.environ.get('DOTS', 15))                            # dots a cell while shaping, and in the painting (DOTS=7 for a quick look)
rng = np.random.default_rng(271)
TILE = [nd.gaussian_filter(rng.random((1024, 1024)).astype('f4'), .7, mode='wrap') for _ in range(6)]
TILE = [(t - t.mean()) / t.std() * .26 + .5 for t in TILE]
def noise(x, z, k=0): return cv2.remap(TILE[k % 6], np.mod(x + 37.7 * k, 1024).astype('f4'), np.mod(z + 91.3 * k, 1024).astype('f4'), cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)
def fbm(x, z, k=0, n=5, gain=.5):
    a, t, v = 1., 0., 0.
    for i in range(n): v = v + a * (noise(x * 2 ** i, z * 2 ** i, k + i) - .5); t += a; a *= gain
    return v / t * 2.2
def ridged(x, z, k=0, n=5, gain=.5):
    a, t, v, w = 1., 0., 0., 1.
    for i in range(n):
        r = 1 - np.abs(2.6 * (noise(x * 2 ** i, z * 2 ** i, k + i) - .5)); r = np.clip(r, 0, 1) ** 2; v = v + a * r * w; w = np.clip(r * 1.6, 0, 1); t += a; a *= gain
    return v / t
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
def grid(k): z, x = np.mgrid[0:H * k, 0:W * k].astype('f4'); return (x + .5) / k, (z + .5) / k
def up(a, k, blur=.0):
    b = cv2.resize(a.astype('f4'), (W * k, H * k), interpolation=cv2.INTER_LINEAR if blur else cv2.INTER_NEAREST); return cv2.GaussianBlur(b, (0, 0), blur * k) if blur else b
def curve(pts, n=26):
    p = np.array([pts[0], *pts, pts[-1]], float); o = []
    for i in range(1, len(p) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * ((2 * p[i]) + (p[i + 1] - p[i - 1]) * t + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t * t + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3))
    return np.array(o + [p[-1]])
def far(lines, k):
    m = np.full((H * k, W * k), 255, 'u1')
    for l in lines: cv2.polylines(m, [np.round(np.array(l) * k * 16).astype('i4')], False, 0, 1, shift=4)
    return cv2.distanceTransform(m, cv2.DIST_L2, 5) / k
water = {n: curve(p) for n, p in L['water'].items()}; roads = [curve(p) for p in L['roads']]; siege = [curve(p) for p in L['siege']]
def smooth(pts, n=4):
    """the closed outline that build/models/euphrates.py gives its water (_smooth)"""
    p = np.array(pts, float); o = []
    for i in range(len(p)):
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o)
def reach(land, k):
    """how far each dot lies from the river basin under a fort that stands in the water; less than 0 inside it"""
    (name, (cx, cz, r, *_)), = S[land].items(); o = smooth(L['reaches'][land]) * [1, -1] * r + [cx, cz]; m = np.zeros((H * k, W * k), 'u1'); cv2.fillPoly(m, [np.round(o * k * 16).astype('i4')], 1, shift=4)
    return (cv2.distanceTransform(1 - m, cv2.DIST_L2, 5) - cv2.distanceTransform(m, cv2.DIST_L2, 5)) / k
def topview(name, n=220, span=1.25):
    """a model seen from straight above, as colours, and where it stands. The ground takes its edge colours from here, so that no model ends in a hard rim"""
    b = gzip.decompress(open(f'{here}/../models/{name}.glbz', 'rb').read()); q = struct.unpack_from('<I', b, 12)[0]; j = json.loads(b[20:20 + q]); body = b[28 + q:]; node = next(v for v in j['nodes'] if 'mesh' in v); pr = j['meshes'][node['mesh']]['primitives'][0]
    def read(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; t = {5120: 'i1', 5121: 'u1', 5122: '<i2', 5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[a['type']]; z = np.dtype(t).itemsize; st = v.get('byteStride', c * z)
        o = np.ndarray((a['count'], c), t, body, v.get('byteOffset', 0) + a.get('byteOffset', 0), (st, z)).astype('f8'); return o / {'i1': 127, 'u1': 255, '<i2': 32767, '<u2': 65535}[t] if a.get('normalized') else o
    p = read(pr['attributes']['POSITION']) * node.get('scale', [1] * 3) + node.get('translation', [0] * 3); uv = read(pr['attributes']['TEXCOORD_0']); f = read(pr['indices']).astype(int).reshape(-1, 3); v = j['bufferViews'][j['images'][0]['bufferView']]
    pic = np.asarray(Image.open(io.BytesIO(body[v['byteOffset']:v['byteOffset'] + v['byteLength']])).convert('RGB')); c = uv[f].mean(1); col = pic[np.clip((c[:, 1] * pic.shape[0]).astype(int), 0, pic.shape[0] - 1), np.clip((c[:, 0] * pic.shape[1]).astype(int), 0, pic.shape[1] - 1)]
    img = np.zeros((n, n, 3), 'u1'); m = np.zeros((n, n), 'u1'); P2 = np.round((p[:, [0, 2]] / span * .5 + .5) * n * 16).astype('i4'); low = p[f][..., 1].max(1)
    for t in np.argsort(low):
        if low[t] > .09: break                                           # the ground of the model, not what leans out over it
        cv2.fillConvexPoly(img, P2[f[t]], col[t].tolist(), cv2.LINE_8, 4); cv2.fillConvexPoly(m, P2[f[t]], 1, cv2.LINE_8, 4)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), 'u1')); return img.astype('f4'), m, span
def edge(k):
    g = np.kron(G, np.ones((k, k), int)); m = np.ones_like(g, 'u1'); m[:, 1:] &= g[:, 1:] == g[:, :-1]; m[1:] &= g[1:] == g[:-1]; m[(g == 0) | (g == 255)] = 0; return cv2.distanceTransform(m, cv2.DIST_L2, 5) / k
#            height, grain (cells), kind of hill, ripple of the flat ground
HILL = {'Palmyra': (1.5, 9, 'fold', .05), 'Danaba': (3.5, 10, 'fold', .1), 'Nazala': (3.1, 10, 'fold', .1), 'Oresa': (3.0, 10, 'fold', .1), 'Thelsee': (1.5, 9, 'fold', .12), 'Damascus': (2.6, 9, 'range', .04),
        'Laodicea': (3.3, 9, 'range', .1), 'Antarados': (3.1, 9, 'range', .1), 'Cyrrhus': (2.3, 9, 'range', .16), 'Apamea': (2.3, 8, 'range', .08), 'Emesa': (.9, 11, 'soft', .12), 'Epiphania': (.9, 10, 'soft', .12), 'Ebla': (1.1, 8, 'soft', .12),
        'Beroea': (.9, 8, 'soft', .14), 'Hierapolis': (.9, 9, 'soft', .14), 'Barbalissos': (1.2, 9, 'mesa', .08), 'Balikh': (.7, 11, 'soft', .12), 'Nicephorium': (1.1, 9, 'mesa', .08), 'Sergiopolis': (1.5, 10, 'mesa', .12), 'Zenobia': (2.4, 9, 'mesa', .1),
        'Circesium': (1.5, 9, 'mesa', .1), 'Dura-Europos': (1.9, 8, 'mesa', .08), 'Mari': (1.1, 9, 'mesa', .06), 'Resaina': (1.0, 9, 'soft', .1), 'Thannouris': (2.0, 9, 'fold', .1), 'Nagar': (.6, 12, 'soft', .12),
        'Trachonitis': (1.5, 6, 'lava', .22), 'Bostra': (1.7, 6, 'lava', .1), 'Desert of Safa': (1.7, 6, 'lava', .25), 'Heliaramia': (1.0, 7, 'dune', .1), 'Eastern Desert': (1.7, 9, 'mesa', .12)}
CONES = L['cones']
@nb.njit(cache=True)
def wear(h, seed, drops, hold):
    np.random.seed(seed); n, m = h.shape
    for _ in range(drops):
        x = np.random.random() * (m - 3) + 1; y = np.random.random() * (n - 3) + 1
        if h[int(y), int(x)] < 1.2: continue
        dx = dy = 0.; v = 1.; w = 1.; s = 0.
        for _ in range(46):
            i, j = int(y), int(x); u, t = x - j, y - i
            a, b, c, d = h[i, j], h[i, j + 1], h[i + 1, j], h[i + 1, j + 1]; gx = (b - a) * (1 - t) + (d - c) * t; gy = (c - a) * (1 - u) + (d - b) * u; z0 = a * (1 - u) * (1 - t) + b * u * (1 - t) + c * (1 - u) * t + d * u * t
            dx = dx * .25 - gx * .75; dy = dy * .25 - gy * .75; q = (dx * dx + dy * dy) ** .5
            if q < 1e-6: break
            dx /= q; dy /= q; X, Y = x + dx, y + dy
            if X < 1 or Y < 1 or X > m - 3 or Y > n - 3: break
            i2, j2 = int(Y), int(X); u2, t2 = X - j2, Y - i2; z1 = h[i2, j2] * (1 - u2) * (1 - t2) + h[i2, j2 + 1] * u2 * (1 - t2) + h[i2 + 1, j2] * (1 - u2) * t2 + h[i2 + 1, j2 + 1] * u2 * t2; dz = z1 - z0
            cap = max(-dz, .012) * v * w * 5.
            if s > cap or dz > 0:
                e = min(dz, s) if dz > 0 else (s - cap) * .3; s -= e
                h[i, j] += e * (1 - u) * (1 - t); h[i, j + 1] += e * u * (1 - t); h[i + 1, j] += e * (1 - u) * t; h[i + 1, j + 1] += e * u * t
            else:
                e = min((cap - s) * .3, -dz) * hold; s += e
                for p in range(-2, 4):
                    for r in range(-2, 4):
                        k = max(0., 2.6 - ((p - t) ** 2 + (r - u) ** 2) ** .5) / 21.
                        if 0 <= i + p < n and 0 <= j + r < m: h[i + p, j + r] -= e * k
            v = max(.05, v * v - dz * 3.) ** .5; w *= .975; x, y = X, Y
def shape():
    x, z = grid(K); g = np.kron(G, np.ones((K, K), int)); tall = np.zeros_like(x); flat = np.zeros_like(x); kinds = {}
    wx = fbm(x * .05, z * .05, 1, 3) * 9; wz = fbm(x * .05 + 40, z * .05, 2, 3) * 9
    amp = np.zeros((256,)); rip = np.zeros(256); kind = {}
    for n, (a, s, t, r) in HILL.items(): amp[ID[n]] = a; rip[ID[n]] = r; kind.setdefault(t, np.zeros(256))[ID[n]] = 1
    c, s = np.cos(np.radians(-27)), np.sin(np.radians(-27)); X, Z = x + wx * .5, z + wz * .5; a, b = X * c + Z * s, -X * s + Z * c
    flat = np.full_like(x, 99)
    for p in P:
        for cx, cz, r, *_ in S[p['n']].values(): flat = np.minimum(flat, np.hypot(x - cx, z - cz) - r * .98)
        u, v = x - p['lx'] - .5, z - p['ly'] - .5; flat = np.minimum(flat, np.hypot(u * .95, np.where(v > 0, v * .84, v * 1.05)) - 3.3)
    near = cv2.GaussianBlur(np.minimum(flat, edge(K) * 1.0 - 1.2), (0, 0), 1.1 * K); shy = ss(6.0, 0, near)
    A = {}
    A['fold'] = .84 * ridged(a * .035, b * .125, 0, 3, .42) ** .8 + .3 * ridged(x * .19, z * .19, 3, 4)
    A['range'] = .72 * ridged(X * .085, Z * .06, 2, 4, .5) ** .8 + .3 * ridged(x * .21, z * .21, 4, 4) + .08
    A['soft'] = .55 * ss(-.5, 1.0, fbm(X * .09, Z * .09, 3, 3)) + .25 * ridged(x * .1, z * .1, 1, 4)
    q = fbm(X * .1, Z * .1, 4, 4, .5) + .27 - .85 * shy; A['mesa'] = .62 * ss(.02, .17, q) + .38 * ss(.3, .44, q) + .1 * ridged(x * .22, z * .22, 2, 4)
    q = fbm(X * .12, Z * .12, 5, 5, .55); A['lava'] = .5 * ss(-.1, .12, q) + .34 * np.abs(fbm(x * .4, z * .4, 2, 4)) + .15 * ridged(x * .3, z * .3, 1, 4)
    d = b * .36 + fbm(x * .09, z * .09, 1, 3) * 2.4; d = d - np.floor(d); A['dune'] = np.where(d < .72, d / .72, (1 - d) / .28) ** 1.35 * (.35 + .65 * ss(-.3, .5, fbm(x * .07, z * .07, 2, 3)))
    for t, m in kind.items():
        w = cv2.GaussianBlur(m[g].astype('f4'), (0, 0), .8 * K); kinds[t] = w; tall += w * A[t]
    tall *= cv2.GaussianBlur(amp[g].astype('f4'), (0, 0), .8 * K)
    for cx, cz, R, top in CONES:
        r = np.hypot(x - cx, z - cz) * (1 + .1 * fbm(x * .5, z * .5, 3, 3)) / R; c = np.clip(1 - r, 0, 1) ** 1.25 * top * 1.28; rim = .24; c = np.where(r < rim, np.minimum(c, top * (.62 + .9 * (r / rim) ** 2 * .36)), c); tall = np.maximum(tall * ss(.55, 1.2, r), c)
    # where the ground must lie still: borders, sights, labels, water and roads
    keep = ss(.9, 4.4, edge(K) - np.clip(fbm(x * .22, z * .22, 1, 4, .55) * 4 - .1, 0, 1.9)); wob = fbm(x * .2, z * .2, 3, 4, .55) * 3.4 + 1.1
    near = cv2.GaussianBlur(flat, (0, 0), .7 * K); keep *= ss(.1, 4.6, near - np.clip(wob, 0, 2.3)); tall = tall * (1.15 + .6 * ss(1, 5, near))
    riv = {n: far([l], K) for n, l in water.items()}
    for n, d in riv.items(): a = L['width'][n]; keep *= ss(a + .6, a + (1.9 if n == 'Euphrates' else 2.6), d + fbm(x * .4, z * .4, 1, 3) * .7)
    keep *= ss(.35, 2.3, far(roads, K)); keep *= .3 + .7 * ss(.5, 1.8, far(siege, K)); green = np.zeros_like(x)
    for cx, cz, rx, rz in L['gardens']: green = np.maximum(green, 1 - ss(.75, 1.15, np.hypot((x - cx) / rx, (z - cz) / rz) + fbm(x * .3, z * .3, 4, 3) * .16))
    keep *= 1 - green; cv2.setNumThreads(0)
    h = tall * keep; e = (h * K).astype('f8'); wear(e, 9, 700000, .55); e = np.clip(e, 0, None) / K
    h = np.where(keep > .001, cv2.GaussianBlur(e.astype('f4'), (0, 0), .8) * np.clip(keep * 3, 0, 1), 0)
    wave = np.maximum(0, fbm(x * .16, z * .16, 5, 4) + .25) * cv2.GaussianBlur(rip[g].astype('f4'), (0, 0), .8 * K) * keep
    return (h + wave).astype('f4'), kinds, green
def hexes(*c): return [np.array([int(v[i:i + 2], 16) for i in (1, 3, 5)], 'f4') for v in c]
def mix(a, b, t): return a + (b - a) * (t[..., None] if isinstance(t, np.ndarray) else t)
def ramp(t, *cs):
    c = np.stack(hexes(*cs)); t = np.clip(t, 0, .9999) * (len(c) - 1); i = t.astype(int); return c[i] + (c[i + 1] - c[i]) * (t - i)[..., None]
def quilt(x, z, size, seed, cs, hedge, rows=3.1):
    """a patchwork of fields, in neighbourhoods that each lie their own way"""
    n = 90; r = np.random.default_rng(seed); px = r.random((n, 2)) * [W, H]; wx = x + fbm(x * .17, z * .17, seed, 3) * 4; wz = z + fbm(x * .17 + 9, z * .17, seed + 1, 3) * 4; x0, z0 = x, z; x = x + fbm(x * .2, z * .2, seed + 2, 3) * 1.5; z = z + fbm(x * .2 + 5, z * .2, seed + 3, 3) * 1.5
    small = np.stack(np.meshgrid((np.arange(W * 3) + .5) / 3, (np.arange(H * 3) + .5) / 3), -1).reshape(-1, 2)
    from scipy.spatial import cKDTree; near = cKDTree(px).query(small)[1].reshape(H * 3, W * 3); near = cv2.remap(near.astype('f4'), (wx * 3).astype('f4'), (wz * 3).astype('f4'), cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE).astype(int)
    a = r.random(n) * 1.1 - .55; a = a[near]; c, s = np.cos(a), np.sin(a); u, v = (x * c + z * s), (-x * s + z * c); w = size * (1.0 + .7 * r.random(n)[near]); l = w * 2.3; i = np.floor(u / w); v2 = v + l * np.mod(i * .377, 1); cut = np.mod(np.sin(i * 91.7 + near * 13.1) * 9173.3, 1); v2 = v2 + l * cut; l = l * (.6 + .9 * np.mod(cut * 57.3, 1)); j = np.floor(v2 / l)
    hsh = np.mod(np.sin(i * 127.1 + j * 311.7 + near * 74.7) * 43758.5453, 1); hs2 = np.mod(hsh * 97.13, 1); col = np.stack(hexes(*cs))[(hsh * len(cs)).astype(int)]
    fu, fv = u / w - i, v2 / l - j; stripe = np.where(hs2 > .5, np.sin(u * 2 * np.pi * rows), np.sin(v * 2 * np.pi * rows)); col = col * (1 + .085 * stripe * (hs2 > .22) + .12 * (hs2 - .5))[..., None]
    e = np.minimum(np.minimum(fu, 1 - fu) * w, np.minimum(fv, 1 - fv) * l); mid = np.stack(hexes(*cs)).mean(0); col = mix(col, mid, .34 + .25 * fbm(x0 * .3, z0 * .3, seed, 3)); return mix(mix(col, hexes(hedge)[0], .62), col, ss(.03, .12, e)), e
def paint(hs, kinds, green):
    x, z = grid(F); up6 = lambda a: cv2.resize(a.astype('f4'), (W * F, H * F), interpolation=cv2.INTER_CUBIC); h = up6(hs); g = np.kron(G, np.ones((F, F), int)); N1 = fbm(x * .1, z * .1, 0, 5); N2 = fbm(x * .55, z * .55, 2, 5, .6); N3 = fbm(x * 2.6, z * 2.6, 3, 4, .65)
    warp = lambda a, s=2.0: cv2.remap(cv2.GaussianBlur(a.astype('f4'), (0, 0), s * 3), ((x + N1 * 2.4 + N2 * .8) * 3).astype('f4'), ((z - N1 * 2.4 + N2 * .8) * 3).astype('f4'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    g3 = np.kron(G, np.ones((3, 3), int)); inside = (g3 > 0) & (g3 < 255); ix = nd.distance_transform_edt(~inside, return_indices=True)[1]; g3 = g3[ix[0], ix[1]]
    def of(*names): m = np.zeros(256); m[[ID[n] for n in names]] = 1; return warp(m[g3])
    rose = of('Sergiopolis', 'Thelsee', 'Heliaramia', 'Eastern Desert', 'Palmyra'); gold = of('Danaba', 'Nazala', 'Oresa'); barley = of('Emesa', 'Epiphania', 'Apamea', 'Ebla', 'Beroea', 'Hierapolis', 'Balikh', 'Resaina', 'Nagar'); dry = of('Barbalissos', 'Nicephorium', 'Zenobia', 'Circesium', 'Dura-Europos', 'Mari', 'Thannouris'); coast = of('Laodicea', 'Antarados', 'Cyrrhus'); lava = of('Trachonitis', 'Bostra', 'Desert of Safa'); oasis = of('Damascus')
    gy, gx = np.gradient(cv2.GaussianBlur(h, (0, 0), 3)); gx *= F; gy *= F; steep = np.hypot(gx, gy); micro = h * 1. + N3 * .035 + N2 * .05; my, mx = np.gradient(cv2.GaussianBlur(micro, (0, 0), 1.1)); mx *= F; my *= F
    n = .5 + .42 * N1 + .25 * N2
    col = np.zeros((*x.shape, 3), 'f4'); tot = np.zeros_like(x)
    def lay(w, c): nonlocal col, tot; col += c * w[..., None]; tot += w
    band = np.mod(h * 2.6 + N1 * .5 + N2 * .05, 1); strata = ss(.08, .2, band) * (1 - ss(.5, .62, band))
    c = ramp(n, '#a05537', '#c0744c', '#d59466', '#e4b081'); c = mix(c, ramp(strata, '#a2533a', '#e3a878'), ss(.45, 1.1, steep) * .8); rip = np.sin((z * .8 + x * .34 + N1 * 3.2) * 7.5 + N2 * 2); c *= (1 + .035 * rip * ss(.5, .2, steep))[..., None]; lay(rose, c)
    c = ramp(n, '#a16233', '#c08246', '#d5a15e', '#e4ba7b'); c = mix(c, ramp(strata, '#8e5430', '#eec78b'), ss(.35, 1.1, steep) * .55); lay(gold, c)
    f, fe = quilt(x, z, 1.5, 3, ('#d2b35b', '#c6a04a', '#e2c777', '#a98f4b', '#b98a52', '#8f9a4c', '#dcbd66', '#a7783f'), '#8a7a45'); c = mix(ramp(n, '#a88d4c', '#bfa35a', '#d6bd76', '#ddc98d'), f, ss(-.12, .1, N1 + .22 - steep * .5) * ss(1.1, .4, steep) * .92); c = mix(c, ramp(strata, '#8c7147', '#d9c08a'), ss(.5, 1.2, steep) * .6); lay(barley, c)
    c = ramp(n, '#a56f49', '#ba875d', '#cfa175', '#dcb78b'); c = mix(c, ramp(strata, '#8c5a42', '#e7c197'), ss(.4, 1.0, steep) * .85); lay(dry, c)
    c = ramp(n + .1 * N2, '#4b6b36', '#66843f', '#86994d', '#a9ab62'); f, _ = quilt(x, z, 1.1, 5, ('#7f9a4a', '#a3a650', '#5f8440', '#c2ae60', '#8b9f4c', '#b98d59'), '#4c6336', 4.2); c = mix(c, f, ss(0, .2, N1 + .05) * ss(.8, .25, steep) * .85); c = mix(c, ramp(strata, '#7d7352', '#b3a57c'), ss(.75, 1.5, steep) * .75); lay(coast, c)
    flow = fbm(x * .16 + N2 * .4, z * .2 + N1, 4, 5, .55); rope = np.abs(np.sin((flow * 16 + N2 * 1.3))); c = ramp(.5 + flow * .6 + .2 * N3, '#2a2831', '#3d3941', '#554c55', '#74666a'); c *= (.86 + .2 * rope)[..., None]; c = mix(c, ramp(n, '#7a4a3a', '#9a6549', '#b98a66'), ss(.18, .42, -flow + N2 * .25) * .8); lay(lava, c)
    c = ramp(n, '#8a7b45', '#a59655', '#c0ac6a', '#d3bd80'); c = mix(c, ramp(strata, '#8d6a46', '#dcbb89'), ss(.4, 1., steep) * .8); lay(oasis, c)
    col /= np.maximum(tot, .01)[..., None]
    # dry washes: pale threads of sand and a little green that wander between the hills of the open country
    for q, (f1, k1) in enumerate(((.055, 2), (.11, 4))):
        v = np.abs(fbm(x * f1 + N2 * .03, z * f1 + N2 * .03, k1, 4, .45)); w_ = ss(-.12, .22, fbm(x * .035, z * .035, 5 - q, 3)) * (rose + gold * .8 + dry * .7) * ss(.5, .2, steep) * ss(.5, .1, h); col = mix(col, hexes('#8f6a45')[0], ss(.05, .03, v) * w_ * .2); col = mix(col, ramp(.5 + N2 * .6, '#e2b98a', '#f0d3a8', '#f8e3c0'), ss(.036, .008, v + .006 * N3) * w_ * .42)
    sz = lambda n_: of(n_)                                              # red earth and vines of Bostra; the salt pan; rust on the cones
    f, _ = quilt(x, z, 1.0, 7, ('#8c3f2b', '#a34d33', '#7e4a30', '#6f7a3a', '#96562f', '#587036'), '#3b2c2b', 5.); col = mix(col, f, sz('Bostra') * ss(.0, .25, N1 + .18) * ss(.9, .3, steep) * .9)
    for cx, cz, R, top in CONES:
        r = np.hypot(x - cx, z - cz) / R; col = mix(col, ramp(.5 + N2 * .6 + (.5 - r) * .6, '#4a2f33', '#7c3b30', '#a94f35', '#c87348'), ss(.85 + .2, .35, r + N2 * .14) * .86)
    for cx, cz, rx, rz in L['salt']:
        r = np.hypot((x - cx) / rx, (z - cz) / rz) + N1 * .22 + N2 * .1; s = ss(1.05, .8, r); crack = np.abs(fbm(x * 1.5, z * 1.5, 1, 3)); c = ramp(.45 + N2 * .5 + .25 * ss(.0, .1, crack), '#cfa695', '#e6cbb6', '#f6e6d2', '#fff5e6'); col = mix(col, hexes('#a9704f')[0], ss(1.3, 1.05, r) * (1 - s) * .5); col = mix(col, c, s * .95); col = mix(col, ramp(n, '#7fa9a6', '#a8c5bd'), ss(.34, .2, r + N2 * .1) * .7)
    G6 = np.clip(up6(green), 0, 1); f, fe = quilt(x, z, .78, 11, ('#3f6f2f', '#56852f', '#2f5c2b', '#7da043', '#6b9238', '#93a84a', '#4b7a34', '#a98a4e'), '#9b7a4c', 5.5); G6 = ss(.25, .7, G6 + N2 * .2); col = mix(col, f, G6 * .97); planted = G6.copy()
    sea = cv2.distanceTransform((g != 0).astype('u1'), cv2.DIST_L2, 5) / F; sh = ss(2.1, .7, sea + N2 * .9); col = mix(col, ramp(.5 + N2 * .5, '#cfae7c', '#ead2a0', '#f6e7c0'), sh * .9)
    # every model's own edge colour runs out into the ground around it
    for land, seats in S.items():
        for name, (cx, cz, r, *_) in seats.items():
            img, m, span = topview(name); R_ = r * span + 1.6; ix_ = np.ix_(np.abs(z[:, 0] - cz) < R_, np.abs(x[0] - cx) < R_); n_ = img.shape[0]; out_, at_ = nd.distance_transform_edt(m == 0, return_indices=True); full = cv2.GaussianBlur(img[at_[0], at_[1]], (0, 0), 3.5); rim_ = np.median(img[(m > 0) & (nd.distance_transform_edt(m) < 7)], 0); full = rim_ + (full - rim_) * np.clip(1.25 - np.abs(full - rim_).max(-1, keepdims=True) / 60, .15, .8)   # a dyer's cloth on the edge must not stain the field
            u = ((x[ix_] - cx) / r / span * .5 + .5) * n_ - .5; v = ((z[ix_] - cz) / r / span * .5 + .5) * n_ - .5; take = lambda a: cv2.remap(a.astype('f4'), u.astype('f4'), v.astype('f4'), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            d = take(out_) * 2 * span * r / n_ + np.maximum(0, np.maximum(np.abs(x[ix_] - cx), np.abs(z[ix_] - cz)) - r * span); k_ = ss(1.5, .1, d + N2[ix_] * .9 + N1[ix_] * .5); col[ix_] = mix(col[ix_], take(full) * (1 + .1 * N3[ix_] + .1 * N2[ix_])[..., None], k_ * .94); planted[ix_] = planted[ix_] * (1 - k_)
    basin = {'Euphrates': [reach(n_, F) for n_ in L['reaches']]}; flow_ = []
    for name, line in water.items():                                     # fields and banks first, all the water after, so that one river runs clean into the other
        d = far([line], F); a = L['width'][name]
        for b_ in basin.get(name, []): d = np.minimum(d, np.where(b_ < 0, np.maximum(0, a + b_ * 1.2), a + b_))
        w = a * (1 + .22 * fbm(x * .22, z * .22, 3, 3)) + .07 * N2; bank = L['strip'][name]; flow_.append((name, line, d, w))
        f, fe = quilt(x, z, .95, 13 + len(name), ('#5f7f3e', '#7c9a45', '#a7a457', '#4c7238', '#93a04a', '#c0a95c', '#6c8d3c'), '#5b5a35', 4.6); on = ss(bank * 1.1, bank * .72, d + N1 * 1.5 + N2 * .5) * (1 - ss(.8, 1.5, steep)); col = mix(col, f, on * .96); planted = np.where(d < w + .5, 0, np.maximum(planted, on))
    for name, line, d, w in flow_: col = mix(col, hexes('#3f5f31')[0] * (1 + .25 * N2)[..., None], ss(w + .75, w + .34, d + N3 * .2) * .85)
    for name, line, d, w in flow_: col = mix(col, ramp(.5 + N2 * .5, '#8d7a55', '#b9a374', '#d7c295'), ss(w + .36, w + .16, d + N3 * .08))
    for name, line, d, w in flow_:
        t = np.clip(d / w, 0, 1); c = ramp(t ** 1.5 + N2 * .1, '#1f5657', '#2c6b66', '#3f857a', '#6fa892'); st = ss(.16, .3, fbm(x * .7 + N1 * 2, z * 1.9, 4, 4)); c = mix(c, hexes('#a9d3c0')[0], st * .22); col = mix(col, c, ss(w + .05, w - .07, d))
        if name == 'Euphrates':                                          # gravel islets, drawn out along the stream
            for q in range(70, len(line) - 40, 47):
                (ax, az), (bx, bz) = line[q], line[q + 2]; o = np.hypot(bx - ax, bz - az); tx, tz = (bx - ax) / o, (bz - az) / o; off = .3 * (1 if q % 2 else -1); ax -= tz * off; az += tx * off; m = (np.abs(x[0] - ax) < 3), (np.abs(z[:, 0] - az) < 3); k_ = np.ix_(m[1], m[0]); u = (x[k_] - ax) * tx + (z[k_] - az) * tz; v = -(x[k_] - ax) * tz + (z[k_] - az) * tx
                r_ = np.hypot(u / (.95 + .5 * (q % 3)), v / .25) + N2[k_] * .4; col[k_] = mix(mix(col[k_], ramp(.5 + N2[k_], '#a99468', '#d9c79a'), ss(1.05, .85, r_) * .95), hexes('#5d7c3c')[0], ss(.6, .4, r_) * .9)
    for cx, cz, rx, rz, to in L['bays']:                                 # the two harbours: open water from the model's own quay out to the shore
        r = np.hypot((x - cx) / rx, (z - cz) / rz); r = np.where(x < cx, np.minimum(r, np.abs(z - cz) / (rz * (.8 + .1 * np.sin(x)))), r) + N1 * .1 + N2 * .07; r = np.where(x < to, r + (to - x) * .5, r)
        col = mix(col, ramp(.5 + N2 * .5, '#cfae7c', '#ead2a0', '#f6e7c0'), ss(1.3, 1.1, r)); col = mix(col, ramp(np.clip(r * .9 + N2 * .2, 0, 1), '#1c5a94', '#2474ac', '#3c9dbb', '#8fd0c2'), ss(1.08, .98, r)); planted = np.where(r < 1.35, 0, planted)
    for i, l in enumerate(roads):
        d = far([l], F) + N2 * .1; col = mix(col, hexes('#8a5a38')[0], ss(.66, .36, d) * .34); col = mix(col, ramp(.5 + N3, '#d9b98a', '#f2dcb0'), ss(.42, .26, d) * .86); col = mix(col, hexes('#a67a50')[0], ss(.06, .02, np.abs(d - .15)) * .45)
    d = far(siege, F) + N2 * .05; col = mix(col, hexes('#e2ae7c')[0], ss(.62, .36, d) * .8); col = mix(col, hexes('#5d3426')[0], ss(.2, .1, d) * .8)
    # the light of the morning, cut by the small forms only: the game's own sun does the large ones
    lam = (-mx * .83 - my * .22 * 1 + .51) / np.sqrt(mx * mx + my * my + 1); k = np.clip(lam / .51, .25, 1.4); k = .56 + .44 * k; shade = np.stack([k ** 1.05, k, k ** .86], -1); col *= shade
    top = col.max(-1); col *= np.where(top > 196, (196 + (top - 196) * .4) / np.maximum(top, 1), 1)[..., None]   # bright sand is held back: the sun is still to come
    low = cv2.resize(h, (W * 4, H * 4), interpolation=cv2.INTER_AREA); pit = cv2.resize(cv2.GaussianBlur(low, (0, 0), 3.4) - low, (W * F, H * F), interpolation=cv2.INTER_LINEAR); col *= (1 - np.clip(pit, -.16, .5) * .62)[..., None]; col *= (1 + .07 * N3)[..., None]
    # brush, orchards and palms as dabs of paint, each with its shade to the west
    r = np.random.default_rng(6); hm = h[7::F, 7::F]; kindat = {n_: w[7::F, 7::F] for n_, w in dict(rose=rose, gold=gold, barley=barley, dry=dry, coast=coast, lava=lava, oasis=oasis, pl=planted, st=steep).items()}; img = np.clip(col, 0, 255).astype('u1')
    clear = np.ones((H, W)); 
    for p in P: clear[max(0, p['ly'] - 3):p['ly'] + 5, max(0, p['lx'] - 5):p['lx'] + 6] = .15
    wet = np.minimum.reduce([far([l], 1) - L['width'][n_] for n_, l in water.items()] + [reach(n_, 1) for n_ in L['reaches']]); way = far(roads, 1); dabs = []
    for _ in range(150000):
        X, Z = r.random() * W, r.random() * H; i, j = int(Z), int(X)
        if not 0 < G[i, j] < 255 or wet[i, j] < .5 or way[i, j] < .6 or any(np.hypot(max(0, X - b[0]) / b[2], (Z - b[1]) / b[3]) < 1.35 for b in L['bays']): continue
        q = {a: b[i, j] for a, b in kindat.items()}; want = .03 * (q['rose'] + q['gold']) + .09 * q['gold'] * (.2 < q['st'] < 1.1) + .05 * q['barley'] + .03 * q['dry'] + .42 * q['coast'] + .035 * q['lava'] + .05 * q['oasis'] + .3 * q['pl']
        if r.random() > want * clear[i, j]: continue
        lush = max(q['pl'], q['coast']); dabs.append((Z, X, (.1 + .17 * r.random()) * (.75 + .5 * lush), lush, r.random()))
    for Z, X, s, lush, t in sorted(dabs):
        c = np.array((62, 96, 42) if lush > .4 else (122, 112, 62), float) * (.8 + .5 * t); p = lambda a, b: (int((X + a) * F * 8), int((Z + b) * F * 8)); R = lambda v: max(6, int(v * F * 8)); under = img[int(Z * F), int(X * F)] * np.array([.55, .52, .6])
        cv2.ellipse(img, p(-s * .9, s * .15), (R(s * 1.15), R(s * .55)), 0, 0, 360, under.tolist(), -1, cv2.LINE_AA, 3); cv2.ellipse(img, p(0, 0), (R(s), R(s * .86)), 0, 0, 360, (c * .62).tolist(), -1, cv2.LINE_AA, 3); cv2.ellipse(img, p(s * .2, -s * .16), (R(s * .7), R(s * .58)), 0, 0, 360, c.tolist(), -1, cv2.LINE_AA, 3); cv2.ellipse(img, p(s * .42, -s * .28), (R(s * .34), R(s * .27)), 0, 0, 360, np.minimum(255, c * 1.45 + 14).tolist(), -1, cv2.LINE_AA, 3)
    return img
if __name__ == '__main__':
    import time; t = time.time(); h, kinds, green = shape(); print('shaped', round(time.time() - t), 'highest', h.max())
    x = np.minimum(np.arange(2 * W + 1) * K // 2, W * K - 1); z = np.minimum(np.arange(2 * H + 1) * K // 2, H * K - 1); hh = cv2.GaussianBlur(h, (0, 0), 1.2); q = hh[np.ix_(z, x)]
    g2 = np.pad(G, 1, constant_values=0); same = np.ones((2 * H + 1, 2 * W + 1), bool); e = edge(K)[np.ix_(z, x)]; q = np.where(e < .8, 0, q); b = np.clip(np.round(q * 24), 0, 255).astype('u1'); b[q < .05] = 0; os.makedirs(out, exist_ok=True); open(f'{out}/relief.bin', 'wb').write(b.tobytes()); print('relief', b.shape, b.size, (b > 0).mean())
    look = f'{here}/../look.js'; js = open(look).read()
    import re
    for tag, v in (('seats', S), ('lines', L)): js = re.sub(rf'/\*{tag}\*/.*?/\*end\*/', lambda m: f'/*{tag}*/' + json.dumps(v, separators=(',', ':'), ensure_ascii=False) + '/*end*/', js, flags=re.S)
    open(look, 'w').write(js)
    if 'nopaint' in sys.argv: sys.exit()
    img = paint(h, kinds, green); im = Image.fromarray(img); im.save(f'{out}/ground.webp', quality=86, method=5); print('painted', round(time.time() - t), os.path.getsize(f'{out}/ground.webp'))
    if len(sys.argv) > 1: im.resize((W * 7, H * 7), Image.LANCZOS).save(sys.argv[1], quality=88)
