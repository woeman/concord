"""Cards and spell icons for the headwaters creatures. Each figure is lifted off its own concept drawing (the one its 3D figure was
made from) and stood in high country at dusk, painted here from noise. Nothing is generated or bought.
    python3 origins/forge/cards.py FOLDER_WITH_CONCEPTS [id ...]        FOLDER/<id>/concept.png"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '../art'); SRC = sys.argv[1]
def blur(a, s): return nd.gaussian_filter(a, (s, s, 0) if a.ndim == 3 else s)
def step(a, lo, hi): t = np.clip((a - lo) / (hi - lo), 0, 1); return t * t * (3 - 2 * t)
def save(a, name, size): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name), quality=88)
def noise(n, scale, seed, fall=.55, octaves=6):
    q = np.random.default_rng(seed); o = np.zeros((n, n), np.float32)
    for k in range(octaves):
        m = min(scale * 2 ** k, n // 4); o += np.asarray(Image.fromarray(q.standard_normal((m + 3, m + 3)).astype(np.float32)).resize((n, n), Image.BICUBIC)) * fall ** k
    return (o - o.min()) / (o.max() - o.min())

# solid: an outline, in the drawing's own pixels, of pale skin that would pass for studio grey.  box: what the card shows, as x, y and width of the drawing.  rim: the light at the edge.  icon: the box for the spell's icon, and its light
LOOK = {
    'karakoncolos': dict(box=(.17, .015, .66), sky=((.30, .36, .47), (.60, .66, .76)), rim=(.45, .62, .95), snow=900, icon=(.40, .03, .34), light=(.42, .62, 1.), at=(.52, .42)),
    'twineagle': dict(box=(.06, .06, .80), sky=((.24, .26, .36), (.80, .60, .44)), rim=(1., .72, .42), snow=120, icon=(.10, .075, .50), light=(1., .70, .30), at=(.5, .45)),
    'vishap': dict(solid=((306, 490), (305, 540), (299, 560), (290, 580), (280, 600), (267, 630), (256, 660), (247, 690), (241, 720), (236, 750), (234, 780), (236, 810), (241, 840), (252, 870), (400, 900), (420, 620), (450, 480), (420, 400), (345, 440)), box=(.06, .05, .70), sky=((.10, .26, .32), (.42, .70, .70)), rim=(.40, .95, .95), snow=160, icon=(.10, .055, .44), light=(.20, .88, 1.), at=(.45, .5)),
    'tepegoz': dict(box=(.17, .02, .62), sky=((.30, .24, .22), (.84, .58, .36)), rim=(1., .66, .34), snow=60, icon=(.47, .035, .20), light=(1., .42, .14), at=(.55, .42)),
    'ullikummi': dict(box=(.14, .02, .66), sky=((.22, .26, .32), (.58, .66, .72)), rim=(.55, .78, .95), snow=420, icon=(.24, .015, .48), light=(.45, .85, 1.), at=(.5, .4)),
}
def lift(cid):      # off the studio grey, which is smooth and nearly colourless: fit it from the border inwards, then keep what differs
    im = np.asarray(Image.open(f'{SRC}/{cid}/concept.png').convert('RGB').resize((1536, 1536), Image.LANCZOS), np.float32) / 255; n = len(im)
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n - .5; base = [np.ones_like(x), x, y, x * x, y * y, x * y]; edge = np.zeros((n, n), bool); w = int(n * .05); edge[:w] = edge[:, :w] = edge[:, -w:] = True
    A = np.stack([b[edge] for b in base], 1); back = np.stack([sum(c * b for c, b in zip(np.linalg.lstsq(A, im[..., k][edge], rcond=None)[0], base)) for k in range(3)], -1)
    d = np.sqrt(((im - back) ** 2).sum(-1)) + 1.6 * np.abs((im - im.mean(-1, keepdims=True)) - (back - back.mean(-1, keepdims=True))).max(-1)
    paper = np.asarray(nd.median_filter(d, 5)); lab, k = nd.label(paper < .095); size = nd.sum(np.ones_like(lab), lab, np.arange(k + 1)); size[0] = 0; out = np.zeros(k + 1, bool)
    out[np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1], lab[-1]]))] = True; out |= size > 1500; out[0] = False; bg = out[lab]
    if 'solid' in LOOK[cid]: m = Image.new('L', (n, n)); ImageDraw.Draw(m).polygon([(px * n / 1024, py * n / 1024) for px, py in LOOK[cid]['solid']], fill=255); solid = np.asarray(m) > 0; bg = bg & ~solid; d = np.where(nd.binary_erosion(solid, iterations=3), 1., np.where(solid, np.maximum(d, .27), d))
    near = nd.binary_dilation(bg, iterations=6)
    a = np.where(bg, 0, np.where(near, step(d, .08, .34), 1.)).astype(np.float32); keep, k = nd.label(a > .5); big = 1 + np.argmax(nd.sum(a > .5, keep, np.arange(1, k + 1))); a *= nd.binary_dilation(keep == big, iterations=6)
    a = blur(a, .9); fig = np.clip((im - back * (1 - a[..., None])) / np.maximum(a[..., None], .15), 0, 1); fig = np.where((a < .97)[..., None], np.minimum(fig, im * .9), fig)
    return fig, a
def crop(im, box, n):
    s = im.shape[0]; x, y, w = box; q = Image.fromarray((np.clip(im, 0, 1) * 255).astype('uint8')); return np.asarray(q.transform((n, n), Image.EXTENT, (x * s, y * s, (x + w) * s, (y + w) * s), Image.BICUBIC), np.float32) / 255
def country(n, sky, seed):      # three ridges, each fainter with distance, snow on what faces the light, mist between
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n; hi, lo = np.array(sky[0], np.float32), np.array(sky[1], np.float32); cl = noise(n, 3, seed)
    a = hi + (lo - hi) * step(y, .0, .62)[..., None] + (blur(np.roll(cl, 9, 1), 3) - .5)[..., None] * .22 * lo
    for k, (top, rough, dark) in enumerate(((.40, .30, .62), (.56, .24, .42), (.74, .18, .22))):
        r = np.random.default_rng(seed * 7 + k); line = np.zeros(n)
        for o in range(7): m = 2 ** (o + 1) + 2; line += np.interp(np.linspace(0, m - 1, n), np.arange(m), r.uniform(-1, 1, m)) * .52 ** o
        line = top - rough * .5 * line / np.abs(line).max(); rock = noise(n, 5, seed * 3 + k, .72, 8); gx = np.gradient(blur(rock, 1.2), axis=1) * n; lit = step(gx, -1.5, 3.5)
        depth = y - line[None]; body = (lo * dark * .62 + hi * dark * .28) * (.55 + .75 * lit)[..., None]; snow = step(rock - depth * (2.6 - .4 * k) + .18, .42, .60) * (.35 + .65 * lit)
        body = body + (snow * (1.05 - .25 * k))[..., None] * (lo * .75 + .12) * dark * 1.5; body = body + (step(depth, .02, .30) * (.55 - .12 * k))[..., None] * (lo * .8 - body)
        m = step(depth, 0, .004)[..., None]; a = a * (1 - m) + body * m
    return a
N = 1024
for k, cid in enumerate(LOOK):
    if sys.argv[2:] and cid not in sys.argv[2:]: continue
    L = LOOK[cid]; fig, al = lift(cid); f, a = crop(fig, L['box'], N), crop(np.repeat(al[..., None], 3, -1), L['box'], N)[..., 0]; y, x = np.mgrid[0:N, 0:N].astype(np.float32) / N; rim = np.array(L['rim'], np.float32)
    back = blur(country(N, L['sky'], 11 + k), 4.5) * .78; glow = np.exp(-(((x - .5) / .42) ** 2 + ((y - .36) / .40) ** 2))[..., None]; back = back + glow * rim * .16
    s = np.gradient(blur(a, 10), axis=1); s /= np.abs(s).max(); edge = np.clip(a - blur(a, 8), 0, 1) * 1.8
    f = f ** 1.18 * (1.04 - .50 * step(y, .55, 1.04))[..., None] * (1.06 - .30 * step(x, .45, 1.))[..., None]
    f = f * (.82 + .30 * rim / rim.max()) + (edge * np.clip(-s * 3, 0, 1))[..., None] * rim * .75 + (edge * np.clip(s * 3, 0, 1))[..., None] * np.array((.55, .60, .70)) * .45
    card = back * (1 - .40 * blur(a, 30)[..., None]) * (1 - a[..., None]) + f * a[..., None]
    mist = step(noise(N, 3, 91 + k) * .6 + y * .75, .82, 1.30)[..., None]; card = card * (1 - .55 * mist) + np.array(L['sky'][1]) * .62 * .55 * mist
    r = np.random.default_rng(5 + k); flakes = np.zeros((N, N), np.float32)
    for _ in range(L['snow']): flakes[r.integers(N), r.integers(N)] += r.uniform(6, 40)
    card += (blur(flakes, 1.5) + 1.8 * blur(np.roll(flakes, 311, 1), 3))[..., None] * .30
    card *= (1 - .48 * step(np.hypot((x - .5) * 1.05, y - .46), .40, .78))[..., None]; save(card, cid + '-1.jpg', 512)
    q = np.concatenate([fig ** 1.1, al[..., None]], -1); yy, xx = np.where(al > .1); c0, c1, w = (xx.min() + xx.max()) // 2, (yy.min() + yy.max()) // 2, int(max(np.ptp(xx), np.ptp(yy)) * .53); Image.fromarray((np.clip(q, 0, 1) * 255).astype('uint8')).transform((384, 384), Image.EXTENT, (c0 - w, c1 - w, c0 + w, c1 + w), Image.BICUBIC).save(os.path.join(OUT, cid + '.webp'), quality=84)     # stands in on the board until the figure loads
    # the icon: the same head up close, lit by its own spell
    M = 512; f, a = crop(fig, L['icon'], M), crop(np.repeat(al[..., None], 3, -1), L['icon'], M)[..., 0]; y, x = np.mgrid[0:M, 0:M].astype(np.float32) / M; li = np.array(L['light'], np.float32); cx, cy = L['at']
    c = noise(M, 3, 5 + k); c = nd.map_coordinates(c, [np.clip((y + .2 * (noise(M, 3, 50 + k) - .5)) * M, 0, M - 1), np.clip((x + .2 * (noise(M, 3, 70 + k) - .5)) * M, 0, M - 1)], order=1); d = np.hypot(x - cx, y - cy)
    ic = (c ** 2.0 * (.18 + 1.25 * np.exp(-(d / .44) ** 2.2)))[..., None] * li + li * .03; g = np.clip((f - .06) * 1.35, 0, 1) ** 1.2; lum = g.mean(-1, keepdims=True); g = (g * .62 + lum * li * .62) * (1.12 - .55 * step(d, .22, .62))[..., None]
    e = np.clip(a - blur(a, 8), 0, 1)[..., None]; g = g + e * (li * .9 + .25) * 1.9; ic = ic * (1 - a[..., None]) + g * a[..., None]; ic += np.exp(-(d / .30) ** 2)[..., None] * li * .10
    for _ in range(40): u, q = r.uniform(0, 6.28), r.uniform(.16, .48); w = r.uniform(.002, .0055); ic += np.exp(-((x - .5 - q * np.cos(u)) ** 2 + (y - .5 - q * np.sin(u)) ** 2) / w ** 2)[..., None] * (li * .7 + .3) * r.uniform(.4, 1.)
    ic *= step(np.minimum(np.minimum(x, 1 - x), np.minimum(y, 1 - y)), 0, .05)[..., None]; save(ic, cid + '-spell.webp', 256)
