#!/usr/bin/env python3
"""The country round the board, so that Ur looks out on desert and only Basra on the sea. Writes ../beyond.js.

    python3 -I beyond.py places.json <folder of Natural Earth 10m GeoJSON> <out.json from grid.py> ../beyond.js

One cell here is one cell of the board. 0 the Gulf, 1 dry land, 2 a river or lake. The same coast and rivers as the board: Natural Earth, public domain.
"""
import base64, json, math, sys
import numpy as np, shapely
from shapely.geometry import shape, box
C, D, O = json.load(open(sys.argv[1])), sys.argv[2].rstrip('/') + '/', json.load(open(sys.argv[3]))
west, south, east, north = O['box']; m, PAD = C['margin'], 170; W, H = O['W'], O['H']
sq = math.cos(math.radians((south + north) / 2)); per = (C['size'] - 2 * m) / (north - south)
xs, ys = west + (np.arange(-PAD, W + PAD) + .5 - m) / per / sq, north - (np.arange(-PAD, H + PAD) + .5 - m) / per
X, Y = np.meshgrid(xs, ys); view = box(xs[0], ys[-1], xs[-1], ys[0]); A = np.zeros(X.shape, int)
def load(name):
    for f in json.load(open(D + name + '.geojson'))['features']:
        if f['geometry']:
            g = shape(f['geometry'])
            if g.intersects(view): yield f['properties'], g
for p, g in load('ne_admin_0_countries'): A[shapely.contains_xy(g.buffer(0).intersection(view), X, Y)] = 1
pts = shapely.points(X * sq, Y)
for p, g in load('ne_rivers_lake_centerlines'):
    if 'Canal' in (p.get('name') or '') and 'Gharraf' not in p['name']: continue
    big = any((p.get('name') or '').startswith(n) for n in ('Tigris', 'Euphrates', 'Shatt'))
    line = shapely.transform(g.intersection(view), lambda c: np.column_stack([c[:, 0] * sq, c[:, 1]]))
    A[(shapely.distance(pts, line) < (1.3 if big else .8) / per) & (A == 1)] = 2
for p, g in load('ne_lakes'): A[shapely.contains_xy(g.buffer(0).intersection(view), X, Y) & (A == 1)] = 2
flat, runs, i = A.ravel().tolist(), bytearray(), 0
while i < len(flat):
    j = i
    while j < len(flat) and flat[j] == flat[i] and j - i < 85: j += 1
    runs.append(flat[i] * 85 + j - i - 1); i = j
open(sys.argv[4], 'w').write('// The country round the board: 0 the Gulf, 1 dry land, 2 a river or lake, in runs of up to 85. Made by build/beyond.py from Natural Earth (public domain).\n'
    f"const AHWAR_BEYOND = {{ pad: {PAD}, w: {len(xs)}, h: {len(ys)}, runs: '{base64.b64encode(bytes(runs)).decode()}' }};\n")
print(len(xs), len(ys), len(runs), 'bytes', np.bincount(A.ravel()))
