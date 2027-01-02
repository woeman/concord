#!/usr/bin/env python3
"""The land of Moab as one continuous surface: valley, scarp, tableland, gorges, Ajlun's hills, Edom's crest, Rum's towers.
    python3 terrain.py <scratch folder>      writes height.npz there (4 samples a cell, over the board and the land round it)
Real forms, stretched with the board: rivers are cut to their beds first, then rain is run over the whole surface (stream power
with a steep limit on slopes) so that side valleys branch the way water branches them, then hard and soft beds step the cliffs.
Towns get level ground. The King's Highway is the cheapest way a loaded camel could walk, cut into the slope."""
import json, sys, heapq
import numpy as np
from numba import njit
from scipy import ndimage as nd
from geo import *
out = sys.argv[1]; B = json.load(open('board.json')); TOWN = {p['n']: (p['lx'] + .5, p['ly'] + .5) for p in B['provinces']}
X0, Y0, X1, Y1 = -70, -60, 254, 244; K = 2; SEA = .26
ny, nx = (Y1 - Y0) * K + 1, (X1 - X0) * K + 1; Y, X = np.mgrid[0:ny, 0:nx] / K; X += X0; Y += Y0
def N(cell, seed, octs=1): return noise2(cell, seed, octs, X1 - X0 + 1, Y1 - Y0 + 1, K)[:ny, :nx]
def ridge(cell, seed, octs=4): # sharp crests
    o = 0; a = 1; t = 0
    for i in range(octs): o = o + a * (1 - np.abs(np.clip(N(cell / 2 ** i, seed + i * 7), -1.4, 1.4))); t += a; a *= .5
    wx_, wy_ = N(11, seed + 3, 4) * 6 * K, N(11, seed + 4, 4) * 6 * K; yy, xx = np.mgrid[0:ny, 0:nx]
    return nd.map_coordinates(o / t, [yy + wy_, xx + wx_], order=1, mode='reflect') if cell > 10 else o / t
u = X - mid(np.clip(Y, -20, 210)) + N(26, 3, 3) * 2.2 * smooth(8, 20, np.abs(X - mid(Y))) # cells east of the valley's middle
I = lambda v, xs, ys: np.interp(v, xs, ys)
sm = lambda a, s: nd.gaussian_filter(a, s * K)
# ---------- the big shapes ----------
floor = I(Y, [-60, 0, 30, 50, 120, 136, 156, 176, 190, 244], [1.5, 1.15, .95, .62, .50, .8, 1.5, 1.25, .6, .4])
crest = I(Y, [-60, 0, 14, 24, 40, 54, 76, 100, 120, 134, 150, 164, 174, 184, 244], [3.0, 3.1, 4.0, 5.0, 4.5, 4.6, 4.9, 5.2, 5.5, 5.7, 6.4, 6.5, 4.6, 3.4, 3.2])
plain = I(Y, [-60, 0, 30, 60, 90, 120, 150, 170, 190, 244], [3.2, 3.2, 3.3, 3.5, 3.9, 4.0, 3.8, 3.2, 2.5, 2.3])
toe = I(Y, [0, 14, 30, 52, 60, 118, 128, 150, 180], [8, 11, 11, 11, 10, 10, 13, 15, 11]); head = I(Y, [0, 12, 22, 50, 80, 118, 140, 165, 185], [19, 24, 33, 31, 29, 30, 33, 30, 30])
t = np.clip((u - toe) / (head - toe), 0, 1); scarp = np.where(t < 1, t ** 1.25 * (1 + .25 * (1 - t) * np.sin(t * 9)), 1); scarp = np.clip(scarp, 0, 1)
back = smooth(head + 6, 120, u); top_ = crest * (1 - back) + plain * back
base = floor + (top_ - floor) * scarp
# the far side of the valley, carried on past the board: lower, softer, going grey
tw = np.clip((-u - 11) / 30, 0, 1); far = floor + (I(Y, [-60, 40, 90, 140, 180, 244], [3.6, 4.2, 4.4, 3.0, 2.6, 4.4]) - floor) * smooth(0, 1, tw) * (1 - .45 * smooth(50, 90, -u)); base = np.where(u < 0, far, base)
def bowl(n, rx_, ry_, d): global base; x, y = TOWN[n] if isinstance(n, str) else n; q = np.hypot((X - x) / rx_, (Y - y) / ry_); base = base - d * np.exp(-q ** 2 * 1.4)
bowl('Azraq', 22, 26, 1.1); bowl((126, 158), 24, 20, 1.3); bowl('Rum', 30, 15, .6)
base += .9 * np.exp(-((X - 140) / 34) ** 2 - ((Y + 2) / 20) ** 2) # the Hauran rises to its volcanoes
rough = I(Y, [-10, 6, 20, 36, 50, 70, 120, 140, 165, 178, 190], [.7, .9, 1.5, 1.35, .9, .5, .6, 1.05, 1.15, .8, .5]) * (1 - .78 * smooth(head + 16, head + 46, u)) * smooth(.02, .3, t) * (u > 0) + .9 * smooth(.1, .6, tw) * (u < 0)
base += rough * (ridge(15, 100) - .55) * 2.0 + N(46, 5, 2) * .22 + N(9, 6, 3) * .10 * smooth(.1, .4, np.maximum(t, tw))
for cx, cy, r, h in [(150, 3, 5, 1.3), (161, 9, 4, 1.0), (168, -4, 6, 1.6), (172, 18, 4.5, 1.1), (154, -9, 6, 1.5), (180, 4, 6, 1.6), (176, 32, 4, .9), (144, -14, 5, 1.2)]: # cinder cones
    q = np.hypot(X - cx, Y - cy) / r; base += h * np.clip(1 - q, 0, 1) ** 1.15 - h * .45 * np.clip(1 - q / .32, 0, 1)
base = np.maximum(base, np.minimum(floor + .1, 1.5) + .6 * np.minimum(scarp, .5))
# ---------- the gorges ----------
def path(pts, step=.5, wig=0, seed=0): # a smooth line through the points, with bends of its own
    p = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; from scipy.interpolate import PchipInterpolator as C
    s = np.arange(0, d[-1], step); q = np.c_[C(d, p[:, 0])(s), C(d, p[:, 1])(s)]
    if wig: g = np.gradient(q, axis=0); g /= np.hypot(*g.T)[:, None] + 1e-9; r = np.random.default_rng(seed).uniform(0, 6, 4); e = np.minimum(1, np.minimum(s, d[-1] - s) / 8); w = wig * (np.sin(s * .42 + r[0]) + .6 * np.sin(s * .83 + r[1]) + .35 * np.sin(s * 1.7 + r[2])) * e; q = q + np.c_[-g[:, 1], g[:, 0]] * w[:, None]
    return q
def nearest(q, reach):
    """distance to a line and how far along it, near the line only"""
    D = np.full((ny, nx), 1e3); S = np.zeros((ny, nx)); m = np.ones((ny, nx), bool); ix = np.round((q[:, 1] - Y0) * K).astype(int); iy = np.round((q[:, 0] - X0) * K).astype(int); ok = (ix >= 0) & (ix < ny) & (iy >= 0) & (iy < nx); m[ix[ok], iy[ok]] = 0; S[ix[ok], iy[ok]] = np.arange(len(q))[ok] / (len(q) - 1)
    d, k = nd.distance_transform_edt(m, return_indices=True); return d / K, S[k[0], k[1]]
L = lambda *a: [at(*p) for p in a]
R = {r[0]: [at(*p) for p in r[1]] for r in RIVERS}; gx, gy = TOWN['Arnon Gorge']
ARNON = [(118.5, 101), (110, 94.6), (104, 95.6), (97, 91.5), (91, 94), (84.5, 90.9), (79, 93.6), (72, 90.6), (66, 92), (59, 89), (52, 87.6), (45, 86.6), (36, 86)]
# name: line from the head down, floor height at mouth, floor half width, wall width at the deep part, bends
CUT = {
 'arnon': (ARNON, .42, 1.5, 5.2, .75), 'heidan': ([(66, 66), (64, 73), (59, 80), (56.5, 88)], .9, .7, 3.2, .5), 'nukheila': ([(112, 109), (105, 104), (99, 99), (94, 93.5)], 1.5, .7, 3.2, .5), 'swaqa': ([(118, 86), (112, 89), (108, 94)], 1.9, .6, 3, .4),
 'zarqa': ([(74, 62), (66, 64), (56, 66.5), (47, 65.5), (38, 66)], .5, .6, 3.6, .6), 'ibnh': ([(68, 101), (60, 102.5), (51, 100), (44, 101), (38, 99)], .6, .5, 3.4, .6), 'karak': ([(72, 113), (66, 117), (57, 114.5), (50, 112.5), (42, 110), (36, 110)], .6, .7, 3.6, .5), 'karak2': ([(70, 126), (63, 124), (56, 123), (50, 119), (46, 112)], 1.3, .5, 3.2, .4),
 'zered': ([(106, 131), (98, 133.5), (90, 130), (80, 132), (70, 130), (58, 131.2), (46, 127), (36, 124), (29, 122)], .6, 1.0, 4.2, .6), 'jabbok': (R['jabbok'], 1.0, 1.1, 3.6, .7), 'yarmouk': ([(114, -3), (98, 1), (84, .6), (70, 2.5), (54, 1.5), (44, 4.5), (33, 7)], 1.1, 1.0, 3.8, .7),
 'dana': ([(62, 144), (54, 146.5), (46, 146), (38, 149), (31, 151)], 1.5, .7, 3.4, .5), 'siq': ([(60, 161), (54, 159.5), (47, 161), (40, 163), (32, 166), (25, 168)], 1.5, .5, 2.6, .6), 'yutm': ([(60, 178), (50, 179), (42, 183), (34, 181.5), (27, 184)], .8, .9, 3.0, .5), 'hisban': ([(70, 47), (60, 50), (50, 50.5), (40, 50), (34, 51)], .8, .5, 3.2, .6), 'shueib': ([(64, 38), (54, 39), (46, 42), (36, 43)], .95, .5, 3, .6), 'yabis': ([(58, 15), (50, 17), (42, 21), (34, 22)], 1.1, .5, 2.8, .6),
}
lines = {}; water = np.full((ny, nx), 1e3); gorge = np.zeros((ny, nx)); cutfloor = {}
bend = N(5, 61, 3) * 1.25 + N(2.2, 62, 2) * .45
H0 = sm(base, 1.2); C = base.copy()
for n, (pts, mouth, fw, ww, wg) in CUT.items():
    q = path(pts, .25, wg, len(n) * 7 + 1); lines[n] = q; d, s = nearest(q, 12)
    ii = np.clip(np.round((q[:, 1] - Y0) * K).astype(int), 0, ny - 1), np.clip(np.round((q[:, 0] - X0) * K).astype(int), 0, nx - 1); rim = nd.gaussian_filter1d(H0[ii], 24); bed = mouth + np.linspace(1, 0, len(q)) ** (2.1 if n == 'arnon' else 1.5) * (rim[0] - .25 - mouth); bed = np.minimum(np.minimum.accumulate(bed), rim - .05); cutfloor[n] = bed
    bd = np.interp(s, np.linspace(0, 1, len(q)), bed); w = ww * np.clip((np.interp(s, np.linspace(0, 1, len(q)), rim) - bd) / 3.4, .25, 1.3); fl = fw + (2.3 * np.exp(-((X - gx) / 6.5) ** 2 - ((Y - gy - .5) / 5) ** 2) if n == 'arnon' else 0); dd = np.maximum(0, d + bend * smooth(fl * .6, fl + 2.4, d) * .9 - fl); k = dd / np.maximum(w, .3)
    # a valley wall in steps: cliff, ledge, cliff, then the gentle top
    wall = np.interp(k, [0, .10, .22, .42, .55, .80, 1.0, 1.5, 2.3, 3.2], [0, .10, .36, .47, .76, .86, .97, 1.06, 1.14, 1.3]); prof = bd + wall * np.maximum(np.interp(s, np.linspace(0, 1, len(q)), rim) - bd, .05) + np.maximum(0, k - 1.1) ** 2 * 3.0 * smooth(1.1, 1.8, k) + 5 * smooth(6.5, 11.5, d) + .05 * np.minimum(1, d / fw) ** 2
    C = np.minimum(C, np.where(d < 11.5, prof, 1e3)); gorge = np.maximum(gorge, np.clip(1 - (k - 1) / .8, 0, 1) * np.clip((np.interp(s, np.linspace(0, 1, len(q)), rim) - bd) / 2, 0, 1)); water = np.minimum(water, d / {'arnon': 1.15, 'jabbok': 1, 'yarmouk': 1, 'zered': .8}.get(n, .55))
C = np.where(C < base, C * .97 + base * .03, base)
# ---------- rain ----------
@njit(cache=True)
def rain(z, Kf, n, dt, talus, sea, upl):
    ny, nx = z.shape; N = ny * nx; rec = np.zeros(N, np.int64); ln = np.zeros(N); A = np.zeros(N); order = np.zeros(N, np.int64)
    for it in range(n):
        f = z.ravel()
        # fill pits with a priority flood from the edge, so that all water leaves
        seen = np.zeros(N, np.uint8); hp = [(0.0, 0)]; hp.pop(); c = 0
        for i in range(ny):
            for j in range(nx):
                k = i * nx + j
                if i == 0 or j == 0 or i == ny - 1 or j == nx - 1 or f[k] <= sea: heapq.heappush(hp, (f[k], k)); seen[k] = 1; rec[k] = k
        while len(hp):
            h, k = heapq.heappop(hp); order[c] = k; c += 1; i, j = k // nx, k % nx
            for a in range(-1, 2):
                for b in range(-1, 2):
                    ii, jj = i + a, j + b
                    if (a == 0 and b == 0) or ii < 0 or jj < 0 or ii >= ny or jj >= nx: continue
                    m = ii * nx + jj
                    if seen[m]: continue
                    seen[m] = 1; rec[m] = k; ln[m] = .5 * (1.41421 if a and b else 1.0); heapq.heappush(hp, (max(f[m], h + 1e-5), m))
        # steepest way down where there is one
        for k in range(N):
            if rec[k] == k: continue
            i, j = k // nx, k % nx; best = 0.0
            for a in range(-1, 2):
                for b in range(-1, 2):
                    if a == 0 and b == 0: continue
                    ii, jj = i + a, j + b
                    if ii < 0 or jj < 0 or ii >= ny or jj >= nx: continue
                    l = .5 * (1.41421 if a and b else 1.0); s = (f[k] - f[ii * nx + jj]) / l
                    if s > best: best = s; rec[k] = ii * nx + jj; ln[k] = l
        od = np.argsort(f); A[:] = .25
        for q in range(N - 1, -1, -1):
            k = od[q]
            if rec[k] != k: A[rec[k]] += A[k]
        for q in range(N):
            k = od[q]; r = rec[k]
            if r == k or f[k] <= f[r]: continue
            F = Kf.ravel()[k] * dt * A[k] ** .45 / ln[k]; f[k] = (f[k] + F * f[r]) / (1 + F)
            s = (f[k] - f[r]) / ln[k]; tl = talus.ravel()[k]
            if s > tl: f[k] = f[r] + tl * ln[k]
    return z, A.reshape(ny, nx).copy()
steep = np.where(gorge > .05, 2.6, 1.25) + .25 * N(7, 71, 2); steep = np.clip(steep, .6, 3)
Kf = .045 * (1 - .72 * smooth(head + 8, head + 40, u)) * (1 + .5 * N(14, 72, 2)); Kf = np.where(u < 0, .03, np.clip(Kf, .004, .09)) * smooth(.0, .22, np.maximum(t, tw))
Z, A = rain(C.copy() + np.random.default_rng(5).random(C.shape) * .05, Kf, 16, 1.0, steep, SEA - .05, 0)
Z = .8 * Z + .2 * sm(Z, .45)
np.savez(out + '/h1.npz', Z=Z, A=A, C=C, base=base, gorge=gorge, water=water, t=t, u=u, lines=np.array(list(lines.items()), dtype=object))
print('rain done', Z.min(), Z.max())
if __name__ == '__main__':
    exec(open('finish.py').read())
