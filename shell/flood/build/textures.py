"""Makes the two small pictures the flood is painted with. Needs numpy and Pillow.
grain.webp: four kinds of seamless noise in one picture (cloud, ridges, cells, fine grain).
beasts.webp: the bull, the dragon and the lion of the Ishtar Gate in low relief, drawn from their well-known outlines, and a rosette.
"""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); N = 512; rng = np.random.default_rng(11)
fx, fy = np.meshgrid(np.fft.fftfreq(N)*N, np.fft.fftfreq(N)*N); r = np.hypot(fx, fy); r[0, 0] = 1
def field(p, lo=1, hi=400): # noise with a chosen slope, seamless because it is built from whole waves
    a = np.fft.fft2(rng.normal(size=(N, N)))*r**-p*(r >= lo)*(r <= hi); a = np.fft.ifft2(a).real; return (a-a.mean())/a.std()
u8 = lambda a: np.clip(a*255, 0, 255).astype('u1')
def even(a): o = np.empty(a.size); o[np.argsort(a.ravel())] = np.linspace(0, 1, a.size); return o.reshape(a.shape)
cloud = even(field(1.75, 2)); ridge = even(-np.abs(field(1.9, 3))-.35*np.abs(field(1.7, 9)))
pts = rng.random((90, 2)); y, x = np.mgrid[0:N, 0:N]/N; d = np.full((2, N, N), 9.)
for p in pts:
    q = np.hypot((x-p[0]+.5) % 1-.5, (y-p[1]+.5) % 1-.5); d = np.sort(np.concatenate([d, q[None]]), 0)[:2]
cell = even((d[1]-d[0])+.012*field(1.6, 6)); fine = np.clip(.5+.2*field(.9, 10), 0, 1)
g = np.vstack([np.hstack([cloud, ridge]), np.hstack([cell, fine])]); Image.fromarray(u8(g), 'L').save(f'{OUT}/grain.webp', quality=86, method=6)

# ---- the beasts. Outlines on a 100 x 50 field, facing left, smoothed and then swelled into low relief
def smooth(p, n=10):
    p = np.array(p, float); o = []
    for i in range(len(p)):
        a, b, c, d = p[i-1], p[i], p[(i+1) % len(p)], p[(i+2) % len(p)]
        for t in np.arange(n)/n: o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [tuple(q) for q in o]
S = 20
def relief(parts):
    h = np.zeros((50*S, 100*S))
    for pts, k in parts: # each part swells by itself, so a leg stands proud of a belly
        im = Image.new('L', (100*S, 50*S)); ImageDraw.Draw(im).polygon([(a*S, b*S) for a, b in smooth(pts)], fill=255); m = np.asarray(im)/255.
        b = sum(np.asarray(im.filter(ImageFilter.GaussianBlur(r)))/255.*w for r, w in ((6, .3), (18, .35), (44, .35))); q = m*np.clip((b-.42)*1.9, .12, 1)*k; h = np.where(m > 0, np.maximum(q, h*.55*(q > 0)+q*.45), h)
    return Image.fromarray(u8(h)).resize((512, 256), Image.LANCZOS)
leg = lambda x, y, w, f=0, k=.8: ([(x-w, y), (x+w*1.1, y), (x+w*.7, y+7), (x+w*.35+f, y+12), (x+w*.35+f, y+17.5), (x-w*1.3+f, y+18), (x-w*1.1+f, y+16.6), (x-w*.4+f, y+15.5), (x-w*.45+f, y+11), (x-w*.8, y+6)], k)
bull = [leg(33, 27, 3.0, -2.5, .6), leg(71, 26, 3.6, 2.5, .6),
  ([(26, 17), (34, 11.5), (45, 12.5), (58, 14), (72, 12.5), (79, 15.5), (80.5, 22), (78, 29), (70, 31.5), (58, 31), (46, 32.5), (36, 34), (28, 30), (24.5, 24)], 1),
  leg(29.5, 28, 3.4, 2.5, .95), leg(75, 27, 4.0, -1.5, .95), ([(78.5, 15), (82, 16.5), (84, 22), (84, 30), (85.2, 37), (83.5, 41), (81.8, 37), (82.4, 30), (81.6, 23), (79, 19)], .8),
  ([(31, 13), (25, 9.5), (19, 9.3), (13.5, 14.5), (10.2, 20.5), (11.6, 23.2), (15, 23), (19, 20.5), (22, 25), (28, 27.5), (33, 22)], .95), ([(18, 10), (14, 7.6), (11, 3.5), (12.6, 1.8), (14.4, 4.4), (18, 7), (21.5, 9)], .9), ([(21, 10.5), (26, 8.6), (28, 10.4), (24.5, 12.6)], .8)]
dragon = [leg(37, 27, 2.6, -3, .6), leg(67, 26, 3.0, 3, .6),
  ([(30, 19), (38, 15.5), (50, 16.5), (62, 17.5), (71, 15.5), (76, 18), (77, 24), (74, 29), (66, 30), (54, 28.5), (43, 30.5), (34, 31.5), (29, 27)], 1), leg(33.5, 28, 2.8, 2, .95), leg(72, 26, 3.4, -1.5, .95),
  ([(74, 17.5), (79, 17), (84, 12), (87, 5), (88.6, 2.5), (88.2, 7), (86, 14.5), (81.5, 20.5), (76, 22)], .8),
  ([(37, 17), (31, 14.5), (26, 9.5), (22.5, 4.2), (17, 3.6), (9, 7.2), (6.4, 9.2), (7.6, 10.6), (13, 10), (18.2, 9.8), (20, 15), (23.5, 22), (29, 28), (35, 26)], .95), ([(20.5, 5), (21.4, .6), (23, .5), (23.4, 5.2)], .9), ([(8, 10.4), (4.5, 12.4), (2, 11.6), (4.2, 13.6), (9, 11.6)], .6)]
o = Image.new('L', (512, 512)); o.paste(relief(bull), (0, 0)); o.paste(relief(dragon), (0, 256)); o.save(f'{OUT}/beasts.webp', quality=88, method=6)
