"""Shahmaran's card and her spell's icon, made from pictures Agora already has. Nothing is generated and nothing is bought.
    python3 origins/forge/portrait.py [the Agora folder]
Her painting was made on studio grey. She is lifted off it, set in front of Agora's own Middle East hall, and lit to suit."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '../../../Agora')
OUT = os.path.join(HERE, '../art'); S = 2          # worked at twice the size, so the cut edge is smooth
load = lambda f: Image.open(os.path.join(AGORA, 'bestiary/art', f)).convert('RGB')
arr = lambda im: np.asarray(im, np.float32) / 255
def save(a, name, size): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name), quality=88)
def blur(a, s): return nd.gaussian_filter(a, (s, s, 0) if a.ndim == 3 else s)
def step(a, lo, hi): t = np.clip((a - lo) / (hi - lo), 0, 1); return t * t * (3 - 2 * t)

src = load('paintings/shahmaran-1.jpg'); src = arr(src.resize((src.width * S, src.height * S), Image.LANCZOS)); H, W, _ = src.shape
y, x = np.mgrid[0:H, 0:W].astype(np.float32); x /= W; y /= H

# ---- lift her off the grey: whatever is that grey and joins on to it from outside, plus the gaps in her hair
paper = np.stack([nd.median_filter(src[:, :, c], 5) for c in range(3)], -1)
grey = np.median(np.concatenate([src[:200, :140].reshape(-1, 3), src[:200, -140:].reshape(-1, 3)]), 0)
off = np.sqrt((((paper - grey) * (1, 1, 1)) ** 2).sum(-1)) + 1.4 * (paper.max(-1) - paper.min(-1))
lab, n = nd.label(off < .17); size = nd.sum(np.ones_like(lab), lab, np.arange(n + 1)); size[0] = 0
back = np.isin(lab, np.flatnonzero(size > 160))
near = nd.binary_dilation(back, iterations=5)
raw = np.sqrt(((src - grey) ** 2).sum(-1)) + 1.2 * (src.max(-1) - src.min(-1))
alpha = np.where(back, 0, np.where(near, step(raw, .10, .46), 1.)); alpha = blur(alpha.astype(np.float32), .9)
her = np.clip((src - grey * (1 - alpha[..., None])) / np.maximum(alpha[..., None], .12), 0, 1)     # take the grey back out of the soft edge
edge = (alpha < .97)[..., None]; her = np.where(edge, np.minimum(her, src * .9), her)

# ---- the hall behind her, at dusk, out of focus, turned towards river green
hall = load('hall-mideast.jpg'); w = hall.width; hall = arr(hall.crop((int(w * .16), int(w * .02), int(w * .84), int(w * .70))).resize((W, H), Image.LANCZOS))
hall = blur(hall, 5.); lum = hall.mean(-1, keepdims=True); hall = (hall * .72 + lum * np.array((.10, .34, .36))) * .80
glow = np.exp(-(((x - .5) / .34) ** 2 + ((y - .42) / .40) ** 2))[..., None]; hall += glow * np.array((.16, .20, .15)) * .55

# ---- light: warm from the left, the hall's green at her right edge, darker towards the hem
inner = blur(alpha, 7); rim = np.clip(alpha - inner, 0, 1) * 1.7; side = np.gradient(blur(alpha, 9), axis=1); side /= np.abs(side).max()
fig = her ** 1.16; fig = fig * (1.06 - .42 * step(y, .52, 1.05))[..., None] * (1.05 - .30 * step(x, .40, 1.))[..., None]
fig = fig + (rim * np.clip(-side * 3, 0, 1))[..., None] * np.array((.16, .50, .46)) + (rim * np.clip(side * 3, 0, 1))[..., None] * np.array((.62, .38, .16))
card = hall * (1 - .35 * blur(alpha, 26)[..., None]) * (1 - alpha[..., None]) + fig * alpha[..., None]
card *= (1 - .45 * step(np.hypot((x - .5) * 1.05, (y - .46)), .42, .78))[..., None]
save(card, 'shahmaran-1.jpg', 512)

# ---- the icon: her two snakes, face to face over the life they have drawn out
I = 512; iy, ix = np.mgrid[0:I, 0:I].astype(np.float32) / I
r = np.random.default_rng(7)
def cloud(scale, seed):
    q = np.random.default_rng(seed); o = np.zeros((I, I), np.float32)
    for k in range(5): o += nd.zoom(q.standard_normal((3 * 2 ** k + 3,) * 2), I / (3 * 2 ** k + 3), order=3)[:I, :I].astype(np.float32) * .55 ** k
    return (o - o.min()) / (o.max() - o.min())
a, b = cloud(3, 5), cloud(3, 9); wx, wy = ix + .16 * (a - .5), iy + .16 * (b - .5); c1 = nd.map_coordinates(a, [np.clip(wy * I, 0, I - 1), np.clip(wx * I, 0, I - 1)], order=1)
fall = np.exp(-((np.hypot(ix - .5, iy - .48) / .40) ** 2.4))
icon = (c1 ** 2.2)[..., None] * np.array((.03, .60, .40)) * (.25 + 1.2 * fall[..., None]) + np.array((.0, .035, .03))
def smooth(v): return blur(v, 1.)
box = (int(.608 * W), int(.325 * H), int(.815 * W), int(.665 * H)); sn, sa = her[box[1]:box[3], box[0]:box[2]], alpha[box[1]:box[3], box[0]:box[2]]
yy, xx = np.mgrid[0:sa.shape[0], 0:sa.shape[1]].astype(np.float32); yy /= sa.shape[0]; xx /= sa.shape[1]
dress = (sn[..., 0] - sn[..., 1] > .22) | (sn.max(-1) < .20) | (sn[..., 2] > sn[..., 1] * 1.25); keep = nd.binary_opening((sa > .5) & ~nd.binary_opening(dress, iterations=2), iterations=2)
l2, n2 = nd.label(keep); big = 1 + np.argmax(nd.sum(keep, l2, np.arange(1, n2 + 1))); keep = nd.binary_fill_holes(nd.binary_closing(l2 == big, iterations=4))
sa = np.minimum(blur(keep.astype(np.float32), 1.3), sa); sa *= 1 - step(yy, .80, .97)
h = int(I * .84); wd = int(h * sa.shape[1] / sa.shape[0])
def size(v): return np.asarray(Image.fromarray((np.clip(v, 0, 1) * 255).astype('uint8')).resize((wd, h), Image.LANCZOS), np.float32) / 255
sn, sa = size(sn), size(sa); sn = np.clip((sn - .10) * 1.32, 0, 1) ** 1.25 * np.array((.72, 1.12, 1.0))
def lay(img, im, al, at):
    x0 = at; y0 = int(I * .10); xs, xe = max(0, x0), min(I, x0 + im.shape[1]); im, al = im[:, xs - x0:xe - x0], al[:, xs - x0:xe - x0]; hh = min(im.shape[0], I - y0); im, al = im[:hh], al[:hh]
    ed = np.clip(al - blur(al, 7), 0, 1)[..., None]; im = im + ed * np.array((.9, 1.5, .8)) * 1.1
    img[y0:y0 + hh, xs:xe] = img[y0:y0 + hh, xs:xe] * (1 - al[..., None]) + im * al[..., None]
d = np.hypot(ix - .5, (iy - .45) * 1.0)
core = np.exp(-(d / .050) ** 2)[..., None] * np.array((1.3, 1.1, .8)) + np.exp(-(d / .12) ** 2)[..., None] * np.array((.95, .30, .12)) + np.exp(-(d / .25) ** 2)[..., None] * np.array((.38, .10, .06))
icon += core * .75
lay(icon, sn, sa, int(I * .485)); lay(icon, sn[:, ::-1], sa[:, ::-1], int(I * .515) - wd)
icon += core * .55
for _ in range(46):
    u = r.uniform(0, 6.28); q = r.uniform(.08, .42); px, py = .5 + q * np.cos(u), .45 + q * np.sin(u) * .9; k = r.uniform(.0025, .006)
    icon += np.exp(-(((ix - px) ** 2 + (iy - py) ** 2) / k ** 2))[..., None] * np.array((.7, 1., .6) if r.uniform() < .6 else (1., .6, .25)) * r.uniform(.4, 1.)
frame = np.minimum(np.minimum(ix, 1 - ix), np.minimum(iy, 1 - iy)); icon *= step(frame, .0, .05)[..., None]
save(icon, 'shahmaran-spell.webp', 256)
