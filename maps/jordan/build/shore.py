"""python shore.py <scratch with height.npz>     after terrain.py: a soft shore line for both seas, a bend in the gulf's coast, the harbour at Ezion-Geber.
The first height map steps from wet to dry in half a cell, which shows as a staircase close up. Keep a copy of height.npz: run it once only."""
import sys, numpy as np; from scipy import ndimage as nd
f = sys.argv[1] + '/height.npz'; d = dict(np.load(f, allow_pickle=True)); Z = d['Z'].astype('f4'); X0, Y0, K = [int(v) for v in d['origin']]
if 'shore' in d: sys.exit('already done')
ny, nx = Z.shape; Y, X = np.mgrid[0:ny, 0:nx].astype('f4'); X = X / K + X0; Y = Y / K + Y0
wet = (Z < 0) & (d['gorge'] < .5); lab, n = nd.label(wet); size = nd.sum(wet, lab, range(1, n + 1)); wet = np.isin(lab, [i + 1 for i, s in enumerate(size) if s > 300])
# signed distance to the water in cells, smoothed, with small bays
s = np.where(wet, -nd.distance_transform_edt(wet) + .5, nd.distance_transform_edt(~wet) - .5) / K; r = np.random.default_rng(4); g = lambda c: (lambda a: a / a.std())(nd.gaussian_filter(r.standard_normal(Z.shape), c * K))
s = nd.gaussian_filter(s, 1.3 * K) + (g(1.6) * .28 + g(4) * .5) * np.exp(-(s / 4) ** 2)
# the harbour: a small bight, so that the ships lie in the sea and the quay stands on its edge
q = np.hypot((X - 17.6) / 4.2, (Y - 188.2) / 2.0); s = np.where(Y > 180, np.minimum(s, (q - 1) * 2.0), s)
beach = np.where(s > 0, s * .17 + .012, np.maximum(s * .22, -.62)); w = np.clip(1 - (s - .5) / 2.6, 0, 1); w = w * w * (3 - 2 * w); near = nd.distance_transform_edt(~wet) / K < 7
Zn = np.where(near & (d['gorge'] < .5), Z * (1 - w) + np.where(s > 0, np.minimum(beach, np.maximum(Z, .02)), beach) * w, Z)
# the town's own ground behind the quay is level
t = np.clip((1.9 - np.hypot((X - 18.4) / 4.0, (Y - 186.2) / 2.6)) / 1.0, 0, 1); t = t * t * (3 - 2 * t); land = s > .05; Zn = np.where(land, Zn * (1 - t) + .035 * t, Zn)
d['Z'] = Zn.astype(Z.dtype); d['shore'] = s.astype('f4'); np.savez_compressed(f, **d); print('wet cells', wet.sum() // K ** 2, 'changed', (abs(Zn - Z) > .02).sum())
