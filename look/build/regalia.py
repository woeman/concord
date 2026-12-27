#!/usr/bin/env python3
"""Makes the carved frames of the shared look: weathered limestone, dark slate, bronze and a little glaze.

  python3 look/build/regalia.py [name ...]       a place (ur), a theme in every place (basalt), or a theme in one place (basalt/hegra).
                                                 Needs Pillow, numpy, scipy, and woeman/agora cloned beside this repo as Agora.
                                                 CUNEIFORM=path/to/NotoSansCuneiform-Regular.ttf for the inscription at Ur

A place goes to look/<place>/. A theme goes to look/themes/<theme>/, and what carries the place's own glaze, sign and beasts to
look/themes/<theme>/<place>/.

Agora's Quiet Stone frames set the tone. Its winged creatures and its slate are used as painted; everything else is carved here
(carve.py), in the same light and the same stone. docs/LOOK.md lists the pieces."""
import os, pathlib, sys
import numpy as np
from carve import *

HERE = pathlib.Path(__file__).resolve().parent; LOOK = HERE.parent; ROOT = LOOK.parent
AGORA = pathlib.Path(os.environ.get('AGORA', ROOT.parent / 'Agora')) / 'bestiary/art/ui/styles'
FONT = os.environ.get('CUNEIFORM', '/tmp/w/ui/NotoSansCuneiform.ttf')
# stone: the limestone's tint. slate: the field. glaze: the inlay, aged. glow: the light in the main button. metal: thin lines
# sign: the small flower or star in every border. beasts: who faces whom along the foot of the board, and how tall. The first also stands on the stone.
PLACES = {
    'ur': dict(stone=(1.0, .985, .955), slate=(28, 32, 41), glaze=(36, 57, 92), glow=(226, 158, 72), metal=(150, 116, 66), gem=(44, 74, 122), sign='rosette', beasts=(('lamassu', 132), ('mushussu', 96))),
    'hasankeyf': dict(stone=(.93, .97, 1.0), slate=(29, 35, 38), glaze=(40, 78, 88), glow=(222, 160, 84), metal=(142, 138, 126), gem=(46, 96, 108), sign='star', beasts=(('horseman', 136), ('leopard', 92)), foot=.6),
    'hegra': dict(stone=(1.05, .89, .78), slate=(44, 29, 23), glaze=(112, 47, 30), glow=(232, 154, 66), metal=(164, 116, 62), gem=(40, 92, 84), sign='steps', beasts=(('caravan', 126), ('leopard', 92)), foot=.62),
    'susa': dict(stone=(1.02, .97, .89), slate=(23, 37, 39), glaze=(28, 80, 84), glow=(230, 156, 66), metal=(160, 120, 62), gem=(28, 100, 100), sign='lotus', beasts=(('goat', 122), ('lamassu', 130)), foot=.6),
    'babylon': dict(stone=(1.03, .93, .81), slate=(29, 31, 40), glaze=(34, 52, 90), glow=(230, 156, 70), metal=(166, 124, 64), gem=(66, 98, 56), sign='rosette', stand='buffalo', beasts=(('mushussu', 116), ('buffalo', 112)), foot=.6),
    'qurna': dict(stone=(.96, 1.0, .93), slate=(27, 35, 30), glaze=(50, 82, 56), glow=(220, 164, 86), metal=(142, 142, 116), gem=(78, 118, 120), sign='lily', beasts=(('buffalo', 116), ('heron', 130)), foot=.6),
}
# The rest is optional. sheet: which of Agora's painted styles to cut from. ramp: brightness to colour, for another stone. vein: how strong
# the grain of the field is. pale: the field is light and the letters are ink. press: the field of the main button. foot: how brightly the
# wall at the foot of the board is lit. ink: how it is drawn, as a pen and wash on parchment in place of carving.
THEMES = { # the other materials a player can choose. The place still gives its glaze, its gem, its sign and its beasts
    'basalt': dict(stone=(1, 1, 1), ramp=[(0, 5, 5, 5), (60, 22, 21, 21), (110, 44, 42, 40), (150, 68, 64, 58), (190, 104, 93, 74), (222, 158, 132, 88), (255, 232, 200, 140)], slate=(23, 22, 21), glaze=(112, 80, 40), glow=(214, 138, 58), metal=(166, 128, 72), gem=(150, 104, 50), foot=.95, vein=1.1, token=(.93, .84, .66)),
    'limestone': dict(stone=(1.0, .985, .95), slate=(203, 192, 170), glaze=(146, 104, 66), glow=(226, 158, 72), metal=(116, 90, 56), gem=(120, 74, 40), pale=True, press=(40, 36, 32), foot=1.0, vein=.35, tablet=(228, 219, 199)),
    'clay': dict(stone=(1, 1, 1), ramp=[(0, 22, 10, 6), (60, 62, 38, 25), (110, 106, 68, 46), (150, 142, 98, 68), (190, 176, 130, 94), (225, 206, 165, 126), (255, 236, 204, 168)], slate=(52, 32, 23), glaze=(34, 24, 20), glow=(238, 142, 62), metal=(196, 140, 92), gem=(38, 26, 22), foot=.92, vein=.8, token=(1.0, .87, .70)),
    'manuscript': dict(sheet='scriptorium', stone=(1, 1, 1), slate=(226, 209, 172), glaze=(134, 52, 36), glow=(104, 30, 20), metal=(158, 112, 44), gem=(150, 96, 30), pale=True, press=(112, 22, 18), foot=1.0, vein=.16, ink=(52, 33, 20), tablet=(236, 222, 190)),
}
# Ur-Nammu's words, stamped on the bricks of the ziggurat at Ur: for Nanna his king, Ur-Nammu king of Ur built his house
WORDS = ['𒀭𒋀𒆠', '𒈗𒀀𒉌', '𒌨𒀭𒇉', '𒈗𒋀𒀊', '𒆠𒈠𒆤', '𒂍𒀀𒉌', '𒈬𒈾𒆕']

OWN = {'panel', 'w-frieze', 'medal', 'crest', 'apron', 'band', 'bandv', 'w-end', 'w-parapet', 'w-stele', 'standard'} # what differs from place to place within a theme

def sign(kind, d, x, y, r, fill=255, hole=90, n=8, core=.26):
    """The place's small ornament: a rosette, an eight-pointed star, the stepped battlement of Hegra's tombs, a lotus wheel, a water lily."""
    pt = lambda a, q: (x + np.cos(a) * q, y + np.sin(a) * q); full = lambda q, f: d.ellipse((x - q, y - q, x + q, y + q), fill=f)
    if kind == 'rosette': return rosette(d, x, y, r, n, core, fill, hole)
    if kind == 'lotus':
        for k in range(12):
            a = k / 12 * 2 * np.pi; d.polygon([pt(a - .2, r * .42), pt(a - .235, r * .8), pt(a, r), pt(a + .235, r * .8), pt(a + .2, r * .42)], fill=fill)
        full(r * .36, hole); full(r * .25, fill)
    if kind == 'star':
        q = r * 1.02
        for o in (0, np.pi / 4): d.polygon([pt(o + k * np.pi / 2, q) for k in range(4)], fill=fill)
        for o in (0, np.pi / 4): d.line([pt(o + k * np.pi / 2, q * .74) for k in range(5)], fill=hole, width=max(1, round(r * .09)))
        full(r * .3, hole); full(r * .2, fill)
    if kind == 'steps':
        u = r / 4.2; half = [(4.2, 3.6), (4.2, 1.6), (3, 1.6), (3, -.2), (1.9, -.2), (1.9, -2), (.85, -2), (.85, -3.8)]
        d.polygon([(x + a * u, y + b * u) for a, b in half] + [(x - a * u, y + b * u) for a, b in reversed(half)], fill=fill); d.rectangle((x - u * .5, y + u * .3, x + u * .5, y + u * 3.6), fill=hole)
    if kind == 'lily':
        for a, l, w in ((-90, 1, .27), (-128, .97, .25), (-52, .97, .25), (-165, .9, .2), (-15, .9, .2)):
            a = np.radians(a); by = y + r * .45; at = lambda t, s: (x + np.cos(a) * r * 1.28 * l * t - np.sin(a) * s * r, by + np.sin(a) * r * 1.28 * l * t + np.cos(a) * s * r)
            d.polygon([at(.08, -w * .3), at(.5, -w), at(.8, -w * .7), at(1, 0), at(.8, w * .7), at(.5, w), at(.08, w * .3)], fill=fill, outline=0)
        for k in (0, 1): d.line([(x + (i / 20 - .5) * r * 1.9, y + r * (.68 + .26 * k) + np.sin(i / 20 * 4 * np.pi) * r * .06) for i in range(21)], fill=fill, width=max(1, round(r * .11)))

def rosette(d, x, y, r, n=8, core=.26, fill=255, hole=90):
    for k in range(n):
        a = k / n * 2 * np.pi; px, py = x + np.cos(a) * r * .60, y + np.sin(a) * r * .60; w = min(r * .27, r * .62 * np.pi / n * .93); pts = []
        for t in np.linspace(0, 2 * np.pi, 20):
            u, v = np.cos(t) * r * .40, np.sin(t) * w * (1 + .25 * np.cos(t)); pts.append((px + u * np.cos(a) - v * np.sin(a), py + u * np.sin(a) + v * np.cos(a)))
        d.polygon(pts, fill=fill)
    d.ellipse((x - r * core, y - r * core, x + r * core, y + r * core), fill=hole); c = core * .68; d.ellipse((x - r * c, y - r * c, x + r * c, y + r * c), fill=fill)

def steps(w, h, cut, n=1):
    """The outline of a plate with its corners stepped in, as a list of points."""
    q = [(0, cut), (cut, cut), (cut, 0)] if n == 1 else [(0, cut), (cut / 2, cut), (cut / 2, cut / 2), (cut, cut / 2), (cut, 0)]
    p = q + [(w - x, y) for x, y in reversed(q)] + [(w - x, h - y) for x, y in q] + [(x, h - y) for x, y in reversed(q)]
    return p
def chamfer(w, h, c): return [(0, c), (c, 0), (w - c, 0), (w, c), (w, h - c), (w - c, h), (c, h), (0, h - c)]
def poly(w, h, pts, dx=0, dy=0, k=4):
    im, d = canvas(w, h, k); d.polygon([((x + dx) * k, (y + dy) * k) for x, y in pts], fill=255); return take(im, w, h)
def inset(fn, W, H, pad, *a): return poly(W, H, fn(W - 2 * pad, H - 2 * pad, *a), pad, pad)

class Place:
    def __init__(s, name, theme=None):
        s.name, s.theme = name, theme; p = PLACES[name]; s.c = dict(p); out = pathlib.Path(os.environ.get('OUT', LOOK))
        if theme:
            s.c = {**THEMES[theme], 'sign': p['sign'], 'beasts': p['beasts'], 'stand': p.get('stand', p['beasts'][0][0])}
            if name != 'ur': s.c['glaze'] = s.level(p['glaze'], 60 if s.c.get('pale') else 48); s.c['gem'] = s.level(p['gem'], 70) # the place's own colours, as deep as the theme has them
        s.shared = theme is None or name == 'ur'; s.out = out / 'themes' / theme if theme else out / name; (s.out / name if theme else s.out).mkdir(exist_ok=True, parents=True); s.pale = s.c.get('pale', False)
        t = np.asarray(Image.open(AGORA / 'stone-stone.webp').convert('RGB'), float); s.t = (t @ [.3, .59, .11]); s.t /= s.t.mean()
    @staticmethod
    def level(c, to): c = np.asarray(c, float); return tuple(c * to / (c @ [.3, .59, .11]) * .68 + to * .32) # as light as asked, and duller
    def sign(s, d, x, y, r, **k): sign(s.c['sign'], d, x, y, r, **k)
    def slate(s, h, w, k=1.0, seed=0):
        t = np.roll(s.t, seed * 97, 1); t = np.tile(t, (h // 512 + 1, w // 512 + 1))[:h, :w][..., None]
        return np.asarray(s.c['slate'], float) * k * (1 + (t - 1) * 1.5 * s.c.get('vein', 1))
    def glaze(s, h, w, seed=4):
        """Old glaze: uneven, crazed, worn through to grey in places."""
        n = noise(h, w, 14, seed, 5); f = noise(h, w, 1.6, seed + 1, 2); g = np.asarray(s.c['glaze'], float) * (.55 + .9 * n)[..., None]
        worn = np.clip((f - .62) * 6, 0, 1)[..., None] * .5; return g * (1 - worn) + np.array([92, 92, 90]) * worn
    def save(s, name, rgb, a, q=90):
        if s.theme and name in OWN: return save(rgb, a, s.out / s.name / f'{name}.webp', q)
        if s.shared: return save(rgb, a, s.out / f'{name}.webp', q)
    def stone(s, h, seed=1, **k):
        if 'ink' in s.c: return s.pen(h, seed)
        return s.dye(light(h, seed, tint=s.c['stone'], **k))
    def dye(s, rgb):
        """The same shapes in another stone: brightness is read off and given that stone's colours."""
        r = s.c.get('ramp')
        if not r: return rgb
        r = np.array(r, float); L = rgb @ [.3, .59, .11]; return np.stack([np.interp(L, r[:, 0], r[:, i]) for i in (1, 2, 3)], -1)
    def pen(s, h, seed):
        """A height map drawn in ink on parchment: a line wherever the surface turns, a wash on the side away from the light."""
        hh, ww = h.shape; gy, gx = np.gradient(blur(h, .45)); g = np.hypot(gx, gy); line = np.clip((g - .28) * 1.5, 0, 1); wash = np.clip(gx * .5 + gy * .7, 0, 1) * .3 + np.clip(blur(h, 5) - h, 0, 3) * .07
        wob = noise(hh, ww, 5, seed + 3, 3); n = noise(hh, ww, 30, seed, 5); paper = np.array([233, 217, 182]) * (.9 + .16 * n)[..., None]; return over(paper, np.ones((hh, ww, 3)) * np.asarray(s.c['ink'], float), np.clip(line * (.62 + .5 * wob) + wash, 0, .93))

    # a frame of moulded stone round a slate field. w, h in picture dots; cut is the corner; bands are widths of the mouldings
    def plate(s, w, h, shape, cut, outer=9, groove=3, inner=4, pad=8, glow=0, field=True, seed=1, slate=1.0, deep=6):
        m0 = inset(shape, w, h, pad, cut); m1 = inset(shape, w, h, pad + outer, cut * .92); m2 = inset(shape, w, h, pad + outer + groove, cut * .9); m3 = inset(shape, w, h, pad + outer + groove + inner, cut * .86)
        H = bevel(m0, outer * .5) * 1.0; H = H * (1 - m1) + (outer * .16) * m1 + bevel(m2, inner * .55) * 1.1 * (1 - m3)
        rgb = s.stone(H, seed, rough=.55, ao=(1.5, 4, 9)); gr = np.clip(m1 - m2, 0, 1); rgb = over(rgb, rgb * .38, gr)
        f = s.slate(h, w, slate, seed); d = edt(m3 > .5); f = f * ((.8 + .2 * np.clip(d / 9, 0, 1)) if s.pale else (.55 + .45 * np.clip(d / 16, 0, 1)))[..., None]                     # the field sits deep: dark under the frame
        hi = np.clip(1 - np.abs(d - 2.2) / 1.6, 0, 1) * (np.linspace(0, 1, h)[:, None] ** 2); f = f + hi[..., None] * (16 if s.pale else 34)
        if glow and s.pale: f = s.slate(h, w, 1, seed) / np.asarray(s.c['slate'], float) * np.asarray(s.c['press'], float) # where things are light, what is chosen is dark
        if glow:
            g = np.exp(-d / (glow * 1.0)) * .6 + np.exp(-d / (glow * 3.2)) * .28; f = f + g[..., None] * np.asarray(s.c['glow']) * .8
        rgb = over(rgb, f, m3)
        a = np.clip(m0 - (0 if field else 1) * m3, 0, 1); sh = shadow(m0 if field else a, 0, 3, 3.2, .75); A = np.maximum(a, sh * (1 - a)); rgb = rgb * a[..., None] + np.array([4, 5, 8]) * (1 - a[..., None])
        return rgb, A, m3

    def all(s):
        c = s.c
        if s.shared: s.plain()
        s.panel(); s.parapet(); s.stele(); s.medals(); s.emblems(); s.board()
        if s.shared: s.die(); s.agora()

    def plain(s):
        c = s.c
        s.save('slab', s.slate(512, 512), np.ones((512, 512)), 86)
        s.save('cloth', s.slate(512, 512, .95 if s.pale else .72), np.ones((512, 512)), 84)
        # clay, for what is read: a smoothed tablet
        n = noise(512, 512, 60, 8, 5, True); f = noise(512, 512, 1.2, 9, 2, True)
        s.save('tablet', np.asarray(c.get('tablet', (222, 211, 189)), float) * (.9 + .16 * n + .05 * (f - .5))[..., None], np.ones((512, 512)), 84)

        # the plain plate, its chosen state, and a bare rim
        for nm, g in (('w-tile', 0), ('w-tile-on', 7)):
            r, a, m = s.plate(160, 92, chamfer, 13, 7, 2, 3, 6, glow=g); s.save(nm, r, a)
        r, a, m = s.plate(240, 128, chamfer, 13, 6, 2, 2, 6, field=False); s.save('w-rim', r, a)
        # a tab is a stela: round-topped, as boundary stones were
        for nm, g in (('w-tab', 0), ('w-tab-on', 7)):
            sh = lambda w, h, c: [(0, h - 4), (0, w * .42)] + [(w / 2 - w / 2 * np.cos(t), w * .42 - w * .42 * np.sin(t)) for t in np.linspace(0, np.pi, 40)] + [(w, h - 4), (w - 4, h), (4, h)]
            r, a, m = s.plate(108, 116, sh, 0, 7, 2, 3, 5, glow=g, seed=3); s.save(nm, r, a)

    def panel(s):
        c = s.c
        # the panel: a double moulding with a line of old glaze let into it, a rosette at each corner
        N = 248; o = inset(chamfer, N, N, 6, 26); i1 = inset(chamfer, N, N, 17, 23); i2 = inset(chamfer, N, N, 26, 21); i3 = inset(chamfer, N, N, 32, 20)
        H = bevel(o, 5); H = H * (1 - i1) + 1.2 * i1 + bevel(i2, 3) * 1.2 * (1 - i3)
        im, d = canvas(N, N); [d.ellipse(((x - 23) * 4, (y - 23) * 4, (x + 23) * 4, (y + 23) * 4), fill=255) for x in (31, N - 31) for y in (31, N - 31)]; boss = take(im, N, N)
        im, d = canvas(N, N); [s.sign(d, x * 4, y * 4, 18 * 4) for x in (31, N - 31) for y in (31, N - 31)]; ros = take(im, N, N)
        rim = np.clip(boss - np.clip(blur(boss, .1), 0, 1) * (edt(boss > .5) > 4), 0, 1)
        H = H * (1 - boss) + boss * (3 + bevel(rim, 3) * .9 + blur(ros, .8) * 4.2)
        rgb = s.stone(H, 5, rough=.6, ao=(1.5, 4, 9)); lap = np.clip(i1 - i2, 0, 1) * (1 - boss); g = s.glaze(N, N); shade = np.clip(edt(lap > .5) / 3, .45, 1)[..., None]; rgb = over(rgb, g * shade * 1.15, lap * .94)
        inner = i3 * (1 - boss); a = np.clip(np.maximum(o, boss) - inner, 0, 1); sh = shadow(a, 0, 4, 4, .85); A = np.maximum(a, sh * (1 - a)); s.save('panel', rgb * a[..., None] + 4 * (1 - a[..., None]), A)

        # the main button, from Agora's own winged guardians: ends and jewel kept, the plain run between them drawn out to fit
        F = np.asarray(Image.open(AGORA / f"{c.get('sheet', 'stone')}-frames.webp").convert('RGBA'), float)[996:1148, 532:888]
        s.button(F, 460, 148)

        # a rosette frieze between two mouldings: the bottom of the top bar. 320 wide, meets itself
        W, Hh = 320, 60; y = np.arange(Hh)[:, None] * np.ones((1, W)); H = np.zeros((Hh, W)); band = lambda a, b, r=3: bevel(((y >= a) & (y < b)).astype(float), r) if b < Hh else 0
        H += band(0, 11, 4) * 1.3 + band(12, 15, 1.5) + band(43, 46, 1.5) + band(47, 57, 4) * 1.3
        im, d = canvas(W, Hh); [(s.sign(d, (32 + 64 * k) * 4, 29 * 4, 13.6 * 4, core=.3), d.polygon([((64 * k + x) * 4, y * 4) for x, y in ((-5, 29), (0, 21), (5, 29), (0, 37))], fill=210)) for k in range(6)]; ros = take(im, W, Hh); H += blur(ros, .7) * 3.4
        rgb = s.stone(np.tile(H, (1, 3)), 7, rough=.6, ao=(1.5, 4, 8))[:, W:2 * W]; field = ((y >= 15) & (y < 43)) * (1 - ros); rgb = over(rgb, s.glaze(Hh, W) * np.clip((y - 14) / 7, .35, 1)[..., None], field * .95)
        s.save('w-frieze', rgb, (y < 57).astype(float))
        # the edge of the wall of doors: one plain moulding
        W, Hh = 24, 256; x = np.arange(W)[None] * np.ones((Hh, 1)); H = bevel(((x >= 1) & (x < 14)).astype(float), 5) * 1.2 + bevel(((x >= 16) & (x < 20)).astype(float), 2)
        s.save('w-edge', np.asarray(s.stone(np.tile(H, (3, 1)), 11, rough=.7, ao=(1.5, 4))[Hh:2 * Hh]), ((x >= 1) & (x < 20)).astype(float))


    def button(s, F, W, H):
        L = F[..., :3] @ [.3, .59, .11]; a = F[..., 3] / 255; h, w = a.shape; k = H / h * .97; hh, ww = round(h * k), round(w * k)
        im = Image.fromarray(F.astype('uint8'), 'RGBA').resize((ww, hh), Image.LANCZOS); F = np.asarray(im, float).copy(); y0 = (H - hh) // 2
        # the sheet's neighbour shows in a corner of the crop: keep only the button itself
        from scipy.ndimage import label, binary_opening, binary_fill_holes
        lb, n = label(F[..., 3] > 40); F[..., 3] *= blur((lb == np.bincount(lb[lb > 0]).argmax()).astype(float), .6)
        end, gem = round(ww * .30), round(ww * .24); mid = (ww - gem) // 2; out = np.zeros((H, W, 4)); put = lambda x, p: out.__setitem__((slice(y0, y0 + hh), slice(x, x + p.shape[1])), p)
        run = np.asarray(Image.fromarray(F[:, end:mid].astype('uint8'), 'RGBA').resize(((W - 2 * end - gem) // 2 + 1, hh), Image.LANCZOS), float)
        put(end, run); put((W + gem) // 2, np.asarray(Image.fromarray(F[:, mid + gem:ww - end].astype('uint8'), 'RGBA').resize((W - end - (W + gem) // 2, hh), Image.LANCZOS), float))
        put(0, F[:, :end]); put(W - end, F[:, ww - end:]); put((W - gem) // 2, F[:, mid:mid + gem])
        rgb = out[..., :3]; al = out[..., 3] / 255; L = rgb @ [.3, .59, .11]; sat = rgb[..., 0] - rgb[..., 2]
        # the field is the dark cool part: found from the middle outward
        dark = binary_opening((L < 92) & (sat < (9 if s.c.get('sheet', 'stone') == 'stone' else 60)) & (al > .9), iterations=2); lb, n = label(dark); f = lb == lb[H // 2 + 14, W // 2]; f = binary_fill_holes(blur(f.astype(float), 1.2) > .5).astype(float); f = blur(f, .8)
        d = edt(f > .5)
        for nm, glow, up in (('w-end', 9, 1.0), ('w-plain', 0, 1.0)):
            v = (s.slate(H, W, 1.05, 2) if 'press' not in s.c or not glow else s.slate(H, W, 1, 2) / np.asarray(s.c['slate'], float) * np.asarray(s.c['press'], float)) * (.6 + .4 * np.clip(d / 12, 0, 1))[..., None] + np.clip(L - 60, -20, 30)[..., None] * .35
            if glow: v = v + (np.exp(-d / glow) * .62 + np.exp(-d / (glow * 3.6)) * .34)[..., None] * np.asarray(s.c['glow']) * .82
            r = over(s.dye(rgb * np.asarray(s.c['stone'])), v, f)
            if s.c.get('sheet', 'stone') == 'stone': g = np.clip((sat - 26) / 14, 0, 1) * (np.abs(np.arange(W) - W / 2) < 34)[None]; r = over(r, L[..., None] / 105 * np.asarray(s.c['gem']) + np.clip(L - 150, 0, 99)[..., None] * .9, blur(g, .6) * .95)
            sh = shadow(al, 0, 3, 3, .7); s.save(nm, r * al[..., None], np.maximum(al, sh * (1 - al)), 92)

    def parapet(s):
        """The wall along the foot of the board: a coping, then the place's beasts facing across its sign. 1440 x 176, meets itself."""
        W, Hh = 1440, 176; y = np.arange(Hh)[:, None] * np.ones((1, W)); H = bevel(((y >= 2) & (y < 17)).astype(float), 5) * 1.25 + bevel(((y >= 19) & (y < 23)).astype(float), 2) + bevel(((y >= 166)).astype(float), 5)
        def put(h, x, base=164):
            hh, ww = h.shape; t = base - hh; xs = np.arange(x, x + ww) % W; H[t:base, xs] = np.maximum(H[t:base, xs], h)
        (n1, h1), (n2, h2) = s.c['beasts']; bull, _ = relief(HERE / f'depths/{n1}.png', h1, 7.5); drag, _ = relief(HERE / f'depths/{n2}.png', h2, 7)
        im, d = canvas(120, 120); s.sign(d, 240, 240, 200, n=12); d.ellipse((12, 12, 468, 468), outline=255, width=20); ros = blur(take(im, 120, 120), .8) * 5
        cx = 360; put(ros, cx - 60, 158); put(bull[:, ::-1], cx - 90 - bull.shape[1]); put(bull, cx + 90)
        cx = 1080; put(ros, cx - 60, 158); put(drag[:, ::-1], cx - 84 - drag.shape[1]); put(drag, cx + 84)
        big = np.tile(H, (1, 3)); rgb = s.stone(big, 13, rough=.75)[:, W:2 * W]; q = s.c.get('foot'); k = np.where(y < 24, .92 if q is None else 1, .56 if q is None else q); cool = np.array([.86, .93, 1.08]) if q is None else np.ones(3); rgb = rgb * np.where(y[..., None] < 24, 1, cool) * k[..., None]
        s.save('w-parapet', rgb, (y >= 2).astype(float), 86)

    def stele(s):
        """What stands at the foot of the wall of doors: a winged bull under an arch, and under it the founder's words. 116 x 560."""
        W, Hh = 116, 560; m = poly(W, Hh, [(5, Hh - 4), (5, 60)] + [(W / 2 - 53 * np.cos(t), 60 - 53 * np.sin(t)) for t in np.linspace(0, np.pi, 50)] + [(W - 5, 60), (W - 5, Hh - 4)])
        d = edt(m > .5); H = bevel(m, 5) * (d < 9) + (d >= 9) * 1.5; bull, _ = relief(HERE / f"depths/{s.c.get('stand', s.c['beasts'][0][0])}.png", 88, 6, 1.1)
        if bull.shape[1] > W - 26: k = (W - 26) / bull.shape[1]; b = zoom(bull, k, order=1); bull = np.zeros((88, b.shape[1])); bull[88 - b.shape[0]:] = b
        im, dr = canvas(W, Hh); s.sign(dr, W * 2, 34 * 4, 15 * 4); H += blur(take(im, W, Hh), .7) * 3
        b = bull[:, :W - 24]; x = (W - b.shape[1]) // 2; H[56:56 + b.shape[0], x:x + b.shape[1]] = np.maximum(H[56:56 + b.shape[0], x:x + b.shape[1]], b + 1.5)
        y = 158; im, dr = canvas(W, Hh); ft = ImageFont.truetype(FONT, 34 * 4) if s.name == 'ur' else None; rules, dr2 = canvas(W, Hh); dr2.rectangle((11 * 4, (y - 6) * 4, (W - 11) * 4, (y - 3) * 4), fill=255)
        for i in range(0 if s.name == 'ur' else 7): # only Ur's stone speaks. The others carry the sign of the place, and water between
            top = y + i * 54; dr2.rectangle((11 * 4, (top + 51) * 4, (W - 11) * 4, (top + 52.6) * 4), fill=255)
            if i % 2: [dr.line([(q * 4, (top + 13 + 11 * j + np.sin(q / 92 * 6 * np.pi) * 3.2) * 4) for q in np.arange(14, W - 13, 1.0)], fill=255, width=11) for j in range(3)]
            else: s.sign(dr, W * 2, (top + 23) * 4, 19 * 4, hole=0); [s.sign(dr, (W / 2 + q * 34) * 4, (top + 23) * 4, 9 * 4, hole=0) for q in (-1, 1)]
        for i, t in enumerate(WORDS if s.name == 'ur' else []):
            top = y + i * 54; bx = dr.textbbox((0, 0), t, font=ft); tw, th = bx[2] - bx[0], bx[3] - bx[1]; k = min(1, 86 * 4 / tw, 44 * 4 / th); g = Image.new('L', (tw + 8, th + 8), 0); ImageDraw.Draw(g).text((4 - bx[0], 4 - bx[1]), t, font=ft, fill=255)
            g = g.resize((round(g.width * k), round(g.height * k)), Image.LANCZOS); im.paste(g, ((W * 4 - g.width) // 2, top * 4 + (48 * 4 - g.height) // 2)); dr2.rectangle((11 * 4, (top + 51) * 4, (W - 11) * 4, (top + 52.6) * 4), fill=255)
        cut = np.maximum(take(im, W, Hh), take(rules, W, Hh) * .7); H = H - blur(cut, .5) * 3.4
        rgb = s.stone(H, 17, rough=.7, ao=(1.5, 4, 9)) * (1 if s.theme else .74 * np.array([.94, .97, 1.03]) if s.name == 'ur' else .78); rgb = rgb * (1 - .45 * blur(cut, .5))[..., None]
        sh = shadow(m, 2, 3, 4, .7); s.save('w-stele', rgb * m[..., None], np.maximum(m, sh * (1 - m)), 88)

    def medals(s):
        N = 224; yy, xx = np.mgrid[0:N, 0:N] - (N - 1) / 2; r = np.hypot(xx, yy); disc = lambda q: np.clip(q - r + .5, 0, 1)
        H = bevel(disc(106), 7) * (1 - disc(90)) + bevel(disc(86), 3) * (1 - disc(80)); a = np.arctan2(yy, xx); beads = ((np.abs(((a / (2 * np.pi) * 48) % 1) - .5) < .36) & (np.abs(r - 97) < 4.4)).astype(float)
        H = H + blur(beads, .8) * 2.2; rgb = s.stone(H, 19, rough=.5, ao=(1.5, 4, 9)); m = disc(106); ring = np.clip(m - disc(80), 0, 1); sh = shadow(m, 0, 3, 4, .7) * (1 - disc(80)); s.save('ring', rgb * ring[..., None], np.maximum(ring, sh * (1 - ring)))
        im, d = canvas(N, N); s.sign(d, N * 2, N * 2, 66 * 4, n=12, core=.24); ros = take(im, N, N); H = H + (r < 80) * 1 + blur(ros, 1) * 6
        rgb = s.stone(H, 20, rough=.55, ao=(1.5, 4, 9)); rgb = over(rgb, s.glaze(N, N) * np.clip((80 - r) / 8, .4, 1)[..., None], disc(79) * (1 - ros) * .95); s.save('medal', rgb * m[..., None], np.maximum(m, shadow(m, 0, 3, 4, .7) * (1 - m)))

    def emblems(s):
        """The winged disc over a title, the thin rules beside it, and the long plaque."""
        B = np.asarray(Image.open(AGORA / 'stone-button.webp').convert('RGBA'), float)
        W, Hh = 360, 72; yy, xx = np.mgrid[0:Hh, 0:W].astype(float); cx, cy = W / 2, 36; H = np.zeros((Hh, W))
        im, d = canvas(W, Hh)
        for sd in (-1, 1):                                                                       # three ranks of feathers, straight as the Assyrians cut them
            for rank, (n, ln, y0, dy) in enumerate(((9, 146, 23, 3.4), (7, 104, 24, 3.2), (5, 62, 25, 3.0))):
                for i in range(n):
                    yb = y0 + i * dy; L = ln * (1 - (i / n) ** 1.6 * .62); d.line([((cx + sd * 14) * 4, (yb) * 4), ((cx + sd * (14 + L)) * 4, (yb - 7 + i * 1.6 + 2) * 4)], fill=int(150 + rank * 48), width=10)
        H = blur(take(im, W, Hh), .55) * 5; im, d = canvas(W, Hh); d.ellipse(((cx - 24) * 4, (cy - 24) * 4, (cx + 24) * 4, (cy + 24) * 4), fill=255); disc = take(im, W, Hh); im, d = canvas(W, Hh); s.sign(d, cx * 4, cy * 4, 17 * 4); ros = take(im, W, Hh); dd = edt(disc > .5)
        H = H * (1 - disc) + disc * (4 + bevel(disc * (dd < 5), 2.5) * 1.2 + blur(ros, .7) * 4); m = np.clip(np.maximum(disc, (H > .7) * 1.0), 0, 1); m = blur(m, .5)
        rgb = s.stone(H, 23, rough=.35, ao=(1.5, 4, 8)); rgb = over(rgb, s.glaze(Hh, W), disc * (dd > 5) * (1 - ros) * .95); sh = shadow(m, 0, 3, 3, .8)
        for nm in ('crest', 'apron'): s.save(nm, rgb * m[..., None], np.maximum(m, sh * (1 - m)))
        for nm, sd in (('rule-l', 1), ('rule-r', -1)):
            W, Hh = 360, 52; xx = np.arange(W)[None] * np.ones((Hh, 1)); yy = np.arange(Hh)[:, None] - 26.; t = xx / W if sd > 0 else 1 - xx / W; w = .7 + 1.1 * t; line = np.clip(w - np.abs(yy) + .5, 0, 1) * np.clip(t * 1.6, 0, 1); u = (t - .955) * W; dia = np.clip(9 - np.abs(u) - np.abs(yy) + .5, 0, 1); line = line * (u < -13)
            s.save(nm, np.ones((Hh, W, 3)) * np.asarray(s.c['metal']) * 1.25 * (1 - yy / 60)[..., None], np.maximum(line, dia))
        r, a, _ = s.plate(400, 104, chamfer, 30, 7, 2, 3, 8, seed=6); s.save('plaque', r, a)
        for nm in ('swag', 'fringe', 'canopy'): save(np.zeros((8, 8, 3)), np.zeros((8, 8)), s.out / f'{nm}.webp')
        # a rosette border for the edges of drawers, level and upright
        W, Hh = 268, 52; yy = np.arange(Hh)[:, None] * np.ones((1, W)); H = bevel(((yy >= 2) & (yy < 10)).astype(float), 3) * 1.2 + bevel(((yy >= 42) & (yy < 50)).astype(float), 3) * 1.2; im, d = canvas(W, Hh); [s.sign(d, (33.5 + 67 * k) * 4, 26 * 4, 13 * 4) for k in range(4)]; ros = take(im, W, Hh); H += blur(ros, .7) * 3
        big = s.stone(np.tile(H, (1, 3)), 29, rough=.6, ao=(1.5, 4, 8))[:, W:2 * W]; rgb = over(big, s.glaze(Hh, W) * .9, ((yy >= 10) & (yy < 42)) * (1 - ros) * .95); al = ((yy >= 2) & (yy < 50)).astype(float); s.save('band', rgb, al); s.save('bandv', rgb.transpose(1, 0, 2), al.T)

    def board(s):
        """What stands on the 3D land: the number stone, the army's stela and the capital's standard. look/carved/board.js draws the
        house colour and the numeral, so the field of the last two is left open."""
        N = 256; yy, xx = np.mgrid[0:N, 0:N] - (N - 1) / 2; r = np.hypot(xx, yy); disc = lambda q: np.clip(q - r + .5, 0, 1)
        m = disc(118); H = bevel(m, 9) * (1 - disc(98)) + 2.5 * disc(98) + bevel(disc(106), 3) * (1 - disc(98)) * 0; rgb = s.stone(H, 37, rough=.5, ao=(2, 5, 10), base=.90) * np.array([1.02, 1, .93]); rgb = np.clip(light(H, 37, rough=.5, ao=(2, 5, 10), base=.92), 0, 255) * np.asarray(s.c['token'], float) if 'token' in s.c else rgb; rgb = over(rgb, rgb * .55, np.clip(1.6 - np.abs(r - 99), 0, 1))
        s.save('token', rgb * m[..., None], np.maximum(m, shadow(m, 0, 4, 5, .8) * (1 - m)))
        def frame(m, w, groove, name, seed, extra=None):
            d = edt(m > .5); ring = m * (d < w); H = bevel(m, w * .5) * (d < w); H = H * (1 - ((d > w * .62) & (d < w * .62 + groove))) ; 
            if extra is not None: H = np.maximum(H, extra)
            a = np.clip(blur(ring.astype(float), .5) * 1.6 - .3, 0, 1); a = a if extra is None else np.maximum(a, (extra > .4) * 1.0); rgb = s.stone(H, seed, rough=.45, ao=(1.5, 4, 8)); fld = np.clip(m - a, 0, 1); inner = np.exp(-np.clip(d - w, 0, 99) / 5) * fld * .8
            whole = np.maximum(m, a); s.save(name, rgb * a[..., None], np.maximum(a, np.maximum(inner, shadow(whole, 0, 4, 5, .8) * (1 - whole))))
        W, Hh = 248, 252; w = 74; cx = 124
        frame(poly(W, Hh, [(cx - w, 228), (cx - w, 92)] + [(cx - w * np.cos(t), 92 - 78 * np.sin(t)) for t in np.linspace(0, np.pi, 50)] + [(cx + w, 92), (cx + w, 228), (cx + w + 7, 228), (cx + w + 7, 240), (cx - w - 7, 240), (cx - w - 7, 228)]), 15, 3, 'badge', 41)
        W, Hh = 512, 640; yy, xx = np.mgrid[0:Hh, 0:W].astype(float); cx, cy = 256, 284; r = np.hypot(xx - cx, yy - cy); m = np.clip(196 - r, 0, 1)
        pole = ((np.abs(xx - cx) < 15 - (yy - 480) * .02) & (yy > 470) & (yy < 634)).astype(float); H = bevel(pole, 13)
        for y0, w, h in ((474, 46, 20), (500, 30, 12), (606, 40, 12)): H = np.maximum(H, bevel(((np.abs(xx - cx) < w) & (yy > y0) & (yy < y0 + h)).astype(float), 6) * 1.6)
        im, d = canvas(W, Hh, 2); [s.sign(d, (cx + np.cos(a) * 174) * 2, (cy + np.sin(a) * 174) * 2, 11 * 2) for a in np.arange(24) / 24 * 2 * np.pi]; H = H + blur(take(im, W, Hh), .8) * 3 * (r < 190)
        dd = 196 - r; ringH = np.where((dd > 0) & (dd < 40), np.minimum(bevel((r < 196).astype(float), 7), 7) * (((dd < 9) | (dd > 33)) * .6 + .4), 0); H = np.maximum(ringH + (H if True else 0) * (dd > 0), H * (dd <= 0)); a = np.clip(m * np.clip(r - 155, 0, 1) + (H > .5) * (dd <= 0), 0, 1); rgb = s.stone(H, 43, rough=.45, ao=(2, 5, 10)); whole = np.maximum(m, a); inner = np.exp(-np.clip(155 - r, 0, 99) / 9) * np.clip(m - a, 0, 1) * .85
        s.save('standard', rgb * a[..., None], np.maximum(a, np.maximum(inner, shadow(whole, 0, 6, 8, .8) * (1 - whole))))

    def agora(s):
        """Agora's own Quiet Stone sheets, with this place's stone, slate and gem."""
        from scipy.ndimage import binary_opening, binary_dilation
        sheet = s.c.get('sheet', 'stone'); dot = np.array([.3, .59, .11])
        for part in ('frames', 'button', 'primary', 'pick', 'stone'):
            F = np.asarray(Image.open(AGORA / f'{sheet}-{part}.webp').convert('RGBA'), float); c = F[..., :3]; L = c @ dot; sat = c[..., 0] - c[..., 2]; red = c[..., 0] - c[..., 1]
            if part == 'stone': s.save('ui-stone', s.slate(*L.shape), np.ones(L.shape), 90); continue
            if part == 'frames' and sheet == 'scriptorium': c, F = s.owls(c, F); L = c @ dot; sat = c[..., 0] - c[..., 2]; red = c[..., 0] - c[..., 1]
            flat = (L < (96 if sheet == 'stone' else 66)) & (sat < (12 if sheet == 'stone' else 62)) & (red < 45) & (F[..., 3] > 200); core = binary_opening(flat, iterations=5); f = blur((binary_dilation(core, iterations=9) & ((L < (112 if sheet == 'stone' else 78)) | core)).astype(float), .8)
            main = np.zeros(L.shape, bool)
            if part == 'primary': main[:] = True
            if part == 'frames': main[890:1160, 1515:2060] = True                                                           # the button that starts the fight
            rgb = s.dye(c * np.asarray(s.c['stone'])); rgb = rgb * .35 + c * .65 if part == 'primary' and 'ramp' in s.c else rgb; mean = L[core].mean() if core.any() else 50; grain = np.clip(1 + (L / mean - 1) * s.c.get('vein', 1) * .8, .3, 2.4)[..., None]
            field = np.asarray(s.c['slate'], float) * grain; press = np.asarray(s.c.get('press', s.c['slate']), float) * grain; v = over(rgb, np.where(main[..., None], press, field), f)
            if sheet == 'stone':
                warm = np.clip((sat - 34) / 14, 0, 1) * np.clip((190 - L) / 40, 0, 1); gem = np.where(main & (f < .5) & (part == 'primary'), 0, warm)
                lit = main & binary_dilation(core, iterations=16) & (warm > .1); gem = gem * ~lit; v = over(v, L[..., None] / 105 * np.asarray(s.c['gem']) + np.clip(L - 150, 0, 99)[..., None] * .9, blur(gem, .8) * .9)
                v = np.where(lit[..., None], c * .55 + L[..., None] / 105 * np.asarray(s.c['glow']) * .45, v)               # the amber round its field stays amber
            s.save('ui-' + part, v, F[..., 3] / 255, 90)

    def owls(s, c, F):
        """Agora's manuscript frames have snails at the ends. Here Agora's stone owls sit there instead, gilded."""
        O = np.asarray(Image.open(AGORA / 'stone-frames.webp').convert('RGBA'), float); r = np.array([(0, 36, 20, 9), (60, 74, 46, 18), (110, 128, 86, 34), (160, 186, 138, 62), (205, 226, 188, 108), (255, 250, 232, 184)], float); L = O[..., :3] @ [.3, .59, .11]
        gold = np.stack([np.interp(L, r[:, 0], r[:, i]) for i in (1, 2, 3)], -1); m = np.zeros(L.shape)
        m[0:200, 520:786] = 1; m[0:200, 1597:1860] = 1; m[930:1170, 1500:1636] = 1; m[930:1170, 1938:2070] = 1; m = np.clip(blur(m, 2), 0, 1); a, b = F[..., 3:] * (1 - m[..., None]), O[..., 3:] * m[..., None]; A = a + b
        return (c * a + gold * b) / np.maximum(A, 1), np.dstack([c, A[..., 0]])

    def die(s):
        N = 96; m = np.zeros((N, N)); im, d = canvas(N, N); d.rounded_rectangle((3 * 4, 3 * 4, (N - 3) * 4, (N - 3) * 4), 15 * 4, fill=255); m = take(im, N, N); H = bevel(m, 11)
        s.save('die', s.stone(H, 31, rough=.7, ao=(2, 6), base=.72) * np.array([1.03, 1, .95]), m)

if __name__ == '__main__':
    for n in sys.argv[1:] or [*PLACES, *THEMES]:
        theme, _, place = n.partition('/') if n.split('/')[0] in THEMES else (None, '', n)
        for p in [place] if place else PLACES: Place(p, theme).all(); print(theme or 'slate', p, flush=True)
