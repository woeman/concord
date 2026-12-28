# Gives a sculpted philosopher's clothes real folds. The sculpture's robe is a smooth tube; here it is given the
# pleats of cloth that hangs from a belt, round ridges with pinched valleys, deepest at the hem, and creases at the elbows.
# Every layer moves together, so embroidery, bones and face are kept.
#   python3 drape.py <rigged.glb> <out.npz>
import sys, io, time, numpy as np
from PIL import Image
from glb import load, acc
src, out = sys.argv[1:3]; T0 = time.time()
j, B = load(src); pr = j['meshes'][0]['primitives'][0]; A = pr['attributes']
P, N, U, J, W = [acc(j, B, A[k]).astype(float) for k in ('POSITION', 'NORMAL', 'TEXCOORD_0', 'JOINTS_0', 'WEIGHTS_0')]; F = acc(j, B, pr['indices']).reshape(-1, 3).astype(int)
names = [j['nodes'][i]['name'] for i in j['skins'][0]['joints']]; nb = len(names)
D = np.zeros((len(P), nb)); np.add.at(D, (np.arange(len(P))[:, None], J.astype(int)), W); D /= D.sum(1, keepdims=True)
tex = next(im for im in j['images'] if im['name'] == 'Image_0'); bv = j['bufferViews'][tex['bufferView']]
T = np.asarray(Image.open(io.BytesIO(B[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']])).convert('RGB'))

def weld(P): _, i, inv = np.unique(np.round(P, 5), axis=0, return_index=True, return_inverse=True); return i, inv.ravel()
def split(P, N, U, D, F, long):
    """Cut every edge longer than `long(mid)` in two, on both sides of a texture seam alike."""
    _, w = weld(P); E = F[:, [[0, 1], [1, 2], [2, 0]]]; mid = (P[E[..., 0]] + P[E[..., 1]]) / 2; cut = np.linalg.norm(P[E[..., 0]] - P[E[..., 1]], axis=-1) > long(mid)
    key = np.sort(E, -1).reshape(-1, 2); uq, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.reshape(-1, 3); c = np.zeros(len(uq), bool); np.logical_or.at(c, inv, cut)
    # an edge is one edge wherever its two ends stand, whichever copy of a vertex it uses
    wk = np.sort(w[uq], 1); _, wi = np.unique(wk, axis=0, return_inverse=True); wi = wi.ravel(); g = np.zeros(wi.max() + 1, bool); np.logical_or.at(g, wi, c); c = g[wi]
    new = np.full(len(uq), -1); new[c] = len(P) + np.arange(c.sum()); a, b = uq[c].T
    n = N[a] + N[b]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    P, N, U, D = np.r_[P, (P[a] + P[b]) / 2], np.r_[N, n], np.r_[U, (U[a] + U[b]) / 2], np.r_[D, (D[a] + D[b]) / 2]; o = []
    for (x, y, z), (p, q, r) in zip(F, new[inv]):
        k = int(p >= 0) + int(q >= 0) + int(r >= 0)
        if k == 0: o.append((x, y, z)); continue
        if k == 3: o += [(x, p, r), (p, y, q), (r, q, z), (p, q, r)]; continue
        while not (p >= 0 and (k == 1 or q >= 0)): x, y, z, p, q, r = y, z, x, q, r, p
        o += [(x, p, z), (p, y, z)] if k == 1 else [(p, y, q), (x, p, z), (p, q, z)]
    return P, N, U, D, np.array(o)
for _ in range(4): P, N, U, D, F = split(P, N, U, D, F, lambda m: np.where(m[..., 1] < 1.42, float(__import__("os").environ.get("EDGE", ".014")), 9.))
print('split', len(P), len(F), round(time.time() - T0)); 
keep, inv = weld(P); V = P[keep]; VF = inv[F]; ok = (VF[:, 0] != VF[:, 1]) & (VF[:, 1] != VF[:, 2]) & (VF[:, 0] != VF[:, 2])

# --- the skirt of the robe, as one plain tube round him: how far out it stands at each height and angle
who = next(k for k in ('ibnsina', 'alfarabi', 'alghazali') if k in src)
SET = {'ibnsina': dict(hem=.115, belt=.98, n=12, deep=.052, flare=.016, seed=5, sleeve=.007), 'alfarabi': dict(hem=.105, belt=.99, n=11, deep=.052, flare=.024, seed=8, sleeve=.008), 'alghazali': dict(hem=.10, belt=1.0, n=11, deep=.052, flare=.022, seed=3, sleeve=.009)}[who]
hem, top = SET['hem'], SET['belt'] + .20
NA, NH = 360, 90; y = V[:, 1]; arm = sum(D[keep][:, i] for i, k in enumerate(names) if any(x in k for x in ('Arm', 'Hand')))
body = (arm < .3) & (y > hem - .01) & (y < top + .03); hs = np.linspace(hem, top, NH); th = np.linspace(-np.pi, np.pi, NA, endpoint=False)
cz = np.median(V[body, 2]); ang = np.arctan2(V[:, 0], V[:, 2] - cz); rad = np.hypot(V[:, 0], V[:, 2] - cz)
prof = np.zeros((NH, NA))
for a in range(NA): # the outermost cloth near this direction
    d = abs((ang - th[a] + np.pi) % (2 * np.pi) - np.pi)
    for h in range(NH): k = body & (d < .075) & (abs(y - hs[h]) < .03); prof[h, a] = np.percentile(rad[k], 96) if k.sum() > 2 else np.nan
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator, griddata
g = np.argwhere(~np.isnan(prof)); q = np.argwhere(np.isnan(prof)); prof[np.isnan(prof)] = griddata(g, prof[~np.isnan(prof)], q, 'nearest') if len(q) else []
prof = gaussian_filter(prof, (3, 8), mode=('nearest', 'wrap'))
down = np.clip((SET['belt'] - .02 - hs) / (SET['belt'] - hem), 0, 1)[:, None] # 0 at the belt, 1 at the hem
rng = np.random.default_rng(SET['seed'])
def pleats(n, start, cut=.8, warp=.35):
    """Soft ridges with pinched valleys between them, n round the body, each beginning at a height of its own."""
    w = rng.uniform(.6, 1.5, n); e = np.r_[0, np.cumsum(w)]; e = e / e[-1] * 2 * np.pi - np.pi; hh = (hs[:, None] - hem) / (top - hem)
    bend = gaussian_filter(rng.normal(size=(NH, NA)), (13, 9), mode=('nearest', 'wrap')); bend *= warp * 2 * np.pi / n / abs(bend).max()
    t = (th + bend + np.pi) % (2 * np.pi) - np.pi; i = np.clip(np.searchsorted(e, t, 'right') - 1, 0, n - 1); u = (t - e[i]) / (e[i + 1] - e[i])
    s0 = rng.uniform(*start, n); size = rng.uniform(.55, 1.25, n) * w ** .5
    grow = np.clip((s0[i] - hh) / s0[i], 0, 1) ** 1.05 * size[i]
    return (np.abs(np.sin(np.pi * u)) ** cut - .62) * grow
fold = SET['deep'] * pleats(SET['n'], (.62, 1.0)) + .3 * SET['deep'] * pleats(SET['n'] * 2 + 3, (.3, .8), 1.1)
fold = gaussian_filter(fold, (1, .7), mode=('nearest', 'wrap'))
flare = SET['flare'] * down ** 1.2
move = np.zeros((NH, NA, 3)); out_ = fold + flare; move[..., 0] = out_ * np.sin(th); move[..., 2] = out_ * np.cos(th); move[..., 1] = -.006 * down * np.sin(3 * th + 1)
wrap = lambda a: np.concatenate([a[:, -4:], a, a[:, :4]], 1); tw = np.r_[th[-4:] - 2 * np.pi, th, th[:4] + 2 * np.pi]
look = RegularGridInterpolator((hs, tw), wrap(move), bounds_error=False, fill_value=None); outer = RegularGridInterpolator((hs, tw), wrap(prof), bounds_error=False, fill_value=None)
at = np.c_[np.clip(y, hem, top), ang]; mv = look(at); deep = rad / np.maximum(outer(at), .02)
ss = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
share = ss(.35, .8, deep) * ss(hem - .015, hem - .003, y) * (1 - ss(top - .1, top, y)) * (1 - ss(.15, .5, arm))
R = V + mv * share[:, None]; pin = 1 - share
# sleeves: creases that ring the arm, close at the elbow and slack towards the wrist
nrm = np.zeros_like(V); fn = np.cross(V[VF[:, 1]] - V[VF[:, 0]], V[VF[:, 2]] - V[VF[:, 0]]); [np.add.at(nrm, VF[:, i], fn) for i in range(3)]; nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12
JP = {j['nodes'][i]['name']: np.linalg.inv(m.reshape(4, 4).T)[:3, 3] for i, m in zip(j['skins'][0]['joints'], acc(j, B, j['skins'][0]['inverseBindMatrices']).astype(float))}
hand = sum(D[keep][:, i] for i, k in enumerate(names) if 'Hand' in k)
for sd in ('Left', 'Right'):
    S0, E0, H0 = (JP[sd + n] for n in ('Arm', 'ForeArm', 'Hand')); ax = H0 - S0; L = np.linalg.norm(ax); ax /= L; q = V - S0; t = q @ ax; o = q - t[:, None] * ax; side = np.cross(ax, [0, 0, 1.]); side /= np.linalg.norm(side); an = np.arctan2(o @ side, o @ np.cross(side, ax)); el = (E0 - S0) @ ax
    mine = sum(D[keep][:, names.index(sd + n)] for n in ('Arm', 'ForeArm')); ph = rng.uniform(0, 6.28, 4)
    z = t / L; warp = .5 * np.sin(an + ph[0]) + .28 * np.sin(2 * an + ph[1] + 5 * z)
    c = np.abs(np.sin(np.pi * (z * 9 + warp * 1.5))) ** .8 - .6; c2 = np.abs(np.sin(np.pi * (z * 15 + 1.7 * np.sin(an + ph[2]) + ph[3]))) - .6
    k = (.35 + .65 * np.exp(-((t - el) / (.22 * L)) ** 2)) * ss(.02, .14, z) * (1 - ss(.86, .95, z)) * ss(.55, .9, mine) * (1 - ss(.02, .2, hand)) * (.6 + .4 * np.sin(an + ph[1]))
    R += nrm * (SET['sleeve'] * k * (c + .4 * c2))[:, None]
print('moved', np.percentile(np.linalg.norm(R - V, axis=1)[share > .5], [50, 90, 99, 100]).round(3))
np.savez_compressed(out, P=P, U=U, D=D, F=F, N=N, inv=inv, V=V, R=R, VF=VF, pin=pin, names=names)
