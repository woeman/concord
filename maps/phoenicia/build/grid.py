#!/usr/bin/env python3
"""The board of the Phoenicia map: thirty real places on the real coast of Lebanon and its neighbours.

    pip install shapely numpy pillow
    npm pack world-atlas@2        (Natural Earth's borders and coasts, public domain, as TopoJSON)
    python3 grid.py places.json countries-10m.json out.json [preview.png]

One cell is C['km'] kilometres, north at the top. Coasts and the edge of Lebanon are Natural Earth's. The lines between places are
ours, drawn by nearness. Three things are bent so that they can be played, and NOTES.md says so: the islands of Tyre and Arwad are drawn much larger
than life and a little further out, and the east of Cyprus is brought nearer.
"""
import base64, json, math, sys
import numpy as np, shapely, shapely.affinity
from PIL import Image, ImageDraw
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union

C = json.load(open(sys.argv[1])); A = json.load(open(sys.argv[2])); KM = C['km']
kx, ky = 111.32 * math.cos(math.radians((C['south'] + C['north']) / 2)) / KM, 110.9 / KM
W, H = round((C['east'] - C['west']) * kx), round((C['north'] - C['south']) * ky)
at = lambda lon, lat: ((lon - C['west']) * kx, (C['north'] - lat) * ky)

# TopoJSON: arcs of whole-number steps, shared between neighbours
s, t = A['transform']['scale'], A['transform']['translate']; arcs = [(np.cumsum(np.array(a), 0) * s + t) for a in A['arcs']]
def ring(ids):
    p = []
    for i in ids: a = arcs[i] if i >= 0 else arcs[~i][::-1]; p += a.tolist() if not p else a.tolist()[1:]
    return p
def country(name):
    g = next(g for g in A['objects']['countries']['geometries'] if g['properties']['name'] == name); polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    return unary_union([Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0) for p in polys])
view = box(C['west'] - 1, C['south'] - 1, C['east'] + 1, C['north'] + 1)
leb, syr = country('Lebanon'), country('Syria').intersection(view)
near = unary_union([leb, syr] + [country(n).intersection(view) for n in ('Israel', 'Palestine', 'Jordan', 'Turkey')])
x0, x1, y0, y1 = C['cyprus']['keep']; cy = unary_union([country('Cyprus'), country('N. Cyprus')] + [country(g['properties']['name']) for g in A['objects']['countries']['geometries'] if g['properties']['name'] in ('Cyprus No Mans Area', 'Dhekelia', 'Akrotiri', 'Dhekelia Sovereign Base Area', 'Cyprus U.N. Buffer Zone')]).buffer(.012).buffer(-.012)
dx, dy = C['cyprus']['move']; cy = shapely.affinity.translate(cy, dx, dy)

Y, X = np.mgrid[0:H, 0:W] + .5; lon, lat = C['west'] + X / kx, C['north'] - Y / ky
inside = lambda g: (shapely.prepare(g), shapely.contains_xy(g, lon, lat))[1]
S = C['syria']; mine = inside(leb) | (inside(syr) & (lat > S['south']) & (lat < S['north']) & (lon < S['east'])); other = inside(near) & ~mine
cyl = inside(cy); cym = cyl & (lon > x0 + dx) & (lon < x1 + dx) & (lat > y0 + dy) & (lat < y1 + dy)
names = list(C['places']); pts = {n: np.array(at(*C['places'][n])) for n in names}
for n in ('Kition', 'Salamis'): pts[n] = np.array(at(C['places'][n][0] + dx, C['places'][n][1] + dy))
rng = np.random.default_rng(7); no = [np.array(Image.fromarray(rng.random((H // s + 2, W // s + 2)).astype('f4')).resize((W, H), Image.BICUBIC)) - .5 for s in (10, 9)]
def nearest(mask, who, bend=5.5):
    D = np.stack([(X + no[0] * bend - pts[n][0]) ** 2 + (Y + no[1] * bend - pts[n][1]) ** 2 - C['weight'].get(n, 0) for n in who]); return np.where(mask, np.array([names.index(n) + 1 for n in who])[D.argmin(0)], 0)
G = np.zeros((H, W), int); G[other] = -1; G[cyl] = -1
main = [n for n in names if n not in ('Tyre', 'Arwad', 'Kition', 'Salamis')]; g = nearest(mine, main); G[g > 0] = g[g > 0]; g = nearest(cym, ['Kition', 'Salamis']); G[g > 0] = g[g > 0]
for n, (a, b, rx, ry) in C['islands'].items(): # an island: an uneven oval with clear water all round
    x, y = at(a, b); q = np.arctan2(Y - y, X - x); r = np.hypot((X - x) / rx, (Y - y) / ry) / (1 + .09 * np.sin(3 * q + 1) + .06 * np.sin(5 * q)); G[(r < 1.62) & (G != 0) & (r >= 1)] = 0; G[r < 1] = names.index(n) + 1; pts[n] = np.array((x, y))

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
for _ in range(2):
    for v in [-1] + list(range(1, len(names) + 1)):
        for k, q in enumerate(blobs(G == v)):
            if v > 0 and k == 0 or v < 0 and len(q) > 40: continue
            s_, n = set(q), {}
            for a, b in q:
                for c, e in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if 0 <= c < H and 0 <= e < W and (c, e) not in s_: n[G[c, e]] = n.get(G[c, e], 0) + 1
            land = {a: b for a, b in n.items() if a > 0} or n; to = max(land, key=land.get)
            for a, b in q: G[a, b] = to
for q in blobs(G == 0)[1:]: # puddles
    n = {}
    for a, b in q:
        for c, e in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if 0 <= c < H and 0 <= e < W and G[c, e] > 0: n[G[c, e]] = n.get(G[c, e], 0) + 1
    if n and len(q) < 60:
        for a, b in q: G[a, b] = max(n, key=n.get)

out = []
for i, n in enumerate(names):
    M = np.pad(G == i + 1, 1); D = np.zeros(M.shape, int)
    while M.any(): D[M] += 1; M = M & np.roll(M, 1, 0) & np.roll(M, -1, 0) & np.roll(M, 1, 1) & np.roll(M, -1, 1)
    D = D[1:-1, 1:-1]; room = min(D.max(), 6); yy, xx = np.nonzero(D >= max(1, room * .8)); k = np.argmin((xx + .5 - pts[n][0]) ** 2 + (yy + .5 - pts[n][1]) ** 2)
    if n in C.get('town', {}): xx, yy, k = [C['town'][n][0]], [C['town'][n][1]], 0 # a town set by hand, to leave room for the city itself
    out.append({'n': n, 'lx': int(xx[k]), 'ly': int(yy[k]), 'cells': int((G == i + 1).sum()), 'adj': set()})
for P, Q in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
    m = (P != Q) & (P > 0) & (Q > 0)
    for a, b in set(zip(P[m].tolist(), Q[m].tolist())): out[a - 1]['adj'].add(b - 1); out[b - 1]['adj'].add(a - 1)
for o in out: o['adj'] = sorted(o['adj'])
flat, runs, i = G.ravel().tolist(), bytearray(), 0
while i < len(flat):
    j = i
    while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
    runs += bytes([255 if flat[i] < 0 else flat[i], j - i]); i = j
json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(runs)).decode(), 'provinces': out, 'scale': [C['west'], C['north'], kx, ky]}, open(sys.argv[3], 'w'), ensure_ascii=False)
print(W, H, len(runs), 'bytes'); [print(o['n'], o['cells'], (o['lx'], o['ly']), ', '.join(names[a] for a in o['adj'])) for o in out]
if len(sys.argv) > 4:
    pal = rng.integers(100, 230, (len(names) + 1, 3)); im = pal[np.clip(G, 0, None)].astype('u1'); im[G == 0] = (50, 60, 120); im[G < 0] = (170, 165, 150)
    im = Image.fromarray(im).resize((W * 5, H * 5), 0); d = ImageDraw.Draw(im)
    for o in out: d.text((o['lx'] * 5 - 20, o['ly'] * 5 + 4), o['n'], fill='black'); d.ellipse([o['lx'] * 5 - 1, o['ly'] * 5 - 1, o['lx'] * 5 + 5, o['ly'] * 5 + 5], fill='red')
    im.save(sys.argv[4])
