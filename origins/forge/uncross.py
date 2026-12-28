# Parts a serpent whose body was sculpted running over itself. Where the two lengths touch, the figure is one fused skin with nothing inside,
# so it tears when the coil opens. This cuts the fused band away and closes each length with a copy of its own skin from just beside the hole.
#   python -I uncross.py -- <light.glb> <settings.json> <parts.npz>      settings: "uncross": {"line": the tail's joints as sculpted, "at": [forward, left], "reach": .17, "over": [i, j], "under": [i, j], "shift": [a, b], "lift": .11}
# "over" and "under" are the joints on either side of the crossing; "shift" is how far along the body each patch is taken from.
import bpy, sys, json, numpy as np
from mathutils import Matrix
src, conf, out = sys.argv[sys.argv.index('--') + 1:]
S = json.load(open(conf)); C = S['uncross']
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
ob = next(o for o in bpy.data.objects if o.type == 'MESH' and not o.name.startswith('Icosphere')); me = ob.data; me.transform(ob.matrix_world); me.calc_loop_triangles()
P0 = np.array([v.co for v in me.vertices]); L = np.array([t.loops for t in me.loop_triangles]); V = np.array([t.vertices for t in me.loop_triangles])
UV = np.array([u.uv for u in me.uv_layers[0].data])[L]; N = np.array([n.vector for n in me.corner_normals])[L]
# the same axes and scale as the ruled pictures: forward, left, up, standing on the floor
F = lambda p: np.stack([-p[..., 1], p[..., 0], p[..., 2]], -1); B = lambda p: np.stack([p[..., 1], -p[..., 0], p[..., 2]], -1)
Q = F(P0); lo, hi = Q.min(0), Q.max(0); mid = (lo + hi) / 2; mid[2] = lo[2]; Q = Q - mid
print('SIZE', Q.min(0).round(3), Q.max(0).round(3)); T = Q[V]; N = F(N)

def path(pts, n=60):      # a smooth line through the joints
    p = np.array(pts, float); p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(p) - 2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = p[i - 1:i + 3]
        o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack(o)
line = path(C['line']); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]); tan = np.gradient(line, s, axis=0); tan /= np.linalg.norm(tan, axis=1)[:, None]
at = np.array(C['at']); near = np.hypot(*(T.mean(1)[:, :2] - at).T) < C['reach'] * 2.4
class Tube:
    def __init__(t, ij, wide=.45):
        i, j = ij[0] * 60, ij[1] * 60; k = i + np.argmin(np.hypot(*(line[i:j, :2] - at).T)); t.s0 = s[k]; t.k = np.where(abs(s - t.s0) < wide)[0]; t.fit()
    def fit(t):      # the true middle and thickness, measured on clean skin and carried across the crossing
        pts = T[near].reshape(-1, 3); sq, off, d = t.local(pts); step = np.linspace(-.42, .42, 29); c = []
        for q in step:
            if abs(q) < .13: continue
            m = (abs(sq - q) < .02) & (d < .115)
            if m.sum() < 25: continue
            o = off[m]; A = np.c_[2 * o, np.ones(len(o))]; x = np.linalg.lstsq(A, (o ** 2).sum(1), rcond=None)[0]; r = np.sqrt(x[2] + x[0] ** 2 + x[1] ** 2); c.append((q, x[0], x[1], r))
        t.c = np.array(c); print('TUBE', t.s0.round(3), t.c.round(3).tolist())
        t.poly = [np.polyfit(t.c[:, 0], t.c[:, k], 3) for k in (1, 2, 3)]
    def frame(t, i): tt = tan[i]; b = np.cross(tt, [0, 0, 1.]); b /= np.linalg.norm(b, axis=-1)[..., None]; return b, np.cross(b, tt)
    def local(t, p):
        d2 = ((p[:, None] - line[t.k][None, ::3]) ** 2).sum(-1); i = t.k[::3][d2.argmin(1)]; b, n = t.frame(i); o = p - line[i]; sq = s[i] - t.s0 + (o * tan[i]).sum(-1)
        off = np.stack([(o * b).sum(-1), (o * n).sum(-1)], -1); return sq, off, np.linalg.norm(off, axis=-1)
    def ratio(t, p): sq, off, _ = t.local(p); c = np.stack([np.polyval(t.poly[0], sq), np.polyval(t.poly[1], sq)], -1); r = np.polyval(t.poly[2], sq); return sq, off - c, np.linalg.norm(off - c, axis=-1) / r
    def put(t, sq, off):      # and back: along the body and round it
        i = np.clip(np.searchsorted(s, sq + t.s0), 0, len(s) - 1); b, n = t.frame(i); c = np.stack([np.polyval(t.poly[0], sq), np.polyval(t.poly[1], sq)], -1); o = off + c
        return line[i] + tan[i] * (sq + t.s0 - s[i])[:, None] + b * o[:, :1] + n * o[:, 1:]
    def turn(t, i0, i1, v):
        def m(i): b, n = t.frame(i); return np.stack([tan[i], b, n], -2)
        return np.einsum('nij,ni->nj', m(i1), np.einsum('nij,nj->ni', m(i0), v))
over, under = Tube(C['over']), Tube(C['under']); zone = np.hypot(*(T.mean(1)[:, :2] - at).T) < C['reach']; I = np.where(zone)[0]; pts = T[I].reshape(-1, 3)
sa, oa, ra = over.ratio(pts); sb, ob_, rb = under.ratio(pts); ra, rb = ra.reshape(-1, 3), rb.reshape(-1, 3); label = np.where(abs(ra - 1) < abs(rb - 1), 0, 1); other_r = np.where(label == 0, rb, ra)
fused = ((label.min(1) != label.max(1)) & (np.maximum(ra, rb) < 1.35).any(1)) | (other_r < 1.05).any(1)
keep = np.ones(len(T), bool); keep[I[fused]] = False; side = np.full(len(T), -1); side[I] = np.round(label.mean(1)).astype(int); print('CUT', fused.sum(), 'of', len(I))
# a length named in "ring" is cut right through on both sides of the crossing, and gets one whole sleeve from further along, which hides better than a ragged patch
ring = C.get('ring', 0)
if ring:
    J = np.where(near & keep)[0]; p = T[J].reshape(-1, 3); sq, _, ru = under.ratio(p); ro = over.ratio(p)[2]; m = (abs(sq.reshape(-1, 3).mean(1)) < ring) & (ru.reshape(-1, 3).mean(1) < 1.3) & (abs(ru - 1).reshape(-1, 3).mean(1) < abs(ro - 1).reshape(-1, 3).mean(1)); keep[J[m]] = False; print('RING', m.sum())
tris, uvs, nrm = [T[keep]], [UV[keep]], [N[keep]]
for tube, mine, other, shift in ((over, 0, under, C['shift'][0]), (under, 1, over, C['shift'][1])):
    J = np.where(near & keep)[0]; p = T[J].reshape(-1, 3); sq, off, r = tube.ratio(p); r3 = r.reshape(-1, 3); sq3 = sq.reshape(-1, 3); theirs = other.ratio(p)[2].reshape(-1, 3); ok = (abs(r3 - 1) < .16).all(1) & (side[J] != 1 - mine) & (theirs > 1.12).all(1)      # clean skin of this length, and none of the other's
    q = tube.put(sq - shift, off * (np.polyval(tube.poly[2], sq - shift) / np.polyval(tube.poly[2], sq))[:, None]); q3 = q.reshape(-1, 3, 3)
    # a map of the skin that is left on this length, along it and round it; the patch goes wherever that map is bare, and a little over the edge
    cell, half = .006, C['reach'] * 1.3; ang = lambda o: np.arctan2(o[:, 1], o[:, 0]); nx, ny = int(2 * half / cell), int(2 * np.pi * .08 / cell); seen = np.zeros((nx, ny), bool)
    spot = lambda s_, o: (np.floor((s_ + half) / cell).astype(int), np.floor((ang(o) + np.pi) / (2 * np.pi) * ny).astype(int) % ny)
    mix = np.array([(i, j, 9 - i - j) for i in range(10) for j in range(10 - i)]) / 9; mine_ = J[ok & (side[J] != 1 - mine)]
    many = lambda t3: np.einsum('kv,nvd->nkd', mix, t3).reshape(-1, 3)
    ss, oo, _ = tube.ratio(many(T[mine_])); x_, y_ = spot(ss, oo); m = (x_ >= 0) & (x_ < nx); seen[x_[m], y_[m]] = True
    grow = lambda a, n: np.any([np.roll(np.pad(a, ((n, n), (0, 0)))[n + i:n + i + nx], j, 1) for i in range(-n, n + 1) for j in range(-n, n + 1)], 0)
    seen = ~grow(~grow(seen, 2), 2); bare = grow(~seen, 5); bare[:int(.05 / cell)] = bare[-int(.05 / cell):] = False; print('BARE', bare.mean().round(3))
    ss, oo, _ = tube.ratio(many(q3)); x_, y_ = spot(ss, oo); m = (x_ >= 0) & (x_ < nx); hit = np.zeros(len(x_), bool); hit[m] = bare[x_[m], y_[m]]; inside = hit.reshape(len(q3), -1).any(1)
    if mine and ring:
        end = (sq3 - shift).mean(1); ok = (r3 < 1.3).all(1) & (r3 > .7).all(1) & (theirs > 1.05).all(1); inside = abs(end) < ring + .03
    use = ok & inside; i0 = np.searchsorted(s, sq + tube.s0).clip(0, len(s) - 1); i1 = np.searchsorted(s, sq - shift + tube.s0).clip(0, len(s) - 1); nn = tube.turn(i0, i1, N[J].reshape(-1, 3)).reshape(-1, 3, 3)
    sunk = q3 - nn * .0012; tris.append(sunk[use]); uvs.append(UV[J][use]); nrm.append(nn[use]); print('PATCH', 'over' if not mine else 'under', use.sum())
T2, U2, N2 = (np.concatenate(x) for x in (tris, uvs, nrm)); 
# the upper length is lifted clear, so that the skeleton can tell the two apart; the clips lay it down again
lift = C.get('lift', 0); mine = np.concatenate([np.zeros(keep.sum(), bool), np.ones(len(tris[1]), bool), np.zeros(len(tris[2]), bool)]); f = np.where(keep)[0]; c = T[f].reshape(-1, 3)
so, _, do = over.local(c); _, _, du = under.ratio(c); near_over = (do.reshape(-1, 3) < .21).all(1); is_under = (abs(du.reshape(-1, 3) - 1) < .2).all(1) & (side[f] != 0); mine[:len(f)] = near_over & ~is_under & (T[f].mean(1)[:, 0] > -.40)
sq = over.local(T2.reshape(-1, 3))[0].reshape(-1, 3); up = lift * np.cos(np.clip(sq / .44, -1, 1) * np.pi / 2) ** 2; T2[..., 2] += np.where(mine[:, None], up, 0); print('LIFTED', mine.sum())
line2 = np.array(C['line']); print('JOINTS', [[*map(float, p[:2]), round(float(p[2] + (lift * np.cos(np.clip(over.local(p[None])[0][0] / .44, -1, 1) * np.pi / 2) ** 2 if i < C['over'][1] + 1 else 0)), 3)] for i, p in enumerate(line2)][:8])
w = B(T2 + mid); n = B(N2)
np.savez(out, pos=np.stack([w[..., 0], w[..., 2], -w[..., 1]], -1).astype('f4').reshape(-1, 3), nrm=np.stack([n[..., 0], n[..., 2], -n[..., 1]], -1).astype('f4').reshape(-1, 3), uv=np.stack([U2[..., 0], 1 - U2[..., 1]], -1).astype('f4').reshape(-1, 2))
print('DONE', len(T2))
