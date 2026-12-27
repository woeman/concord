#!/usr/bin/env python3
"""Makes the pictures Concord's shared look needs, from the frames Vassalia already has. No new painting.

  python3 look/build/sheets.py [place ...]        needs Pillow and numpy, and woeman/Anatolia cloned beside this repo

For each place it writes look/<place>/:
  <piece>.webp      only where the place has colours of its own: Vassalia's piece with its glaze and metal recoloured
  ui-frames.webp    the same pieces laid out the way Agora's interface sheet is (its tools/ui-styles/pack.py has the layout)
  ui-button.webp  ui-primary.webp  ui-stone.webp  ui-pick.webp     the other four pictures an Agora style is made of
"""
import os, pathlib, sys
import numpy as np
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parents[1]
ROOT = HERE.parent
VASSALIA = pathlib.Path(os.environ.get('ANATOLIA', ROOT.parent / 'Anatolia')) / 'assets/ui'
KEEP = {('babylon', 'w-statue'), ('qurna', 'w-statue')} # drawn for Concord by the maps of those places, so never made again from Vassalia's
WALLS = {'w-top', 'w-ledge', 'w-wall', 'w-spl', 'w-spr', 'w-statue'}

# ---------------------------------------------------------------- colour, in OKLCH so that light and shade survive
def lch(rgb):
    c = rgb / 255
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    m = np.cbrt(c @ np.array([[.4122214708, .2119034982, .0883024619], [.5363325363, .6806995451, .2817188376], [.0514459929, .1073969566, .6299787005]]))
    o = m @ np.array([[.2104542553, 1.9779984951, .0259040371], [.793617785, -2.428592205, .7827717662], [-.0040720468, .4505937099, -.808675766]])
    return o[..., 0], np.hypot(o[..., 1], o[..., 2]), np.degrees(np.arctan2(o[..., 2], o[..., 1])) % 360

def rgb(L, C, H):
    h = np.radians(H); o = np.stack([L, C * np.cos(h), C * np.sin(h)], -1)
    m = (o @ np.array([[1, 1, 1], [.3963377774, -.1055613458, -.0894841775], [.2158037573, -.0638541728, -1.291485548]])) ** 3
    c = np.clip(m @ np.array([[4.0767416621, -1.2684380046, -.0041960863], [-3.3077115913, 2.6097574011, -.7034186147], [.2309699292, -.3413193965, 1.707614701]]), 0, 1)
    return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055) * 255

def near(H, a, b, soft=12):
    """1 inside the hues a to b, easing to 0 over `soft` degrees either side"""
    mid, half = (a + b) / 2, (b - a) / 2
    d = np.abs((H - mid + 180) % 360 - 180) - half
    return np.clip(1 - d / soft, 0, 1)

def turn(im, *rules):
    """rules: (from hue, to hue, new hue, colour x, light x). A new hue of None keeps the old one."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32); L, C, H = lch(a[..., :3])
    new, keep = np.zeros_like(a[..., :3]), np.ones_like(L)
    for lo, hi, hue, much, light in rules:
        w = near(H, lo, hi) * np.clip((C - .012) / .02, 0, 1) * keep
        new += w[..., None] * rgb(np.clip(L * light, 0, 1), C * much, H if hue is None else np.full_like(H, hue)); keep = keep - w
    a[..., :3] = new + keep[..., None] * a[..., :3]
    return Image.fromarray(a.clip(0, 255).round().astype('uint8'), 'RGBA')

BLUE, GOLD, TEAL, RED, AMBER = (235, 285), (70, 105), (165, 215), (352, 392), (40, 78)

def hasankeyf(name, im):
    """cold highland: grey stone, pewter, and meltwater where the red was"""
    if name == 'w-end': return turn(im, (*RED, 222, .5, .86), (*BLUE, 235, .4, .8), (*GOLD, 85, .22, 1.02), (*TEAL, 210, .7, 1))
    a = turn(im, (*RED, 240, .2, 1.02), (*BLUE, 240, .35, .9), (*GOLD, 85, .24, 1.0), (*TEAL, 208, .75, .95))
    if name in WALLS: # white tile to wet grey stone
        b = np.asarray(a).astype(np.float32); L, C, H = lch(b[..., :3]); w = np.clip((L - .6) / .2, 0, 1) * np.clip((.05 - C) / .02, 0, 1)
        b[..., :3] = b[..., :3] * (1 - w[..., None]) + rgb(L * .72, np.full_like(L, .013), np.full_like(L, 235)) * w[..., None]; a = Image.fromarray(b.round().astype('uint8'), 'RGBA')
    return a

def babylon(name, im):
    """lapis on the crown of the wall, baked brick below it, palm green for the thing to press"""
    if name == 'w-end': return turn(im, (*AMBER, 142, .72, .74), (*TEAL, 262, 1.3, .8))
    im = turn(im, (*TEAL, 145, .9, .95))
    if name not in WALLS: return im
    brick = turn(im, (*BLUE, 45, .5, 1.12)); h = im.height
    if name in ('w-wall',): return brick
    # the lapis keeps to the battlements; a hard joint on the gold rail
    cut = {'w-ledge': (.52, 1), 'w-top': (0, .5)}.get(name)
    if not cut: return im
    out = im.copy(); box = (0, round(h * cut[0]), im.width, round(h * cut[1])); out.paste(brick.crop(box), box[:2]); return out

def qurna(name, im):
    """the marshes: reed green, silver, and still water"""
    if name == 'w-end': return turn(im, (*AMBER, 205, .5, .84), (*BLUE, 135, .45, 1.05), (*GOLD, 100, .3, 1.02))
    return turn(im, (*BLUE, 138, .42, 1.06), (*GOLD, 105, .32, 1.03), (*TEAL, 205, .55, 1.1))

def susa(name, im):
    return turn(im, (*RED, 62, .95, 1.12)) if name == 'w-end' else None

PLACES = { # where Vassalia's pieces are, and what this place does to them
    'ur': (VASSALIA / 'irq', None), 'hasankeyf': (VASSALIA / 'tur', hasankeyf), 'hegra': (ROOT / 'maps/saudi/ui', None),
    'susa': (ROOT / 'maps/iran/ui', susa), 'babylon': (VASSALIA / 'irq', babylon), 'qurna': (VASSALIA / 'irq', qurna),
}

# ---------------------------------------------------------------- Agora's sheets
SHEET, K = (1585, 992), 1.5

def nine(im, size, cut, scale=1., hollow=False):
    """nine-slice: corners of `cut` (x, y) source pixels drawn at `scale`, edges and middle stretched"""
    W, H = size; cx, cy = cut; w, h = im.size; dx, dy = min(round(cx * scale), W // 2), min(round(cy * scale), H // 2)
    out = Image.new('RGBA', size)
    xs, ys = [(0, cx, 0, dx), (cx, w - cx, dx, W - dx), (w - cx, w, W - dx, W)], [(0, cy, 0, dy), (cy, h - cy, dy, H - dy), (h - cy, h, H - dy, H)]
    for i, (a, b, c, d) in enumerate(xs):
        for j, (e, f, g, k) in enumerate(ys):
            if d > c and k > g and not (hollow and i == j == 1): out.paste(im.crop((a, e, b, f)).resize((d - c, k - g), Image.LANCZOS), (c, g))
    return out

def agora(place, piece, out):
    tile, end, plaque, ring, panel, cloth, crest = (piece(n) for n in ('w-tile', 'w-end', 'plaque', 'ring', 'panel', 'cloth', 'crest'))
    sheet = Image.new('RGBA', tuple(round(v * K) for v in SHEET))
    def put(im, box): sheet.alpha_composite(im, (round(box[0] * K), round(box[1] * K)))
    def fit(box): return round((box[2] - box[0]) * K), round((box[3] - box[1]) * K)
    # the crown: a name plate under the place's crest, and four small plates in a row
    c = crest.crop(crest.getbbox())
    for x0, w, flip in ((372, 250, 0), (963, 250, 0)): put(c.resize((round(w * K), round(w * K * c.height / c.width)), Image.LANCZOS), (x0, 16))
    put(nine(plaque, (round(330 * K), 90), (70, 50), .86), (627.5, 1))
    for box in ((527, 64, 715, 109), (757, 64, 829, 109), (876, 64, 1005, 109), (1022, 63, 1155, 110)): put(nine(tile, fit(box), (44, 40), .72), box)
    for box in ((179, 668, 349, 764), (354, 667, 591, 763), (594, 667, 812, 763), (815, 667, 1016, 763)): # gold, roll, xp, lock
        box = (box[0] + 2, box[1] + 9, box[2] - 2, box[3] - 5); put(nine(tile, fit(box), (44, 42), 1.1), box)
    end = end.crop(end.getbbox()); put(end.resize(fit((1028, 654, 1352, 764)), Image.LANCZOS), (1028, 654))
    put(nine(tile, fit((1213, 516, 1393, 558)), (44, 40), .7), (1213, 516))
    # a socket for a creature on the bench
    r = fit((462, 601, 529, 665)); well = cloth.crop((0, 0, 100, 100)).resize(r, Image.LANCZOS); disc = Image.new('L', (r[0] * 4, r[1] * 4)); from_ = r[0] * .4, r[1] * .4
    from PIL import ImageDraw
    ImageDraw.Draw(disc).ellipse((from_[0], from_[1], r[0] * 4 - from_[0], r[1] * 4 - from_[1]), fill=255); well.putalpha(disc.resize(r, Image.LANCZOS)); put(well, (462, 601)); put(ring.resize(r, Image.LANCZOS), (462, 601))
    # the setting of a creature in the shop: a jewelled frame, open in the middle, over a name plate
    x0, y0, x1, y1 = 423, 773, 667, 987; put(nine(panel, fit((x0, y0, x1, y0 + 162)), (84, 84), .62, hollow=True), (x0, y0))
    put(nine(tile, fit((x0 + 2, y0 + 136, x1 - 2, y0 + 188)), (44, 40), .9), (x0 + 2, y0 + 136))
    sheet.save(out / 'ui-frames.webp', quality=88, method=6)
    nine(tile, (1100, 367), (44, 42), 2.0).save(out / 'ui-button.webp', quality=86, method=6)
    # the main button: the same outline, filled with the colour of the place's own "End turn"
    w, h = end.size; fill = end.crop((round(w * .2), round(h * .22), round(w * .8), round(h * .76))).resize((1100, 367), Image.LANCZOS)
    rim = nine(piece('w-rim'), (1100, 367), (66, 50), 1.7); base = nine(tile, (1100, 367), (44, 42), 2.0)
    a = np.asarray(base).astype(np.float32); L, C, _ = lch(a[..., :3]); inside = Image.fromarray(((L < .32) * (a[..., 3] > 250) * 255).astype('uint8')); base.paste(fill, (0, 0), inside)
    base.save(out / 'ui-primary.webp', quality=86, method=6)
    # the cloth behind panels, dimmed and repeated without a seam
    t = cloth.convert('RGB').resize((256, 341), Image.LANCZOS).resize((256, 256), Image.LANCZOS); stone = Image.new('RGB', (512, 512))
    for x in (0, 256):
        for y in (0, 256): stone.paste(t, (x, y))
    stone.save(out / 'ui-stone.webp', quality=82, method=6)
    pick = stone.resize((480, 480)).crop((0, 0, 480, 240)).convert('RGBA'); pick.alpha_composite(sheet.crop((round(346 * K), 0, round(1239 * K), 183)).resize((460, 63), Image.LANCZOS), (10, 30)); pick.alpha_composite(end.resize((220, 68), Image.LANCZOS), (130, 140))
    pick.convert('RGB').save(out / 'ui-pick.webp', quality=82, method=6)

for name in sys.argv[1:] or PLACES:
    src, dress = PLACES[name]; out = HERE / name; out.mkdir(exist_ok=True); made = {}
    if dress:
        for f in sorted(src.glob('*.webp')):
            if (name, f.stem) in KEEP: continue
            im = dress(f.stem, Image.open(f).convert('RGBA'))
            if im: made[f.stem] = im; im.save(out / f.name, quality=90, method=6)
    agora(name, lambda n: made.get(n) or Image.open(src / f'{n}.webp').convert('RGBA'), out)
    print(name, sum(f.stat().st_size for f in out.glob('*.webp')) // 1024, 'KB')
