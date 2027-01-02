"""python finish.py, once after each run of terrain.py: two last touches to the painted land. The Negev warms from rose to apricot,
and the ground lightens towards the rim of every landmark so that its own earth or grass runs into the land without an edge."""
import json, os
import numpy as np
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); Image.MAX_IMAGE_PIXELS = None; step = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); q = np.random.default_rng(2)
GREEN = {'almonds', 'figs', 'flock', 'sheepfold', 'aphek', 'besor', 'dan', 'jericho', 'samaria', 'oakhamlet', 'terraces', 'megiddo', 'hazor', 'gezer', 'tirzah', 'ramatrahel', 'lachish'}
p = D + '/../land/ground.webp'; im = np.asarray(Image.open(p).convert('RGB')).astype('f4') / 255; h, w = im.shape[:2]; k = w / 130; z, x = np.mgrid[0:h, 0:w].astype('f4') / k
s = step(172, 184, z)[..., None]; im = im * (1 + s * np.array([.0, .08, -.15], 'f4'))
for L in json.load(open(D + '/seats.json')).values():
    for n, a, b, R, _ in L:
        m = np.s_[max(0, int((b - 2 * R) * k)):int((b + 2 * R) * k), max(0, int((a - 2 * R) * k)):int((a + 2 * R) * k)]; c = im[m]; dx, dz = x[m] - a, z[m] - b; t = np.arctan2(dz, dx); r = np.hypot(dx, dz) / R + .09 * np.sin(t * 5 + a) + .06 * np.sin(t * 11 + b); f = step(1.55, .92, r)[..., None] * (1 - s[m] * .5)
        g = c.mean(-1, keepdims=True); tone = np.array([.52, .53, .27] if n in GREEN else [.64, .53, .36], 'f4'); im[m] = c * (1 - f * .72) + tone * (.62 + 1.25 * g) * f * .72
Image.fromarray((im.clip(0, 1) * 255).astype('u1')).save(p, quality=88, method=5)
p = D + '/../land/beyond.webp'; im = np.asarray(Image.open(p).convert('RGBA')).astype('f4'); z = np.linspace(-75, 305, im.shape[0])[:, None]; im[..., :3] *= 1 + step(172, 184, z)[..., None] * np.array([.0, .08, -.15]); Image.fromarray(im.clip(0, 255).astype('u1')).save(p, quality=84, method=5)
