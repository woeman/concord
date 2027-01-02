#!/usr/bin/env python3
"""Paints the Israel map's title picture from the two layers drawn by scene.mjs (see there for how to run both).

Adds the sky after rain, snow-topped and blue hills, a strip of sea, mist and morning light, then goes over everything with a brush:
broad strokes first, finer ones only where the picture needs them, and a little raised paint at the end.
Usage: python3 scene.py <work folder> <out.webp>      needs numpy, scipy and Pillow. The seed is fixed, so the picture never changes.
"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gauss, sobel

W, H, F = 2400, 1000, np.float32
src, out = sys.argv[1:3]
rng = np.random.default_rng(12)
Y, X = np.mgrid[0:H, 0:W].astype(F); x, y = X / 10, Y / 10          # the picture is laid out 240 wide and 100 high
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], F) / 255
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))

def noise(sx, sy, octaves=4, gain=.5):   # clouds of soft noise, about -1 to 1
    o = np.zeros((H, W), F); k = 1.
    for _ in range(octaves):
        h, w = max(4, int(H / sy) + 4), max(4, int(W / sx) + 4); g = rng.standard_normal((h, w)).astype(F)
        o += k * np.asarray(Image.fromarray(g).resize((int(w * sx), int(h * sy)), Image.BICUBIC).crop((0, 0, W, H)), F); k *= gain; sx /= 2; sy /= 2
        if min(sx, sy) < 2: break
    return o / o.std() * .5

# ---------- sky ----------
def ramp(v, stops): return np.stack([np.interp(v, [s[0] for s in stops], [rgb(s[1])[c] for s in stops]) for c in range(3)], -1).astype(F)
sun = (222., 36.)
c = ramp(y + 3 * noise(700, 200, 2), [(0, '#6d9dbd'), (14, '#90b6cb'), (26, '#b6cfd4'), (36, '#dbdcd0'), (44, '#f1dfc6'), (52, '#f3d5b6')])
d = np.hypot((x - sun[0]) * .8, (y - sun[1]) * 1.25)
c = mix(c, rgb('#ffe3b4'), .55 * np.exp(-(d / 36) ** 2)); c = mix(c, rgb('#fff6dc'), np.exp(-(d / 9) ** 2)); glow = np.exp(-(d / 60) ** 2)
# the last rain clouds: billows, lit from the low sun, blue-grey beneath
warp = noise(200, 110, 4) * 30; cl = noise(250, 84, 7, .58); cl2 = noise(520, 90, 5, .55)
n1 = np.take_along_axis(cl, np.clip(X + warp, 0, W - 1).astype(int), 1)
cover = .30 * np.exp(-((y - 11) / 8) ** 2) + .22 * np.exp(-((y - 26) / 4) ** 2) - .5 * np.exp(-(d / 22) ** 2) - .22 * np.exp(-(((x - 150) / 26) ** 2 + ((y - 16) / 9) ** 2))
den = np.clip((n1 + cover - .36) * 1.5, 0, 1); hgt = gauss(n1, 9) * 1.5 + .22 * gauss(noise(90, 46, 4, .5), 4) * sm(0, .5, den)
lx, ly = np.gradient(hgt, axis=1), np.gradient(hgt, axis=0)
lit = np.clip(.60 - (lx * .9 - ly * .9) * 13 - .34 * sm(.15, .9, gauss(den, 12)) + .1, 0, 1)
cc = ramp(lit, [(0, '#8c9fb0'), (.3, '#a9b7c1'), (.55, '#d5d4d0'), (.78, '#f6ead9'), (1, '#fffbf1')]); cc = mix(cc, rgb('#ffdcb0'), .55 * glow)
c = mix(c, cc, sm(0, .6, den) * .92)
wisp = np.clip((cl2 + .1 - np.abs(y - 33) / 20) * 1.1, 0, 1); c = mix(c, mix(np.broadcast_to(rgb('#f7ece0'), c.shape), rgb('#ffe0b6'), glow), wisp * .5)

# ---------- far hills ----------
def line(pts, rough, sc, seed):   # the crest of a range
    r = np.random.default_rng(seed); u = np.arange(W) / 10; h = np.zeros(W)
    px, py = np.array(pts, float).T; i = np.clip(np.searchsorted(px, u) - 1, 0, len(px) - 2); t = np.clip((u - px[i]) / (px[i + 1] - px[i]), 0, 1); t = t * t * (3 - 2 * t); h = py[i] + (py[i + 1] - py[i]) * t
    for k in range(6): s = sc / 2 ** k; g = gauss(r.standard_normal(W), s, mode='wrap'); h += g / g.std() * rough * 1.9 / 1.6 ** k
    return h.astype(F)
def hills(c, crest, depth, dark, mid, light, haze, hz, fold, snow=None):
    top = crest[None]; v = y - top; a = np.clip(v * 10 + .5, 0, 1)
    # gullies run down from the crest, leaning with the slope
    lean = np.gradient(gauss(crest, 30)) * 10; q = noise(fold * 1.7, fold * 1.5, 5, .52); sx = np.clip(X - v * 10 * .7 - lean[None] * v * 9, 0, W - 1).astype(int); q = np.take_along_axis(q, sx, 1)
    gx = np.gradient(gauss(q, 3), axis=1) * fold * .5 - np.gradient(gauss(q, 3), axis=0) * fold * .16; e = np.clip(.46 - gx * .42 - lean[None] * .5, 0, 1)
    col = mix(mix(np.broadcast_to(rgb(dark), c.shape), rgb(mid), e * 2), rgb(light), e * 2 - 1)
    if snow is not None: s = sm(-.5, .6, snow - v + .9 * q); col = mix(col, mix(np.broadcast_to(rgb('#a9bfd6'), c.shape), rgb('#fff7ea'), e * 1.6 - .2), s)
    t = np.clip(v / depth, 0, 1); col = mix(col, mix(np.broadcast_to(rgb(haze), c.shape), rgb('#ffe2bd'), glow * .9), hz[0] + (hz[1] - hz[0]) * t); return mix(c, col, a)
c = hills(c, line([[0, 48], [96, 46], [120, 44], [140, 39.6], [154, 35.4], [165, 31.6], [176, 33.6], [190, 38.6], [206, 41.4], [240, 42]], .22, 46, 3), 14, '#7893b0', '#98aec2', '#cfcdcb', '#d5dad6', (.12, .7), 120, snow=5.5)
c = hills(c, line([[0, 48], [60, 48], [78, 46.4], [94, 44.6], [110, 45.2], [126, 42.8], [144, 43.8], [166, 42.4], [188, 40.6], [206, 42.2], [226, 39.8], [240, 40.6]], .22, 40, 5), 12, '#5c7f9d', '#7f9cb0', '#b9c2bf', '#d9ddd4', (.08, .66), 90)
# the sea past Carmel, shining
sea = np.clip((y - 46.2) * 10, 0, 1) * np.clip((96 - x) / 24, 0, 1); rip = noise(70, 3.2, 3, .6); sc = ramp(y + rip * .25, [(46.2, '#fdf3dc'), (47.4, '#cfe5e0'), (49.5, '#8cc4cc'), (52.5, '#5fa6b4')]); sc = mix(sc, rgb('#fffaf0'), np.clip(rip * 1.4 - .35, 0, 1) * .9); c = mix(c, sc, sea)
c = hills(c, line([[0, 42.6], [12, 41.2], [26, 42.2], [40, 43.6], [52, 45.4], [62, 47.4], [70, 49.6], [76, 52], [240, 60]], .2, 30, 7), 9, '#54788f', '#7799a0', '#b4c2b2', '#dfe5db', (.05, .6), 70)
c = hills(c, line([[0, 51], [16, 49.8], [34, 51], [52, 52.8], [70, 53.2], [88, 51.6], [104, 50.8], [124, 49.4], [146, 50], [166, 48.2], [186, 47.2], [204, 48.6], [222, 46.4], [240, 46.8]], .2, 26, 9), 10, '#45646a', '#708b7c', '#aeb591', '#dcdccb', (.0, .6), 60)
mist = np.exp(-((y - 55.6 + 1.2 * noise(500, 60, 3)) / 3.2) ** 2); c = mix(c, mix(np.broadcast_to(rgb('#eef0e6'), c.shape), rgb('#ffe9c8'), glow * 1.2), mist * .62)

# ---------- the drawn layers, with the mist lying between them ----------
def layer(c, name):
    a = np.asarray(Image.open(os.path.join(src, name + '.png')).convert('RGBA'), F) / 255; return a[..., :3], a[..., 3]
m, a = layer(c, 'middle')
big, fine = noise(240, 90, 4), noise(26, 12, 3); g = np.clip((y - 55) / 6, 0, 1); far = np.clip((66 - y) / 12, 0, 1)
land = (m[..., 1] > m[..., 2] * 1.12)[..., None] * np.clip((y - 54.6) / 2, 0, 1)[..., None]       # fields and slopes, not the walls
walls = (1 - np.clip(land * 9, 0, 1)) * (y < 56)[..., None]; m = m * (1 + walls * (.05 * big + .07 * fine)[..., None]) * (1 - walls * (.20 * np.clip((140 - x) / 44, 0, 1))[..., None] * np.array([1, .85, .6], F)); m = m * (1 + land * (.17 * big + .11 * fine)[..., None]); dapple = sm(.15, .75, noise(420, 70, 3) + .1)   # cloud shadows drifting over the plain
m = m * (1 - land * (.26 * dapple * np.clip((x < 232) * 1., 0, 1))[..., None] * np.array([1, .86, .66], F)); 
m = mix(m, mix(np.broadcast_to(rgb('#dfe8dc'), m.shape), rgb('#ffe6c0'), glow), .30 * far * np.clip((y - 54) / 2, 0, 1) * (1 - sm(0, 26, 62 + 1.2 * (y - 54) - np.abs(x - 139))))
c = mix(c, m, a)
ground = np.exp(-((y - 60.6 + 1.6 * noise(380, 50, 3)) / 1.5) ** 2) * np.clip((np.abs(x - 139) - 38) / 14, 0, 1); c = mix(c, mix(np.broadcast_to(rgb('#f2f2e6'), c.shape), rgb('#ffe9c6'), glow), ground * .5)
for sx, sy, k in ((116., 43., .9), (160.4, 41.2, 1.), (129.4, 40, .7)):   # breakfast fires
    u = sy - y; cx = sx + .9 * np.sin(u * .42) * np.clip(u / 7, 0, 1) - .035 * u * np.abs(u) * .6; w = (.35 + .11 * np.maximum(u, 0)) * k; s = np.exp(-((x - cx) / w) ** 2) * np.clip(u / .8, 0, 1) * np.clip(1 - u / 15, 0, 1) * (.72 + .5 * fine); c = mix(c, mix(np.broadcast_to(rgb('#f3f1ee'), c.shape), rgb('#fff0d2'), glow), np.clip(s, 0, 1) * .62)
c = c + (np.exp(-(d / 70) ** 2) * .10)[..., None] * rgb('#ffd79a')
n, b = layer(c, 'near'); c = mix(c, c * .6, np.clip(gauss(np.roll(b, (6, -10), (0, 1)), 9) - b, 0, 1) * .5 * (y > 72)); n = n * (1 + (.10 * big + .07 * fine)[..., None]); c = mix(c, n, b)
ang = np.arctan2(y - sun[1], sun[0] - x); ray = np.clip(.5 + .5 * np.sin(ang * 31 + 2.3 * np.sin(ang * 9)), 0, 1) ** 2 * np.exp(-d / 95) * (y > sun[1] - 6); c = c + (gauss(ray, 5) * .06)[..., None] * rgb('#ffe2b0')
c = np.clip(c, 0, 1).astype(F)

# ---------- the brush ----------
lum = lambda i: i @ np.array([.3, .59, .11], F)
L = gauss(lum(c), 2.5); gx, gy = sobel(L, 1), sobel(L, 0); J = [gauss(v, 8) for v in (gx * gx, gy * gy, gx * gy)]; th = .5 * np.arctan2(2 * J[2], J[0] - J[1]) + np.pi / 2; co = np.sqrt((J[0] - J[1]) ** 2 + 4 * J[2] ** 2) / (J[0] + J[1] + 1e-6)
hyp = np.where(y < 52, .12 * np.sin(x * .07), 0)   # where nothing leads the eye, strokes lie level
strong = np.clip(co * 1.3, 0, 1) * np.clip((J[0] + J[1]) * 400, 0, 1); dx, dy = np.cos(th), np.sin(th); s0 = np.where(dx < 0, -1, 1); dx, dy = dx * s0, dy * s0; dx, dy = mix(np.cos(hyp)[..., None], dx[..., None], strong)[..., 0], mix(np.sin(hyp)[..., None], dy[..., None], strong)[..., 0]
cv = np.broadcast_to(c.mean((0, 1)), c.shape).copy(); hm = np.zeros((H, W), F); detail = gauss(np.abs(lum(c) - gauss(lum(c), 5)), 5)
for R, keep, long in ((15, 0, 5), (7.5, .016, 5), (3.8, .022, 4.5), (1.9, .026, 4), (1.1, .034, 3)):
    ref = gauss(c, (R * .45, R * .45, 0)) if R > 1.5 else c; st = R * 1.05; py, px = np.mgrid[0:H + st:st, 0:W + st:st]; px = (px + rng.uniform(-.5, .5, px.shape) * st * 1.2).ravel(); py = (py + rng.uniform(-.5, .5, py.shape) * st * 1.2).ravel(); k = (px >= 0) & (px < W) & (py >= 0) & (py < H); px, py = px[k], py[k]
    ix, iy = px.astype(int), py.astype(int)
    if keep: er = gauss(np.abs(cv - c).mean(-1), R * .6)[iy, ix]; k = er > keep; px, py, ix, iy = px[k], py[k], ix[k], iy[k]
    o = rng.permutation(len(px)); px, py, ix, iy = px[o], py[o], ix[o], iy[o]; col = ref[iy, ix]; f = rng.normal(0, .016 if R > 3 else .010, (len(px), 1)); tint = rng.normal(0, .007, (len(px), 3)); col = np.clip(col * (1 + f * 1.6) + tint, 0, 1); ln = R * long * rng.uniform(.5, 1.1, len(px)) * np.where(detail[iy, ix] > .03, .6, 1)
    P = [(px, py)]; qx, qy = px.copy(), py.copy()
    for _ in range(3): jx, jy = np.clip(qx, 0, W - 1).astype(int), np.clip(qy, 0, H - 1).astype(int); go = np.abs(ref[jy, jx] - col).mean(-1) < .085; qx, qy = qx + dx[jy, jx] * ln / 3 * go, qy + dy[jy, jx] * ln / 3 * go; P.append((qx, qy))
    im = Image.fromarray((np.clip(cv, 0, 1) * 255 + .5).astype(np.uint8)); hi = Image.fromarray((np.clip(hm, 0, 1) * 255).astype(np.uint8)); D, Dh = ImageDraw.Draw(im), ImageDraw.Draw(hi); ci = (col * 255 + .5).astype(int); hv = rng.integers(70, 200, len(px)); w = max(1, int(round(R * 1.7)))
    A = np.stack([np.stack(p, -1) for p in P], 1)
    for i in range(len(px)):
        q = [tuple(t) for t in A[i].tolist()]; D.line(q, fill=tuple(ci[i].tolist()), width=w, joint='curve'); Dh.line(q, fill=int(hv[i]), width=w, joint='curve')
        if w > 3: (ex, ey), (fx_, fy) = q[0], q[-1]; r = w / 2 - .5; D.ellipse((ex - r, ey - r, ex + r, ey + r), fill=tuple(ci[i].tolist())); D.ellipse((fx_ - r, fy - r, fx_ + r, fy + r), fill=tuple(ci[i].tolist()))
    new = np.asarray(im, F) / 255; cv = new if R < 3 else gauss(new, (.7, .7, 0)); hm = np.asarray(hi, F) / 255; print('brush', R, len(px), flush=True)
# small things that must stay crisp keep a little of the drawing
k = np.clip(detail * 9, 0, .62)[..., None]; cv = cv * (1 - k) + c * k
# raised paint: bristle marks along the strokes, lit from the right
br = rng.standard_normal((H, W)).astype(F); hz_, vt = gauss(br, (.6, 7)), gauss(br, (7, .6)); bris = np.where(np.abs(dx) > np.abs(dy), hz_ / hz_.std(), vt / vt.std()); h = gauss(hm, 1) * 1.5 + bris * .10; em = -np.gradient(h, axis=1) * -.5 + np.gradient(h, axis=0) * .6
cv = cv * (1 + np.clip(em, -.3, .3) * .34)[..., None]
# the last glaze: warm lights, cool shadows, a slightly darker foot
l = lum(cv)[..., None]; cv = l + (cv - l) * (.93 - .10 * sm(.45, .9, l)); green = np.clip(cv[..., 1:2] - np.maximum(cv[..., 0:1], cv[..., 2:3]), 0, 1); cv = cv + green * np.array([.34, -.06, .04], F); cv = cv + (l - .5) * np.array([.05, .012, -.045], F); cv = np.clip(cv, 0, 1) ** .88; cv = .5 + (cv - .5) * 1.05; cv = cv * (1 - .20 * np.clip((y - 84) / 16, 0, 1) ** 1.5)[..., None]
im = Image.fromarray((np.clip(cv, 0, 1) * 255 + .5).astype(np.uint8)).resize((1920, 800), Image.LANCZOS); im.save(out, 'WEBP', quality=82, method=6); im.save(os.path.join(src, 'scene.png')); print(out, os.path.getsize(out) // 1024, 'KB')
