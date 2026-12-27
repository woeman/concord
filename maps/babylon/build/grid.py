#!/usr/bin/env python3
"""The board of the Babylon map: real places and real rivers, inside the round land of the Babylonian Map of the World.

    pip install numpy pillow
    python3 grid.py places.json ne_10m_rivers_lake_centerlines.geojson out.json [preview.png]

One cell is C['km'] kilometres, north at the top. Rivers are Natural Earth's (public domain). Each river cuts the land, and every
cell then goes to the nearest place on its own bank ('weight' gives a crowded place a little more room, or an empty one less). The round edge, the ring of water and the eight points are from the tablet.
"""
import base64, json, math, sys
import numpy as np
from PIL import Image, ImageDraw

C = json.load(open(sys.argv[1])); clon, clat = C['centre']; R0, WR, BY = C['ring'], C['water'], C['beyond']
half = R0 + WR + BY + C['margin']; W = H = 2 * half + 1
KM = C['km']; kx, ky = 111.32 * math.cos(math.radians(clat)) / KM, 110.9 / KM
at = lambda lon, lat: ((lon - clon) * kx + half + .5, (clat - lat) * ky + half + .5)
Y, X = np.mgrid[0:H, 0:W] + .5
dx, dy = X - half - .5, Y - half - .5; rad, ang = np.hypot(dx, dy), np.arctan2(dy, dx)
edge = R0 + C['wobble'] * (np.sin(ang * 5 + 1) * .5 + np.sin(ang * 11 + 2.2) * .3 + np.sin(ang * 19 + .4) * .2) - C['wobble'] * .6
land = rad < edge

# the rivers, a little smoothed, drawn at eight times the size so their width is even
S, im = 8, Image.new('L', (W * 8, H * 8)); d = ImageDraw.Draw(im); lines = {}
for f in json.load(open(sys.argv[2]))['features']:
    n, g = f['properties'].get('name'), f['geometry']
    if not g or n not in ('Tigris', 'Euphrates', 'Shatt al Hillah'): continue
    for c in g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]:
        p = np.array([at(*q[:2]) for q in c]); keep = (abs(p[:, 0] - half) < half * 1.3) & (abs(p[:, 1] - half) < half * 1.3)
        if keep.sum() < 2: continue
        p = p[np.nonzero(keep)[0][0]:np.nonzero(keep)[0][-1] + 1]
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; t = np.arange(0, s[-1], .5); p = np.c_[np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])]
        k = np.hanning(13); k /= k.sum(); q = np.c_[[np.convolve(np.pad(p[:, i], 6, mode='edge'), k, 'valid') for i in (0, 1)]].T
        lines.setdefault(n, []).append(q); r = C['river'] * S
        # a last stretch out to the ring, so that no river stops short of it
        d.line([tuple(v) for v in q * S], fill=255, width=int(2 * r), joint='curve')
        for v in q * S: d.ellipse([v[0] - r, v[1] - r, v[0] + r, v[1] + r], fill=255)
river = np.array(im.resize((W, H), Image.BOX)) > 127

names = list(C['places']); pts = {n: np.array(at(*C['places'][n])) for n in names}
def blobs(mask):
    seen, out = np.zeros_like(mask), []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        seen[y, x] = True; q = [(y, x)]
        for a, b in q:
            for c, e in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < H and 0 <= e < W and mask[c, e] and not seen[c, e]: seen[c, e] = True; q.append((c, e))
        out.append(q)
    return sorted(out, key=len, reverse=True)
dry = land & ~river; banks = [b for b in blobs(dry) if len(b) > 60]; bank = np.zeros((H, W), int)
for i, b in enumerate(banks):
    for y, x in b: bank[y, x] = i + 1
# each place belongs to the bank its town is really on; the few that sit in the river's pixels are told which
def side(n):
    x, y = pts[n]; w = C['bank'].get(n); m = bank > 0
    if w: m = m & ((Y < y - 3) & (abs(X - x) < 4) if w == 'north' else ((X > x + 1) if w == 'east' else (X < x - 1)) & (abs(Y - y) < 5))
    o = np.where(m, np.hypot(X - x, Y - y), 1e9); return bank.ravel()[o.argmin()]
on = {n: side(n) for n in names}
G = np.zeros((H, W), int)
rng = np.random.default_rng(5); no = [np.array(Image.fromarray(rng.random((H // s + 2, W // s + 2)).astype('f4')).resize((W, H), Image.BICUBIC)) - .5 for s in (9, 5)]
for i in range(1, len(banks) + 1):
    mine = [n for n in names if on[n] == i]
    if not mine: print('empty bank', i, len(banks[i - 1])); continue
    D = np.stack([(X + no[0] * 5 - pts[n][0]) ** 2 + (Y + no[1] * 4 - pts[n][1]) ** 2 - C['weight'].get(n, 0) / KM ** 2 for n in mine]); G[bank == i] = np.array([names.index(n) + 1 for n in mine])[D.argmin(0)][bank == i]
# stray cells join their neighbour
for v in range(1, len(names) + 1):
    for q in blobs(G == v)[1:]:
        s, n = set(q), {}
        for a, b in q:
            for c, e in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if (c, e) not in s and G[c, e] > 0: n[G[c, e]] = n.get(G[c, e], 0) + 1
        for a, b in q: G[a, b] = max(n, key=n.get) if n else 0

# beyond the bitter river: the clay, with nothing on it that can be played
G[rad > R0 + WR] = -1

out = []
for i, n in enumerate(names):
    M = np.pad(G == i + 1, 1); D = np.zeros(M.shape, int)
    while M.any(): D[M] += 1; M = M & np.roll(M, 1, 0) & np.roll(M, -1, 0) & np.roll(M, 1, 1) & np.roll(M, -1, 1)
    D = D[1:-1, 1:-1]; room = min(D.max(), 6); yy, xx = np.nonzero(D >= max(1, room * .8)); k = np.argmin((xx + .5 - pts[n][0]) ** 2 + (yy + .5 - pts[n][1]) ** 2)
    out.append({'n': n, 'lx': int(xx[k]), 'ly': int(yy[k]), 'cells': int((G == i + 1).sum()), 'adj': set(), 'off': round(float(np.hypot(xx[k] - pts[n][0], yy[k] - pts[n][1])), 1)})
for A, B in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
    for a, b in set(zip(A[(A != B) & (A > 0) & (B > 0)].tolist(), B[(A != B) & (A > 0) & (B > 0)].tolist())): out[a - 1]['adj'].add(b - 1); out[b - 1]['adj'].add(a - 1)
for o in out: o['adj'] = sorted(o['adj'])
# where each crossing meets the water: the narrowest place between the two lands
cross = []
for a, b in C['crossings']:
    A, B = [np.argwhere(G == names.index(n) + 1) for n in (a, b)]; mid = (pts[a] + pts[b]) / 2
    best = None
    for p in A[::1]:
        e = np.hypot(*(B - p).T); j = e.argmin(); c = (p + B[j]) / 2; s = e[j] + .08 * np.hypot(c[1] - mid[0], c[0] - mid[1])
        if best is None or s < best[0]: best = (s, p, B[j], e[j])
    _, p, q, w = best; cross.append([a, b, [round(float(v), 1) for v in (p[1] + .5, p[0] + .5, q[1] + .5, q[0] + .5)]]); print(f'{a} to {b}: {w:.1f} cells of water')
flat, runs, i = G.ravel().tolist(), bytearray(), 0
while i < len(flat):
    j = i
    while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
    runs += bytes([255 if flat[i] < 0 else flat[i], j - i]); i = j
for n, p in C['outside'].items():
    x, y = at(*p); print(n, 'is outside the round:', not land[int(y), int(x)])
json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(runs)).decode(), 'provinces': out, 'cross': cross, 'ring': [half + .5, R0, WR, BY],
           'rivers': {n: [[[round(float(v), 1) for v in p] for p in q[::6]] for q in l] for n, l in lines.items()}}, open(sys.argv[3], 'w'), ensure_ascii=False)
print(W, H, len(runs), 'bytes'); [print(o['n'], o['cells'], (o['lx'], o['ly']), o['off'], ', '.join(names[a] for a in o['adj'])) for o in out]
if len(sys.argv) > 4:
    pal = rng.integers(90, 230, (len(names) + 1, 3)); im = pal[np.clip(G, 0, None)].astype('u1'); im[G == 0] = (40, 80, 140); im[G < 0] = (170, 150, 120)
    im = Image.fromarray(im).resize((W * 5, H * 5), 0); d = ImageDraw.Draw(im)
    for o in out: d.text((o['lx'] * 5 - 20, o['ly'] * 5), o['n'], fill='black'); d.ellipse([o['lx'] * 5 - 3, o['ly'] * 5 - 6, o['lx'] * 5 + 3, o['ly'] * 5], fill='red')
    for a, b, c in cross: d.line([v * 5 for v in c], fill='white', width=6)
    im.save(sys.argv[4])
