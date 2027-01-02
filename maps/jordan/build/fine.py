"""python fine.py ../land     writes fine.webp: small patterns that repeat, laid over the painted ground and the models so that they stay crisp close up.
red: soil, grit and pebbles. green: a rock face, beds lying level with joints and pits. blue: leaves and tufts. Middle grey changes nothing. Seamless."""
import sys, numpy as np; from PIL import Image; from scipy import ndimage as nd
N = 1024; r = np.random.default_rng(7); G = lambda a, s: nd.gaussian_filter(a, s, mode='wrap'); Z = lambda a: (a - a.mean()) / (a.std() + 1e-6); noise = lambda s: Z(G(r.standard_normal((N, N)), s)); Y, X = np.mgrid[0:N, 0:N].astype('f4')
def stamp(out, x, y, rad, h, sq=1, ang=0, fn=None):
    a = int(rad * 1.5) + 2; j, i = np.mgrid[-a:a + 1, -a:a + 1].astype('f4'); u = i * np.cos(ang) + j * np.sin(ang); v = (-i * np.sin(ang) + j * np.cos(ang)) * sq; d = np.hypot(u, v) / rad; p = fn(u / rad, v / rad, d) if fn else np.sqrt(np.clip(1 - d * d, 0, 1))
    jj, ii = (int(y) + np.arange(-a, a + 1)) % N, (int(x) + np.arange(-a, a + 1)) % N; s = np.ix_(jj, ii); out[s] = np.where(p > 0, np.maximum(out[s], p * h), out[s])
def lit(h, k=1.2): # shade a height as if lit from the upper left, so that it reads even where the light is flat
    return (np.roll(h, 1, 1) + np.roll(h, 1, 0) - np.roll(h, -1, 1) - np.roll(h, -1, 0)) * -k
# soil
st = np.zeros((N, N), 'f4')
for n, lo, hi in [(5200, 1.6, 3.4), (900, 3.5, 7), (110, 8, 15)]:
    for _ in range(n): q = r.uniform(lo, hi); stamp(st, *r.uniform(0, N, 2), q, .35 + .65 * q / 15, r.uniform(1, 1.7), r.uniform(0, 3.14))
st *= 1 + .10 * noise(2); crack = -np.exp(-(np.abs(noise(16) + .25 * noise(5)) / .05) ** 2) * (noise(50) > .2); soil = .30 * noise(.8) + .34 * noise(2.2) + .25 * noise(7) + .18 * noise(24) + 1.5 * (st > 0) * (st * .8 - .1) - 1.1 * np.clip(G((np.roll(np.roll(st, 3, 1), 3, 0) > .25).astype('f4'), 1) - (st > 0), 0, 1) + .7 * G(crack, .8) + lit(G(st, .7), 1.6)
# a rock face
wob = noise(60) * 9 + noise(18) * 2.5; y = (Y + wob) % N; cuts = np.sort(np.r_[0, np.cumsum(r.uniform(18, 74, 40))]); cuts = cuts[cuts < N - 16]; k = np.searchsorted(cuts, y, 'right') - 1; nxt = np.r_[cuts[1:], N][k]; dy = np.minimum(y - cuts[k], nxt - y); tone = r.uniform(-.7, .7, 64)[k]; bed = -1.5 * np.exp(-(dy / 2.4) ** 2) + .5 * np.exp(-((y - cuts[k] - 6) / 4) ** 2)
jo = np.zeros((N, N)); 
for b in range(len(cuts)):
    xs = np.sort(r.uniform(0, N, r.integers(5, 13))); d = np.min(np.abs(((X[None] + noise(9) * 2.5 - xs[:, None, None] + N / 2) % N) - N / 2), 0) if False else None
    m = k == b; xx = (X + wob * 1.3)[m]; d = np.min(np.abs(((xx[None] - xs[:, None]) + N / 2) % N - N / 2), 0); jo[m] = -1.3 * np.exp(-(d / 1.9) ** 2) + r.uniform(-.35, .35, len(xs))[np.searchsorted(xs, xx % N) % len(xs)]
pit = np.zeros((N, N), 'f4')
for _ in range(1500): stamp(pit, *r.uniform(0, N, 2), r.uniform(1.5, 5.5), 1, r.uniform(1.2, 2.6))
lay = Z(nd.gaussian_filter(r.standard_normal((N, N)), (1.4, 22), mode='wrap')); rock = bed + jo + tone * .7 - .8 * pit + .42 * lay + .3 * noise(1) + .35 * noise(5) + .25 * noise(20)
# leaves and tufts
lf = np.zeros((N, N), 'f4'); leaf = lambda u, v, d: np.clip(1 - np.abs(v) * 2.6 - u * u, 0, 1) ** .5 * (1 - .35 * (np.abs(v) < .06))
for i in range(15000): stamp(lf, *r.uniform(0, N, 2), r.uniform(6, 13), .25 + .75 * i / 15000 * r.uniform(.6, 1), 1, r.uniform(0, 6.28), leaf)
leafy = 2.2 * (lf - .5) + lit(lf, 1.5) + .35 * noise(14) + .2 * noise(1)
def put(a, s): a = Z(a); a = np.tanh(a * .62) / .9; return np.clip(.5 + a * s, 0, 1)
im = np.dstack([put(soil, .40), put(rock, .40), put(leafy, .44)]); im += .5 - im.mean((0, 1)); Image.fromarray((np.clip(im, 0, 1) * 255 + .5).astype('u1')).save(sys.argv[1] + '/fine.webp', quality=88, method=6)
Image.fromarray((np.clip(np.hstack([im[..., i] for i in range(3)]), 0, 1) * 255).astype('u1')).save('/tmp/jor/r/fine.png')
