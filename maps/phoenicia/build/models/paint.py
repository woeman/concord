"""Surface pictures that only Phoenicia needs: pale coast limestone, cedar, purple cloth, glass, shell and snow. Drawn here, so nothing needs a licence."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from textures import ashlar, plaster, leaves, rock, snowpeak, water, brick, _tint, _noise, _rgb, _star

def bossed(size, base, joint, rows, seed):
    """Phoenician ashlar: long headers and stretchers, each with a drafted edge and a rough middle"""
    S = size * 2; im = Image.new('RGB', (S, S), joint); d = ImageDraw.Draw(im); h = S / rows; r = np.random.default_rng(seed)
    for j in range(rows):
        x = 0; widths = [2.4, 1.0, 2.0, 1.0, 1.6] if j % 2 else [1.0, 2.2, 1.0, 1.8, 2.0]; t = sum(widths); off = (j * .31 % 1) * S
        for w in widths:
            a, b = x * S / t + off, (x + w) * S / t + off; x += w; k = 1 + (r.random() - .5) * .2; c = _rgb(base) * k
            for o in (0, -S):
                d.rectangle([a + o + 3, j * h + 3, b + o - 3, (j + 1) * h - 3], fill=tuple(np.clip(c * 1.06, 0, 255).astype(int))); g = h * .16
                d.rounded_rectangle([a + o + g, j * h + g, b + o - g, (j + 1) * h - g], 9, fill=tuple(np.clip(c * .93, 0, 255).astype(int)), outline=tuple(np.clip(c * .8, 0, 255).astype(int)), width=3)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .34)

def cloth(size, field, band, gold, seed, stripes=4):
    """woven stripes with a fine gold line, for sails and awnings"""
    im = Image.new('RGB', (size, size), field); d = ImageDraw.Draw(im); w = size / stripes
    for i in range(stripes): d.rectangle([i * w, 0, i * w + w * .34, size], fill=band); d.rectangle([i * w + w * .38, 0, i * w + w * .42, size], fill=gold); d.rectangle([i * w - w * .07, 0, i * w - w * .03, size], fill=gold)
    a = np.asarray(im, float); y = np.arange(size)[:, None, None]; a = a * (.95 + .05 * np.sin(y * math.pi / 1.5)); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .2)

def tiles(size, base, dark, n, seed):
    """rows of round clay roof tiles"""
    S = size * 2; im = Image.new('RGB', (S, S), dark); d = ImageDraw.Draw(im); w = S / n; r = np.random.default_rng(seed)
    for j in range(n):
        for i in range(n):
            c = _rgb(base) * (.84 + .3 * r.random()); x, y = i * w, j * w
            for q in range(5): f = .7 + .42 * math.sin((q + .5) / 5 * math.pi); d.rectangle([x + w * (.06 + q * .176), y + 2, x + w * (.06 + (q + 1) * .176), y + w - w * .12], fill=tuple(np.clip(c * f, 0, 255).astype(int)))
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .25)

def planks(size, base, seed, n=7):
    """sawn cedar: long boards with a wandering grain"""
    a = np.zeros((size, size, 3)); g = _noise(size, 1.2, seed); r = np.random.default_rng(seed); y = np.arange(size)
    for i in range(n):
        s = slice(i * size // n, (i + 1) * size // n); v = np.sin((y[s, None] * .5 + g[s] * 26 + i * 5)) * .07 + 1; a[s] = (_rgb(base) * (.86 + .28 * r.random())) * v[..., None]; a[i * size // n: i * size // n + 3] *= .5
    return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .24)

def shells(size, seed):
    """a bank of crushed murex, white and grey with purple still in it"""
    im = Image.new('RGB', (size, size), '#a698a4'); d = ImageDraw.Draw(im); r = np.random.default_rng(seed); C = ['#efe8e0', '#dcd0cc', '#c9b6c4', '#9a74a0', '#f6f0e8', '#b9a6a0', '#6e3f7c']
    for i in range(3200):
        x, y, a, l = r.random() * size, r.random() * size, r.random() * 6.28, size * (.007 + .011 * r.random()); c = C[int(r.random() ** 1.4 * 7)]
        d.polygon([(x + math.cos(a) * l * 1.7, y + math.sin(a) * l * 1.7), (x + math.cos(a + 2.2) * l, y + math.sin(a + 2.2) * l), (x + math.cos(a - 2.2) * l, y + math.sin(a - 2.2) * l)], fill=c)
    return _tint(im, seed, .2)

def frieze(size, ground, a, b, gold, seed):
    """a painted band of lotus buds and rosettes, the Phoenician border"""
    S = size * 2; im = Image.new('RGB', (S, S), ground); d = ImageDraw.Draw(im); n = 4; h = S / n
    for j in range(n):
        y = j * h; d.rectangle([0, y, S, y + h * .1], fill=gold); d.rectangle([0, y + h * .13, S, y + h * .19], fill=b)
        for i in range(8):
            x = (i + .5) * S / 8; c = y + h * .58
            if i % 2: _star(d, x, c, h * .3, 8, .55, gold); _star(d, x, c, h * .2, 8, .6, b)
            else:
                for q in (-1, 0, 1): e = q * .55; d.polygon([(x, c + h * .3), (x + math.sin(e - .22) * h * .42, c + h * .3 - math.cos(e - .22) * h * .42), (x + math.sin(e) * h * .62, c + h * .3 - math.cos(e) * h * .62), (x + math.sin(e + .22) * h * .42, c + h * .3 - math.cos(e + .22) * h * .42)], fill=a if q else gold)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .16)

def surfaces(out):
    n = 512; S = {
        'lime': lambda: bossed(n, '#dfd0ae', '#a08f6e', 8, 61), 'limesmall': lambda: ashlar(n, '#e2d5b8', '#a99a7c', 13, .2, 62), 'limewash': lambda: plaster(n, '#efe7d6', 63, .16, 260), 'ochrewash': lambda: plaster(n, '#e0b982', 64, .22, 300), 'rosewash': lambda: plaster(n, '#d9a08a', 65, .22, 300), 'roofclay': lambda: plaster(n, '#cdb894', 66, .3, 600),
        'basalt': lambda: ashlar(n, '#57525a', '#332f36', 9, .26, 67), 'roman': lambda: ashlar(n, '#e0bf8c', '#a5814f', 6, .16, 68), 'cedar': lambda: planks(n, '#8c4b2b', 69), 'cedarpale': lambda: planks(n, '#b57a4a', 70), 'redtile': lambda: tiles(n, '#c4512f', '#6e2616', 12, 71),
        'purple': lambda: cloth(n, '#5c1f6e', '#7d2f92', '#e2b552', 72), 'sail': lambda: cloth(n, '#6a2380', '#f0e4cc', '#e2b552', 73, 3), 'crimson': lambda: cloth(n, '#8e1f3a', '#b23a4c', '#ecd9a8', 74), 'dyed': lambda: plaster(n, '#5a1c70', 75, .3, 900), 'glass': lambda: brick(n, '#2a78b8', '#123f74', 10, 20, .4, 76), 'frieze': lambda: frieze(n, '#5c1f6e', '#d8e6e0', '#2f7f9a', '#e2b552', 77),
        'gold': lambda: plaster(n, '#d9a93c', 78, .3, 200), 'emerald': lambda: plaster(n, '#1f8f5c', 79, .4, 120), 'shells': lambda: shells(n, 80), 'needles': lambda: leaves(n, '#2f5f4c', '#5c8f6e', '#183a30', 81), 'olive': lambda: leaves(n, '#7f8f68', '#b3bd96', '#4d5a3c', 82), 'vine': lambda: leaves(n, '#6b8f34', '#a8bf52', '#3f5a22', 83), 'maquis': lambda: leaves(n, '#7c8f4c', '#a8b068', '#56683a', 84),
        'cliff': lambda: rock(n, '#c3b69e', '#e6dcc6', '#8d8068', 85, .2), 'redearth': lambda: plaster(n, '#a9613c', 86, .4), 'snowlime': lambda: snowpeak(n, 87, .4, '#7f8a58', '#a39a90', '#c9c0b4'), 'snowbroad': lambda: snowpeak(n, 88, .5, '#8a8f58', '#a08f86', '#c4b4a6'), 'deepsea': lambda: water(n, '#123a78', '#2f86b0', 89), 'spring': lambda: water(n, '#1f86a0', '#a5e6e0', 90), 'foam': lambda: water(n, '#cfeeee', '#ffffff', 91), 'snow': lambda: plaster(n, '#eef2f6', 92, .1, 60),
        'copper': lambda: plaster(n, '#b8683a', 93, .5, 300), 'terracotta': lambda: plaster(n, '#c0693f', 94, .3, 200), 'wheat': lambda: leaves(n, '#d3ad55', '#ecd28a', '#a37f34', 95)}
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): f().save(p)
    return list(S)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); ks = surfaces(o); W = Image.new('RGB', (9 * 200, 5 * 200))
    for i, k in enumerate(ks): W.paste(Image.open(f'{o}/{k}.png').resize((196, 196)), (i % 9 * 200, i // 9 * 200))
    W.save(o + '/all.jpg', quality=88)
