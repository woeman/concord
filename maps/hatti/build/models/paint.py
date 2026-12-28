"""Surface pictures for the Hatti map: grey-blue rock, great fitted stones, pale mud plaster, rust-red timber, tuff, salt and snow.
Drawn here, so nothing needs a licence. To restyle the whole map, change PALETTE, delete the pictures in IRAN_TEX and run make.py again."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from textures import ashlar, plaster, leaves, rock, snowpeak, water, brick, _tint, _noise, _rgb, _star

PALETTE = {
    'stone': '#8e98a3', 'joint': '#474d58', 'cut': '#a9afb4', 'rock': '#7d8894', 'rocklight': '#b3bcc3', 'rockdark': '#4a525f',   # Hattusa's grey-blue limestone
    'mud': '#dcc6a0', 'mudpale': '#ebdcbd', 'brick': '#c9a878', 'roof': '#bfa681', 'trim': '#8f3b25', 'timber': '#6e4630', 'pale': '#b48a5c',
    'green': '#3f7f63', 'tuff': '#ead6c2', 'tufflight': '#fbf0e2', 'tuffdark': '#c39f8a', 'cap': '#6e5d58', 'basalt': '#4d5058', 'marble': '#e9e6e1',
    'grass': '#bfae84', 'pine': '#33564a', 'oak': '#6f8447', 'wheat': '#dcb95e', 'snow': '#f0f4f9', 'salt': '#f4eeec', 'saltpool': '#d9a7a8', 'melt': '#2f8fa3', 'bronze': '#a8743a', 'gold': '#d8a83e',
}
C = PALETTE

def fitted(size, base, joint, n, seed, vary=.24, gap=.055):
    """great stones of many sides, each cut to fit its neighbours, as in the walls of Hattusa"""
    r = np.random.default_rng(seed); g = np.arange(n); P = np.array([((i + .5 + (r.random() - .5) * .8) / n, (j + .5 + (r.random() - .5) * .75) / n) for i in g for j in g]); y, x = np.mgrid[0:size, 0:size] / size; w = (_noise(size, 1.4, seed) - .5) * .05; x = x + w; y = y - w
    a = np.full((size, size), 9.); b = a.copy(); k = np.zeros((size, size), int)
    for i, (px, py) in enumerate(P):
        dx = np.abs(x - px); dy = np.abs(y - py); d = np.hypot(np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy) * 1.25) * n; near = d < a; b = np.where(near, a, np.minimum(b, d)); k = np.where(near, i, k); a = np.where(near, d, a)
    e = b - a; t = np.clip((e - gap) / .09, 0, 1)[..., None]; tone = (1 + (r.random(len(P)) - .5) * vary)[k][..., None]; hue = np.array([_rgb(base), _rgb(base) * [1.04, 1.0, .93], _rgb(base) * [.98, 1.0, 1.02]])[r.integers(0, 3, len(P))[k]]
    im = hue * tone * (.9 + .13 * np.clip(e / .5, 0, 1))[..., None] * t + _rgb(joint) * (1 - t); return _tint(Image.fromarray(im.clip(0, 255).astype('uint8')), seed, .3)

def planks(size, base, seed, n=7):
    a = np.zeros((size, size, 3)); g = _noise(size, 1.2, seed); r = np.random.default_rng(seed); y = np.arange(size)
    for i in range(n): s = slice(i * size // n, (i + 1) * size // n); v = np.sin(y[s, None] * .5 + g[s] * 26 + i * 5) * .07 + 1; a[s] = (_rgb(base) * (.86 + .28 * r.random())) * v[..., None]; a[i * size // n: i * size // n + 3] *= .5
    return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .24)

def kilim(size, ground, bands, seed):
    """flat-woven wool: bands of stepped lozenges"""
    S = size * 2; im = Image.new('RGB', (S, S), ground); d = ImageDraw.Draw(im); n = 4; h = S / n; q = S / 32
    for j in range(n):
        y = j * h; c, e, f = [bands[(j + i) % len(bands)] for i in range(3)]; d.rectangle([0, y, S, y + q], fill=e); d.rectangle([0, y + q * 1.6, S, y + q * 2], fill=c)
        for i in range(4):
            x, m = (i + .5) * S / 4, y + h * .56
            for r, col in ((3, c), (2, f), (1, e)):
                for s in range(-r, r + 1): w = (r - abs(s) + .5) * q; d.rectangle([x - w, m + (s - .5) * q * .9, x + w, m + (s + .5) * q * .9], fill=col)
    a = np.asarray(im.resize((size, size), Image.LANCZOS), float) * (.94 + .06 * np.sin(np.arange(size)[:, None, None] * math.pi / 1.5)); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .16)

def guilloche(size, ground, a, b, seed):
    """the twisted band that Hittite carvers and potters loved, in rows with rosettes between"""
    S = size * 2; im = Image.new('RGB', (S, S), ground); d = ImageDraw.Draw(im); n = 4; h = S / n
    for j in range(n):
        y = j * h; d.rectangle([0, y + h * .02, S, y + h * .07], fill=a); d.rectangle([0, y + h * .93, S, y + h * .98], fill=a)
        for i in range(-1, 9):
            x = (i + .5) * S / 8; r = h * .27; d.ellipse([x - r, y + h * .5 - r, x + r, y + h * .5 + r], outline=a if (i + j) % 2 else b, width=int(h * .09)); _star(d, x, y + h * .5, h * .1, 6, .5, b if i % 2 else a)
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .16)

def cap(size, seed):
    """tuff, pale at the foot and banded with rose and ochre"""
    n = _noise(size, 1.5, seed); y = np.arange(size)[:, None] / size; t = np.clip(.5 + .42 * np.sin(y * 2 * np.pi * 5 + (n - .5) * 5) + (n - .5) * .9, 0, 1)[..., None]; a = _rgb(C['tuffdark']) * (1 - t) + _rgb(C['tuff']) * t; u = np.clip((n - .55) * 5, 0, 1)[..., None]; return _tint(Image.fromarray((a * (1 - u) + _rgb(C['tufflight']) * u).clip(0, 255).astype('uint8')), seed, .22)

def surfaces(out):
    n = 512; S = {
        'cyclop': lambda: fitted(n, C['stone'], C['joint'], 6, 101), 'cyclopsmall': lambda: fitted(n, C['stone'], C['joint'], 10, 102, .3), 'cut': lambda: ashlar(n, C['cut'], C['joint'], 7, .16, 103), 'cutpale': lambda: ashlar(n, '#c6c7c3', '#7f858c', 8, .14, 104), 'carved': lambda: plaster(n, '#b4b9ba', 105, .3, 500), 'relief': lambda: plaster(n, '#cfd0c9', 106, .22, 300),
        'crag': lambda: rock(n, C['rock'], C['rocklight'], C['rockdark'], 107, .12), 'cragwarm': lambda: rock(n, '#a39a8c', '#cfc6b4', '#6d655e', 108, .22), 'peak': lambda: snowpeak(n, 109, .40, '#7d8468', '#5f6b7c', '#8b97a5'), 'volcano': lambda: snowpeak(n, 110, .52, '#a99c6c', '#6d6a72', '#8d8a90'), 'snow': lambda: plaster(n, C['snow'], 111, .1, 60),
        'mudwash': lambda: plaster(n, C['mud'], 112, .3, 1100), 'mudpale': lambda: plaster(n, C['mudpale'], 113, .22, 700), 'mudbrick': lambda: brick(n, C['brick'], '#94744c', 12, 7, .2, 114), 'roofmud': lambda: plaster(n, C['roof'], 115, .34, 1500), 'trim': lambda: plaster(n, C['trim'], 116, .3, 300), 'timber': lambda: planks(n, C['timber'], 117), 'pale': lambda: planks(n, C['pale'], 118), 'thatch': lambda: leaves(n, '#b99a5c', '#dcc283', '#7c6238', 119),
        'green': lambda: rock(n, C['green'], '#7fb79a', '#23513d', 120), 'tuff': lambda: cap(n, 121), 'tuffcap': lambda: rock(n, C['cap'], '#93807a', '#43383a', 122), 'basalt': lambda: ashlar(n, C['basalt'], '#2b2d34', 7, .2, 123), 'marble': lambda: ashlar(n, C['marble'], '#a9a5a2', 6, .08, 124),
        'dry': lambda: leaves(n, C['grass'], '#dacda6', '#8f7c56', 125), 'pine': lambda: leaves(n, C['pine'], '#5f8a70', '#1c342e', 126), 'oak': lambda: leaves(n, C['oak'], '#a3b468', '#43552c', 127), 'poplar': lambda: leaves(n, '#a9ad4e', '#d8cf6e', '#6c7330', 128), 'blossom': lambda: leaves(n, '#f0d3d6', '#fff4f2', '#b98f8c', 129), 'citrus': lambda: leaves(n, '#3f7040', '#7fa557', '#234527', 130), 'wheat': lambda: leaves(n, C['wheat'], '#f3dc98', '#a88338', 131), 'cotton': lambda: leaves(n, '#7f8f52', '#f7f4ec', '#4f5f34', 132), 'earth': lambda: plaster(n, '#9a7250', 133, .4),
        'salt': lambda: plaster(n, C['salt'], 134, .14, 200), 'saltpool': lambda: water(n, C['saltpool'], '#f7e3df', 135), 'melt': lambda: water(n, C['melt'], '#bfe9e6', 136), 'deep': lambda: water(n, '#16465e', '#4f93a4', 137), 'foam': lambda: water(n, '#d5ecee', '#ffffff', 138),
        'bronze': lambda: plaster(n, C['bronze'], 139, .4, 200), 'gold': lambda: plaster(n, C['gold'], 140, .3, 200), 'kilim': lambda: kilim(n, '#8f2f26', ['#e6d3a8', '#274b63', '#d29a38', '#1f2a33'], 141), 'kilimblue': lambda: kilim(n, '#2c5570', ['#efe0ba', '#9c3a28', '#d8a83e', '#17232e'], 142), 'band': lambda: guilloche(n, C['trim'], C['mudpale'], C['gold'], 143), 'wool': lambda: plaster(n, '#ece3d0', 144, .3, 1600), 'felt': lambda: plaster(n, '#cdbfa6', 145, .35, 1400), 'redtile': lambda: brick(n, '#b9583a', '#6e2c1c', 14, 14, .24, 146), 'clay': lambda: plaster(n, '#b4633c', 147, .3, 200)}
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): f().save(p)
    return list(S)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); ks = surfaces(o); W = Image.new('RGB', (10 * 180, 6 * 180))
    for i, k in enumerate(ks): W.paste(Image.open(f'{o}/{k}.png').resize((176, 176)), (i % 10 * 180, i // 10 * 180))
    W.save(o + '/all.jpg', quality=88)
