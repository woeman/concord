"""Seamless surface pictures for the models, drawn here so that nothing needs a licence. surfaces(folder) writes them once."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def _noise(n, beta, seed):
    """seamless cloudy noise, 0..1: beta sets how smooth it is"""
    r = np.random.default_rng(seed); f = np.fft.fftfreq(n); k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1
    a = np.fft.ifft2(np.fft.fft2(r.standard_normal((n, n))) / k ** beta).real; a -= a.min(); return a / a.max()
def _rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
def _tint(im, seed, amount, beta=1.3):
    a = np.asarray(im, float); n = _noise(a.shape[0], beta, seed)[..., None]; g = _noise(a.shape[0], .3, seed + 9)[..., None]
    return Image.fromarray(np.clip(a * (1 + (n - .5) * amount + (g - .5) * amount * .5), 0, 255).astype('uint8'))

def brick(size, base, mortar, cols, rows, vary, seed, bond=.5):
    S = size * 2; im = Image.new('RGB', (S, S), mortar); d = ImageDraw.Draw(im); r = np.random.default_rng(seed); w, h = S / cols, S / rows; g = max(1.4, h * .085)
    for j in range(rows):
        for i in range(-1, cols + 1):
            q = np.random.default_rng(seed * 1000 + j * 97 + i % cols); c = np.clip(_rgb(base) * (1 + (q.random() - .5) * vary) + (q.random() - .5) * 14 * np.array([1, .6, .2]), 0, 255).astype(int)
            x = (i + (bond if j % 2 else 0)) * w; d.rounded_rectangle([x + g, j * h + g, x + w - g, (j + 1) * h - g], h * .1, fill=tuple(c))
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .3)

def ashlar(size, base, joint, rows, vary, seed):
    """courses of cut stone, blocks of different lengths"""
    S = size * 2; im = Image.new('RGB', (S, S), joint); d = ImageDraw.Draw(im); r = np.random.default_rng(seed); h = S / rows
    for j in range(rows):
        cuts = np.sort(r.random(4)) * .6 + np.arange(4) * .1; cuts = (cuts / cuts[-1] * .86 + .04 + j * .37) % 1; cuts = np.sort(cuts) * S
        for k in range(4):
            a, b = cuts[k], cuts[(k + 1) % 4] + (S if k == 3 else 0); c = tuple(np.clip(_rgb(base) * (1 + (r.random() - .5) * vary), 0, 255).astype(int))
            for o in (0, -S): d.rounded_rectangle([a + o + 2.5, j * h + 2.5, b + o - 2.5, (j + 1) * h - 2.5], 5, fill=c)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .35)

def plaster(size, base, seed, amount=.34, straw=900):
    im = Image.new('RGB', (size, size), base); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for _ in range(straw):
        x, y, a, l = r.random() * size, r.random() * size, r.random() * math.pi, 2 + r.random() * 6; k = .84 + r.random() * .3
        d.line([x, y, x + math.cos(a) * l, y + math.sin(a) * l], fill=tuple(np.clip(_rgb(base) * k, 0, 255).astype(int)))
    return _tint(im, seed, amount, 1.5)

def _star(d, x, y, r, k, q, fill, a0=0):
    d.polygon([(x + (r if i % 2 == 0 else r * q) * math.cos(a0 + i * math.pi / k), y + (r if i % 2 == 0 else r * q) * math.sin(a0 + i * math.pi / k)) for i in range(k * 2)], fill=fill)

def starcross(size, ground, star, line, petal, dot, seed, n=4):
    """star and cross tilework"""
    S = size * 3; im = Image.new('RGB', (S, S), line); d = ImageDraw.Draw(im); u = S / n
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = i * u, j * u; s = u * .5
            for a in range(4):
                t = a * math.pi / 2; c, z = math.cos(t), math.sin(t); d.polygon([(x + (c * p - z * q) * s, y + (z * p + c * q) * s) for p, q in ((0, 0), (.24, .3), (.44, .27), (.86, 0), (.44, -.27), (.24, -.3))], fill=ground)
            _star(d, x, y, s * .22, 4, .4, petal)
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = (i + .5) * u, (j + .5) * u; _star(d, x, y, u * .5, 8, .765, line); _star(d, x, y, u * .465, 8, .765, star); _star(d, x, y, u * .33, 8, .42, petal); d.ellipse([x - u * .07, y - u * .07, x + u * .07, y + u * .07], fill=dot)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .22)

def arabesque(size, ground, vine, flower, heart, seed, n=2):
    """scrolling vines and lotus flowers, as on the domes of Isfahan"""
    S = size * 3; im = Image.new('RGB', (S, S), ground); d = ImageDraw.Draw(im); u = S / n; w = int(u * .026)
    def spiral(x, y, r, a0, turn, col):
        p = [(x + r * (1 - t * .82) * math.cos(a0 + turn * t * 7.4), y + r * (1 - t * .82) * math.sin(a0 + turn * t * 7.4)) for t in np.linspace(0, 1, 60)]; d.line(p, fill=col, width=w, joint='curve')
        for t in (12, 24, 36, 46):
            (a, b), (e, f) = p[t], p[t + 1]; q = math.atan2(f - b, e - a) + turn * 1.0; l = u * .1; d.polygon([(a, b), (a + math.cos(q - .5) * l * .6, b + math.sin(q - .5) * l * .6), (a + math.cos(q) * l, b + math.sin(q) * l), (a + math.cos(q + .5) * l * .6, b + math.sin(q + .5) * l * .6)], fill=col)
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = (i + .5) * u, (j + .5) * u
            for k in range(4): spiral(x + u * .25 * (1 if k in (0, 3) else -1), y + u * .25 * (1 if k < 2 else -1), u * .235, k * math.pi / 2 + .6, 1 if k % 2 else -1, vine)
            for fx, fy, r in ((x, y, .15), (x + u / 2, y + u / 2, .15), (x + u / 2, y, .09), (x, y + u / 2, .09)):
                _star(d, fx, fy, u * r, 8, .62, flower); d.ellipse([fx - u * r * .42, fy - u * r * .42, fx + u * r * .42, fy + u * r * .42], fill=heart)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .2)

def banded(size, cols, n, line, seed):
    """bands of plain glaze, for rims and string courses"""
    im = Image.new('RGB', (size, size)); d = ImageDraw.Draw(im); h = size / n
    for j in range(n):
        d.rectangle([0, j * h, size, (j + 1) * h], fill=cols[j % len(cols)]); d.rectangle([0, j * h, size, j * h + h * .1], fill=line)
        for i in range(16): d.line([i * size / 16, j * h, i * size / 16, (j + 1) * h], fill=line, width=1)
    return _tint(im, seed, .2)

def hazarbaf(size, base, joint, a, b, seed):
    """plain brick with glazed bricks set in it in lozenges: the 'thousand weave' of Timurid walls"""
    n = 32; S = size * 2; im = Image.new('RGB', (S, S), joint); d = ImageDraw.Draw(im); u = S / n
    for j in range(n):
        for i in range(n):
            x, y = i % 16, j % 16; m = abs(x - 8) + abs(y - 8); q = np.random.default_rng(seed * 99 + j * n + i)
            c = a if m in (7,) else b if m in (2, 3) else tuple(np.clip(_rgb(base) * (1 + (q.random() - .5) * .22), 0, 255).astype(int)); d.rectangle([i * u + 1, j * u + 1, (i + 1) * u - 1.5, (j + 1) * u - 1.5], fill=c)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .22)

def leaves(size, base, light, dark, seed):
    im = Image.new('RGB', (size, size), dark); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for i in range(2600):
        x, y, a, l = r.random() * size, r.random() * size, r.random() * 6.28, size * (.012 + r.random() * .014); c = _rgb(base) * (1 - i / 5200 * 0) * (.72 + r.random() * .4) if i % 3 else _rgb(light) * (.85 + r.random() * .25)
        p = [(x + math.cos(a) * l, y + math.sin(a) * l), (x + math.cos(a + 1.9) * l * .5, y + math.sin(a + 1.9) * l * .5), (x - math.cos(a) * l, y - math.sin(a) * l), (x + math.cos(a - 1.9) * l * .5, y + math.sin(a - 1.9) * l * .5)]
        for ox in (0, size, -size):
            for oy in (0, size, -size):
                if -20 < x + ox < size + 20 and -20 < y + oy < size + 20: d.polygon([(q[0] + ox, q[1] + oy) for q in p], fill=tuple(np.clip(c, 0, 255).astype(int)))
    return _tint(im, seed, .3)

def rock(size, base, light, dark, seed, strata=0.0):
    n = _noise(size, 1.5, seed); m = _noise(size, 1.0, seed + 3); y = np.arange(size)[:, None] / size; r = 1 - np.abs(2 * ((n * 5) % 1) - 1); t = np.clip(.5 + (m - .5) * 2.2 + (r - .5) * .35 + strata * np.sin(y * 2 * np.pi * 11 + (n - .5) * 9), 0, 1)[..., None]
    a = np.where(t < .5, _rgb(dark) * (1 - t * 2) + _rgb(base) * t * 2, _rgb(base) * (2 - t * 2) + _rgb(light) * (t * 2 - 1)); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .3)

def snowpeak(size, seed, line=.52, low='#6d6a4a', mid='#6b6068', hi='#8b8088'):
    """a whole mountainside, foot at the bottom of the picture: scrub, violet rock, then snow running down the gullies"""
    n = _noise(size, 1.4, seed); y = 1 - np.arange(size)[:, None] / size; x = np.arange(size)[None] / size; rib = .5 + .5 * np.sin(x * 2 * np.pi * 11 + (n - .5) * 26); rib2 = .5 + .5 * np.sin(x * 2 * np.pi * 29 + (n - .5) * 41)
    t = np.clip(y * 2.4 + (n - .5) * .9, 0, 1)[..., None]; g = (.86 + .16 * rib * rib2 + .3 * (n - .5))[..., None]; a = (_rgb(low) * (1 - t) + (_rgb(mid) * (1 - rib[..., None]) + _rgb(hi) * rib[..., None]) * t) * g
    s = np.clip((y - line + (n - .5) * .55 - rib * .2 * (1.25 - y)) * 7 + .5, 0, 1)[..., None]; w = _rgb('#f4f5f7') * (.88 + .12 * (1 - rib[..., None] * .8)); return _tint(Image.fromarray((a * (1 - s) + w * s).clip(0, 255).astype('uint8')), seed, .1)

def water(size, deep, light, seed):
    n = _noise(size, 1.7, seed); r = 1 - np.abs(2 * ((n * 7) % 1) - 1); t = np.clip(.35 * _noise(size, 1.4, seed + 1) + .65 * r ** 5, 0, 1)[..., None]; return Image.fromarray((_rgb(deep) * (1 - t) + _rgb(light) * t).clip(0, 255).astype('uint8'))

def rug(size, field, border, gold, ink, seed):
    """one whole carpet: three borders, corner pieces and a medallion"""
    S = size * 2; im = Image.new('RGB', (S, S), ink); d = ImageDraw.Draw(im); q = lambda a, c: d.rectangle([S * a, S * a, S * (1 - a), S * (1 - a)], fill=c); q(.015, gold); q(.035, border); q(.13, gold); q(.145, ink); q(.17, field)
    for i in range(14):
        t = .035 + .0475 + i * (1 - .165) / 13
        for x, y in ((t, .0825), (t, .9175), (.0825, t), (.9175, t)): _star(d, x * S, y * S, S * .026, 6, .5, gold if i % 2 else field); d.ellipse([x * S - S * .009, y * S - S * .009, x * S + S * .009, y * S + S * .009], fill=ink)
    for x, y in ((.17, .17), (.83, .17), (.17, .83), (.83, .83)):
        for r, c in ((.2, border), (.155, gold), (.135, ink), (.07, border)):
            a0 = {(.17, .17): 0, (.83, .17): 90, (.83, .83): 180, (.17, .83): 270}[(x, y)]; d.pieslice([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], a0, a0 + 90, fill=c)
    for r, k, z, c in ((.27, 12, .84, gold), (.25, 12, .84, border), (.17, 8, .7, ink), (.15, 8, .7, gold), (.09, 8, .6, field), (.03, 6, .7, gold)): _star(d, S / 2, S / 2, S * r, k, z, c)
    r = np.random.default_rng(seed)
    for _ in range(90):
        x, y = .2 + r.random() * .6, .2 + r.random() * .6
        if math.hypot(x - .5, y - .5) > .29 and min(math.hypot(x - a, y - b) for a in (.17, .83) for b in (.17, .83)) > .23: _star(d, x * S, y * S, S * .012, 5, .5, gold if r.random() < .5 else border)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .16)

def surfaces(out):
    os.makedirs(out, exist_ok=True); n = 512
    S = {
        'brick': lambda: brick(n, '#c99a68', '#8e6a45', 8, 22, .3, 3), 'brickpale': lambda: brick(n, '#d9b98a', '#a5835a', 8, 22, .24, 4), 'brickred': lambda: brick(n, '#b57a52', '#7d5638', 8, 22, .3, 5),
        'mud': lambda: plaster(n, '#d0ad7c', 6), 'mudpale': lambda: plaster(n, '#e0c79d', 7, .26), 'mudred': lambda: plaster(n, '#c08a5e', 8), 'white': lambda: plaster(n, '#ece6d8', 9, .16, 200), 'yellow': lambda: plaster(n, '#ddb566', 10, .26),
        'stone': lambda: ashlar(n, '#c4b698', '#7c6f59', 9, .22, 11), 'greystone': lambda: ashlar(n, '#a39d92', '#5f5a52', 9, .24, 12), 'marble': lambda: ashlar(n, '#ddd7ca', '#aaa294', 5, .1, 13), 'rubble': lambda: ashlar(n, '#a8977b', '#665842', 15, .4, 14),
        'star': lambda: starcross(n, '#1b98a0', '#164a94', '#0b2740', '#f0ead8', '#e2a233', 15), 'turq': lambda: arabesque(n, '#1f9fa6', '#f1ead6', '#f6f0e0', '#1c4f98', 16), 'cobalt': lambda: arabesque(n, '#17458c', '#4fc0bd', '#f3ecd9', '#e2a233', 17),
        'cream': lambda: arabesque(n, '#dcc292', '#1f4f8f', '#f7f0de', '#2a9aa0', 18), 'glaze': lambda: banded(n, ['#1f9fa6', '#17458c', '#1f9fa6', '#f0ead8'], 8, '#0b2740', 19), 'hazarbaf': lambda: hazarbaf(n, '#cfa271', '#8e6a45', '#1f9fa6', '#17458c', 20),
        'plainturq': lambda: brick(n, '#2fb0b2', '#1f8f97', 14, 28, .13, 21),
        'leaf': lambda: leaves(n, '#62803c', '#94a855', '#374d23', 30), 'leafdark': lambda: leaves(n, '#3f6b3a', '#6a934c', '#21401f', 31), 'frond': lambda: leaves(n, '#7f9a45', '#b3bd66', '#4d6a2c', 32), 'grass': lambda: leaves(n, '#8ba052', '#b4b86a', '#667f3a', 33), 'rice': lambda: leaves(n, '#8dbb48', '#c3da72', '#5c8f36', 34),
        'berry': lambda: leaves(n, '#b3242c', '#e0503c', '#5f3a1c', 35), 'crocus': lambda: leaves(n, '#7a4fb8', '#b48ae0', '#4a2c86', 36), 'soil': lambda: plaster(n, '#a47a50', 37, .5), 'goldthatch': lambda: leaves(n, '#c9a552', '#e6cc80', '#94702f', 51), 'goathair': lambda: plaster(n, '#3a302b', 38, .5), 'wool': lambda: plaster(n, '#eee6d4', 39, .3),
        'crag': lambda: rock(n, '#968574', '#bfae98', '#665447', 40, .1), 'redcrag': lambda: rock(n, '#b07d58', '#d3a478', '#80523c', 41, .13), 'tan': lambda: rock(n, '#bfa074', '#dcc497', '#8d7050', 42, .16), 'salt': lambda: rock(n, '#efece4', '#ffffff', '#cfc7b8', 43),
        'damavand': lambda: snowpeak(n, 44, .5), 'sabalan': lambda: snowpeak(n, 45, .58, '#7f8a4c', '#6e6658', '#94897a'), 'water': lambda: water(n, '#1f7d92', '#7fd0d0', 46), 'lake': lambda: water(n, '#14618a', '#49a9bd', 47),
        'rug1': lambda: rug(n, '#a3202c', '#17386e', '#e0b45c', '#14142a', 48), 'rug2': lambda: rug(n, '#17406f', '#a3202c', '#ead9ae', '#14142a', 49), 'rug3': lambda: rug(n, '#d8c08a', '#8a2430', '#1f6f78', '#2a1c14', 50), 'rug4': lambda: rug(n, '#1b7f80', '#c98a2c', '#f0e2bc', '#142a34', 51),
        'wood': lambda: _tint(Image.fromarray(np.repeat((np.linspace(0, 1, n)[:, None, None] * 0 + 1) * _rgb('#7a5636')[None, None] * (1 + .4 * (_noise(n, .9, 22)[:, :1, None] - .5)), n, 1).clip(0, 255).astype('uint8')), 22, .3),
    }
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): f().save(p)
    return list(S)
if __name__ == '__main__':
    import sys; o = sys.argv[1]; ks = surfaces(o); W = Image.new('RGB', (7 * 260, 3 * 260))
    for i, k in enumerate(ks): W.paste(Image.open(f'{o}/{k}.png').resize((256, 256)), (i % 7 * 260, i // 7 * 260))
    W.save(o + '/all.jpg', quality=88)
