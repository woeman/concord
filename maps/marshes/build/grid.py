#!/usr/bin/env python3
"""Draws the marshes board: rivers and marsh pools are water, and territories stop at the river banks.

    pip install shapely numpy
    python3 -I grid.py places.json <folder of Natural Earth 10m GeoJSON> out.json

Writes the same out.json as maps/iran/build/grid.py, so maps/iran/build/make.mjs joins it to words.mjs.
"""
import base64, heapq, json, math, sys
import numpy as np, shapely
from shapely.geometry import shape
from shapely.ops import unary_union

C, D = json.load(open(sys.argv[1])), sys.argv[2].rstrip('/') + '/'
def load(name):
    for f in json.load(open(D + name + '.geojson'))['features']:
        if f['geometry']: yield f['properties'], shape(f['geometry'])
gov = {k: None for k in C['governorates']}
for p, g in load('ne_admin_1_states_provinces'):
    for k, iso in C['governorates'].items():
        if p.get('iso_3166_2') == iso: gov[k] = g.buffer(0)
west, _, east, north = unary_union(list(gov.values())).bounds
south, m = C['south'], C['margin']
sq = math.cos(math.radians((south + north) / 2))
per = (C['size'] - 2 * m) / (north - south)
W, H = round((east - west) * sq * per) + 2 * m, C['size']
xs, ys = west + (np.arange(W) + .5 - m) / per / sq, north - (np.arange(H) + .5 - m) / per
X, Y = np.meshgrid(xs, ys)
inside = lambda g: shapely.contains_xy(g, X, Y)
to = lambda q: ((q[0] - west) * sq * per + m, (north - q[1]) * per + m)

rng = np.random.default_rng(C['seed'])
def noise(step):                                    # smooth noise, about -1 to 1, one bump every `step` cells
    a = rng.uniform(-1, 1, (H // step + 3, W // step + 3)); y, x = np.arange(H) / step, np.arange(W) / step
    s = lambda t: t * t * (3 - 2 * t); yi, xi = y.astype(int), x.astype(int); fy, fx = s(y - yi)[:, None], s(x - xi)[None]
    g = lambda i, j: a[np.ix_(yi + i, xi + j)]
    return (g(0, 0) * (1 - fx) + g(0, 1) * fx) * (1 - fy) + (g(1, 0) * (1 - fx) + g(1, 1) * fx) * fy

land = np.zeros((H, W), bool)
for p, g in load('ne_admin_0_countries'):
    if g.bounds[2] > xs[0] and g.bounds[0] < xs[-1] and g.bounds[3] > ys[-1] and g.bounds[1] < ys[0]: land |= inside(g.buffer(0))
where = np.full((H, W), '', object)
for k, g in gov.items(): where[inside(g)] = k
edge = south + .035 * (noise(8)[0] + 1)             # the desert south of here is off the board; a soft edge, not a ruled one
where[Y < edge[None, :]] = ''
play = where != ''

# rivers: every cell close to the line
water = np.zeros((H, W), bool); cell = 1 / per
grid_xy = shapely.points(X * sq, Y)
for p, g in load('ne_rivers_lake_centerlines'):
    wide = next((w for n, w in C['rivers'].items() if (p.get('name') or '').startswith(n)), 0)
    if not wide: continue
    line = shapely.transform(g, lambda c: np.column_stack([c[:, 0] * sq, c[:, 1]]))
    water |= shapely.distance(grid_xy, line) < wide * cell
river = water.copy()

names = list(C['places']); home = [C['places'][n]['in'] for n in names]
G = np.where(land, -1, 0); free = play & ~river; G[play & river] = 0
G[~play & river & land] = -1
# towns take the land nearest to them, walking, never crossing water or a governorate's border
rough = np.exp(C['wobble'] * (noise(4) * .5 + noise(9) * .6))   # easy and hard ground, so borders wander
best = np.full((H, W), np.inf); own = np.full((H, W), -1); q = []
def dry(pt, k):
    x, y = to(pt); yy, xx = np.nonzero(free & (where == k)); i = np.argmin((xx + .5 - x) ** 2 + (yy + .5 - y) ** 2); return int(yy[i]), int(xx[i])
for i, n in enumerate(names):
    for pt in [C['places'][n]['at']] + C['places'][n].get('also', []):
        y, x = dry(pt, home[i]); best[y, x] = 0; own[y, x] = i; q.append((0., y, x, i))
heapq.heapify(q)
while q:
    d, y, x, i = heapq.heappop(q)
    if d > best[y, x] or own[y, x] != i: continue
    for dy, dx, s in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (-1, -1, 1.414)):
        a, b = y + dy, x + dx
        if not (0 <= a < H and 0 <= b < W) or not free[a, b] or where[a, b] != home[i]: continue
        if dy and dx and not (free[y, b] and free[a, x]): continue
        e = d + s * (rough[y, x] + rough[a, b]) / 2
        if e < best[a, b]: best[a, b] = e; own[a, b] = i; heapq.heappush(q, (e, a, b, i))
G[free] = own[free] + 1                              # -1+1 = 0: land no town can walk to, settled below

def blobs(mask):
    seen, out = np.zeros_like(mask), []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        seen[y, x] = True; r = [(y, x)]
        for a, b in r:
            for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if 0 <= c < H and 0 <= d < W and mask[c, d] and not seen[c, d]: seen[c, d] = True; r.append((c, d))
        out.append(r)
    return sorted(out, key=len, reverse=True)
def touch(r):
    s, n = set(r), {}
    for a, b in r:
        for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
            if 0 <= c < H and 0 <= d < W and (c, d) not in s: n[G[c, d]] = n.get(G[c, d], 0) + 1
    return n
for r in blobs(free & (own < 0)):                    # slips of bank cut off by a river
    n = {k: v for k, v in touch(r).items() if k > 0} or touch(r); new = max(n, key=n.get)
    print('cut off:', len(r), 'cells near', round(xs[r[0][1]], 2), round(ys[r[0][0]], 2), 'to', names[new-1] if new > 0 else new)
    for a, b in r: G[a, b] = new
for i in range(len(names)):                          # stray bits
    for r in blobs(G == i + 1)[1:]:
        n = {k: v for k, v in touch(r).items() if k > 0}
        if len(r) > 25: print('two parts:', names[i], len(r))
        if len(r) <= 25: 
            for a, b in r: G[a, b] = max(n, key=n.get) if n else 0

# Lake Hammar and the marsh pools: water inside marsh territories, never on a border, never cutting one in two
pool = np.zeros((H, W), bool); wet = noise(4) + .55 * noise(7)
for p, g in load('ne_lakes'):
    if p.get('name') == 'Lake Hammar': lake = inside(g.buffer(0))
for n, share in C['ponds'].items():
    i = names.index(n) + 1; M = G == i
    deep = M.copy()
    for ax in (0, 1):
        for s in (1, -1, 2, -2): deep &= np.roll(M, s, ax)
    x, y = to(C['places'][n]['at']); score = wet + .9 * lake
    score[(np.arange(W)[None] - x) ** 2 + (np.arange(H)[:, None] - y) ** 2 < 36] = -9
    v = np.sort(score[deep])[::-1]; cut = v[int(share * M.sum())]
    for r in blobs(deep & (score > cut)):
        if len(r) < 3: continue
        for a, b in r: G[a, b] = 0
        if len(blobs(G == i)) > 1:
            for a, b in r: G[a, b] = i

out = []
for i, n in enumerate(names):
    M = np.pad(G == i + 1, 1); Z = np.zeros(M.shape, int)
    while M.any(): Z[M] += 1; M = M & np.roll(M, 1, 0) & np.roll(M, -1, 0) & np.roll(M, 1, 1) & np.roll(M, -1, 1)
    Z = Z[1:-1, 1:-1]; room = min(Z.max(), 6); x, y = to(C['places'][n]['at']); yy, xx = np.nonzero(Z >= max(1, room * .8))
    k = np.argmin((xx + .5 - x) ** 2 + (yy + .5 - y) ** 2)
    out.append({'n': n, 'lx': int(xx[k]), 'ly': int(yy[k]), 'cells': int((G == i + 1).sum()), 'adj': set()})
for A, B in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
    k = (A != B) & (A > 0) & (B > 0)
    for a, b in set(zip(A[k].tolist(), B[k].tolist())): out[a-1]['adj'].add(b-1); out[b-1]['adj'].add(a-1)
for o in out: o['adj'] = sorted(o['adj'])
flat, runs, i = G.ravel().tolist(), bytearray(), 0
while i < len(flat):
    j = i
    while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
    runs += bytes([255 if flat[i] < 0 else flat[i], j - i]); i = j
json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(runs)).decode(), 'provinces': out, 'box': [west, south, east, north]}, open(sys.argv[3], 'w'), ensure_ascii=False)
print(W, H, len(runs), 'bytes'); [print(o['n'], o['cells'], o['lx'], o['ly'], '|', ', '.join(names[a] for a in o['adj'])) for o in out]
