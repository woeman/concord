"""Where every sight stands, and where each land's town and number go, so that no city hides behind its own crest.
python seats.py   reads helpers/maps/boards/isr.json, writes board.json and seats.json beside this file. Same result every time."""
import json, base64, math, os
import numpy as np
from scipy import ndimage as nd
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(D, '../../..')
b = json.load(open(f'{R}/helpers/maps/boards/isr.json')); raw = base64.b64decode(b['g']); W, H = b['W'], b['H']
G = np.concatenate([np.full(raw[i + 1], raw[i], 'u1') for i in range(0, len(raw), 2)]).reshape(H, W)
at = lambda lon, lat: ((lon - b['scale'][0]) * b['scale'][2], (b['scale'][1] - lat) * b['scale'][3])
# land: [sight, ground it covers in cells, where it really is (lon, lat), how strongly that matters, how far it may overhang]
S = {
 'Upper Galilee': [('oakhamlet', 3.3, 35.36, 33.03, .2)], 'Hazor': [('hazor', 4.9, 35.57, 33.02, .3), ('dan', 3.1, 35.65, 33.25, .5)], 'Plain of Acco': [('acco', 4.3, 35.07, 32.92, 1.2)],
 'Lower Galilee': [('kinneret', 3.5, 35.50, 32.84, 1.2)], 'Carmel': [('caves', 3.4, 34.96, 32.67, .5), ('winepress', 2.3, 35.1, 32.72, .2)], 'Megiddo': [('megiddo', 6.0, 35.16, 32.58, .2)],
 'Jezreel': [('threshing', 3.1, 35.33, 32.62, .2)], 'Beth Shean': [('bethshean', 4.5, 35.50, 32.53, .2), ('beehives', 2.1, 35.55, 32.45, .3)], 'Gilboa': [('sheepfold', 2.7, 35.42, 32.44, .2)],
 'Dor': [('dor', 4.2, 34.92, 32.62, 1.0)], 'Sharon': [('flock', 3.1, 34.9, 32.33, .2)], 'Dothan': [('almonds', 3.3, 35.24, 32.41, .2)], 'Samaria': [('samaria', 4.6, 35.19, 32.28, .2)], 'Tirzah': [('tirzah', 3.7, 35.34, 32.29, .2)],
 'Jordan Valley': [('figs', 3.2, 35.47, 32.15, .2)], 'Ephraim': [('terraces', 3.7, 35.2, 32.1, .2)], 'Yarkon': [('aphek', 3.7, 34.93, 32.10, .3)], 'Joppa': [('joppa', 4.2, 34.75, 32.03, 1.0)], 'Gezer': [('gezer', 3.9, 34.92, 31.86, .2)],
 'Benjamin': [('gibeon', 3.7, 35.18, 31.93, .2)], 'Jericho': [('jericho', 4.0, 35.44, 31.9, .2)], 'Sorek': [('ekron', 3.9, 34.85, 31.76, .2)], 'Shephelah': [('bellcaves', 3.5, 34.95, 31.66, .2)], 'Judah': [('ramatrahel', 3.8, 35.2, 31.7, .4), ('vineyard', 2.4, 35.1, 31.5, .2)],
 'Judean Desert': [('scrollcaves', 3.5, 35.42, 31.72, .5)], 'En Gedi': [('masada', 4.1, 35.34, 31.3, .5), ('engedi', 2.9, 35.37, 31.47, .6)], 'Lachish': [('lachish', 5.8, 34.84, 31.55, .2)], 'Ashkelon': [('ashkelon', 4.4, 34.57, 31.68, 1.0)],
 'Besor': [('besor', 3.5, 34.45, 31.36, .1)], 'Beersheba': [('beersheba', 4.8, 34.83, 31.24, .2)], 'Arad': [('arad', 4.0, 35.13, 31.28, .3)], 'Zin': [('negevfort', 3.9, 34.98, 30.95, .1), ('copper', 3.2, 35.2, 30.85, .1)], 'Negev': [('avdat', 4.8, 34.77, 30.79, .1), ('desertfarm', 3.6, 34.6, 30.95, .1)],
}
COAST = {'acco', 'dor', 'joppa', 'ashkelon', 'kinneret'}
TOK = 2.7; rng = np.random.default_rng(9); seats, tokens = {}, {}; U = 4
for i, p in enumerate(b['provinces']):
    m = np.kron(G == i + 1, np.ones((U, U), bool)); d = nd.distance_transform_edt(np.pad(m, 1))[1:-1, 1:-1] / U; sea = nd.distance_transform_edt(np.kron(G != 0, np.ones((U, U), bool))) / U; zs, xs = np.nonzero(m); n = len(xs); L = S[p['n']]; best = None; reach = d.max()
    for t in range(60000):
        q = rng.integers(n); tx, tz, td = (xs[q] + .5) / U, (zs[q] + .5) / U, d[zs[q], xs[q]]
        if td < min(3.0, reach * .55): continue
        score = min(0, td - 3.6) * .9 - .03 * math.hypot(tx - p['lx'], tz - p['ly']); pos = [(tx, tz, TOK)]; ok = True
        for k, r, lon, lat, w in L:
            q = rng.integers(n); x, z, dd = (xs[q] + .5) / U, (zs[q] + .5) / U, d[zs[q], xs[q]]; c = k in COAST; need = r * (.55 if c else .93)
            if c and sea[zs[q], xs[q]] > r * .95: ok = False; break
            lack = max(0, need - dd); score -= lack * (1.6 if r > 4.5 else 1.3); gx, gz = at(lon, lat); score -= w * .12 * math.hypot(x - gx, z - gz)
            for j, (a, e, s) in enumerate(pos):
                gap = math.hypot(x - a, z - e) - (r * (.95) + s); score += min(0, gap) * 2.2 + .05 * min(3, gap)
                if j == 0 and z < e:  # behind the crest: needs to stand well to one side
                    score -= .5 * max(0, r * .55 + 1.6 - abs(x - a))
            pos.append((x, z, r))
        if ok and (best is None or score > best[0]): best = (score, pos)
    sc, pos = best; tokens[p['n']] = pos[0][:2]; out = []
    for (k, r, *_), (x, z, _) in zip(L, pos[1:]): out.append([k, round(x, 2), round(z, 2), r, 0])
    seats[p['n']] = out; print(f"{p['n']:14s} {sc:6.2f} reach {reach:.1f} token {pos[0][0]:.0f},{pos[0][1]:.0f}", out)
    p['lx'], p['ly'] = int(pos[0][0]), int(pos[0][1])
json.dump(b, open(f'{D}/board.json', 'w'), ensure_ascii=False); json.dump(seats, open(f'{D}/seats.json', 'w'), indent=0)
