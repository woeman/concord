# rig.mjs puts this just after Agora's skinning. A cloak is two skins a finger apart with fur close under them, and when one follows the arm
# while the other follows the back they pass through each other. This finds the cloth of a cloak that hangs behind (seen from
# behind it comes first, inside an outline) and moves both skins as one, by where they hang.
#   "cloak": {"chain": "cape", "box": [[forward], [left], [up]], "thick": 0.045, "outline": [[up, half width], ...], "arm": [from, to, low, high]}
# "low": under this height, only what lies further back than this is cloth (the legs show there).
# "arm": the cloth starts to go with the upper arm at `from` out from the middle and is fully with it at `to`, fading from `high` down to `low`.
if 'cloak' in SET:
    from mathutils.bvhtree import BVHTree as _BVH
    _c = SET['cloak']; _tree = _BVH.FromPolygons([Vector(p) for p in UNIQ], [tuple(int(i) for i in f) for f in (FACES if np.max(FACES) < len(UNIQ) else TWIN[FACES])]); _b = _c['box']
    _in = np.all([(UNIQ[:, k] >= (-9 if b is None or b[0] is None else b[0])) & (UNIQ[:, k] <= (9 if b is None or b[1] is None else b[1])) for k, b in enumerate(_b)], 0); _cloth = np.zeros(len(UNIQ), bool)
    for _i in np.where(_in)[0]:      # looked at from straight behind: whatever is within a finger of the first thing seen, inside the cloak's outline, is cloth
        _p = UNIQ[_i]; _h = _tree.ray_cast(Vector((-3, _p[1] + 1e-4, _p[2] + 1e-4)), Vector((1, 0, 0))); _y = np.interp(_p[2], *zip(*_c['outline']))
        _cloth[_i] = _h[0] is not None and not (_p[2] < _c["low"][0] and _h[0][0] > _c["low"][1]) and abs(_p[1]) < _y and _p[0] - _h[0][0] < min(.11, _c.get('thick', .045) / max(.2, abs(_h[1][0])))
    _ch = CHAINS[_c['chain']][0]; _z = [BONES[b].head[2] for b in _ch]; _top = _z[0] + .10; _par = BONES[_ch[0]].parent; _s = lambda v: float(ease(min(1, max(0, v))))
    for _i in np.where(_cloth)[0]:
        x, y, z = UNIQ[_i]; w = np.zeros(len(NAMES)); u = _s((_top - z) / .16); w[NAMES.index(_par)] = 1 - u
        q = np.array([math.exp(-((z - (h - (h - (_z[j + 1] if j + 1 < len(_z) else h - .25)) / 2)) / .13) ** 2) for j, h in enumerate(_z)]); q /= q.sum()
        for b, v in zip(_ch, q): w[NAMES.index(b)] += u * v
        a0, a1, lo_, hi_ = _c['arm']; a = _s((abs(y) - a0) / (a1 - a0)) * _s((z - lo_) / (hi_ - lo_)); arm = 'arm_L' if y > 0 else 'arm_R'; w *= 1 - a; col = _s((abs(y) - .05) / .3); w[NAMES.index(arm + '_01')] += a * _c.get('hold', .8); w[NAMES.index(arm + '_collar')] += a * (1 - _c.get('hold', .8))
        w[np.argsort(-w)[4:]] = 0; UWEIGHT[_i] = w / w.sum()
    if 'hide' in _c:      # what the cloak hides (its lining, and the back under it) is taken out, so that nothing can come through it: [how far in from the hem, how deep]
        _gone = np.zeros(len(UNIQ), bool)
        for _i in np.where((UNIQ[:, 0] < -.13) & (UNIQ[:, 2] < _b[2][1]) & (UNIQ[:, 2] > _b[2][0]))[0]:
            _p = UNIQ[_i]; _h = _tree.ray_cast(Vector((-3, _p[1] + 1e-4, _p[2] + 1e-4)), Vector((1, 0, 0))); _gone[_i] = _h[0] is not None and not (_p[2] < _c["low"][0] and _h[0][0] > _c["low"][1]) and abs(_p[1]) < np.interp(_p[2], *zip(*_c['outline'])) - _c['hide'][0] and .006 < _p[0] - _h[0][0] < _c['hide'][1]
        import bmesh
        triangles(OB); _out = _gone[FACES].all(1); _bm = bmesh.new(); _bm.from_mesh(OB.data); _bm.faces.ensure_lookup_table(); _poly = np.array([t.polygon_index for t in OB.data.loop_triangles])
        bmesh.ops.delete(_bm, geom=[_bm.faces[int(i)] for i in np.unique(_poly[_out])], context='FACES_ONLY'); _bm.to_mesh(OB.data); _bm.free(); FACES = FACES[~_out]; print('CUT', int(_out.sum()), 'triangles the cloak hides')
        _e = np.concatenate([FACES[:, [0, 1]], FACES[:, [1, 2]], FACES[:, [2, 0]]]); _e = np.unique(np.concatenate([_e, _e[:, ::-1]]), axis=0); _m = sparse.csr_matrix((np.ones(len(_e)), (_e[:, 0], _e[:, 1])), (len(UNIQ),) * 2) + sparse.eye(len(UNIQ)) * 1e-6
        NEXT = sparse.diags(1 / np.asarray(_m.sum(1)).ravel()) @ _m
    print('RELAX cloak', int(_cloth.sum()), 'of', int(_in.sum()))
