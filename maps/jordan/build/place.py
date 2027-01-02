"""python place.py <scratch with height.npz and seats.json> ../land      writes land/things.json: where the trees, villages, tents, milestones and caravans stand.
Each entry is [x, z, size in cells, turn]. Landmarks are set by hand in look.js; this keeps clear of them, of towns, water, cliffs and the road."""
import sys, json, math, base64, os, numpy as np
from scipy import ndimage as nd
S, out = sys.argv[1:3]; D = np.load(S + '/height.npz'); HERE = os.path.dirname(os.path.abspath(__file__)); X0, Y0, K = D['origin']; Z, water, gorge, red, sea = (D[k] for k in ('Z', 'water', 'gorge', 'red', 'sea')); ny, nx = Z.shape; road = D['road']
seats = json.load(open(S + '/seats.json')); B = json.load(open(HERE + '/board.json')); W, H = B['W'], B['H']; g = np.zeros(W * H, int); n = 0; r = base64.b64decode(B['g'])
for k in range(0, len(r), 2): g[n:n + r[k + 1]] = r[k]; n += r[k + 1]
g = g.reshape(H, W); P = B['provinces']; names = [p['n'] for p in P]
gy, gx = np.gradient(nd.gaussian_filter(Z, 1.0)); slope = np.hypot(gx, gy) * K; px = lambda x, z: (min(ny - 1, max(0, int(round((z - Y0) * K)))), min(nx - 1, max(0, int(round((x - X0) * K)))))
def far(mask): return nd.distance_transform_edt(~mask) / K
rd = np.zeros((ny, nx), bool)
for x, z in road: rd[px(x, z)] = 1
wet = (sea > .5) | (Z < .1); Dr, Dw = far(rd), np.minimum(water, far(wet)); rng = np.random.default_rng(7); used = []; mine = (g > 0) & (g < 255)  # 'water' is already the way to the nearest river
inner = nd.distance_transform_edt(np.pad(mine, 1))[1:-1, 1:-1]; border = np.zeros((H, W), bool); border[:, 1:] |= g[:, 1:] != g[:, :-1]; border[1:] |= g[1:] != g[:-1]; Db = nd.distance_transform_edt(~border)
def land(x, z): i, j = int(z), int(x); return names[g[i, j] - 1] if 0 <= i < H and 0 <= j < W and mine[i, j] else None
def free(x, z, r, steep, roadgap=.9, wetgap=.7, rim=.9):
    if not (0 <= x < W and 0 <= z < H) or not land(x, z) or Db[int(z), int(x)] < rim: return False
    q = px(x, z)
    if slope[q] > steep or Dr[q] < roadgap or Dw[q] < wetgap: return False
    if any(math.hypot(x - a, z - b) < c * 1.06 + r for a, b, c in seats.values()): return False
    if any(math.hypot(x - p['lx'] - .5, z - p['ly'] - .5) < 3.4 + r for p in P): return False
    return all(math.hypot(x - a, z - b) > r + c for a, b, c in used)
def scatter(n, where, r, steep, size, clump=0, near=None, keep=True, **kw):
    o = []; tries = 0
    while len(o) < n and tries < 60000:
        tries += 1
        if clump and o and rng.random() < .8: a = o[-1] if rng.random() < .75 else o[rng.integers(len(o))]; x, z = a[0] + rng.normal() * clump, a[1] + rng.normal() * clump
        else: x, z = rng.random() * W, rng.random() * H
        if land(x, z) not in where or not free(x, z, r, steep, **kw): continue
        if near is not None and Dw[px(x, z)] > near: continue
        o.append([round(float(x), 2), round(float(z), 2), round(float(size * (.82 + .36 * rng.random())), 2), round(float(rng.random() * 6.28), 2)])
        if keep: used.append((x, z, r))
    return o
north = {'Gadara', 'Ajlun', 'Gerasa', 'Pella', 'Arbela', 'Rabbath Ammon', 'Succoth'}; hills = {'Gadara', 'Arbela', 'Rabbath Ammon', 'Heshbon', 'Nebo', 'Madaba', 'Ataroth', 'Gerasa', 'Areopolis', 'Karak', 'Shobak', 'Bozrah', 'Dhiban'}
desert = {'Kharana', 'Azraq', 'Bayir', 'Jafr', 'Lejjun', 'Mephaat', 'Maan', 'Rum', 'Humayma', 'Ezion-Geber', 'Feynan', 'Tannur', 'Umm el-Jimal'}; wheat = {'Arbela', 'Heshbon', 'Madaba', 'Dhiban', 'Areopolis', 'Rabbath Ammon', 'Karak', 'Bostra', 'Bozrah'}
T = {}
T['farm'] = scatter(11, wheat, 1.9, .22, 3.5); T['village'] = scatter(9, hills | {'Pella', 'Succoth', 'Zoar', 'Gadara'}, 1.9, .3, 3.3)
T['tent1'] = scatter(11, desert - {'Umm el-Jimal'}, 1.1, .25, 2.1)
T['house3'] = scatter(16, {'Bostra', 'Umm el-Jimal', 'Azraq', 'Gadara'}, .8, .3, 1.5, 1.2)
for k in ('farm', 'village', 'tent1', 'house3'):
    for e in T[k]: e[3] = round((e[3] - 3.14) * .16, 2)  # fronts to the south, where the camera is
T['tree-broad'] = scatter(190, {'Ajlun', 'Gerasa', 'Gadara', 'Pella'}, .42, .8, 1.15, .9); T['tree-olive'] = scatter(150, hills, .42, .5, .95, .9)
T['palmtree'] = scatter(46, {'Zoar', 'Succoth', 'Azraq', 'Ezion-Geber', 'Feynan'}, .5, .4, 1.7, .9, near=7, wetgap=.35); T['acaciatree'] = scatter(60, desert, .7, .4, 1.5, 1.6)
T['scrubs'] = scatter(150, desert | {'Petra', 'Shobak'}, .3, .6, .9, 2.0, keep=False)
# milestones beside the white road, one every ten cells or so; caravans on it
d = np.r_[0, np.cumsum(np.hypot(*np.diff(road, axis=0).T))]; T['milestone'] = []; T['caravan'] = []
for s in np.arange(5, d[-1] - 4, 11.5):
    i = int(np.searchsorted(d, s)); a, b = road[max(0, i - 4)], road[min(len(road) - 1, i + 4)]; t = (b - a) / np.hypot(*(b - a))
    for q in (1, -1):
        x, z = road[i][0] - t[1] * .95 * q, road[i][1] + t[0] * .95 * q
        if free(x, z, .2, .35, roadgap=.5): T['milestone'].append([round(float(x), 2), round(float(z), 2), .75, round(float(rng.random() * 6.28), 2)]); used.append((x, z, .4)); break
def level(i): return slope[px(*road[i])] < .3
json.dump(dict(things=T, road=[[round(float(a), 2), round(float(b), 2)] for a, b in road[::3]]), open(out + '/things.json', 'w'), separators=(',', ':')); print({k: len(v) for k, v in T.items()}, os.path.getsize(out + '/things.json'))
