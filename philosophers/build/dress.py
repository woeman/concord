# Colours, cloth and the last changes of shape, then one .glb.
#   python3 dress.py <who> <ours|rival> <rigged.glb> <draped.npz> <bake.npz> <out.glb>
# ours: his own clothes, as on his card. rival: the black dress of the Abbasid court, which its judges and officials had to wear, with a
# tall black cap, a crimson sash and gold tiraz bands. The face is never touched beyond the colour of the beard.
import sys, io, json, struct, colorsys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
from glb import load
who, side, src, dr, bk, out = sys.argv[1:7]; rival = side == 'rival'
j, B = load(src); z = np.load(dr); P, U, D, F, N, inv, V, R, VF = (z[k] for k in ('P', 'U', 'D', 'F', 'N', 'inv', 'V', 'R', 'VF')); names = [str(n) for n in z['names']]; bake = np.load(bk)
def pic(name): im = next(i for i in j['images'] if i['name'] == name); v = j['bufferViews'][im['bufferView']]; o = v.get('byteOffset', 0); return np.asarray(Image.open(io.BytesIO(B[o:o + v['byteLength']])).convert('RGB').resize((2048, 2048), Image.LANCZOS)).astype(np.float32) / 255
C, ORM, NM = pic('Image_0'), pic('Image_1'), pic('normal'); up = lambda a: np.stack([zoom(a[..., i].astype(np.float32), 2, order=1) for i in range(a.shape[-1])], -1) if a.ndim == 3 else zoom(a.astype(np.float32), 2, order=1)
was, ao = up(bake['was']), up(bake['ao']) / 255; x, y, zz = was[..., 0], was[..., 1], was[..., 2]
mx, mn = C.max(-1), C.min(-1); sat = (mx - mn) / (mx + 1e-4); r, g, b = np.moveaxis(C, -1, 0); lum = C @ np.array([.3, .59, .11], np.float32)
soft = lambda m, s=1.2: gaussian_filter(m.astype(np.float32), s)[..., None]; mix = lambda a, b, m: a * (1 - m) + b * m
dye = lambda c, light, k=1.: np.array(c, np.float32) * np.clip(light, 0, 2.2)[..., None] ** k
HEAD = {'ibnsina': 1.46, 'alfarabi': 1.47, 'alghazali': 1.45}[who]
# --- who is what
white = (sat < .22) & (lum > .5)
hair = (y > HEAD - .09) & (zz > -.03) & (y < HEAD + .062) & (lum < .46) & (b > r * .86) & (sat < .5) & (abs(x) < .10)
skin = (r > g * 1.13) & (g > b * 1.02) & (lum > .28) & (sat < .55) & ((y > HEAD - .1) & (y < HEAD + .17) & (zz > 0) | (abs(x) > .36) & (y < 1.0) & (y > .6)) & ~white
skin |= (y > HEAD + .062) & (y < HEAD + .19) & (abs(x) < .066) & (zz > .03) & (r > g * 1.06) & (g > b) & ~white & (sat > .24) & (lum > .2)
eyes = (y > HEAD + .06) & (y < HEAD + .145) & (abs(x) < .062) & (zz > .02) # left exactly as sculpted
grey = np.zeros_like(hair)
if who == 'alghazali': skin &= ~((sat < .33) & (y < HEAD) & (y > 1.2)) # his scarf is nearly the colour of a face
# Al-Ghazali's own grey beard and the hair at his ears, left as sculpted
if who == 'alghazali': grey = gaussian_filter(((y > HEAD - .15) & (y < HEAD + .12) & (zz > -.06) & (abs(x) < .115) & (sat < .16) & (lum > .2)).astype(np.float32), 5) > .42; hair &= ~grey; skin &= ~grey
cloth = ~skin & ~hair & ~eyes & ~grey; white &= ~eyes
grain = gaussian_filter(np.random.default_rng(1).normal(size=lum.shape).astype(np.float32), .8) * .05
# --- beard: the sculpture's is blue and shines like paint
m = soft(hair); f = lum / max(.02, float(np.median(lum[hair]))) if hair.any() else lum
C = mix(C, dye({'ibnsina': (.115, .088, .070), 'alfarabi': (.20, .165, .135), 'alghazali': (.42, .39, .36)}[who], f * 1.0 + grain), m)
# --- skin: warmer and a little uneven, as weathered skin is
C = mix(C, np.clip(C * np.array([.93, .86, .80]) * (1 + grain * .7)[..., None], 0, 1), soft(skin))
rough = np.full(lum.shape, .92, np.float32); rough[skin] = .58; rough[hair] = .82
metal = np.zeros_like(lum)
if rival:
    turban = cloth & (y > {'alfarabi': HEAD - .02, 'ibnsina': HEAD + .085 + .5 * np.minimum(zz + .055, 0), 'alghazali': HEAD - .06}[who])
    if who == 'alghazali': turban &= ~((gaussian_filter(((lum > .3) & (sat < .4)).astype(np.float32), 6) > .45) & (y < HEAD + .10)) # his scarf comes up to it
    base = np.zeros_like(C); L = np.where(white, lum / .80, 1)
    if who == 'alfarabi':
        coat = cloth & ~white & (r > b * 1.9) & (lum > .27); trim = cloth & ~white & ~coat & ~turban
        med = float(np.median(lum[coat])); wool = lum / med
        base = np.where(coat[..., None], dye((.118, .110, .122), wool, 1.3), C)
        # carved leather becomes crimson silk; what stands up in it is gold thread
        hi = np.clip((lum - gaussian_filter(lum, 14)) * 9 + .12, 0, 1); tr = mix(dye((.26, .030, .038), lum / float(np.median(lum[trim]))), dye((.74, .52, .22), .7 + lum), hi[..., None])
        base = np.where(trim[..., None], tr, base); metal = np.where(trim, hi * .35, 0); rough = np.where(trim, .62 - .15 * hi, rough)
        shoe = cloth & (y < .10); base = np.where(shoe[..., None], dye((.055, .045, .042), lum / .3), base)
        shirt = white & ~turban; base = np.where(shirt[..., None], dye((.66, .61, .53), lum / .84, 1.4), base)
        base = np.where(turban[..., None], dye((.115, .108, .122), np.where(white, lum / .80, wool), 2.0), base)
    else:
        linen = cloth & ~turban & (gaussian_filter(((lum > (.42 if who == 'ibnsina' else .3)) & (sat < (.36 if who == 'ibnsina' else .4))).astype(np.float32), 2.5 if who == 'ibnsina' else 6) > .5) & (y > (.12 if who == 'ibnsina' else HEAD - .35)); med = float(np.median(lum[linen]))
        if who == 'ibnsina': # his embroidery stays: gold thread on crimson where it lies thick, on black wool elsewhere
            thread = cloth & ~turban & ~linen & (r > b * 1.12) & (lum > .2); sash = cloth & ~turban & ~linen & ~thread & (r > b * 1.35) & (r > g * 1.5)
            thick = np.clip((gaussian_filter((thread & ~sash).astype(np.float32), 26) - .10) / .10, 0, 1); hi = np.clip((lum - .2) / .22, 0, 1) * thread
            coat = cloth & ~turban & ~linen & ~sash; wool = lum / float(np.median(lum[coat & ~thread]))
            ground = mix(dye((.118, .110, .122), .75 + .25 * wool), dye((.21, .026, .034), .8 + .2 * wool), thick[..., None]); base = mix(ground, dye((.74, .52, .22), .45 + lum), hi[..., None])
        else: # plain man, plain wool: black coat, crimson robe under it, a thread of gold where the borders are woven
            under = cloth & ~turban & ~linen & (gaussian_filter((b > r * .8).astype(np.float32), 5) > .5) & (y > .13); sash = np.zeros_like(under); coat = cloth & ~turban & ~linen & ~under; wool = lum / float(np.median(lum[coat])); fine = lum - gaussian_filter(lum, 9)
            hi = np.clip(fine * 14 - .12, 0, 1) * coat * np.clip((gaussian_filter(np.abs(fine), 12) - .017) / .006, 0, 1); base = mix(dye((.118, .110, .122), np.clip(wool, .5, 1.6)), dye((.74, .52, .22), .8 + lum), hi[..., None])
            base = np.where(under[..., None], dye((.24, .030, .038), np.clip(lum / float(np.median(lum[under])), .5, 1.25)), base)
        base = np.where(sash[..., None], dye((.26, .030, .038), lum / max(.05, float(np.median(lum[sash]))) if sash.any() else lum), base); metal = np.where(coat, hi * .35, 0); rough = np.where(coat, .92 - .4 * hi, rough)
        base = np.where(linen[..., None], dye((.66, .61, .53), lum / med, 1.4), base); shoe = cloth & (y < .10) & (abs(x) < .2) & (lum < .3) & (zz > .05); base = np.where(shoe[..., None], dye((.055, .045, .042), lum / .15), base)
        base = np.where(turban[..., None], dye((.115, .108, .122), .8 + .35 * (lum - gaussian_filter(lum, 20)) / (gaussian_filter(lum, 20) + .05) * 2, 2.0), base)
    m = soft(cloth, .8); C = mix(C, base, m)
    # tiraz: the gold band on the upper sleeve that marked a man of the court
    IB = {}
    acc_ = j['accessors'][j['skins'][0]['inverseBindMatrices']]; bv = j['bufferViews'][acc_['bufferView']]; M = np.frombuffer(B, np.float32, acc_['count'] * 16, bv.get('byteOffset', 0) + acc_.get('byteOffset', 0)).reshape(-1, 4, 4)
    for i, n in enumerate(names): IB[n] = np.linalg.inv(M[i].T)[:3, 3]
    for s in ('Left', 'Right'):
        a, e = IB[s + 'Arm'], IB[s + 'ForeArm']; ax = e - a; Ln = np.linalg.norm(ax); ax /= Ln; q = was - a; t = q @ ax; o = q - t[..., None] * ax; an = np.arctan2(o @ np.cross(ax, [0, 0, 1.]), o[..., 2]) * .075
        on = cloth & (np.sign(x) == np.sign(a[0])) & (np.linalg.norm(o, axis=-1) < .19) & (abs(x) > abs(a[0]) + .02) & (y > .9); v = (t - Ln * .56) / .026
        band = on & (abs(v) < 1); edge = on & (abs(v) > .78) & (abs(v) < 1)
        # real ones carried an inscription. Ours is a chain of diamonds, so nothing pretends to be writing
        u = (an / .024) % 1; d = abs(u - .5) * 2 + abs(v) / .66
        ink = band & (((d < 1) & (d > .66)) | (d < .3))
        C[band] = np.array([.20, .024, .030]) * (.7 + .6 * ao[band])[:, None]; gold = edge | ink; C[gold] = np.array([.72, .50, .20]) * (.65 + .5 * ao[gold])[:, None]; metal[gold] = .35; rough[band] = .6
else:
    # linen that has been washed, not paper
    C = mix(C, C * np.array([.88, .85, .79]), soft(cloth & white))
    if who == 'ibnsina': # the coat is wool with gold thread: the wool loses its plastic shine, the thread keeps some
        gold = cloth & (r > b * 1.25) & (lum > .27) & ~white; metal = np.where(gold, .3, 0); rough = np.where(gold, .6, rough); C = mix(C, C * np.array([1.12, 1.02, .82]), soft(gold, .7))
        blue = cloth & (b > r * 1.25); C = mix(C, np.clip(mix(C, lum[..., None] * np.array([.80, 1.02, 1.50]), .5) * 1.25, 0, 1), soft(blue))
    if who == 'alghazali': C = mix(C, np.clip(C * 1.3, 0, 1), soft(cloth & (r > b * 1.3) & (lum < .3))) # his brown wool, light enough for its folds to show
    if who == 'alfarabi': coat = cloth & (r > b * 1.9) & (lum > .27); C = mix(C, mix(C, lum[..., None] * np.array([1.12, .98, .72]), .22), soft(coat)) # ochre, not mustard
C = C * (.6 + .4 * np.clip(ao * 1.15, 0, 1) ** .8)[..., None] # folds stay dark even in the court's own lamps
orm = np.stack([np.clip(ao * 1.05, 0, 1), rough, metal], -1)
NM = NM * 2 - 1; NM[..., :2] *= np.where(cloth, .8, 1)[..., None]; NM = NM / np.linalg.norm(NM, axis=-1, keepdims=True) * .5 + .5
# --- shape
if rival: # the tall cap: what shows above the turban is drawn up
    top = V[:, 1].max(); lo = {'alfarabi': 1.665, 'ibnsina': 1.68, 'alghazali': 1.67}[who]; cx = np.array([np.median(V[V[:, 1] > lo + .02, i]) for i in (0, 2)]); t = np.clip((V[:, 1] - lo) / (top - lo), 0, 1); near = np.clip((.105 - np.hypot(V[:, 0] - cx[0], V[:, 2] - cx[1])) / .035, 0, 1); near = near * near * (3 - 2 * near); up_ = near * np.clip(t * 2.2, 0, 1)
    R = R.copy(); R[:, 1] += .062 * up_; R[:, 2] -= .012 * up_
def smooth(V): n = np.zeros_like(V); f = np.cross(V[VF[:, 1]] - V[VF[:, 0]], V[VF[:, 2]] - V[VF[:, 0]]); [np.add.at(n, VF[:, i], f) for i in range(3)]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
n = N + (smooth(R) - smooth(V))[inv]; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
o = np.argsort(-D, 1)[:, :4]; w = np.take_along_axis(D, o, 1); w /= w.sum(1, keepdims=True)
# --- the file: his bones as they were, the new skin and pictures
def jpg(a, q): f = io.BytesIO(); Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f, 'JPEG', quality=q, subsampling=0); return f.getvalue()
blob = bytearray(); views, accs = [], []
def put(b): blob.extend(b'\0' * (-len(blob) % 4)); views.append({'buffer': 0, 'byteOffset': len(blob), 'byteLength': len(b)}); blob.extend(b); return len(views) - 1
def arr(a, kind, ct): accs.append({'bufferView': put(a.tobytes()), 'componentType': ct, 'count': len(a), 'type': kind, **({'min': a.min(0).tolist(), 'max': a.max(0).tolist()} if kind == 'VEC3' else {})}); return len(accs) - 1
ib = j['accessors'][j['skins'][0]['inverseBindMatrices']]; bv = j['bufferViews'][ib['bufferView']]; at = bv.get('byteOffset', 0) + ib.get('byteOffset', 0); keep = np.frombuffer(B, np.float32, ib['count'] * 16, at).reshape(-1, 16)
f4 = lambda a: a.astype(np.float32)
prim = {'attributes': {'POSITION': arr(f4(R[inv]), 'VEC3', 5126), 'NORMAL': arr(f4(n), 'VEC3', 5126), 'TEXCOORD_0': arr(f4(U), 'VEC2', 5126), 'JOINTS_0': arr(o.astype(np.uint8), 'VEC4', 5121), 'WEIGHTS_0': arr(f4(w), 'VEC4', 5126)}, 'indices': arr(F.astype(np.uint32).reshape(-1, 1), 'SCALAR', 5125), 'material': 0}
skin_ = {**j['skins'][0], 'inverseBindMatrices': arr(keep, 'MAT4', 5126)}
imgs = [{'name': n, 'mimeType': 'image/jpeg', 'bufferView': put(jpg(a, 93))} for n, a in (('colour', C), ('orm', orm), ('normal', NM))]
J = {'asset': {'version': '2.0'}, 'scene': j.get('scene', 0), 'scenes': j['scenes'], 'nodes': j['nodes'], 'skins': [skin_], 'meshes': [{'name': who + '-' + side, 'primitives': [prim]}], 'accessors': accs, 'bufferViews': views, 'images': imgs, 'textures': [{'source': i} for i in range(3)],
     'materials': [{'name': 'cloth', 'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicRoughnessTexture': {'index': 1}, 'metallicFactor': 1, 'roughnessFactor': 1}, 'occlusionTexture': {'index': 1}, 'normalTexture': {'index': 2}}], 'buffers': [{'byteLength': len(blob)}]}
js = json.dumps(J).encode(); js += b' ' * (-len(js) % 4); blob.extend(b'\0' * (-len(blob) % 4))
open(out, 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(js) + len(blob)) + struct.pack('<I', len(js)) + b'JSON' + js + struct.pack('<I', len(blob)) + b'BIN\0' + bytes(blob)); print(out, 'hair', int(hair.sum()), 'skin', int(skin.sum()))
