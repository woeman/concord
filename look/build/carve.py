"""Carves pictures in stone. A piece is drawn as a height map, then lit from above left the way Agora's painted frames are,
with grime in the hollows, wear on the edges and the grain of limestone. The colours of the ramp are taken from those frames.
Used by regalia.py. Needs numpy, scipy and Pillow."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as blur, distance_transform_edt as edt, zoom

RAMP = np.array([[0, 16, 13, 10], [40, 48, 39, 30], [70, 78, 69, 58], [100, 107, 97, 85], [140, 149, 139, 125], [180, 188, 178, 164], [215, 217, 208, 195], [255, 240, 232, 219]], float)

def noise(h, w, size, seed, octaves=5, tile=False):
    """Soft cloudy noise, 0 to 1. With tile it meets itself at every edge."""
    r = np.random.default_rng(seed); out = np.zeros((h, w)); amp = 1; total = 0
    for o in range(octaves):
        s = max(1.0, size / 2 ** o); n = r.standard_normal((h, w)); n = blur(n, s, mode='wrap' if tile else 'reflect'); n /= n.std() + 1e-9
        out += n * amp; total += amp ** 2; amp *= .55
    return np.clip(.5 + out / np.sqrt(total) * .2, 0, 1)

def canvas(w, h, k=4):
    """A drawing k times too large, for clean edges. Read it back with take()."""
    im = Image.new('L', (w * k, h * k), 0); return im, ImageDraw.Draw(im)
def take(im, w, h): return np.asarray(im.resize((w, h), Image.LANCZOS), float) / 255

def bevel(mask, width, round=True):
    """The height of a raised shape: it climbs from its edge over `width` pixels, then is flat."""
    d = np.clip((edt(mask > .5) - .5) / width, 0, 1); d = np.sqrt(1 - (1 - d) ** 2) if round else d
    return d * width * np.clip(mask * 2, 0, 1)

def relief(path, size, depth=9, detail=1.0):
    """A low relief from a depth picture of one of the models (depths.mjs). The far side is pressed forward, as a carver does it.
    Gives height and mask, both `size` high."""
    a = np.asarray(Image.open(path), float); m = a[..., 3] > 0; v = a[..., 0] + a[..., 1] / 255
    ys, xs = np.where(m); box = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1)); m = m[box]; v = v[box]
    lo, hi = np.percentile(v[m], [2, 98]); v = np.where(m, np.clip((v - lo) / (hi - lo), 0, 1), 0)
    def mb(x, s): w = blur(m.astype(float), s); return np.where(m, blur(x * m, s) / np.maximum(w, 1e-3), 0)
    H = m.shape[0]; big = mb(v, H * .05); mid = mb(v, H * .012); fine = v - mid; mid = mid - big
    lift = np.clip(edt(m) / (H * .022), 0, 1) ** .5
    h = (.55 * lift + .3 * big + 1.5 * np.tanh(mid * 5) * .16 * detail + 2.2 * np.tanh(fine * 14) * .075 * detail) * m
    k = size / H; h = zoom(h, k, order=1); mk = np.clip(zoom(m.astype(float), k, order=1), 0, 1)
    return h * depth, mk

def light(h, seed=1, rough=1.0, base=.62, warm=1.0, grime=1.0, wear=1.0, ao=(2, 6, 16), tile=False, tint=None):
    """Lights a height map as pale limestone. Returns RGB floats."""
    H, W = h.shape; mode = 'wrap' if tile else 'nearest'
    grain = noise(H, W, 1.1, seed, 2, tile) - .5; cloud = noise(H, W, 26, seed + 1, 5, tile) - .5; pits = noise(H, W, 2.4, seed + 2, 2, tile)
    hh = h + (grain * .55 - np.clip(.24 - pits, 0, 1) * 4) * rough
    gy, gx = np.gradient(hh); n = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1); nx, ny = -gx * n, -gy * n
    lx, ly, lz = -.42, -.72, .55; lit = nx * lx + ny * ly + n * lz
    fill = np.clip(nx * .5 + ny * .5 + n * .3, 0, 1) * .10
    occ = sum(np.clip(blur(h, s, mode=mode) - h, 0, None) / (s * .55) for s in ao) / len(ao)
    edge = np.clip(h - blur(h, 1.6, mode=mode), 0, None)
    L = 255 * (base * (.18 + 1.45 * np.clip(lit, 0, 1.1)) + fill) * (1 + cloud * .32) * np.exp(-occ * 2.1 * grime) + np.clip(edge, 0, 2) * 26 * wear
    # a hard shadow just under what stands proud
    sh = np.zeros_like(h)
    for i in range(1, 9): sh = np.maximum(sh, np.roll(np.roll(h, i, 0), int(i * .55), 1) - h - i * .85)
    L *= 1 - .45 * np.clip(sh / 3, 0, 1); L = np.clip(L, 0, 250)
    c = np.stack([np.interp(L, RAMP[:, 0], RAMP[:, i]) for i in (1, 2, 3)], -1)
    stain = noise(H, W, 40, seed + 5, 3, tile)[..., None]
    c = c * (1 + (stain - .5) * np.array([.10, .02, -.16]) * warm)
    return c if tint is None else c * np.asarray(tint, float)

def over(under, rgb, a): a = a[..., None]; return under * (1 - a) + rgb * a
def shadow(mask, dx, dy, s, strength): return np.clip(blur(np.roll(np.roll(mask, dy, 0), dx, 1), s), 0, 1) * strength
def save(rgb, alpha, path, q=90):
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(alpha, 0, 1) * 255]).astype('uint8'), 'RGBA'); im.save(path, quality=q, method=6, exact=False); return im
