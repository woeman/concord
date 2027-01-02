"""python3 maps/palmyra/build/around.py [preview.jpg]
Makes the country around the Syria board, so that the map goes on to the skyline from every side:
land/around.webp (its painted ground) and land/around.bin (where its lines lie, its heights, its trees), and the villages in look.js (/*around*/).
The dots and the height lines lie close together near the board and wide apart far away. The same hands as terrain.py paint it.
The lie of the land follows the real one loosely: the Taurus in the north, the Cilician coast and Cyprus in the west, Lebanon with its snow in
the south-west, lava and the Hauran in the south, the sand and table hills of the desert in the south-east, Sinjar in the north-east."""
import json, os, re, sys, time
import cv2, numpy as np
import terrain as T
from terrain import W, H, G, L, P, fbm, ridged, ss, ramp, mix, hexes, curve, here, out
X0, X1, Z0, Z1, K = -150, 430, -170, 380, 5; N = (232, 220); SIZE = (2700, 2560); TALL = 22.
t0 = time.time(); w, h = (X1 - X0) * K, (Z1 - Z0) * K
z, x = np.mgrid[0:h, 0:w].astype('f4'); x = X0 + (x + .5) / K; z = Z0 + (z + .5) / K
px = lambda l: [np.round((np.array(l, float) - [X0, Z0]) * K * 16).astype('i4')]
def far(lines):
    m = np.full((h, w), 255, 'u1')
    for l in lines: cv2.polylines(m, px(l), False, 0, 1, shift=4)
    return cv2.distanceTransform(m, cv2.DIST_L2, 5) / K
blur = lambda a, s: cv2.GaussianBlur(a.astype('f4'), (0, 0), s * K)
# ---------- land and sea ----------
NORTH = [(24, 32), (21, 22), (23, 10), (31, -4), (36, -18), (33, -32), (22, -39), (4, -37), (-12, -45), (-34, -44), (-52, -53), (-82, -50), (-108, -60), (-170, -56)]
SOUTH = [(14, 136), (8, 142), (5, 152), (1, 166), (-3, 184), (-10, 204), (-14, 228), (-25, 258), (-34, 290), (-52, 330), (-70, 400)]
CYPRUS = [(-118, 92), (-104, 84), (-88, 86), (-72, 80), (-56, 70), (-62, 84), (-60, 96), (-74, 104), (-82, 112), (-98, 110), (-112, 108)]
wob = fbm(x * .11, z * .11, 1, 5, .55); land = np.zeros((h, w), 'u1')
cv2.fillPoly(land, px(list(curve(NORTH)) + [(-170, -400), (600, -400), (600, 32)]), 1, shift=4); cv2.fillPoly(land, px(list(curve(SOUTH)) + [(-70, 600), (600, 600), (600, 136)]), 1, shift=4); cv2.fillPoly(land, px([(W - 4, 30), (600, 30), (600, 140), (W - 4, 140)]), 1, shift=4); cv2.fillPoly(land, px(curve(CYPRUS + CYPRUS[:1])), 1, shift=4)
gx, gz = np.clip(x.astype(int), 0, W - 1), np.clip(z.astype(int), 0, H - 1); on = (x >= 0) & (x < W) & (z >= 0) & (z < H); g = np.where(on, G[gz, gx], 255); play = (g > 0) & (g < 255)
strip = on & (z > 30) & (z < 139); land = np.where(strip, g != 0, land > 0) | play; coast_ = blur(land, 1.0) + wob * .22 * ~cv2.dilate(play.astype('u1'), np.ones((5 * K, 5 * K), 'u1')).astype(bool); land = coast_ > .5
shore = (cv2.distanceTransform(land.astype('u1'), cv2.DIST_L2, 5) - cv2.distanceTransform(1 - land.astype('u1'), cv2.DIST_L2, 5)) / K
off = cv2.distanceTransform(1 - play.astype('u1'), cv2.DIST_L2, 5) / K                                  # how far outside the board
# ---------- rivers and roads go on ----------
E, O = L['water']['Euphrates'], L['water']['Orontes']
RIV = [([[40, -230], [52, -180], [66, -140], [60, -112], [72, -88], [69, -58], [80, -34], [76, -12], E[0], E[1], E[2]], .92, 4.6), ([E[-3], E[-2], E[-1], [184, 155], [199, 160], [213, 173], [232, 176], [250, 190], [268, 191], [290, 210], [316, 214], [344, 236], [378, 242], [440, 276]], .98, 5.4),
       ([O[-3], O[-2], O[-1], [27, 41], [25, 35], [20, 31]], .5, 2.3), ([[62, -46], [58, -36], [46, -32], [36, -26]], .34, 2.4), ([[20, 236], [10, 226], [2, 222], [-16, 218]], .3, 2.0), ([[24, 150], [15, 149], [9, 151], [1, 150]], .26, 1.8), ([[330, -190], [318, -140], [326, -100], [312, -60], [330, -20], [352, 10], [366, 50], [398, 80], [440, 96]], 1.0, 5.)]
RIV = [(curve(l), a, b) for l, a, b in RIV]
ROADS = [curve(l) for l in ([[36.5, 200.6], [37, 212], [33, 226], [36, 250], [30, 290], [34, 390]], [[164.4, 110.2], [178, 117], [196, 138], [214, 152], [246, 166], [290, 178], [350, 206], [440, 226]], [[84, 8], [92, -8], [88, -30], [98, -60], [92, -100], [110, -180]], [[205, 40], [222, 34], [250, 30], [284, 12], [320, 8], [440, -20]], [[116, 158], [128, 176], [150, 196], [166, 224], [196, 250], [214, 300], [250, 390]], [[46, 30], [44, 14], [40, 0], [44, -22], [30, -46], [0, -52], [-40, -60], [-90, -70], [-160, -74]], [[16, 128], [13, 142], [8, 156], [4, 176], [-2, 202], [-6, 232], [-18, 266], [-28, 300], [-60, 390]])]
rd = [(far([l]), a, b) for l, a, b in RIV]; way = far(ROADS)
# ---------- heights ----------
def spine(pts, wide, top, rough=1.):                                                                     # a mountain chain along a line: how high it may stand here
    d = far([curve(pts)]) * (1 + .35 * fbm(x * .04, z * .04, 3, 3)); return top * ss(wide, wide * .12, d)
warpx, warpz = x + fbm(x * .03, z * .03, 1, 3) * 12, z + fbm(x * .03 + 9, z * .03, 2, 3) * 12
alp = .74 * ridged(warpx * .05, warpz * .05, 2, 5, .5) ** .85 + .24 * ridged(x * .15, z * .15, 4, 4) + .06
mount = np.maximum.reduce([spine([[-170, -104], [-90, -96], [-20, -86], [40, -104], [120, -112], [210, -104], [310, -130], [440, -120]], 74, 20), spine([[46, -10], [43, -36], [52, -70]], 20, 9), spine([[23, 142], [20, 166], [15, 196], [7, 232], [-4, 280], [-20, 330]], 19, 15) * ss(120, 205, z) + spine([[23, 142], [20, 166], [15, 190]], 14, 6.5),
    spine([[236, 22], [268, 14], [300, 20]], 17, 9), spine([[-106, 98], [-90, 97], [-78, 93]], 15, 9), spine([[230, -30], [290, -44], [380, -30]], 34, 7)])
q = fbm(warpx * .045, warpz * .045, 4, 5, .5) + .05; mesa = .55 * ss(.03, .12, q) + .45 * ss(.2, .29, q) + .07 * ridged(x * .2, z * .2, 2, 4)
qd = (x * .55 + z * .83) * .12 + fbm(x * .03, z * .03, 1, 4) * 3.2; qd = qd - np.floor(qd); dune = np.where(qd < .74, qd / .74, (1 - qd) / .26) ** 1.3 * (.25 + .75 * ss(-.3, .5, fbm(x * .025, z * .025, 2, 3)))
fold = ridged((x * .87 - z * .5) * .018, (x * .5 + z * .87) * .07, 0, 4, .45) ** .9
south = ss(150, 215, z + (x - 110) * .18 + wob * 20); east = ss(190, 235, x + wob * 24)
sand = ss(-.05, .25, fbm(x * .016 + 3, z * .016, 5, 3) + .25 * ss(200, 300, z)) * np.maximum(south, east) * ss(60, 110, x)
lavam = ss(62, 30, np.hypot((x - 52) * .8, (z - 232) * .95) + wob * 16)
low = .6 * ss(-.4, 1., fbm(x * .05, z * .05, 3, 4)) + .3 * ridged(x * .08, z * .08, 1, 4)
tall = mount * alp + (1 - ss(1, 6, mount)) * (low * 1.5 + (1 - sand) * np.maximum(south, east) * (mesa * 4.6 + fold * 1.3) + sand * dune * 2.5)
tall = tall * (1 - lavam) + lavam * (.9 * ss(-.1, .12, q) + .7 * np.abs(fbm(x * .3, z * .3, 2, 4)) + .5)
rng = np.random.default_rng(81); cones = [(44, 226, 7, 4.4), (58, 232, 5, 2.8), (66, 218, 5.4, 3.4), (37, 243, 5, 2.9), (80, 232, 6.4, 3.8), (60, 250, 7.5, 4.9), (88, 250, 5, 2.6), (74, 265, 5.6, 3.2), (46, 262, 5, 2.7)]
for cx, cz, R, top in cones:
    r = np.hypot(x - cx, z - cz) * (1 + .1 * fbm(x * .4, z * .4, 3, 3)) / R; c = np.clip(1 - r, 0, 1) ** 1.25 * top * 1.28; c = np.where(r < .24, np.minimum(c, top * (.62 + .32 * (r / .24) ** 2)), c); tall = np.maximum(tall * ss(.5, 1.2, r), c)
keep = ss(1.6, 9, off + wob * 5) * ss(.6, 7, shore + wob * 3) * (.62 + .38 * ss(8, 40, off)) 
keep = np.maximum(keep, ss(5, 11, mount) * ss(2.5, 11, off) * ss(1, 8, shore) * .9)
for d, a, b in rd: keep *= ss(a + 1, a + b * 1.5, d + wob * 2)
keep *= .12 + .88 * ss(.5, 3.4, way)
# the villages: place by hand, as (what, x, z, half its width in cells)
V = [('town', 88, -6, 3.4), ('village', 64, -24, 2.6), ('village', 97, -38, 2.6), ('farm', 108, -14, 2.4), ('village', 128, 6, 2.6), ('farm', 150, 4, 2.4), ('farm', 50, 2, 2.3), ('castle1', 38, 8, 2.1), ('village', 30, -50, 2.6), ('town', -8, -54, 3.2), ('village', -50, -62, 2.6), ('village', -92, -66, 2.6),
     ('town', 232, 38, 3.2), ('village', 246, 26, 2.5), ('farm', 216, 28, 2.4), ('village', 262, 40, 2.5), ('village', 192, 150, 2.6), ('town', 218, 165, 3.2), ('village', 241, 191, 2.6), ('farm', 205, 171, 2.4), ('village', 274, 184, 2.6), ('town', 300, 204, 3.2), ('tents', 196, 118, 2.9), ('tents', 226, 128, 2.9), ('tents', 150, 168, 2.9), ('tents', 176, 192, 2.9), ('tents', 126, 206, 2.9), ('market', 156, 200, 2.2), ('caravan', 246, 161, 3.4), ('tents', 262, 120, 2.9), ('castle2', 208, 84, 2.2), ('tents', 226, 74, 2.9),
     ('village', 29, 220, 2.6), ('farm', 40, 212, 2.3), ('castle2', 72, 206, 2.1), ('village', 46, 276, 2.6), ('town', 13, 145, 2.7), ('village', 1, 158, 2.3), ('town', -1, 196, 3.0), ('village', -7, 224, 2.5), ('farm', 29, 138, 2.0), ('village', 13, 172, 2.2), ('village', 30, 182, 2.3), ('town', -70, 88, 3.), ('village', -98, 104, 2.5)]
hh = tall * keep * land; e = cv2.resize(hh, (w * 3 // K, h * 3 // K), interpolation=cv2.INTER_AREA).astype('f8') * 3; T.wear(e, 5, 1300000, .6); hh = np.clip(cv2.resize((np.clip(e, 0, None) / 3).astype('f4'), (w, h), interpolation=cv2.INTER_CUBIC), 0, TALL) * ss(.02, .2, keep) * land
for _, cx, cz, r in V:                                                                                  # each village stands on a level shelf at the height of its own hillside
    d = np.hypot(x - cx, z - cz); m_ = d < r; hh = hh + (float(np.median(hh[m_])) - hh) * ss(r * 2.2, r * 1.02, d)
print('shaped', round(time.time() - t0), 'highest', hh.max())
# ---------- paint ----------
n1, n2, n3 = fbm(x * .07, z * .07, 0, 5), fbm(x * .5, z * .5, 2, 5, .6), fbm(x * 2., z * 2., 3, 3, .65); n = .5 + .42 * n1 + .25 * n2
gy, gx_ = np.gradient(blur(hh, .5)); gx_ *= K; gy *= K; steep = np.hypot(gx_, gy); lie = np.arctan2(gy, gx_)
S4 = 4; zz, xx = np.mgrid[Z0:Z1:S4, X0:X1:S4].astype('f4'); xx += 2; zz += 2; a_, b_ = xx + fbm(xx * .05, zz * .05, 1, 4) * 16, zz + fbm(xx * .05 + 5, zz * .05, 2, 4) * 16
look = open(f'{here}/../look.js').read(); kindof = {n: k for k, ns in re.findall(r"^    (\w+): \[.*'([^']*)'\],?$", look, re.M) for n in ns.split('|')}; NAMES = dict(rose='rose', gold='gold', barley='barley', river='dry', coast='coast', lava='lava', oasis='barley')
assert len(kindof) >= 31, len(kindof)
seeds = [(p['lx'], p['ly'], NAMES[kindof[p['n']]], 1.) for p in P] + [(a, b, k, 3.) for a, b, k in ((150, 230, 'rose'), (200, 190, 'rose'), (260, 250, 'gold'), (330, 290, 'rose'), (150, 320, 'rose'), (100, 290, 'dry'), (260, 120, 'rose'), (340, 150, 'gold'), (250, 70, 'dry'), (240, 20, 'barley'), (330, 30, 'barley'), (150, -10, 'barley'), (90, -20, 'barley'), (200, -40, 'barley'), (110, -90, 'gold'), (40, 10, 'coast'), (36, -40, 'coast'), (-40, -60, 'coast'), (-110, -70, 'coast'), (18, 136, 'coast'), (12, 160, 'coast'), (4, 200, 'coast'), (-10, 250, 'coast'), (-85, 97, 'coast'), (30, 290, 'barley'), (50, 232, 'lava'), (66, 250, 'lava'), (300, -90, 'gold'), (400, 200, 'rose'))]
ws = {k: np.zeros_like(xx) for k in ('rose', 'gold', 'barley', 'dry', 'coast', 'lava')}
for u, v, k, s in seeds: ws[k] += s / ((u - a_) ** 2 + (v - b_) ** 2 + 50) ** 2.3
tot = sum(ws.values()); ws = {k: cv2.resize(v / tot, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1) for k, v in ws.items()}
ws['lava'] = np.maximum(ws['lava'], lavam)
def fields(size, seed, cs, hedge, rows):
    r = np.random.default_rng(seed); pt = np.stack([r.random(700) * (X1 - X0) + X0, r.random(700) * (Z1 - Z0) + Z0], 1); from scipy.spatial import cKDTree
    near = cKDTree(pt).query(np.stack([(xx + 0).ravel(), zz.ravel()], 1))[1].reshape(xx.shape); wx, wz = x + n1 * 7 + n2, z - n1 * 7 + n2; near = cv2.remap(near.astype('f4'), ((wx - X0) / S4).astype('f4'), ((wz - Z0) / S4).astype('f4'), cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE).astype(int)
    an = r.random(700) * 1.1 - .55; c, s = np.cos(an)[near], np.sin(an)[near]; a, b = x + n1 * 2, z - n1 * 2; u, v = a * c + b * s, -a * s + b * c; i = np.floor(u / size); l = size * 2.2; cut = np.mod(np.sin(i * 91.7 + near * 13.1) * 9173.3, 1); v = v + l * cut; l = l * (.6 + .9 * np.mod(cut * 57.3, 1)); j = np.floor(v / l)
    k = np.mod(np.sin(i * 127.1 + j * 311.7 + near * 74.7) * 43758.5453, 1); c = np.stack(hexes(*cs))[(k * len(cs)).astype(int)] * (1 + .07 * np.sin(u * 6.28 * rows) + .12 * (np.mod(k * 97.1, 1) - .5))[..., None]; e = np.minimum(np.minimum(u / size - i, 1 - u / size + i) * size, np.minimum(v / l - j, 1 - v / l + j) * l); return mix(mix(c, hexes(hedge)[0], .6), c, ss(.04, .2, e))
band = np.mod(hh * 1.9 + n1 * .5 + n2 * .05, 1); strata = ss(.08, .2, band) * (1 - ss(.5, .62, band)); col = np.zeros((h, w, 3), 'f4'); tot = np.zeros((h, w), 'f4')
def lay(k, c): global col, tot; col += c * ws[k][..., None]; tot += ws[k]
c = ramp(n, '#a05537', '#c0744c', '#d59466', '#e4b081'); c = mix(c, ramp(strata, '#a2533a', '#e3a878'), ss(.4, 1.1, steep) * .8); rip = np.sin((z * .8 + x * .34 + n1 * 5) * 4.5 + n2 * 2); c *= (1 + .04 * rip * ss(.5, .2, steep))[..., None]; lay('rose', c)
c = ramp(n, '#a8683a', '#c48a4e', '#d8a768', '#e6bf84'); c = mix(c, ramp(strata, '#8e5430', '#eec78b'), ss(.35, 1.1, steep) * .55); lay('gold', c)
f = fields(2.0, 3, ('#d2b35b', '#c6a04a', '#e2c777', '#a98f4b', '#b98a52', '#8f9a4c', '#dcbd66', '#7f9448'), '#857843', 2.2); c = mix(ramp(n, '#a08a4a', '#b9a056', '#d0b970', '#d9c587'), f, ss(-.2, .1, n1 + .1 - steep * .7) * .9); c = mix(c, ramp(strata, '#8c7147', '#d9c08a'), ss(.5, 1.2, steep) * .6); lay('barley', c)
c = ramp(n, '#a56f49', '#ba875d', '#cfa175', '#dcb78b'); c = mix(c, ramp(strata, '#8c5a42', '#e7c197'), ss(.4, 1., steep) * .85); lay('dry', c)
f = fields(1.5, 5, ('#7f9a4a', '#a3a650', '#5f8440', '#c2ae60', '#8b9f4c', '#b98d59', '#6b8d42'), '#4c6336', 3.); c = ramp(n + .1 * n2, '#46662f', '#5f7f3b', '#809548', '#a3a75d'); c = mix(c, f, ss(-.1, .15, n1 + .05) * ss(.7, .2, steep) * .88); lay('coast', c)
flow = fbm(x * .12 + n2 * .4, z * .15 + n1, 4, 5, .55); c = ramp(.5 + flow * .6 + .2 * n3, '#2a2831', '#3d3941', '#554c55', '#74666a') * (.86 + .2 * np.abs(np.sin(flow * 16 + n2 * 1.3)))[..., None]; c = mix(c, ramp(n, '#7a4a3a', '#9a6549', '#b98a66'), ss(.18, .42, -flow + n2 * .25) * .8); lay('lava', c)
col /= np.maximum(tot, .01)[..., None]
for cx, cz, R, top in cones: r = np.hypot(x - cx, z - cz) / R; col = mix(col, ramp(.5 + n2 * .6 + (.5 - r) * .6, '#4a2f33', '#7c3b30', '#a94f35', '#c87348'), ss(1.05, .35, r + n2 * .14) * .86)
c = ramp(.5 * qd + .3 + n2 * .2, '#bd7a4d', '#d5965f', '#e6b27c', '#f0c894'); c *= (1 + .035 * np.sin((x * .5 + z * .9 + n1 * 3) * 8))[..., None]; col = mix(col, c, sand * ss(4, 1, mount) * .85)
# mountains: wooded feet, bare rock, snow on the very top
m = ss(1.2, 4.5, mount) * ss(.5, 2.2, hh); green_ = np.maximum(ws['coast'] * ss(-150, -96, z + wob * 40), ss(60, -40, z) * ss(-132, -96, z + wob * 40) * ss(240, 140, x) * .8); rock = ramp(.5 + n2 * .5 + .25 * (strata - .5), '#77604f', '#9a7f67', '#bda286', '#d6c0a2'); wood = ramp(.5 + n2 * .7, '#2f4a2a', '#436236', '#5f7c42', '#82914f')
col = mix(col, rock, m * np.clip(.35 + .5 * ss(.5, 1.3, steep), 0, 1)); col = mix(col, wood, m * green_ * ss(9.5, 5., hh + n2 * 3 + n1 * 2) * ss(-.5, .25, n2 + n1 * .6 + .25) * .88)
snow = ss(8.6, 11.2, hh + n2 * 2. - steep * .7); col = mix(col, ramp(.5 + n2 * .4 + .3 * np.cos(lie), '#b9b8d0', '#e4dcea', '#fbf1ec'), snow * .94)
for q_, (f1, k1) in enumerate(((.03, 2), (.06, 4))):                                                       # dry washes
    v = np.abs(fbm(x * f1 + n2 * .03, z * f1 + n2 * .03, k1, 4, .45)); w_ = (ws['rose'] + ws['gold'] * .8 + ws['dry'] * .7) * (1 - sand) * ss(.5, .2, steep) * ss(1.2, .3, hh); col = mix(col, hexes('#8a6b42')[0], ss(.05, .03, v) * w_ * .22); col = mix(col, ramp(.5 + n2 * .6, '#d9ac7c', '#e6c398', '#efd4ab'), ss(.022, .004, v + .006 * n3) * w_ * .26)
planted = np.zeros((h, w), 'f4'); f = fields(1.25, 17, ('#5f7f3e', '#7c9a45', '#a7a457', '#4c7238', '#93a04a', '#c0a95c', '#6c8d3c'), '#5b5a35', 3.4)
for d, a, b in rd: o = ss(b * 1.15, b * .7, d + n1 * 2 + n2 * .6) * (1 - ss(.8, 1.5, steep)); col = mix(col, f, o * .95); planted = np.maximum(planted, np.where(d < a + .6, 0, o))
for _, cx, cz, r in V:
    d = np.hypot(x - cx, z - cz) + n1 * 2 + n2; dry_ = float(ws['rose'][int((cz - Z0) * K), int((cx - X0) * K)] + ws['lava'][int((cz - Z0) * K), int((cx - X0) * K)])
    if dry_ < .5: o = ss(r * 2.5, r * 1.6, d); col = mix(col, f, o * .8); planted = np.maximum(planted, o * .5)
    col = mix(col, ramp(.5 + n2 * .5, '#b58a5c', '#d0a877', '#e2c295'), ss(r * 1.35, r * .8, d) * .8)
for d, a, b in rd: w_ = a * (1 + .2 * fbm(x * .2, z * .2, 3, 3)) + .07 * n2; col = mix(col, hexes('#3f5f31')[0], ss(w_ + .85, w_ + .35, d + n3 * .2) * .8); col = mix(col, ramp(.5 + n2 * .5, '#8d7a55', '#b9a374', '#d7c295'), ss(w_ + .4, w_ + .16, d + n3 * .08))
for d, a, b in rd: w_ = a * (1 + .2 * fbm(x * .2, z * .2, 3, 3)) + .07 * n2; t = np.clip(d / w_, 0, 1); c = ramp(t ** 1.5 + n2 * .1, '#1f5657', '#2c6b66', '#3f857a', '#6fa892'); col = mix(col, c, ss(w_ + .08, w_ - .1, d) * land)
d = way + n2 * .12; wet = np.minimum.reduce([a - b for a, b, _ in rd]); ok = ss(.2, .8, wet); col = mix(col, hexes('#8a5a38')[0], ss(.75, .4, d) * .3 * ok); col = mix(col, ramp(.5 + n3, '#d9b98a', '#f2dcb0'), ss(.5, .28, d) * .8 * ok)
beach = ss(2.0, .4, shore + n2 * .7) * (1 - ss(.5, 1.4, steep)); col = mix(col, ramp(.5 + n2 * .5, '#cfae7c', '#ead2a0', '#f6e7c0'), beach * .9)
micro = hh * .9 + n3 * .05 + n2 * .09; my, mx = np.gradient(cv2.GaussianBlur(micro, (0, 0), 1.1)); mx *= K; my *= K; lam = (-mx * .83 - my * .22 + .51) / np.sqrt(mx * mx + my * my + 1); k = .56 + .44 * np.clip(lam / .51, .25, 1.45); col *= np.stack([k ** 1.05, k, k ** .86], -1)
pit = blur(hh, 2.2) - hh; col *= (1 - np.clip(pit, -.5, 1.6) * .17)[..., None] * (1 + .06 * n3)[..., None]; top = col.max(-1); col *= np.where(top > 196, (196 + (top - 196) * (.4 + .35 * snow)) / np.maximum(top, 1), 1)[..., None]
# ---------- trees: the near ones stand up, the far ones are paint ----------
r = np.random.default_rng(6); img = np.clip(col, 0, 255).astype('u1'); dabs, stand = [], []; at = lambda a, X, Z: a[min(h - 1, int((Z - Z0) * K)), min(w - 1, int((X - X0) * K))]
off_, wob_ = (lambda X, Z: at(off, X, Z)), (lambda X, Z: at(wob, X, Z))
for _ in range(420000):
    X, Z = X0 + r.random() * (X1 - X0), Z0 + r.random() * (Z1 - Z0)
    if at(off, X, Z) < .9 or at(shore, X, Z) < 1.1 or at(wet, X, Z) < .5 or at(way, X, Z) < .7: continue
    st, hi, pl, co = at(steep, X, Z), at(hh, X, Z), at(planted, X, Z), at(ws['coast'], X, Z); clump = ss(-.1, .35, at(n1, X, Z) + .5 * at(n2, X, Z))
    want = .30 * pl + .42 * co * (.15 + .85 * clump) + .05 * at(ws['barley'], X, Z) + .012 * (at(ws['rose'], X, Z) + at(ws['gold'], X, Z) + at(ws['dry'], X, Z)) + .02 * at(ws['lava'], X, Z) + .3 * at(m, X, Z) * at(green_, X, Z) * (hi < 7.5)
    if r.random() < .1 and off_(X, Z) < 60 and pl < .1 and co < .5 and at(ws['barley'], X, Z) < .35 and wob_(X, Z) > .12: stand.append((X, Z, 3,   .14 + .8 * r.random() ** 4)); continue
    if r.random() > want or hi > 8.5 or any(np.hypot(X - a, Z - b) < s * 1.05 for _, a, b, s in V): continue
    lush = max(pl, co, at(m, X, Z) * at(green_, X, Z)); s = (.17 + .2 * r.random()) * (.8 + .6 * lush); dabs.append((Z, X, s, lush, r.random()))
    if lush > .45 and at(off, X, Z) < 80 and r.random() < .55: stand.append((X, Z, 1 if pl > .5 and Z > 95 and r.random() < .6 else 2 if hi > 2.6 and r.random() < .8 else 0, s))
for Z, X, s, lush, t in sorted(dabs):
    c = np.array((62, 96, 42) if lush > .4 else (122, 112, 62), float) * (.8 + .5 * t); p = lambda a, b: (int((X + a - X0) * K * 8), int((Z + b - Z0) * K * 8)); R = lambda v: max(6, int(v * K * 8)); under = img[int((Z - Z0) * K), int((X - X0) * K)] * np.array([.55, .52, .6])
    cv2.ellipse(img, p(-s * .9, s * .15), (R(s * 1.15), R(s * .55)), 0, 0, 360, under.tolist(), -1, cv2.LINE_AA, 3); cv2.ellipse(img, p(0, 0), (R(s), R(s * .86)), 0, 0, 360, (c * .66).tolist(), -1, cv2.LINE_AA, 3); cv2.ellipse(img, p(s * .25, -s * .2), (R(s * .62), R(s * .5)), 0, 0, 360, np.minimum(255, c * 1.12).tolist(), -1, cv2.LINE_AA, 3)
# ---------- squeeze: close lines near the board, wide ones far away ----------
def lines(a, b, lo, hi, n_):
    s = np.linspace(a, b, 4001); d = .36 + .64 * ss(60, 4, np.maximum(lo - s, s - hi)); c = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2)]); return np.interp(np.linspace(0, 1, n_), c / c[-1], s)
XS, ZS = lines(X0, X1, 0, W, N[0] + 1), lines(Z0, Z1, 0, H, N[1] + 1); px_ = np.interp((np.arange(SIZE[0]) + .5) / SIZE[0] * N[0], np.arange(N[0] + 1), XS); pz_ = np.interp((np.arange(SIZE[1]) + .5) / SIZE[1] * N[1], np.arange(N[1] + 1), ZS)
mx_, mz_ = np.meshgrid(((px_ - X0) * K - .5).astype('f4'), ((pz_ - Z0) * K - .5).astype('f4')); soft = cv2.GaussianBlur(img, (0, 0), .9); d = np.clip((np.gradient(px_) * K - 1.1) / .8, 0, 1)[None, :, None]; A = cv2.remap(img, mx_, mz_, cv2.INTER_CUBIC); A = A + (cv2.remap(soft, mx_, mz_, cv2.INTER_LINEAR).astype('f4') - A) * d
alpha = cv2.remap(ss(-.28, .12, shore).astype('f4'), mx_, mz_, cv2.INTER_LINEAR); 
from PIL import Image
Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype('u1')).save(f'{out}/around.webp', quality=80, alpha_quality=80, method=5)
vx, vz = np.meshgrid(((XS - X0) * K - .5).clip(0, w - 1).astype('f4'), ((ZS - Z0) * K - .5).clip(0, h - 1).astype('f4')); hv = cv2.remap(blur(hh, .35), vx, vz, cv2.INTER_LINEAR)
stand = sorted(stand); tr = np.array([[(a - X0) * 100, (b - Z0) * 100, k * 256 + min(255, s * 300)] for a, b, k, s in stand]).round().astype('<u2')
open(f'{out}/around.bin', 'wb').write(np.array([N[0] + 1, N[1] + 1, len(tr), X0 + 1000, Z0 + 1000, TALL], '<f4').tobytes() + XS.astype('<f4').tobytes() + ZS.astype('<f4').tobytes() + np.round(hv / TALL * 65535).clip(0, 65535).astype('<u2').tobytes() + tr.tobytes())
js = open(f'{here}/../look.js').read(); js = re.sub(r'/\*around\*/.*?/\*end\*/', lambda _: '/*around*/' + json.dumps([[k, a, b, s] for k, a, b, s in V], separators=(',', ':')) + '/*end*/', js, flags=re.S); open(f'{here}/../look.js', 'w').write(js)
print('painted', round(time.time() - t0), 'trees', len(tr), 'picture', os.path.getsize(f'{out}/around.webp'), 'heights', os.path.getsize(f'{out}/around.bin'))
if len(sys.argv) > 1: q = img.copy(); q[~land] = (40, 80, 130); q[play] = q[play] // 2 + 60; cv2.imwrite(sys.argv[1], cv2.resize(q, (1450, 1375), interpolation=cv2.INTER_AREA)[..., ::-1])
