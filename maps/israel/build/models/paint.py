"""Surface pictures for the Israel map: fieldstone, honey limestone, mudbrick, chalk, basalt, trodden earth, goat hair and blossom. Drawn here, so nothing needs a licence."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from textures import ashlar, plaster, leaves, rock, water, brick, _tint, _noise, _rgb

def rubble(size, base, joint, n, vary, seed, flat=1.5, warm=None):
    """a wall of unhewn stones, each with its own colour, a lit upper edge and a dark joint. flat: how much wider than high"""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(seed); cols = int(math.sqrt(n / flat)); rows = n // cols; P = np.array([((i + .5 * (j % 2) + (r.random() - .5) * .62) / cols, (j + .5 + (r.random() - .5) * .5) / rows) for j in range(rows) for i in range(cols)]) % 1
    Q = np.concatenate([P + (a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]); k = np.array([1, flat]); y, x = np.mgrid[0:size, 0:size] / size; d, i = cKDTree(Q * k).query(np.stack([x, y], -1) * k, k=2); e = (d[..., 1] - d[..., 0]) * cols; who = i[..., 0] % len(P)
    c = np.array([_rgb(warm if warm and r.random() < .2 else base) * (1 + (r.random() - .5) * vary) for _ in P]); a = c[who]; dy = (y - Q[i[..., 0]][..., 1]) * rows; t = np.clip(e / .16, 0, 1)[..., None]; a = a * (1 + np.clip(-dy, -.6, .6) * .24)[..., None] * (.82 + .18 * np.clip(e / .5, 0, 1))[..., None]
    return _tint(Image.fromarray((_rgb(joint) * (1 - t) + a * t).clip(0, 255).astype('uint8')), seed, .34)

def ground(size, cols, seed, stones=0, stone='#e2d5b4', tuft=None, tufts=0):
    """open ground: drifts of several earths, pebbles, and tufts of green if asked"""
    a = np.ones((size, size, 3)) * _rgb(cols[0])
    for i, c in enumerate(cols[1:]): n = np.clip((_noise(size, 1.25, seed + i) - .38) * 4, .02, 1)[..., None]; a = a * (1 - n) + _rgb(c) * n
    im = Image.fromarray(a.clip(0, 255).astype('uint8')); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for _ in range(tufts):
        x, y = r.random(2) * size
        for q in range(5): t = -1.57 + (r.random() - .5) * 2; l = size * (.008 + .012 * r.random()); d.line([x, y, x + math.cos(t) * l, y + math.sin(t) * l], fill=tuple(np.clip(_rgb(tuft) * (.75 + .5 * r.random()), 0, 255).astype(int)), width=2)
    for _ in range(stones):
        x, y = r.random(2) * size; l = size * (.003 + .009 * r.random() ** 2); k = .8 + .3 * r.random(); d.ellipse([x - l * .9, y - l * .4, x + l * 1.3, y + l * .9], fill=tuple((_rgb(cols[0]) * .6).astype(int))); d.ellipse([x - l, y - l * .7, x + l, y + l * .7], fill=tuple(np.clip(_rgb(stone) * k, 0, 255).astype(int)))
    return _tint(im, seed, .26)

def planks(size, base, seed, n=8):
    a = np.zeros((size, size, 3)); g = _noise(size, 1.2, seed); r = np.random.default_rng(seed); y = np.arange(size)
    for i in range(n): s = slice(i * size // n, (i + 1) * size // n); v = np.sin((y[s, None] * .5 + g[s] * 26 + i * 5)) * .07 + 1; a[s] = (_rgb(base) * (.86 + .28 * r.random())) * v[..., None]; a[i * size // n: i * size // n + 3] *= .5
    return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .24)

def stripes(size, cols, seed, each=(5, 2, 1, 2)):
    """woven cloth: bands along the picture, with the weave showing"""
    im = Image.new('RGB', (size, size), cols[0]); d = ImageDraw.Draw(im); y = i = 0; u = size / 40
    while y < size: h = u * each[i % len(each)]; d.rectangle([0, y, size, y + h], fill=cols[i % len(cols)]); y += h; i += 1
    a = np.asarray(im, float); q = np.arange(size); a = a * (.94 + .06 * np.sin(q[:, None, None] * 2.1)) * (.96 + .04 * np.sin(q[None, :, None] * 2.1)); return _tint(Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .2)

def tiles(size, base, dark, n, seed):
    S = size * 2; im = Image.new('RGB', (S, S), dark); d = ImageDraw.Draw(im); w = S / n; r = np.random.default_rng(seed)
    for j in range(n):
        for i in range(n):
            c = _rgb(base) * (.84 + .3 * r.random()); x, y = i * w, j * w
            for q in range(5): f = .7 + .42 * math.sin((q + .5) / 5 * math.pi); d.rectangle([x + w * (.06 + q * .176), y + 2, x + w * (.06 + (q + 1) * .176), y + w - w * .12], fill=tuple(np.clip(c * f, 0, 255).astype(int)))
    return _tint(im.resize((size, size), Image.LANCZOS), seed, .25)

def combs(size, seed):
    """the front of a beehive stack: clay rounds, each with its small dark door"""
    im = Image.new('RGB', (size, size), '#a8825a'); d = ImageDraw.Draw(im); n = 4; u = size / n
    for j in range(n):
        for i in range(n): x, y = (i + .5) * u, (j + .5) * u; d.ellipse([x - u * .44, y - u * .44, x + u * .44, y + u * .44], fill='#6f4f33'); d.ellipse([x - u * .39, y - u * .41, x + u * .39, y + u * .37], fill='#dcbf90'); d.ellipse([x - u * .09, y - u * .02, x + u * .09, y + u * .16], fill='#2c1d14')
    return _tint(im, seed, .3)

# name: what it is for. Every surface a model may use besides the plain '#rrggbb' colours and Iran's leaf, leafdark, frond, grass, grain, wood, water
def table():
    n = 512; return {
        'honey': lambda: ashlar(n, '#dcc598', '#9c8458', 9, .2, 201), 'honeybig': lambda: ashlar(n, '#dfc99e', '#98805a', 5, .18, 202), 'honeysmall': lambda: ashlar(n, '#e0cca4', '#a58e66', 15, .24, 203),  # cut limestone
        'field': lambda: rubble(n, '#cdb88e', '#7d6747', 190, .34, 204, 1.5, '#b99a6c'), 'fieldbig': lambda: rubble(n, '#cbb58c', '#75603f', 80, .34, 205, 1.5, '#b4956a'), 'terrace': lambda: rubble(n, '#d9cba6', '#6e5c3e', 120, .3, 206, 2.2),  # unhewn stone walls
        'basalt': lambda: rubble(n, '#645f5f', '#332e2d', 170, .36, 207, 1.5, '#7a6f68'), 'basaltcut': lambda: ashlar(n, '#676262', '#35302f', 9, .24, 208),
        'mudbrick': lambda: brick(n, '#c39a6b', '#8c6a46', 9, 22, .24, 209), 'mudred': lambda: brick(n, '#b07a52', '#7c5537', 9, 22, .26, 210), 'mudwash': lambda: plaster(n, '#d8bd90', 211, .3), 'mudpale': lambda: plaster(n, '#e4cfa6', 212, .26), 'mudwarm': lambda: plaster(n, '#c9a074', 213, .3),
        'lime': lambda: plaster(n, '#f1e9d8', 214, .16, 240), 'rose': lambda: plaster(n, '#d9a888', 215, .22, 300), 'roof': lambda: plaster(n, '#d2b78c', 216, .34, 1500), 'roofpale': lambda: plaster(n, '#dfcba4', 217, .3, 1300), 'pave': lambda: rubble(n, '#dccaa2', '#a48d64', 90, .2, 218, 1.15), 'court': lambda: ground(n, ['#d8c094', '#c9ab7c', '#e0cba2'], 219, 260),
        'tell': lambda: ground(n, ['#b79f68', '#a3a05a', '#c7a877', '#8f9a52'], 220, 420, '#dccda6', '#7d8d45', 800), 'tellbare': lambda: ground(n, ['#c9ab7a', '#b8925f', '#d8c094'], 221, 520, '#e6d8b6', '#98954f', 220), 'turf': lambda: ground(n, ['#8fa458', '#a9b46a', '#7c9449', '#c0b878'], 222, 120, '#dccda6', '#6c8a3c', 1500),
        'earth': lambda: ground(n, ['#b98c5c', '#a87a4c', '#c9a173'], 223, 200), 'redearth': lambda: ground(n, ['#94502f', '#a5623c', '#7f4228'], 224, 160, '#c9a37c'), 'dust': lambda: ground(n, ['#d9bd90', '#cba877', '#e4cda4'], 225, 320), 'sand': lambda: ground(n, ['#e6d3a6', '#dcc490', '#efe0ba'], 226, 60),
        'chalk': lambda: rock(n, '#ded0b0', '#f6eedc', '#b39f7a', 227, .28), 'cliff': lambda: rock(n, '#c9a878', '#e6cfa4', '#8f6c48', 228, .3), 'limecrag': lambda: rock(n, '#cfc2a0', '#ece2c8', '#8f8263', 229, .08), 'darkrock': lambda: rock(n, '#5f5852', '#8a8078', '#38322e', 230, .05), 'kurkar': lambda: rock(n, '#d0aa72', '#ead0a0', '#95713f', 231, .16),
        'timber': lambda: planks(n, '#8f6238', 232), 'timberpale': lambda: planks(n, '#b98a56', 233), 'thatch': lambda: leaves(n, '#b99a58', '#dcc383', '#7f6532', 234), 'redtile': lambda: tiles(n, '#c8603a', '#73301a', 12, 235), 'marble': lambda: ashlar(n, '#efe6d6', '#bfb29c', 5, .1, 236), 'mosaic': lambda: brick(n, '#c8a070', '#efe3c8', 26, 26, .9, 237),
        'goathair': lambda: stripes(n, ['#3b2b24', '#57402f', '#2b1f1b', '#8a6b48'], 238), 'red': lambda: stripes(n, ['#9b2335', '#c3a15a', '#7a1828', '#e9dcc0'], 239, (7, 1, 3, 1)), 'blue': lambda: stripes(n, ['#3a5f8f', '#e9dcc0', '#2c4a74', '#c3a15a'], 240, (7, 1, 3, 1)), 'linen': lambda: stripes(n, ['#eee4cc', '#e2d3b2', '#f5eedd', '#c9a06a'], 241, (6, 1, 6, .5)), 'ochre': lambda: stripes(n, ['#d09a45', '#f0e2c0', '#b57a30', '#8a3324'], 242, (6, 1, 3, 1)), 'purple': lambda: stripes(n, ['#6a2b72', '#874091', '#54205c', '#d8b56a'], 243, (7, 2, 3, .6)),
        'clay': lambda: plaster(n, '#b8693f', 244, .3, 200), 'claypale': lambda: plaster(n, '#d3a674', 245, .26, 200), 'bronze': lambda: plaster(n, '#a9743a', 246, .4, 300), 'copper': lambda: plaster(n, '#b9623a', 247, .5, 400), 'combs': lambda: combs(n, 248),
        'olive': lambda: leaves(n, '#8b9a72', '#bcc6a2', '#566343', 249), 'almond': lambda: leaves(n, '#f0c4cf', '#fff3f2', '#b8707f', 250), 'vine': lambda: leaves(n, '#86a04c', '#b6c670', '#56702f', 251), 'fig': lambda: leaves(n, '#67884a', '#95b066', '#3e582c', 252), 'oak': lambda: leaves(n, '#5c7a3c', '#87a052', '#374e26', 253), 'reeds': lambda: leaves(n, '#8fa04c', '#c0c070', '#5a6b2c', 254), 'anemone': lambda: leaves(n, '#c8321f', '#e8553a', '#6f8a3c', 255), 'flax': lambda: leaves(n, '#8fa6d8', '#c3cff0', '#6d8a4a', 256), 'barley': lambda: leaves(n, '#c9bb62', '#e6dc94', '#8f9440', 257), 'figs': lambda: plaster(n, '#7a4a3a', 258, .5, 900),
        'spring': lambda: water(n, '#1f7a80', '#8fdcd0', 259), 'pool': lambda: water(n, '#2c8a86', '#a8e4d4', 260), 'sea': lambda: water(n, '#2a8fbe', '#8fdde2', 261), 'oil': lambda: plaster(n, '#8f8a2c', 262, .2, 60), 'wine': lambda: plaster(n, '#6e1a34', 263, .25, 60), 'grain': lambda: plaster(n, '#d9b45e', 265, .45, 1600), 'flour': lambda: plaster(n, '#e9d9a8', 264, .2, 500)}
def surfaces(out):
    for k, f in table().items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): (f() if k in ('almond', 'bronze', 'olive', 'oak', 'fig', 'vine', 'turf', 'reeds') else f().point([round(255 * (i / 255) ** 1.22 * .98) for i in range(256)] * 3)).save(p)  # laid deeper than it should look: the game's sun is strong
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True); surfaces(o); ks = list(table()); W = Image.new('RGB', (10 * 180, (len(ks) + 9) // 10 * 196)); d = ImageDraw.Draw(W)
    for i, k in enumerate(ks): W.paste(Image.open(f'{o}/{k}.png').resize((176, 176)), (i % 10 * 180, i // 10 * 196)); d.text((i % 10 * 180 + 4, i // 10 * 196 + 180), k, fill='white')
    W.save(o + '/all.jpg', quality=88)
