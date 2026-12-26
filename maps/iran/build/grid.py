#!/usr/bin/env python3
"""Turn openly licensed boundaries into the grid a Vassalia map needs. Works for any country.

    pip install shapely numpy
    python3 grid.py settings.json out.json

settings.json (paths are from the folder you run in):
  provinces   GeoJSON of the provinces                      country  [property, value] to keep, or leave out for all
  countries   GeoJSON of the world's countries (for coasts) name     the property that holds a province's name
  lakes       GeoJSON of lakes, and which to draw as water: ["file", "name", ...] (optional)
  size        cells on the longer side                      margin   blank cells around the edge
  cities      {"Fars": [52.53, 29.61], ...}: the town each province's label should sit near, and the province order
  smallest    islands with fewer cells than this are dropped

out.json: { W, H, g, provinces: [{ n, lx, ly, cells, adj }], box: [west, south, east, north] }
"""
import base64, json, math, sys
import numpy as np, shapely
from shapely.geometry import shape
from shapely.ops import unary_union

C = json.load(open(sys.argv[1]))
load = lambda p: json.load(open(p))['features']
want = C.get('country')
parts = {}
for f in load(C['provinces']):
    if want and f['properties'].get(want[0]) != want[1]: continue
    parts.setdefault(f['properties'][C['name']], []).append(shape(f['geometry']).buffer(0))
names = list(C['cities'])
assert set(names) == set(parts), set(names) ^ set(parts)
prov = [unary_union(parts[n]) for n in names]
west, south, east, north = unary_union(prov).bounds
squeeze = math.cos(math.radians((south + north) / 2))
m, size = C.get('margin', 5), C['size']
per = (size - 2 * m) / max((east - west) * squeeze, north - south)            # cells per degree of latitude
W, H = round((east - west) * squeeze * per) + 2 * m, round((north - south) * per) + 2 * m
xs = west + (np.arange(W) + 0.5 - m) / per / squeeze
ys = north - (np.arange(H) + 0.5 - m) / per
X, Y = np.meshgrid(xs, ys)

# 0 sea, -1 other countries, 1.. provinces
land = np.zeros((H, W), bool)
for f in load(C['countries']):
    g = shape(f['geometry'])
    if g.bounds[2] < xs[0] or g.bounds[0] > xs[-1] or g.bounds[3] < ys[-1] or g.bounds[1] > ys[0]: continue
    g = g.buffer(0); shapely.prepare(g); land |= shapely.contains_xy(g, X, Y)
G = np.where(land, -1, 0)
for i, g in enumerate(prov):
    shapely.prepare(g); G[shapely.contains_xy(g, X, Y)] = i + 1
if C.get('lakes'):
    for f in load(C['lakes'][0]):
        if f['properties'].get('name') in C['lakes'][1:]:
            g = shape(f['geometry']).buffer(0); shapely.prepare(g); G[shapely.contains_xy(g, X, Y)] = 0

def blobs(mask):
    seen, out = np.zeros_like(mask), []
    for y, x in zip(*np.nonzero(mask)):
        if seen[y, x]: continue
        seen[y, x] = True; q = [(y, x)]
        for a, b in q:
            for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if 0 <= c < H and 0 <= d < W and mask[c, d] and not seen[c, d]: seen[c, d] = True; q.append((c, d))
        out.append(q)
    return sorted(out, key=len, reverse=True)
def around(q):
    n = {}
    for a, b in q:
        for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
            if 0 <= c < H and 0 <= d < W and (c, d) not in q: n[G[c, d]] = n.get(G[c, d], 0) + 1
    return n

# slivers between two sets of borders: gaps and stray bits go to whatever they touch most
for v in [-1, 0] + list(range(1, len(names) + 1)):
    for k, q in enumerate(blobs(G == v)):
        if v > 0 and k == 0: continue
        if len(q) >= C.get('smallest', 6): continue
        n = around(set(q))
        if v > 0 and set(n) == {0}: new = 0                                     # a tiny island
        else:
            near = {a: b for a, b in n.items() if a > 0} or n
            new = max(near, key=near.get)
        for a, b in q: G[a, b] = new

# where the town stands: near the real city, but well inside the province
out = []
for i, n in enumerate(names):
    M = np.pad(G == i + 1, 1); D = np.zeros(M.shape, int); d = 0
    while M.any(): D[M] += 1; M = M & np.roll(M, 1, 0) & np.roll(M, -1, 0) & np.roll(M, 1, 1) & np.roll(M, -1, 1)
    D = D[1:-1, 1:-1]; room = min(D.max(), C.get('room', 6))
    lon, lat = C['cities'][n]; cx, cy = (lon - west) * squeeze * per + m, (north - lat) * per + m
    yy, xx = np.nonzero(D >= max(1, room * 0.8))
    k = np.argmin((xx + 0.5 - cx) ** 2 + (yy + 0.5 - cy) ** 2)
    out.append({'n': n, 'lx': int(xx[k]), 'ly': int(yy[k]), 'cells': int((G == i + 1).sum()), 'adj': set()})
for A, B in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
    for a, b in set(zip(A[(A != B) & (A > 0) & (B > 0)].tolist(), B[(A != B) & (A > 0) & (B > 0)].tolist())):
        out[a-1]['adj'].add(b-1); out[b-1]['adj'].add(a-1)
for o in out: o['adj'] = sorted(o['adj'])

flat, runs = G.ravel().tolist(), bytearray()
i = 0
while i < len(flat):
    j = i
    while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
    runs += bytes([255 if flat[i] < 0 else flat[i], j - i]); i = j
json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(runs)).decode(), 'provinces': out,
           'box': [west, south, east, north]}, open(sys.argv[2], 'w'), ensure_ascii=False)
print(W, H, len(runs), 'bytes'); [print(o['n'], o['cells'], o['lx'], o['ly'], ', '.join(names[a] for a in o['adj'])) for o in out]
