#!/usr/bin/env python3
"""Draft layouts for the five maps still to build: real coasts, lands drawn by nearness to real places, and a picture of each.

    pip install shapely numpy pillow scipy;  npm pack world-atlas@2     (Natural Earth, public domain, as TopoJSON)
    python3 layout.py countries-10m.json <folder for pictures> [tur yem jor syr isr]

It checks what the game needs: at most 254 lands, every land in one piece and not tiny, and all of them joined by land.
Edges between lands are ours. They are not today's districts, and nothing here is meant as a border.
"""
import base64, json, math, os, sys
import numpy as np, shapely
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
here = os.path.dirname(os.path.abspath(__file__)); A = json.load(open(sys.argv[1])); out = sys.argv[2]; L = json.load(open(here + '/layouts.json')); os.makedirs(out, exist_ok=True)
s, t = A['transform']['scale'], A['transform']['translate']; arcs = [np.cumsum(np.array(a), 0) * s + t for a in A['arcs']]
def ring(ids):
    p = []
    for i in ids: a = (arcs[i] if i >= 0 else arcs[~i][::-1]).tolist(); p += a if not p else a[1:]
    return p
NEAR = ['N. Cyprus', 'Saudi Arabia'] + 'Turkey Greece Bulgaria Syria Lebanon Israel Palestine Jordan Iraq Iran Egypt Georgia Armenia Yemen Oman Eritrea Djibouti Ethiopia Somalia Somaliland Russia Cyprus'.split()
def shape(g): return unary_union([Polygon(o, [h for h in map(ring, p[1:]) if len(h) > 3]).buffer(0) for p in (g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]) if len(o := ring(p[0])) > 3])
FONT = next((f for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf') if os.path.exists(f)), None)
font = lambda z: ImageFont.truetype(FONT, z) if FONT else ImageFont.load_default(z)
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

def layout(id):
    C = L[id]; KM = C['km']; kx, ky = 111.32 * math.cos(math.radians((C['south'] + C['north']) / 2)) / KM, 110.9 / KM; W, H = round((C['east'] - C['west']) * kx), round((C['north'] - C['south']) * ky)
    at = lambda lon, lat: ((lon - C['west']) * kx, (C['north'] - lat) * ky); Y, X = np.mgrid[0:H, 0:W] + .5; lon, lat = C['west'] + X / kx, C['north'] - Y / ky
    view = box(C['west'] - .5, C['south'] - .5, C['east'] + .5, C['north'] + .5); geo = {g['properties']['name']: g for g in A['objects']['countries']['geometries'] if g['properties']['name'] in NEAR}
    every = {n: q for n, g in geo.items() if not (q := shape(g).intersection(view)).is_empty}; inside = lambda g: (shapely.prepare(g), shapely.contains_xy(g, lon, lat))[1]
    home = unary_union([every[n] for n in C['land']] + ([Polygon(C['extra'])] if 'extra' in C else [])).buffer(.004); x0, x1, y0, y1 = C['clip']
    dry = inside(unary_union(list(every.values())).buffer(.004)); mine = inside(home) & (lon > x0) & (lon < x1) & (lat > y0) & (lat < y1)
    lake = np.zeros((H, W), bool)
    for _, p in C.get('lakes', []): lake |= inside(Polygon(p).buffer(0))
    dry &= ~lake; mine &= dry; names = list(C['places']); rng = np.random.default_rng(11)
    no = [np.array(Image.fromarray(rng.random((H // 10 + 2, W // 10 + 2)).astype('f4')).resize((W, H), Image.BICUBIC)) - .5 for _ in range(2)]; pts = np.array([at(*C['places'][n][:2]) for n in names]); G = np.where(dry, -1, 0)
    # even out the sizes: a few rounds that give small lands a little more reach
    wt = np.zeros(len(names)); goal = mine.sum() / len(names)
    for _ in range(24):
        D = np.stack([(X + no[0] * 6 - x) ** 2 + (Y + no[1] * 6 - y) ** 2 - w for (x, y), w in zip(pts, wt)]); q = np.where(mine, D.argmin(0) + 1, 0); size = np.bincount(q.ravel(), minlength=len(names) + 1)[1:]; wt += np.clip((goal * .8 - size) / goal, -.6, .8) * goal * .06
    G[q > 0] = q[q > 0]
    for v in range(1, len(names) + 1): # one piece each: scraps go to a neighbour
        lab, n = nd.label(G == v)
        if n > 1:
            keep = 1 + np.argmax(nd.sum(G == v, lab, range(1, n + 1)))
            for k in range(1, n + 1):
                if k == keep: continue
                m = lab == k; r = G[nd.binary_dilation(m) & ~m]; r = r[(r > 0) & (r != v)]; G[m] = np.bincount(r).argmax() if len(r) else -1
    adj = {i: set() for i in range(1, len(names) + 1)}
    for P, Q in ((G[:, :-1], G[:, 1:]), (G[:-1], G[1:])):
        for a, b in {(int(a), int(b)) for a, b in zip(P[(P != Q) & (P > 0) & (Q > 0)], Q[(P != Q) & (P > 0) & (Q > 0)])}: adj[a].add(b); adj[b].add(a)
    seen, todo = {1}, [1]
    for a in todo: todo += [b for b in adj[a] if b not in seen]; seen |= adj[a]
    size = np.bincount(G[G > 0].ravel(), minlength=len(names) + 1)[1:]; flat = G.ravel(); cuts = np.flatnonzero(np.diff(flat)) + 1; runs = sum(-(-int(n) // 255) for n in np.diff(np.r_[0, cuts, len(flat)])) * 2
    ok = len(seen) == len(names) and size.min() >= 60; print(f"{id}: {W} by {H} cells, {len(names)} lands, smallest {names[size.argmin()]} {size.min()}, largest {names[size.argmax()]} {size.max()}, grid {runs * 4 / 3 / 1000:.1f} KB, {'all joined' if len(seen) == len(names) else 'NOT JOINED: ' + ', '.join(names[i - 1] for i in adj if i not in seen)}{'' if ok else '  <-- FIX'}")
    json.dump({'W': W, 'H': H, 'names': names, 'size': size.tolist(), 'adj': {names[a - 1]: [names[b - 1] for b in sorted(v)] for a, v in adj.items()}}, open(f'{out}/{C["file"]}.json', 'w'), ensure_ascii=False)

    if os.environ.get('BOARD'): # the board itself, for iran/build/make.mjs, when a draft is ready to be built
        prov = []
        for i, n in enumerate(names):
            if n in C.get('town', {}): x, y = map(int, at(*C['town'][n]))
            else: D = nd.distance_transform_edt(np.pad(G == i + 1, 1))[1:-1, 1:-1]; yy, xx = np.nonzero(D >= D.max() * .72); k = np.argmin((xx + .5 - pts[i][0]) ** 2 + (yy + .5 - pts[i][1]) ** 2); x, y = int(xx[k]), int(yy[k])
            prov.append({'n': n, 'lx': x, 'ly': y, 'cells': int(size[i]), 'adj': sorted(b - 1 for b in adj[i + 1])})
        rl, i = bytearray(), 0
        while i < len(flat):
            j = i
            while j < len(flat) and flat[j] == flat[i] and j - i < 255: j += 1
            rl += bytes([255 if flat[i] < 0 else int(flat[i]), j - i]); i = j
        json.dump({'W': W, 'H': H, 'g': base64.b64encode(bytes(rl)).decode(), 'provinces': prov, 'scale': [C['west'], C['north'], kx, ky]}, open(os.environ['BOARD'], 'w'), ensure_ascii=False)
    # the picture
    z = 1500 / max(W, H); w, h = round(W * z), round(H * z); up = lambda a, m=Image.NEAREST: np.array(Image.fromarray(a).resize((w, h), m)); big = lambda m: nd.gaussian_filter(up(m.astype('f4'), Image.BILINEAR), z * .45) > .5
    who = np.zeros((h, w), int); best = np.full((h, w), .5 / 4, 'f4')
    for v in range(1, len(names) + 1): q = nd.gaussian_filter(up((G == v).astype('f4'), Image.BILINEAR), z * .5); m = q > best; who[m] = v; best[m] = q[m]
    ground = big(G != 0); who[~ground] = 0; play = who > 0; noise = sum(np.array(Image.fromarray(rng.random((h // k + 2, w // k + 2)).astype('f4')).resize((w, h), Image.BICUBIC)) * a for k, a in ((90, .5), (34, .3), (12, .2))) - .5; grain = rng.random((h, w)) - .5
    tone = np.array([[0, 0, 0]] + [rgb(C['tones'][C['places'][n][2]]) for n in names]); col = tone[who]; col = np.stack([nd.gaussian_filter(col[..., c] * play, z * 1.1) / np.maximum(nd.gaussian_filter(play.astype('f4'), z * 1.1), 1e-3) for c in range(3)], -1)
    rough = np.array([0] + [1.6 if C['places'][n][2] in ('high', 'cliff', 'gorge', 'rose', 'terrace', 'ridge', 'wood', 'tuff', 'chalk') else .45 for n in names])[who]; hill = nd.gaussian_filter(noise + sum(np.abs(np.array(Image.fromarray(rng.random((h // k + 2, w // k + 2)).astype('f4')).resize((w, h), Image.BICUBIC)) - .5) * a for k, a in ((44, 1.0), (20, .5))), 1.4); gy, gx = np.gradient(hill); shade = 1 + np.clip((gx + gy) * 16, -.3, .3) * nd.gaussian_filter(rough.astype('f4'), z)
    im = np.where(play[..., None], col * shade[..., None] * (1 + noise[..., None] * .16 + grain[..., None] * .05), 0); off = ground & ~play; im[off] = (np.array([176, 164, 142]) * (1 + noise[..., None] * .14 + grain[..., None] * .04))[off]
    deep = nd.distance_transform_edt(~ground) / z; k = np.exp(-deep / 5)[..., None]; sea = np.array([22, 62, 92]) * (1 - k) + np.array([104, 178, 178]) * k; ringy = (np.abs((deep / 2.2) % 1 - .5) < .06) & (deep < 7); sea = sea * (1 + noise[..., None] * .1) + ringy[..., None] * 22; im[~ground] = sea[~ground]
    edge = np.zeros((h, w), bool); edge[:, 1:] |= who[:, 1:] != who[:, :-1]; edge[1:] |= who[1:] != who[:-1]; edge = nd.gaussian_filter((edge & (play | off)).astype('f4'), 1.1); im = im * (1 - np.clip(edge * 1.9, 0, .8)[..., None]) + np.array([60, 38, 24]) * np.clip(edge * 1.9, 0, .8)[..., None]
    out_edge = nd.gaussian_filter((nd.binary_dilation(play, iterations=3) ^ play).astype('f4'), 1.2); im = im * (1 - out_edge[..., None] * .75) + np.array([44, 26, 18]) * out_edge[..., None] * .75
    S = 2; pic = Image.fromarray(np.clip(im, 0, 255).astype('u1')).resize((w * S, h * S), Image.LANCZOS); d = ImageDraw.Draw(pic); zz = z * S; pt = lambda a: tuple(v * zz for v in at(*a))
    def curve(p):
        p = [np.array(pt(a)) for a in p]; p = [p[0]] + p + [p[-1]]; o = []
        for i in range(1, len(p) - 2):
            for u in np.linspace(0, 1, 24): o.append(tuple(.5 * (2 * p[i] + (p[i + 1] - p[i - 1]) * u + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * u * u + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * u ** 3)))
        return o
    def words(x, y, s, f, fill, halo, wide=5):
        d.text((x, y), s, font=f, fill=fill, anchor='mm', stroke_width=wide, stroke_fill=halo)
    for n, p, *_ in C['rivers']: q = curve(p); d.line(q, fill='#173f57', width=13, joint='curve'); d.line(q, fill='#4fa3bb', width=8, joint='curve')
    for p in C['roads']:
        q = curve(p); acc = 0
        for a, b in zip(q, q[1:]):
            acc += math.dist(a, b)
            if acc > 21: acc = 0; d.ellipse([b[0] - 6.5, b[1] - 6.5, b[0] + 6.5, b[1] + 6.5], fill='#4a2413'); d.ellipse([b[0] - 4, b[1] - 4, b[0] + 4, b[1] + 4], fill='#fff0c4')
    f = font(33)
    spots = []
    for i, n in enumerate(names):
        M = np.pad(G == i + 1, 1); D = nd.distance_transform_edt(M)[1:-1, 1:-1]; yy, xx = np.nonzero(D >= D.max() * .6); k = np.argmin((xx + .5 - pts[i][0]) ** 2 + (yy + .5 - pts[i][1]) ** 2); x, y = (xx[k] + .5) * zz, (yy[k] + .5) * zz; key = n in C['key']; r = 17 if key else 9
        if key: st = [(x + (r * 1.5 if j % 2 == 0 else r * .62) * math.sin(j * math.pi / 5), y - (r * 1.5 if j % 2 == 0 else r * .62) * math.cos(j * math.pi / 5)) for j in range(10)]; d.polygon(st, fill='#ffd45e', outline='#4a2413', width=4)
        else: d.ellipse([x - r, y - r, x + r, y + r], fill='#fff6df', outline='#4a2413', width=4)
        spots.append((n, x, y + r + 24, key))
    for n, x, y, key in spots:
        parts = n.split(' ') if len(n) > 11 and ' ' in n else [n]
        for j, q in enumerate(parts): g = font(39 if key else 31); wd = d.textlength(q, font=g) / 2 + 8; words(min(max(x, wd), w * S - wd), y + j * 34, q, g, '#fff3d0' if key else '#fffaf0', '#33170c', 6)
    for n, a, b in C.get('labels', []): x, y = pt((a, b)); words(x, y, n, font(29), '#f2e6ff', '#3a2450', 5)
    for n, p, *f_ in C['rivers']:
        if n: q = curve(p); x, y = q[int(len(q) * (f_[0] if f_ else .5))]; words(x, y - 26, n, font(25), '#d9f4ff', '#123447', 5)
    for n, p in C.get('lakes', []): x, y = np.mean([pt(a) for a in p], 0); words(x, y, n, font(25), '#e4fbff', '#123447', 5)
    pic.resize((w, h), Image.LANCZOS).save(f'{out}/{C["file"]}.jpg', quality=90); return ok
good = [layout(i) for i in (sys.argv[3:] or L)]; sys.exit(0 if all(good) else 1)
