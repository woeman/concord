"""Surface pictures for Jordan: chalk limestone, black basalt, banded rose sandstone, mosaic, goat hair and copper. Drawn here, so nothing needs a licence."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from textures import ashlar, plaster, leaves, rock, water, brick, _tint, _noise, _rgb, _star
q8 = lambda c: tuple(np.clip(c, 0, 255).astype(int))

def bossed(size, base, joint, rows, seed):
    """fortress blocks: each with a smooth drafted edge and a rough raised middle"""
    S = size * 2; im = Image.new('RGB', (S, S), joint); d = ImageDraw.Draw(im); h = S / rows; r = np.random.default_rng(seed)
    for j in range(rows):
        x = 0; W = [2.2, 1.1, 1.8, 1.2, 1.7] if j % 2 else [1.2, 2.0, 1.1, 1.9, 1.8]; t = sum(W); off = (j * .31 % 1) * S
        for w in W:
            a, b = x * S / t + off, (x + w) * S / t + off; x += w; c = _rgb(base) * (1 + (r.random() - .5) * .22); g = h * .15
            for o in (0, -S): d.rectangle([a + o + 3, j * h + 3, b + o - 3, (j + 1) * h - 3], fill=q8(c * 1.07)); d.rounded_rectangle([a + o + g, j * h + g, b + o - g, (j + 1) * h - g], 9, fill=q8(c * .92), outline=q8(c * .78), width=3)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .36)

def fieldstone(size, base, joint, n, seed, vary=.34, warm=18):
    """rough stones fitted together without mortar, no two alike"""
    r = np.random.default_rng(seed); P = np.array([((i + .5 + (r.random() - .5) * .75 + (j % 2) * .5) / n, (j + .5 + (r.random() - .5) * .6) / (n * 1.35)) for j in range(int(n * 1.35)) for i in range(n)]); P[:, 1] *= n * 1.35 / int(n * 1.35)
    y, x = np.mgrid[0:size, 0:size] / size; d1 = np.full((size, size), 9.); d2 = d1.copy(); own = np.zeros((size, size), int); w = _noise(size, 1.2, seed + 1) * .03
    for k, (a, b) in enumerate(P):
        dx = np.abs(x + w - a); dx = np.minimum(dx, 1 - dx); dy = np.abs(y - b); dy = np.minimum(dy, 1 - dy) * 1.5; e = np.maximum(dx, dy) * .55 + np.hypot(dx, dy) * .45; m = e < d1; d2 = np.where(m, d1, np.minimum(d2, e)); d1 = np.where(m, e, d1); own = np.where(m, k, own)
    k = 1 + (r.random(len(P)) - .5) * vary; c = _rgb(base)[None] * k[:, None] + ((r.random(len(P)) - .5) * warm)[:, None] * np.array([1, .4, -.4]); edge = np.clip((d2 - d1) * n * 5, 0, 1)[..., None]; lit = (1.06 - .2 * np.clip(edge[..., 0], 0, 1) * 0)[..., None] if False else 1
    a = _rgb(joint) * (1 - edge) + c[own] * edge * lit * (.94 + .1 * edge); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .4)

def strata(size, bands, seed, wave=.05, fine=.16, dust=.2):
    """level beds of coloured rock that waver and run into each other, as in the gorges and at Petra. bands: [(colour, thickness)...]"""
    n = _noise(size, 1.8, seed); m = _noise(size, 1.1, seed + 2); y = np.arange(size)[:, None] / size; T = sum(b[1] for b in bands); t = ((y + (n - .5) * wave) % 1) * T; e = 0; a = np.zeros((size, size, 3)); C = [_rgb(b[0]) for b in bands]; W = [b[1] for b in bands]
    for i in range(len(bands)):
        mid = e + W[i] / 2; dd = np.abs(t - mid); dd = np.minimum(dd, T - dd); k = np.clip((W[i] / 2 - dd) / (T * .012) + .5, 0, 1)[..., None]; a = a * (1 - k) + C[i] * k; e += W[i]
    line = np.sin((y + (n - .5) * wave * 1.6) * 2 * np.pi * 46) * .5 + np.sin((y + (n - .5) * wave) * 2 * np.pi * 21 + m * 6) * .5; a *= (1 + fine * .5 * line + dust * (m - .5))[..., None]; return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .22)

def weave(size, field, bands, seed, n=3, teeth=True):
    """a flat-woven cloth or rug: stripes with rows of small woven lozenges between"""
    S = size * 2; im = Image.new('RGB', (S, S), field); d = ImageDraw.Draw(im); h = S / n
    for j in range(n):
        y = j * h; d.rectangle([0, y, S, y + h * .10], fill=bands[0]); d.rectangle([0, y + h * .12, S, y + h * .17], fill=bands[1]); d.rectangle([0, y + h * .78, S, y + h * .83], fill=bands[1]); d.rectangle([0, y + h * .86, S, y + h * .96], fill=bands[0])
        if teeth:
            for i in range(8):
                x = (i + .5) * S / 8; u = S / 8 * .44; c = y + h * .475
                for r, col in ((1, bands[0]), (.68, field), (.42, bands[2])): d.polygon([(x - u * r, c), (x, c - h * .24 * r), (x + u * r, c), (x, c + h * .24 * r)], fill=col)
    a = np.asarray(im.resize((size, size), Image.LANCZOS), float); x = np.arange(size)[None, :, None]; a = a * (.94 + .06 * np.sin(x * math.pi / 1.6)); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .26)

def goathair(size, seed):
    """tent cloth: black and dark brown strips sewn side by side, with a thin pale thread now and then"""
    r = np.random.default_rng(seed); a = np.zeros((size, size, 3)); n = 9; y = np.arange(size)
    for i in range(n):
        s = slice(i * size // n, (i + 1) * size // n); a[s] = _rgb(['#2f2724', '#3d312b', '#282120', '#4a3a30'][i % 4]) * (.92 + .2 * r.random()); a[i * size // n:i * size // n + 3] *= .55
        if i % 3 == 1: m = (i * size + size // 2) // n; a[m:m + 5] = _rgb('#cdb892')
    a *= (.92 + .08 * np.sin(y * math.pi / 1.7))[:, None, None]; return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .34)

def planks(size, base, seed, n=7):
    a = np.zeros((size, size, 3)); g = _noise(size, 1.2, seed); r = np.random.default_rng(seed); y = np.arange(size)
    for i in range(n): s = slice(i * size // n, (i + 1) * size // n); v = np.sin((y[s, None] * .5 + g[s] * 26 + i * 5)) * .07 + 1; a[s] = (_rgb(base) * (.86 + .28 * r.random())) * v[..., None]; a[i * size // n: i * size // n + 3] *= .5
    return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .24)

def tiles(size, base, dark, n, seed):
    """rows of round clay roof tiles"""
    S = size * 2; im = Image.new('RGB', (S, S), dark); d = ImageDraw.Draw(im); w = S / n; r = np.random.default_rng(seed)
    for j in range(n):
        for i in range(n):
            c = _rgb(base) * (.84 + .3 * r.random()); x, y = i * w, j * w
            for q in range(5): f = .7 + .42 * math.sin((q + .5) / 5 * math.pi); d.rectangle([x + w * (.06 + q * .176), y + 2, x + w * (.06 + (q + 1) * .176), y + w - w * .12], fill=q8(c * f))
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .25)

def tesserae(a, seed, cell=6):
    """cut a picture into little stones with pale mortar between"""
    n = a.shape[0] // cell; r = np.random.default_rng(seed); s = a[cell // 2::cell, cell // 2::cell][:n, :n].astype(float) * (1 + (r.random((n, n, 1)) - .5) * .26); b = np.repeat(np.repeat(s, cell, 0), cell, 1); m = np.ones(b.shape[:2]); m[::cell] = 0; m[:, ::cell] = 0; b = np.where(m[..., None] > 0, b, _rgb('#cdbd9a')); return Image.fromarray(b.clip(0, 255).astype('uint8'))

def mosaic(size, seed, whole=True):
    """a floor in the manner of Madaba: a plaited border round fruit trees, a ram and a gazelle, birds and baskets. whole: one complete floor; otherwise a pattern that repeats"""
    S = 768; c = dict(ground='#f0e3c6', red='#a8402c', rose='#d08a6a', ink='#33302f', blue='#3f6680', green='#6f8a4a', gold='#d29a3a', brown='#7c5233'); im = Image.new('RGB', (S, S), c['ground']); d = ImageDraw.Draw(im)
    if not whole:
        n = 4; u = S / n
        for j in range(n + 1):
            for i in range(n + 1):
                x, y = i * u, j * u
                for r, k in ((.5, 'ink'), (.45, 'ground'), (.34, 'red'), (.24, 'gold'), (.12, 'blue')): d.polygon([(x - u * r, y), (x, y - u * r), (x + u * r, y), (x, y + u * r)], fill=c[k])
                x += u / 2; y += u / 2
                for r, k in ((.5, 'ink'), (.45, 'ground'), (.34, 'blue'), (.24, 'rose'), (.12, 'red')): d.polygon([(x - u * r, y), (x, y - u * r), (x + u * r, y), (x, y + u * r)], fill=c[k])
        return tesserae(np.asarray(im), seed, 8).resize((size, size), Image.LANCZOS)
    b = S * .13; d.rectangle([0, 0, S, S], fill=c['ink']); d.rectangle([8, 8, S - 8, S - 8], fill=c['gold']); d.rectangle([18, 18, S - 18, S - 18], fill=c['ink'])
    for k in range(4):
        for i in range(260):  # the plait
            t = i / 259; p = b * .5 + t * (S - b)
            for s, col in ((1, 'red'), (-1, 'ground'), (1, 'blue')):
                o = b * .5 + s * math.sin(t * math.pi * 14 + (0 if col != 'blue' else 2.1)) * b * .24; x, y = (p, o) if k == 0 else (p, S - o) if k == 1 else (o, p) if k == 2 else (S - o, p); d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=c[col])
    d.rectangle([b, b, S - b, S - b], fill=c['ink']); d.rectangle([b + 9, b + 9, S - b - 9, S - b - 9], fill=c['ground'])
    def tree(x, y, h, fruit): d.line([x, y, x, y - h * .5], fill=c['brown'], width=16); [d.ellipse([x + math.cos(a) * h * .2 - h * .17, y - h * .66 + math.sin(a) * h * .17 - h * .15, x + math.cos(a) * h * .2 + h * .17, y - h * .66 + math.sin(a) * h * .17 + h * .15], fill=c['green']) for a in np.arange(6) * 1.047]; [d.ellipse([x + math.cos(a) * h * .22 - 10, y - h * .66 + math.sin(a) * h * .2 - 10, x + math.cos(a) * h * .22 + 10, y - h * .66 + math.sin(a) * h * .2 + 10], fill=c[fruit]) for a in np.arange(5) * 1.256]
    def goat(x, y, s, col, horn): d.ellipse([x - 62, y - 62, x + 62, y - 14], fill=c[col]); [d.line([x + o, y - 30, x + o + 5 * s, y + 22], fill=c[col], width=12) for o in (-48, -30, 34, 50)]; d.polygon([(x + s * 40, y - 50), (x + s * 66, y - 104), (x + s * 88, y - 100), (x + s * 62, y - 34)], fill=c[col]); d.polygon([(x + s * 62, y - 108), (x + s * 108, y - 88), (x + s * 104, y - 74), (x + s * 66, y - 80)], fill=c[col]); d.arc([x + s * 62 - 34, y - 156, x + s * 62 + 34, y - 92], 150 if s > 0 else 210, 330 if s > 0 else 30, fill=c[horn], width=9); d.ellipse([x + s * 80 - 4, y - 98, x + s * 80 + 4, y - 90], fill=c['ink'])
    def bird(x, y, s, col): d.ellipse([x - 34, y - 20, x + 34, y + 16], fill=c[col]); d.ellipse([x + s * 24 - 14, y - 38, x + s * 24 + 14, y - 12], fill=c[col]); d.polygon([(x + s * 36, y - 30), (x + s * 54, y - 24), (x + s * 36, y - 18)], fill=c['gold']); d.polygon([(x - s * 30, y - 8), (x - s * 72, y - 22), (x - s * 66, y + 12)], fill=c[col]); [d.line([x + o, y + 12, x + o, y + 30], fill=c['red'], width=5) for o in (-6, 8)]
    M = S / 2; tree(M, S * .80, 330, 'red'); tree(S * .24, S * .44, 190, 'gold'); tree(S * .76, S * .44, 190, 'gold'); goat(S * .30, S * .74, 1, 'rose', 'brown'); goat(S * .70, S * .74, -1, 'brown', 'gold'); bird(S * .40, S * .26, 1, 'blue'); bird(S * .60, S * .26, -1, 'red'); d.line([b + 9, S * .775, S - b - 9, S * .775], fill=c['brown'], width=8)
    return tesserae(np.asarray(im), seed, 6).resize((size, size), Image.LANCZOS)

def surfaces(out):
    n = 512; S = {
        'lime': lambda: bossed(n, '#e4d2a8', '#8f7850', 8, 201), 'limesmall': lambda: ashlar(n, '#e9d9b4', '#a48c62', 12, .22, 202), 'limebig': lambda: ashlar(n, '#eadbb8', '#9a8258', 6, .16, 203), 'limerough': lambda: fieldstone(n, '#d9c49a', '#8a7352', 9, 204), 'limefield': lambda: fieldstone(n, '#cdb78c', '#7d6848', 14, 205, .4),
        'limewash': lambda: plaster(n, '#f2e8d2', 206, .16, 260), 'dressed': lambda: plaster(n, '#eadbb9', 207, .2, 160), 'mudwash': lambda: plaster(n, '#d9ba8a', 208, .28, 900), 'roofclay': lambda: plaster(n, '#dcc79d', 209, .3, 800), 'ochrewash': lambda: plaster(n, '#dca864', 210, .22, 300), 'rosewash': lambda: plaster(n, '#d98f74', 211, .22, 300), 'paving': lambda: fieldstone(n, '#e6d8b8', '#a89068', 7, 212, .2, 8),
        'basalt': lambda: ashlar(n, '#4d4b50', '#232226', 9, .3, 213), 'basaltrough': lambda: fieldstone(n, '#47454a', '#1f1e22', 11, 214, .44, 12), 'basaltpale': lambda: ashlar(n, '#8a8578', '#4a4843', 8, .2, 215), 'basaltsmooth': lambda: plaster(n, '#39383d', 216, .34, 400),
        'gorge': lambda: strata(n, [('#e3cda0', 2.0), ('#a9764f', .5), ('#d3b081', 1.7), ('#7c5a4a', .28), ('#c79f6e', 1.5), ('#ecdcb6', .8), ('#9a6c4b', .5), ('#d9b98a', 1.6)], 217, .045), 'chalk': lambda: strata(n, [('#f1e6cc', 2), ('#dcc79c', 1), ('#eadbb8', 2.2), ('#c9b084', .4)], 218, .05, .12),
        'rose': lambda: strata(n, [('#cf7256', 1.7), ('#97402f', .7), ('#dc8d68', 1.2), ('#efc39a', .45), ('#c4573f', 1.4), ('#7d4653', .35), ('#d67c5c', 1.3), ('#a84a36', .7)], 219, .10, .14), 'rosecut': lambda: strata(n, [('#d98062', 2.4), ('#c5644a', 1.0), ('#e39a76', 1.7), ('#b85440', .5), ('#dd8868', 2.0)], 220, .09, .07, .14), 'rosedark': lambda: strata(n, [('#8a3b2e', 1.5), ('#6a2f30', .8), ('#a24a38', 1.2), ('#c0694e', .4)], 221, .08), 'rosesand': lambda: plaster(n, '#dd9468', 222, .24, 300),
        'flint': lambda: fieldstone(n, '#8b7560', '#c6a477', 16, 223, .4, 14), 'sand': lambda: plaster(n, '#dfbc8a', 224, .2, 300), 'earth': lambda: plaster(n, '#a87e52', 225, .4), 'redearth': lambda: plaster(n, '#a65c3a', 226, .4),
        'cedar': lambda: planks(n, '#7c4a2c', 227), 'cedarpale': lambda: planks(n, '#b98652', 228), 'redtile': lambda: tiles(n, '#c25c38', '#6a2a18', 12, 229), 'marble': lambda: ashlar(n, '#efe9dc', '#bdb19c', 6, .07, 230),
        'goat': lambda: goathair(n, 231), 'madder': lambda: weave(n, '#a8322a', ['#2a2422', '#e0a030', '#f0e0bc'], 232), 'indigo': lambda: weave(n, '#2f4a7a', ['#f0e0bc', '#e0a030', '#a8322a'], 233), 'saffron': lambda: weave(n, '#e0a030', ['#a8322a', '#2f4a7a', '#fbf0d4'], 234), 'linen': lambda: weave(n, '#f0e6cf', ['#a8322a', '#d9c49a', '#2f4a7a'], 235, 3, False), 'sail': lambda: weave(n, '#f2e7cf', ['#a8322a', '#e0a030', '#2f4a7a'], 236, 2, False),
        'mosaic': lambda: mosaic(768, 237), 'mosaictile': lambda: mosaic(n, 238, False),
        'copper': lambda: plaster(n, '#bd6c38', 239, .5, 300), 'verdigris': lambda: rock(n, '#5f9a86', '#9cc9b0', '#2f6a5c', 240), 'greenore': lambda: rock(n, '#6f8f7a', '#58b39a', '#8a5a40', 241, .1), 'slag': lambda: rock(n, '#37302f', '#5f5350', '#1b1718', 242), 'ember': lambda: rock(n, '#e8702a', '#ffd070', '#8a2414', 243), 'bronze': lambda: plaster(n, '#a8743a', 244, .4, 200), 'gold': lambda: plaster(n, '#d9a93c', 245, .3, 200), 'terracotta': lambda: plaster(n, '#c0693f', 246, .3, 200),
        'wheat': lambda: leaves(n, '#dcb04c', '#f3d98a', '#a67c2e', 247), 'stubble': lambda: leaves(n, '#cfab62', '#e6cc8c', '#9a7840', 248), 'spring': lambda: leaves(n, '#8fa04e', '#bcc46c', '#66763a', 249), 'olive': lambda: leaves(n, '#8a9a6c', '#bcc69c', '#525f3c', 250), 'oak': lambda: leaves(n, '#55683a', '#86984e', '#2f3f22', 251), 'vine': lambda: leaves(n, '#6b8f34', '#a8bf52', '#3f5a22', 252), 'acacia': lambda: leaves(n, '#7f8a48', '#adb268', '#4f5a2c', 253), 'scrub': lambda: leaves(n, '#a39a68', '#c9bf8c', '#6f6844', 254), 'pomegranate': lambda: leaves(n, '#4f7a38', '#c8402c', '#2c4a22', 255), 'reed': lambda: leaves(n, '#8fa24e', '#c9c77a', '#5a6c34', 256), 'oleander': lambda: leaves(n, '#5f7f48', '#e58aa0', '#37502e', 257), 'sugar': lambda: leaves(n, '#9fc04e', '#d9e08a', '#5f8030', 258),
        'deadsea': lambda: water(n, '#3f9aa8', '#bfe6df', 259), 'gulf': lambda: water(n, '#1a6f9a', '#5fc0cc', 260), 'pool': lambda: water(n, '#1d5f78', '#74c0bd', 261), 'springwater': lambda: water(n, '#3a93a0', '#a6e0d8', 262), 'foam': lambda: water(n, '#d9efec', '#ffffff', 263), 'salt': lambda: rock(n, '#f6efe6', '#ffffff', '#dcd2c6', 264), 'wool': lambda: plaster(n, '#ece3d0', 265, .3, 1600), 'fresco': lambda: weave(n, '#d8b48a', ['#3f6680', '#a8402c', '#f0e3c6'], 266, 2), 'kilim': lambda: weave(n, '#8f2f26', ['#1f2a33', '#e6d3a8', '#d29a38'], 267, 2)}
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): f().save(p)
    return list(S)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); ks = surfaces(o); W = Image.new('RGB', (11 * 130, 7 * 130))
    for i, k in enumerate(ks): W.paste(Image.open(f'{o}/{k}.png').resize((126, 126)), (i % 11 * 130, i // 11 * 130))
    W.save(o + '/../all.jpg', quality=90); print(len(ks), ' '.join(ks))
