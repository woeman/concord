"""python3 maps/palmyra/build/board.py [picture.png]
Softens the draft Syria board so that it follows land, not a border of today, and writes board.json beside this file.
Each cell looks up the draft through a slow wobble. The coast keeps its own shape. The far north-east tip is rounded off.
Rivers and roads (degrees, from helpers/maps/layouts.json) go through the same wobble and come out in board cells."""
import base64, json, math, os, sys
import numpy as np
from scipy import ndimage as nd
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.join(here, '../../..')
old = json.load(open(f'{root}/helpers/maps/boards/syr.json')); lay = json.load(open(f'{root}/helpers/maps/layouts.json')); lay = lay.get('maps', lay)['syr']
W, H = old['W'], old['H']; raw = base64.b64decode(old['g']); G = np.concatenate([np.full(raw[i + 1], raw[i]) for i in range(0, len(raw), 2)]).reshape(H, W).astype(int)
names = [p['n'] for p in old['provinces']]; N = {n: i + 1 for i, n in enumerate(names)}
rng = np.random.default_rng(272)
def slow(s):
    a = nd.gaussian_filter(rng.standard_normal((H + 80, W + 80)), s)[40:-40, 40:-40]; return a / np.abs(a).max()
zz, xx = np.mgrid[0:H, 0:W].astype(float)
calm = np.clip((xx - 26) / 26, 0, 1)                      # nothing moves at the sea
dx = (slow(11) * 9 + slow(4.5) * 2.6) * calm; dz = (slow(11) * 9 + slow(4.5) * 2.6) * calm
def at(f, x, z): return float(nd.map_coordinates(f, [[z], [x]], order=1, mode='nearest')[0])
sx = np.clip(np.round(xx + dx), 0, W - 1).astype(int); sz = np.clip(np.round(zz + dz), 0, H - 1).astype(int); B = G[sz, sx]
# round the tip and the straight runs of the outline, leaving the coast alone
land = (B > 0) & (B < 255); tip = (xx - 192) ** 2 / 27 ** 2 + (zz - 34) ** 2 / 24 ** 2 > 1; B[(B == N['Nagar']) & tip & (xx > 196)] = 255
land = (B > 0) & (B < 255); near = nd.binary_dilation(B == 0, iterations=14); s = nd.gaussian_filter(land.astype(float), 3.2) > .5
B[land & ~s & ~near] = 255; grow = s & ~land & ~near & (B == 255)
idx = nd.distance_transform_edt(~((B > 0) & (B < 255)), return_indices=True)[1]; B[grow] = B[idx[0][grow], idx[1][grow]]
B[:3] = np.where(B[:3] == 0, 0, 255); B[-3:] = np.where(B[-3:] == 0, 0, 255); B[:, -3:] = 255
# room for the capital: the oasis is the heart of the board
B[((xx - 100) / 20.5) ** 2 + ((zz - 128) / 18.5) ** 2 < 1 + .12 * np.sin(np.arctan2(zz - 128, xx - 100) * 5 + 1)] = N['Palmyra']
for n, x, z, r in (('Dura-Europos', 170, 109.5, 7.4), ('Mari', 169.5, 131, 7)): B[((xx - x) ** 2 + (zz - z) ** 2 < r * r) & (B > 0)] = N[n]
# every land in one piece, with smoothed borders
for _ in range(3):
    votes = np.stack([nd.uniform_filter((B == k + 1).astype(float), 5) for k in range(len(names))]); in_ = (B > 0) & (B < 255); B = np.where(in_, votes.argmax(0) + 1, B)
for k in range(len(names)):
    l, n = nd.label(B == k + 1)
    if n > 1:
        big = 1 + np.argmax(nd.sum(B == k + 1, l, range(1, n + 1))); stray = (l > 0) & (l != big); keep = (B > 0) & (B < 255) & ~stray; idx = nd.distance_transform_edt(~keep, return_indices=True)[1]; B[stray] = B[idx[0][stray], idx[1][stray]]
CUT = (slice(0, 218), slice(0, 222)); B = B[CUT].copy(); B[-3:] = np.where(B[-3:] == 0, 0, 255); B[:, -3:] = 255; H, W = B.shape
# where the towns and lines go
def moved(x, z):
    a, b = x, z
    for _ in range(40): a, b = x - at(dx, a, b), z - at(dz, a, b)
    return a, b
w, n_, kx, kz = old['scale'] if len(old['scale']) == 4 else (None,) * 4
west, north = old['scale'][0], old['scale'][1]; fx = old['scale'][2]; fz = old['scale'][3]
cell = lambda lon, lat: ((lon - west) * fx, (north - lat) * fz)
LABEL = json.load(open(f'{here}/labels.json')) if os.path.exists(f'{here}/labels.json') else {}
SEAT = json.load(open(f'{here}/seats.json'))
P = []
for k, p in enumerate(old['provinces']):
    m = B == k + 1; d = nd.distance_transform_edt(m); x, z = LABEL.get(p['n']) or moved(p['lx'], p['ly']); x, z = int(round(x)), int(round(z))
    # as near the wished place as the border allows, and clear of every sight (the nameplate hangs to the south, so sights below need more room)
    zz_, xx_ = np.mgrid[0:H, 0:W]; cost = np.hypot(xx_ - x, zz_ - z) + 1e4 * ~m + 30 * np.clip(5.2 - d, 0, 9)
    for sx_, sz_, sr, *_ in SEAT[p['n']].values():
        need = sr + 4.4; u, v = xx_ + .5 - sx_, zz_ + .5 - sz_; away = np.hypot(u, v * np.where(v < 0, .86, 1)); cost += 22 * np.clip(need - away, 0, 99)
    z, x = np.unravel_index(cost.argmin(), cost.shape)
    P.append({'n': p['n'], 'lx': int(x), 'ly': int(z), 'cells': int(m.sum()), 'room': round(float(d[z, x]), 1)})
adj = [set() for _ in P]
for a, b in ((B[:, :-1], B[:, 1:]), (B[:-1], B[1:])):
    for u, v in {(int(u), int(v)) for u, v in zip(a[(a != b)], b[(a != b)])}:
        if 0 < u < 255 and 0 < v < 255: adj[u - 1].add(v - 1); adj[v - 1].add(u - 1)
for p, q in zip(P, adj): p['adj'] = sorted(q)
f = B.ravel(); out = bytearray(); i = 0
while i < len(f):
    j = i
    while j < len(f) and f[j] == f[i] and j - i < 255: j += 1
    out += bytes((int(f[i]), j - i)); i = j
lines = {n: [[round(c, 1) for c in moved(*cell(*q))] for q in pts] for n, pts in lay['rivers']}
roads = [[[round(c, 1) for c in moved(*cell(*q))] for q in pts] for pts in lay['roads']]
json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(out)).decode(), 'provinces': P, 'rivers': lines, 'roads': roads}, open(f'{here}/board.json', 'w'))
for p in P: print(p['n'], p['lx'], p['ly'], p['cells'], 'room', p['room'], 'next to', len(p['adj']))
if len(sys.argv) > 1:
    from PIL import Image, ImageDraw
    K = 6; r = np.random.default_rng(5); C = np.vstack([[[40, 80, 120]], r.integers(110, 230, (len(names), 3)), np.full((256 - len(names) - 1, 3), 190)]).astype('uint8'); im = Image.fromarray(np.kron(C[B], np.ones((K, K, 1), 'uint8'))); d = ImageDraw.Draw(im)
    for x in range(0, W, 10): d.line([x * K, 0, x * K, H * K], fill=(0, 0, 0) if x % 50 == 0 else (120, 120, 120)); d.text((x * K + 2, 2), str(x), fill=(255, 0, 0))
    for z in range(0, H, 10): d.line([0, z * K, W * K, z * K], fill=(0, 0, 0) if z % 50 == 0 else (120, 120, 120)); d.text((2, z * K + 2), str(z), fill=(255, 0, 0))
    for pts in lines.values(): d.line([(x * K, z * K) for x, z in pts], fill=(0, 60, 200), width=4)
    for pts in roads: d.line([(x * K, z * K) for x, z in pts], fill=(120, 60, 0), width=3)
    S = json.load(open(f'{here}/seats.json'))
    for p in P:
        for k, (x, z, r, *_) in S[p['n']].items():
            m = B == names.index(p['n']) + 1; e = nd.distance_transform_edt(m)[int(z), int(x)]; d.ellipse([(x - r) * K, (z - r) * K, (x + r) * K, (z + r) * K], outline=(200, 0, 0), width=3); d.text((x * K - 20, z * K), k, fill=(120, 0, 0))
            if e < r * .9: print('TIGHT', p['n'], k, round(float(e), 1), r)
    for p in P: d.ellipse([p['lx'] * K - 6, p['ly'] * K - 6, p['lx'] * K + 6, p['ly'] * K + 6], fill=(255, 255, 255)); d.text((p['lx'] * K - 20, p['ly'] * K + 8), p['n'], fill=(0, 0, 0))
    im.save(sys.argv[1])
