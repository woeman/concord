#!/usr/bin/env python3
"""The Jordan board: 33 lands, drawn by nearness to real places and then stretched where the play is.
    python3 board.py board.json [picture.png]
The middle of the map (Madaba to Karak) is drawn more than twice as large as the rest, and the west, where nearly every
old city stood, is wider than the empty east. Edges between lands are ours and follow no border of any date.
geo.py holds the same stretch, so the hills, rivers and the road use it too."""
import base64, json, sys
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
from geo import W, H, at, DEAD, GULF, smooth, noise2
# name: real place (lon, lat), then a nudge in cells, then a longer seed line in cells from the place, then weight
P = {
 'Bostra': (36.48, 32.52, 0, 0), 'Gadara': (35.68, 32.66, 2, 0), 'Arbela': (36.02, 32.58, -2, 0), 'Pella': (35.62, 32.42, 3, 2), 'Ajlun': (35.78, 32.33, 8, 1),
 'Gerasa': (35.98, 32.25, 10, 2), 'Umm el-Jimal': (36.45, 32.25, 4, 3), 'Succoth': (35.62, 32.12, 5, 1), 'Rabbath Ammon': (35.97, 31.95, 4, 0), 'Heshbon': (35.84, 31.8, 6, 2),
 'Nebo': (35.66, 31.78, 3, -2), 'Madaba': (35.86, 31.66, 7, 1), 'Ataroth': (35.66, 31.58, 3, -1), 'Dhiban': (35.82, 31.49, 4, -2), 'Arnon Gorge': (35.76, 31.37, 2, 1),
 'Mephaat': (36.14, 31.5, 1, 0), 'Areopolis': (35.76, 31.24, 4, 3), 'Karak': (35.70, 31.12, -2, 2), 'Lejjun': (35.98, 31.18, 8, 4), 'Zoar': (35.5, 30.98, 8, 2),
 'Tannur': (35.78, 30.94, 6, 3), 'Bozrah': (35.62, 30.74, 6, 2), 'Feynan': (35.42, 30.6, 0, 1), 'Shobak': (35.6, 30.5, 6, 3), 'Petra': (35.45, 30.29, 6, 2), 'Maan': (35.85, 30.16, 4, 2),
 'Humayma': (35.38, 29.95, 6, 1), 'Rum': (35.48, 29.52, 10, 0), 'Ezion-Geber': (35.05, 29.56, 8, 2), 'Kharana': (36.46, 31.75, -2, 2), 'Azraq': (36.85, 31.9, 0, 2), 'Bayir': (36.6, 30.85, -6, 2), 'Jafr': (36.3, 30.26, -4, 0),
}
from geo import RIVERS
LINE = {'Zoar': [(-3, -5), (0, 5)], 'Feynan': [(-2, -5), (0, 6)], 'Rum': [(-8, 0), (6, 0)], 'Bayir': [(0, -6), (0, 6)], 'Succoth': [(-2, -4), (0, 4)], 'Mephaat': [(-4, 0), (6, 1)], 'Azraq': [(0, -6), (0, 6)], 'Ataroth': [(-3, -2), (1, 3)]}
river = {r[0]: [at(*p) for p in r[1]] for r in RIVERS}
PATH = {'Arnon Gorge': [p for p in river['arnon'] ]}; STIFF = {}
NAMES = list(P)
def build():
    Y, X = np.mgrid[0:H, 0:W] + .5
    dx = noise2(13, 21, 2) * 3.6 + noise2(5, 22, 2) * 1.7; dy = noise2(13, 31, 2) * 3.6 + noise2(5, 32, 2) * 1.7
    sea = DEAD(X, Y) | GULF(X, Y)
    pts = {n: np.array(at(p[0], p[1])) + p[2:4] for n, p in P.items()}
    def dist(n):
        q = pts[n]; L = LINE.get(n)
        if n in PATH:
            d = np.full((H, W), 1e9)
            for a, b in zip(PATH[n], PATH[n][1:]): a, b = np.array(a, float), np.array(b, float); v = b - a; xx, yy = X + dx * .8 - a[0], Y + dy * .8 - a[1]; t = np.clip((xx * v[0] + yy * v[1]) / (v @ v), 0, 1); d = np.minimum(d, np.hypot(xx - t * v[0], yy - t * v[1]))
            return d * STIFF.get(n, 1)
        if not L: return np.hypot(X + dx - q[0], Y + dy - q[1])
        d = None
        a, b = np.array(L[0]) + q, np.array(L[1]) + q; v = b - a; t = np.clip(((X + dx * .7 - a[0]) * v[0] + (Y + dy * .7 - a[1]) * v[1]) / (v @ v), 0, 1)
        return np.hypot(X + dx * .7 - a[0] - t * v[0], Y + dy * .7 - a[1] - t * v[1])
    D = np.stack([dist(n) for n in NAMES]); gi = NAMES.index('Arnon Gorge'); strip = (D[gi] < 5.7 + 1.1 * noise2(9, 41, 2)) ; D[gi] = 1e4 # the gorge is cut through afterwards, from the lake to the steppe
    # the outline: never a straight line. West it stops at the valley floor; east it fades into the steppe
    from geo import west, east, top, foot
    mine = (X > west(Y)) & (X < east(Y)) & (Y > top(X)) & (Y < foot(X)) & ~sea
    wt = np.zeros(len(NAMES)); goal = mine.sum() / len(NAMES); aim = np.array([{'Arnon Gorge': 1.25, 'Dhiban': 1.05, 'Petra': 1.1, 'Rum': 1.2, 'Azraq': 1.2, 'Bayir': 1.3, 'Jafr': 1.3}.get(n, 1) for n in NAMES]) * goal
    for _ in range(90):
        q = np.where(mine & ~strip, (D ** 2 - wt[:, None, None]).argmin(0) + 1, 0); size = np.bincount(q.ravel(), minlength=len(NAMES) + 1)[1:]; wt += np.clip((aim * .9 - size) / goal, -.6, .8) * goal * .05; wt = np.clip(wt, -goal * .8, goal * .8)
    q = np.where(strip & mine, gi + 1, q)
    # soften the edges: a vote among neighbours, a few times over
    for _ in range(3):
        v = np.stack([nd.gaussian_filter((q == i + 1).astype('f4'), 1.5) for i in range(len(NAMES))]); q = np.where(mine, v.argmax(0) + 1, 0)
    G = np.where(sea, 0, -1); G[q > 0] = q[q > 0]
    for v in range(1, len(NAMES) + 1):
        lab, n = nd.label(G == v)
        if n > 1:
            keep = 1 + np.argmax(nd.sum(G == v, lab, range(1, n + 1)))
            for k in range(1, n + 1):
                if k == keep: continue
                m = lab == k; r = G[nd.binary_dilation(m) & ~m]; r = r[(r > 0) & (r != v)]; G[m] = np.bincount(r).argmax() if len(r) else -1
    return G, pts
if __name__ == '__main__':
    G, pts = build(); adj = {i: {} for i in range(1, len(NAMES) + 1)}
    for A, B in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
        for a, b in zip(A[(A != B) & (A > 0) & (B > 0)], B[(A != B) & (A > 0) & (B > 0)]): adj[a][b] = adj[a].get(b, 0) + 1; adj[b][a] = adj[b].get(a, 0) + 1
    size = np.bincount(G[G > 0].ravel(), minlength=len(NAMES) + 1)[1:]; prov = []; inn = []
    for i, n in enumerate(NAMES):
        E = nd.distance_transform_edt(np.pad(G == i + 1, 1))[1:-1, 1:-1]; lim = {'Dhiban': .7, 'Karak': .7}.get(n, .72); yy, xx = np.nonzero(E >= E.max() * lim); TOWN = {'Arnon Gorge': (82.5, 93), 'Dhiban': (79.5, 76.5), 'Ezion-Geber': (28, 181)}; pts[n] = TOWN.get(n, pts[n]); k = np.argmin((xx + .5 - pts[n][0]) ** 2 + (yy + .5 - pts[n][1]) ** 2)
        x, y = int(xx[k]), int(yy[k]); inn.append(E[y, x]); prov.append({'n': n, 'lx': x, 'ly': y, 'cells': int(size[i]), 'adj': sorted(int(b) - 1 for b in adj[i + 1])})
    print(W, H, 'cells', size.sum(), 'smallest', NAMES[size.argmin()], size.min(), 'largest', NAMES[size.argmax()], size.max())
    for i, n in enumerate(NAMES): print(f"{n:14} {size[i]:5} room {inn[i]:4.1f}", ', '.join(f"{NAMES[b-1]}{'!' if c < 4 else ''}" for b, c in sorted(adj[i + 1].items())))
    flat = G.ravel(); rl = bytearray(); i = 0
    while i < len(flat):
        j = i
        while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
        rl += bytes([255 if flat[i] < 0 else int(flat[i]), j - i]); i = j
    json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(rl)).decode(), 'provinces': prov}, open(sys.argv[1], 'w'), ensure_ascii=False)
    if len(sys.argv) > 2:
        from geo import ROAD
        rng = np.random.default_rng(4); pal = np.vstack([[60, 140, 160], rng.integers(110, 235, (len(NAMES), 3)), [90, 85, 80]]).astype('u1'); im = Image.fromarray(pal[np.where(G < 0, len(NAMES) + 1, G)]).resize((W * 6, H * 6), Image.NEAREST); d = ImageDraw.Draw(im)
        for r in RIVERS: d.line([tuple(np.array(at(*p)) * 6) for p in r[1]], fill='#1d5f78', width=5)
        d.line([tuple(np.array(p) * 6) for p in ROAD(prov)], fill='white', width=5)
        for p in prov: d.ellipse([p['lx'] * 6 - 6, p['ly'] * 6 - 6, p['lx'] * 6 + 6, p['ly'] * 6 + 6], fill='red'); d.text((p['lx'] * 6 - 20, p['ly'] * 6 + 8), p['n'], fill='black')
        im.save(sys.argv[2])
