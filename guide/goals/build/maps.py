"""The six lands, ready for carving: one picture each, with which province a point is in, how far it is from that province's
edge, and how far from the coast. python3 maps.py <folder with land-N.json from render.mjs>   needs numpy, scipy, Pillow"""
import base64, json, sys, os, glob
import numpy as np
from scipy import ndimage as nd
from PIL import Image
N = 1620
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'land-*.json'))):
    if f.endswith('-at.json'): continue
    m = json.load(open(f)); W, H = m['W'], m['H']; b = base64.b64decode(m['g'])
    g = np.concatenate([np.full(b[i+1], b[i], np.uint8) for i in range(0, len(b), 2)]).reshape(H, W)
    own = (g > 0) & (g < 255); ys, xs = np.where(own); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    k = min(m['wide']*N/(x1-x0), m['tall']*N/(y1-y0)); ox = N*.5-(x0+x1)/2*k; oy = N*m['mid']-(y0+y1)/2*k   # grid to picture
    Y, X = np.mgrid[0:N, 0:N].astype(np.float32); gy, gx = (Y-oy)/k-.5, (X-ox)/k-.5
    # each province is blurred on its own and the strongest wins, so the steps of the grid turn into drawn lines
    best = np.zeros((N, N), np.float32); who = np.zeros((N, N), np.uint8)
    wob = nd.gaussian_filter(np.random.default_rng(3).normal(size=(N, N)).astype(np.float32), 9); wob *= .55/wob.std()*1.0; wob2 = np.roll(wob, 311, 0)
    gp = np.pad(g, 12, mode='edge')
    for v in np.unique(gp):
        s = nd.gaussian_filter((gp == v).astype(np.float32), 1.05); a = nd.map_coordinates(s, [np.clip(gy+12+wob*.5, 0, H+23), np.clip(gx+12+wob2*.5, 0, W+23)], order=1); t = a > best; best[t] = a[t]; who[t] = v
    edge = np.zeros((N, N), bool); edge[:, 1:] |= who[:, 1:] != who[:, :-1]; edge[1:] |= who[1:] != who[:-1]
    d = nd.distance_transform_edt(~edge); sea = who == 0; mine = (who > 0) & (who < 255)
    c = np.where(sea, -nd.distance_transform_edt(sea), nd.distance_transform_edt(~sea)) if sea.any() else np.full((N, N), 127.)
    rim = np.where(mine, 128+np.clip(nd.distance_transform_edt(mine)*2, 0, 127), 127-np.clip(nd.distance_transform_edt(~mine)/3, 0, 126))
    Image.fromarray(np.dstack([who, np.clip(d*4, 0, 255), np.clip(c/2+128, 0, 255), rim]).astype(np.uint8), 'RGBA').save(f.replace('.json', '.png'))
    ps = {}
    for v in range(1, 255):
        a = who == v
        if a.any(): i = np.argmax(np.where(a, d, 0)); y, x = np.unravel_index(i, a.shape); ps[v-1] = [float(x/N), float(1-y/N), float(d[y, x]/N)]
    json.dump({'at': ps, 'k': k/N, 'ox': ox/N, 'oy': oy/N}, open(f.replace('.json', '-at.json'), 'w')); print(f, len(ps), 'k', round(k, 2))
