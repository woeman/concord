"""The fine grain the game lays over a surface up close: one tall picture of eight 512 squares that repeat without a seam.
Red: lighter or darker (128 is unchanged). Green: height. Blue: warmer or cooler.   python3 grain.py <out.webp>"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
N = 512
def noise(b, seed, sx=1, sy=1):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(N); k = np.hypot(*np.meshgrid(f * sx, f * sy)); k[0, 0] = 1; a = np.fft.ifft2(np.fft.fft2(r.standard_normal((N, N))) * np.minimum(1, (k * 60) ** 2) / k ** b).real; return a / a.std()
def dots(n, lo, hi, seed, soft=1.0):
    r = np.random.default_rng(seed); y, x = np.mgrid[:N, :N]; a = np.zeros((N, N))
    for _ in range(n):
        cx, cy, q = r.random() * N, r.random() * N, lo + (hi - lo) * r.random() ** 2; w = int(q * 1.6) + 2; ix, iy = int(cx), int(cy); yy, xx = np.mgrid[-w:w + 1, -w:w + 1]; d = np.hypot(xx + ix - cx, (yy + iy - cy) * (1 + r.random() * .6)) / q; v = np.clip((1 - d) * soft * 2, 0, 1); ya, xa = (yy + iy) % N, (xx + ix) % N; a[ya, xa] = np.maximum(a[ya, xa], v * (.6 + .4 * r.random()))
    return a
def lines(n, seed, ang=0, spread=3.2, ln=(10, 40)):
    r = np.random.default_rng(seed); a = np.zeros((N, N))
    for _ in range(n):
        x, y, t, l, v = r.random() * N, r.random() * N, ang + (r.random() - .5) * spread, r.uniform(*ln), r.random()
        for k in np.arange(0, l, .5): a[int(y + np.sin(t) * k) % N, int(x + np.cos(t) * k) % N] = v
    return nd.gaussian_filter(a, .6, mode='wrap') * 2
def one(h, tone, warm=None, k=.16, t=.12):
    h = (h - h.mean()) / h.std(); tone = (tone - tone.mean()) / tone.std(); w = noise(1.3, 99) if warm is None else warm
    return np.clip(np.stack([128 + 127 * np.clip(tone * t, -.9, .9), 128 + 127 * np.clip(h * .3, -1, 1), 128 + 127 * np.clip(w * .12, -1, 1)], -1), 0, 255)
def strip():
    a = noise(1.1, 1); f = noise(.35, 2); p = dots(520, 1.5, 9, 3); stone = one(a * .5 + f * .35 - p * 2.6, a * .6 + f * .6 - p * 1.6)
    b = noise(1.5, 4); s = lines(900, 5, 0, 6.3, (6, 26)); plaster = one(b + f * .25 + s * .5, b * .7 + f * .4 + s * .9, t=.09)
    g = dots(1500, 1.2, 7, 7, 2); g2 = dots(70, 7, 17, 8, 2); earth = one(noise(1.2, 9) * .5 + g * 1.3 + g2 * 2.2 + f * .25, noise(1.1, 10) * .7 + g * .8 + g2 * 1.1 + f * .6, t=.14)
    r = noise(1.25, 11, 1.6, .28); cr = np.abs(noise(1.5, 12)); cr = np.clip(1 - cr * 9, 0, 1); rock = one(r + noise(.8, 13) * .4 - cr * 1.8, r * .7 + f * .4 - cr * 1.4, t=.16)
    w = noise(1.0, 14, 9, .5); wood = one(w, w + f * .3, t=.16)
    y, x = np.mgrid[:N, :N]; c = np.sin(x * 2 * np.pi / 8) * np.sin(y * 2 * np.pi / 8) + .5 * np.sin(x * 2 * np.pi / 8 + np.pi * ((y // 8) % 2)); cloth = one(c + noise(1.4, 15) * .5, c * .5 + noise(1.2, 16) * .6, t=.10)
    gr = lines(7000, 17, 1.57, 1.7, (8, 26)); gr2 = noise(1.3, 18); grass = one(gr + gr2 * .35, gr * 1.1 + gr2 * .5, t=.24)
    m = noise(1.6, 19); metal = one(m + dots(160, 2, 8, 20) * -.6, m * .6 + f * .3, t=.07)
    return Image.fromarray(np.concatenate([stone, plaster, earth, rock, wood, cloth, grass, metal]).astype('uint8'))
if __name__ == '__main__': strip().save(sys.argv[1], quality=88, method=6)
