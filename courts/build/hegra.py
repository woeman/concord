"""Saga III at Hegra (Mada'in Salih, Saudi Arabia): a court cut into the red sandstone before a Nabataean tomb, in hard sun.
    AGORA=../../../Agora python3 hegra.py <desk|phone> <height> <samples> <out.exr> [crop]

The builders, the camera and the way a canyon wall is made are Agora's own (blender/saga-film in woeman/agora), read from a copy beside
this repo and never changed. The tomb fronts are modelled here as fine reliefs, from the real ones: two half crowsteps, a hollow
cornice, a low attic, horned capitals, and a gabled door with urns and an eagle. Everything is cut out of the wall it stands in.
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = os.environ.get('AGORA', os.path.join(HERE, '../../../Agora')); sys.path[:0] = [HERE, os.path.join(AGORA, 'blender/saga-film')]
from stage import *
import lastpool as canyon, saltroad as camp
from lastpool import sheet, smooth, line_noise, quick
from scipy.ndimage import gaussian_filter
ARENA = 'buried-treasury'          # Agora's own camera for this match
SUN = (-.60, -.42, .68)            # towards the sun: from the left and a little in front, so the tomb is raked by it. hegra.js must use the same
SIDE = .55                         # how much of the desert floor lies below the court
DRAFT = float(os.environ.get('DRAFT', 1)); F32 = np.float32


# ------------------------------------------------------------------ the rock
def rock(name, obj=False, cut=False, block=False):
    """Hegra's sandstone: red ochre in thin beds, dark varnish let down from the ledges, paler and pinker where a mason has dressed it."""
    k = Nodes(name); P = k.n('TexCoord').outputs['Object'] if obj else k.P; sx, sy, z = k.sep(P)
    a = k.noise(.30, 6, .6, vec=P); b = k.noise(2.3, 8, .66, vec=P); c = k.noise(24, 6, .72, vec=P)
    f = k.math('ADD', k.math('MULTIPLY', a, .6), k.math('MULTIPLY', b, .4))
    w = k.warp(P, .55, .45); l1 = k.noise(3.6, 5, .68, vec=w, stretch=(.09, .09, 1.)); l2 = k.noise(17, 4, .7, vec=w, stretch=(.05, .05, 1.)); l3 = k.noise(1.25, 4, .6, vec=w, stretch=(.10, .10, 1.))
    red, ochre, deep, pale = (.395, .108, .046), (.560, .218, .092), (.200, .050, .028), (.655, .345, .180)
    if cut: red, ochre = (.520, .185, .088), (.640, .285, .142)
    col = k.mix(k.ramp(f, .34, .66), red, ochre)
    col = k.mix(k.math('MULTIPLY', k.ramp(l3, .46, .64), .55), col, pale)                      # broad pale beds
    col = k.mix(k.math('MULTIPLY', k.ramp(l1, .50, .68), .55 if not cut else .38), col, deep)   # iron-dark ones
    col = k.mix(k.math('MULTIPLY', k.ramp(l2, .55, .70), .32), col, pale); col = k.mix(k.math('MULTIPLY', k.ramp(l2, .46, .32), .28), col, deep)
    s1 = k.noise(1.6, 6, .62, vec=P, stretch=(1, 1, .06), distort=.12); s2 = k.noise(7, 5, .66, vec=P, stretch=(1, 1, .04), distort=.10)
    if cut:
        v = k.math('ADD', k.math('MULTIPLY', k.math('SUBTRACT', s1, .5), 1.2), k.math('ADD', k.math('MULTIPLY', k.math('SUBTRACT', s2, .5), 1.1), k.attr('run')))
        vv = k.math('MULTIPLY', k.ramp(v, .30, .85), .62)
    else:
        v = k.math('ADD', k.attr('varn') if not block else .1, k.math('ADD', k.math('MULTIPLY', k.math('SUBTRACT', s1, .5), 1.25), k.math('MULTIPLY', k.math('SUBTRACT', s2, .5), 1.0)))
        vv = k.math('MULTIPLY', k.math('MULTIPLY', k.ramp(v, .42, .90), .80), k.math('SUBTRACT', 1, k.math('MULTIPLY', k.ramp(c, .52, .74), .4)))
        col = k.mix(k.math('MULTIPLY', k.attr('fresh'), .5), col, k.mix(b, (.58, .25, .115), (.72, .40, .215)))
    col = k.mix(vv, col, k.mix(b, (.060, .026, .020), (.150, .062, .040)))
    if not block and not cut: col = k.mix(k.math('MULTIPLY', k.attr('crev'), .75), col, (.060, .022, .014))
    if cut:                                                                                     # soot-dark corners and sand on the ledges
        ao = k.n('AmbientOcclusion', samples=6); ao.inputs['Distance'].default_value = .16; col = k.mix(k.ramp(ao.outputs['AO'], .82, .30, 0, .62), col, (.105, .040, .024))
        col = k.mix(k.math('MULTIPLY', k.attr('worn'), .55), col, k.mix(b, (.58, .28, .145), (.70, .40, .225)))
    up = k.sep(k.geo.outputs['Normal'])[2]; dust = k.math('MULTIPLY', k.ramp(up, .60, .94), k.ramp(k.noise(1.3, 6, .65, vec=P), .34, .62, .15, .85)); col = k.mix(dust, col, k.mix(b, (.56, .285, .14), (.68, .40, .215)))
    n = k.bump(k.math('ADD', l1, k.math('MULTIPLY', b, .6)), .30 if cut else .60, .06 if cut else .085); n = k.bump(l2, .35 if cut else .55, .018 if cut else .028, n)
    pit = k.ramp(k.voronoi(7.5, vec=k.warp(P, 3, .16)), .06, .34); pm = k.ramp(k.noise(.9, 5, vec=P), .50, .64); ph = k.mix(pm, (1, 1, 1), pit); n = k.bump(ph, .35 if cut else .75, .022 if cut else .05, n)
    if not cut: col = k.mix(.45, col, ph, 'MULTIPLY')
    else:                                                                                       # the mason's point, in slanting rows
        t = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL', wave_profile='SAW'); t.inputs['Scale'].default_value = 5.2; t.inputs['Distortion'].default_value = 3.2; t.inputs['Detail'].default_value = 3; t.inputs['Detail Scale'].default_value = 2.2; k.link(P, t.inputs['Vector'])
        n = k.bump(k.math('MULTIPLY', t.outputs[1], k.ramp(k.noise(.8, 4, vec=P), .30, .62)), .30, .010, n)
    n = k.bump(c, .50, .016, n); n = k.bump(k.noise(120, 3, .75, vec=P), .35, .004, n)
    return quick(k, k.principled(**{'Base Color': col, 'Roughness': k.math('SUBTRACT', .92, k.math('MULTIPLY', vv, .22)), 'Specular IOR Level': .25, 'Normal': n}), (.60, .285, .135, 1))


def desert(name='desert'):
    """Sand the colour of the rock it came from, combed by the wind, with darker grit in the hollows."""
    k = Nodes(name); a = k.noise(.32, 6, .6); b = k.noise(3.2, 7, .65); g = k.noise(130, 3, .75)
    col = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .6), k.math('MULTIPLY', b, .4)), .36, .64), (.500, .232, .105), (.640, .355, .180))
    col = k.mix(k.math('MULTIPLY', k.ramp(g, .52, .72), .32), col, (.27, .10, .045)); col = k.mix(k.math('MULTIPLY', k.ramp(k.noise(.12, 5, .6), .50, .66), .45), col, (.40, .160, .072))
    wave = k.n('TexWave', wave_type='BANDS', bands_direction='Y', wave_profile='SIN'); wave.inputs['Scale'].default_value = 1.25; wave.inputs['Distortion'].default_value = 5.5; wave.inputs['Detail'].default_value = 2.5; wave.inputs['Detail Scale'].default_value = .8
    mp = k.n('Mapping'); k.link(k.P, mp.inputs[0]); mp.inputs['Rotation'].default_value = (0, 0, .55); k.link(mp.outputs[0], wave.inputs['Vector']); open_ = k.math('MULTIPLY', k.ramp(k.noise(.28, 4), .46, .66), k.ramp(k.attr('open'), .0, 1.))
    n = k.bump(k.math('MULTIPLY', wave.outputs[1], open_), .42, .05); n = k.bump(b, .35, .05, n); n = k.bump(k.noise(14, 6, .7), .35, .015, n); n = k.bump(g, .40, .005, n)
    return quick(k, k.principled(**{'Base Color': col, 'Roughness': .95, 'Specular IOR Level': .15, 'Normal': n}), (.62, .36, .18, 1))


def weave(name, stripes, along='x', period=1., worn=.35, dust=(.50, .29, .15)):
    """Woven goat hair and wool: stripes = [(where it starts 0-1, colour), ...] repeated every `period` along the cloth."""
    k = Nodes(name); P = k.n('TexCoord').outputs['Object']; x, y, z = k.sep(P); q = {'x': x, 'y': y}[along]; b = k.noise(7, 6, .66, vec=P); c = k.noise(60, 4, .7, vec=P)
    t = k.math('FRACT', k.math('ADD', k.math('DIVIDE', q, period), k.math('MULTIPLY', k.math('SUBTRACT', k.noise(2.2, 4, vec=P), .5), .05 / period))); cr = k.n('ValToRGB'); k.link(t, cr.inputs[0]); e = cr.color_ramp; e.interpolation = 'CONSTANT'
    for i, (at, col) in enumerate(stripes): el = e.elements[i] if i < 2 else e.elements.new(at); el.position = at; el.color = (*col, 1)
    col = k.mix(.75, cr.outputs[0], k.mix(b, (.62, .60, .58), (1.30, 1.28, 1.24)), 'MULTIPLY'); col = k.mix(k.math('MULTIPLY', k.ramp(c, .52, .72), .30), col, (.03, .02, .015)); up = k.sep(k.geo.outputs['Normal'])[2]; col = k.mix(k.math('MULTIPLY', k.ramp(up, .55, .98), k.ramp(k.noise(3.1, 6, .65, vec=P), .48, .74, 0, worn)), col, dust)
    n = k.bump(k.noise(5, 5, .6, vec=P), .4, .03); n = k.bump(c, .7, .008, n); return k.finish(k.principled(**{'Base Color': col, 'Roughness': .94, 'Specular IOR Level': .12, 'Sheen Weight': .3, 'Normal': n}))


# ------------------------------------------------------------------ a tomb front, as one fine relief
def box(U, Z, u0, u1, z0, z1): return (U >= u0) & (U <= u1) & (Z >= z0) & (Z <= z1)

def inscription(w, h, px):
    """The words over the door. The first line is the real opening of these tombs' inscriptions, 'dnh kpr' dy 'bd', 'This is the tomb which ... made'; the rest has weathered past reading."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = int(w / px), int(h / px); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); font = os.environ.get('NABATAEAN', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'font/NotoSansNabataean.ttf'))
    if not os.path.exists(font): return np.zeros((H, W), F32)
    N = {'d': 0x10885, 'n': 0x10895, 'H': 0x10886, 'k': 0x1088F, 'p': 0x10898, 'r': 0x1089B, 'A': 0x10880, 'y': 0x1088C, 'E': 0x10897, 'b': 0x10883}; R = rng(3); rows = 2; s = H / (rows + .25)
    f = ImageFont.truetype(font, int(s * .92), layout_engine=ImageFont.Layout.BASIC); t = ''.join(' ' if c == ' ' else chr(N[c]) for c in 'dnH kprA dy Ebd')[::-1]; d.text(((W - d.textlength(t, font=f)) / 2, s * .12), t, 255, font=f)
    for i in range(1, rows):                      # below it only the strokes are left, and those are fading
        x = W * .05
        while x < W * .93: h = s * R.uniform(.25, .62); d.line([(x, s * (i + .75)), (x + R.normal(0, s * .10), s * (i + .75) - h)], 150, max(1, int(s * .07))); x += s * R.uniform(.16, .5)
    a = gaussian_filter(np.asarray(im, F32) / 255, .6); y, x = np.mgrid[0:H, 0:W]; fade = np.clip(1.15 - (y / s - .9) * .9 + 1.1 * fbm(x / W * 4, y / H * 3, octaves=4, seed=9), 0, 1); return np.where(y < s * 1.05, a, a * fade)[::-1]

def eagle(U, Z, s):
    """An eagle with its wings half open, its head gone, as they mostly are."""
    u, z = U / s, Z / s; o = np.zeros_like(U); body = 1 - (u / .17) ** 2 - ((z - .02) / .36) ** 2; o = np.maximum(o, np.sqrt(np.clip(body, 0, 1)) * .16)
    for sg in (-1, 1):
        q = sg * u; t = np.clip((q - .08) / .52, 0, 1); top = .26 + .10 * np.sin(t * 2.6); low = -.34 + .30 * t ** 1.5; on = smooth((top - z) / .04) * smooth((z - low) / .05) * smooth((q - .06) / .05) * smooth((.62 - q) / .05); feather = .5 + .5 * np.cos((q * 1.0 + (top - z) * .28) * 58); o = np.maximum(o, on * (.085 + .03 * (1 - t) + .018 * feather * smooth((top - .16 - z) / .06)))
    o = np.maximum(o, .09 * smooth((.13 - np.abs(u)) / .03) * smooth((z + .52) / .03) * smooth((-.26 - z) / .06)); return o * s

def urn(U, Z, s):
    u, z = np.abs(U) / s, Z / s; r = np.interp(z, [0, .05, .08, .16, .30, .46, .56, .62, .68, .74, .80], [.20, .20, .08, .09, .21, .24, .16, .08, .13, .14, .0]); return np.where((z > 0) & (z < .8) & (u < r), np.sqrt(np.clip(1 - (u / np.maximum(r, 1e-3)) ** 2, 0, 1)) * r * .8 * s, 0)


def tomb(name, w, h, mat, seed, at, normal, grand=True, base=0., door=(1.36, 2.35), px=.0125, recess=.0, steps=5, words=True, half=True):
    """A front w wide and h high. at: its foot in the middle (x, y, z). normal: which way it faces. base: the sill of the door."""
    px = px * DRAFT; u = np.arange(-w / 2 - .16, w / 2 + .161, px); z = np.arange(-.45, h + .12, px); U, Z = np.meshgrid(u.astype(F32), z.astype(F32)); D = np.zeros_like(U); A = np.abs(U); R = rng(seed)
    def put(m, d): np.copyto(D, np.maximum(D, d), where=m)
    q = h / 7.4; pw = .30 * w / 7.6 * (1. if grand else .9); e = w / 2 - .06
    zc = h * (.755 if grand else .70); za = h * (.620 if grand else .56); cap = .44 * q      # foot of the cornice, top of the main order, capital height
    body = .30 if grand else .22
    put(A < e, body * smooth((zc + .9 * q - Z) / .02))
    # pilasters
    cols = (e - pw - .02, e * .40) if grand else (e - pw - .02,)
    for c in cols:
        a = np.abs(A - c); put((a < pw) & (Z < za - cap) & (Z > -1), body + .13 * q ** .5); put((a < pw * 1.18) & (Z < .24 * q + base * .0) & (Z > -1), body + .17 * q ** .5); put((a < pw * 1.09) & (Z >= .24 * q) & (Z < .32 * q), body + .15 * q ** .5)
        t = np.clip((Z - (za - cap)) / cap, 0, 1); inn = (Z >= za - cap) & (Z < za); fl = pw * (1 + .46 * t ** 1.8)     # the horned capital: a hollow flare, a boss, and a plain slab over it
        put(inn & (a < fl) & (t < .80), body + (.13 + .15 * t ** 1.8) * q ** .5 - .05 * smooth(1 - np.abs(a - pw * .75) / (pw * .45)) * smooth((t - .35) * 4) * q ** .5); put(inn & (a < pw * .26) & (t > .30) & (t < .80), body + .25 * q ** .5)
        put(inn & (a < pw * 1.50) & (t >= .80), body + .27 * q ** .5); put(inn & (a < pw * 1.08) & (t < .09), body + .165 * q ** .5)
    # entablature: three quiet bands and a moulding
    b0 = za
    for dz, d in ((.17, .17), (.10, .20), (.30, .14), (.09, .22), (.07, .27)): put((A < e + .02) & (Z >= b0) & (Z < b0 + dz * q), body + d * q ** .5); b0 += dz * q
    # attic, with dwarf pilasters on the grand ones
    if grand:
        for c in cols: put((np.abs(A - c) < pw * .92) & (Z >= b0) & (Z < zc), body + .10); put((np.abs(A - c) < pw * 1.12) & (Z >= zc - .10 * q) & (Z < zc), body + .15)
    # the hollow Egyptian cornice
    ch = (.80 if grand else .62) * q; t = np.clip((Z - zc) / ch, 0, 1); roll = np.clip(1 - ((Z - zc) / (.075 * q)) ** 2, 0, 1); put((A < e + .03) & (np.abs(Z - zc) < .075 * q), body + .06 + .10 * np.sqrt(roll))
    put((A < e + .02 + .10 * t ** 2) & (Z >= zc) & (Z < zc + ch * .80), body + .02 + .40 * q ** .5 * (1 - np.sqrt(np.clip(1 - np.clip(t / .80, 0, 1) ** 2, 0, 1)))); put((A < e + .13) & (Z >= zc + ch * .80) & (Z < zc + ch), body + .46 * q ** .5)
    zt = zc + ch; top = h - zt
    if half:      # two great half stairways climbing to the corners
        n = steps; run = (e - .16 * w / 7.6) / n; k_ = np.clip(np.floor((A - .16 * w / 7.6) / run), -1, n - 1); put((Z >= zt) & (A < e + .06) & (Z < zt + top * (k_ + 1) / n), body + .16)
    else:         # a row of small crowsteps
        for r0 in ((0, .52), (.60, 1.)) if grand else ((0, 1.),):
            z0, z1 = zt + top * r0[0], zt + top * r0[1]; m = max(3, round(2 * e / ((z1 - z0) * 1.45))); pit = 2 * e / m; f = np.abs(((U + e) / pit) % 1 - .5) * 2; lv = 4; kk = np.floor((1 - f) * (lv + .6)); put((Z >= z0) & (A < e) & (Z < z0 + (z1 - z0) * np.clip(kk + .0, 0, lv) / lv), body + .12)
        if grand: put((A < e + .02) & (Z >= zt + top * .52) & (Z < zt + top * .60), body + .20)
    # the door: its own little temple front
    dw, dh = door[0] / 2, door[1]; s = dw / .68; jam = .20 * s; o = dw + jam
    put((A < o + .10 * s) & (Z > base - .02) & (Z < base + dh + .60 * s), body + .05); put((A > dw) & (A < o) & (Z > base - .02) & (Z < base + dh - .02), body + .16); put((A > dw - .02) & (A < o + .05 * s) & (Z > base + dh - .24 * s) & (Z < base + dh), body + .22); put((A > dw) & (A < o + .04 * s) & (Z > base - .02) & (Z < base + .14 * s), body + .19)
    for a, b_, d in ((0, .12, .20), (.12, .30, .16), (.30, .38, .25)): put((A < o + .06 * s + (.05 if a > .2 else 0)) & (Z >= base + dh + a * s) & (Z < base + dh + b_ * s), body + d)
    gz = base + dh + .38 * s; gw = o + .13 * s; gh = .50 * s; line = gz + gh * (1 - A / gw); put((Z >= gz) & (Z < line) & (A < gw), body + .12); put((Z >= gz) & (Z < line) & (Z > line - .105 * s) & (A < gw), body + .25)
    put((np.hypot(U, (Z - gz - .16 * s)) < .085 * s), body + .20)                                                         # a rosette in the gable
    top_ = gz + gh
    for sg in (-1, 1): put(np.abs(U - sg * (gw - .12 * s)) < .3 * s, np.where(urn(U - sg * (gw - .12 * s), Z - gz - .13 * s, .62 * s) > 0, body + .06 + urn(U - sg * (gw - .12 * s), Z - gz - .13 * s, .62 * s), 0)); put(box(U, Z, sg * (gw - .12 * s) - .12 * s, sg * (gw - .12 * s) + .12 * s, gz, gz + .14 * s), body + .2)
    if grand: g = eagle(U, Z - top_ - .20 * s, .56 * s); put(g > .004, body + .05 + g * 1.2)
    # the panel for the words
    if words:
        pw_, ph_ = 1.62, .50; pz = za - ph_ - .11; on = box(U, Z, -pw_ / 2, pw_ / 2, pz, pz + ph_); fr = box(U, Z, -pw_ / 2 - .07, pw_ / 2 + .07, pz - .07, pz + ph_ + .07) & ~on; put(fr, body + .055); np.copyto(D, body - .03, where=on)
        im = inscription(pw_ * .94, ph_ * .90, px); H, W = im.shape; i0, j0 = np.searchsorted(z, pz + ph_ * .05), np.searchsorted(u, -pw_ * .47); D[i0:i0 + H, j0:j0 + W] -= .055 * im[:D.shape[0] - i0, :D.shape[1] - j0]
    # weather: corners rounded, the foot scoured by blown sand, pieces gone along the beds
    fb = lambda sc, o_, sd: fbm(U * sc + seed, Z * sc, octaves=o_, seed=seed + sd)
    scour = np.clip(.95 - Z / (1.0 * q) + .75 * fb(.8, 5, 1), 0, 1) * (np.abs(U) > dw * 1.0); wear = np.clip(.05 + .9 * np.clip(fb(.55, 5, 2) - .10, 0, 1) + .70 * scour, 0, 1)
    soft = gaussian_filter(D, .012 / px); rough = gaussian_filter(D, .085 / px); D = soft * (1 - wear) + rough * wear; bed = np.clip(line_noise((Z + .05 * fb(.5, 3, 4) * 2) * 9, seed + 5), -1, 1)
    D = D - .10 * scour * np.clip(.5 + 1.2 * fb(1.7, 5, 3), 0, 1.4) - .030 * wear * (.5 + .5 * bed) + .006 * fb(3.5, 4, 6) - .07 * np.clip((fb(1.1, 6, 7) - .52) * 5, 0, 1)
    # the way in
    way = (A < dw) & (Z > base) & (Z < base + dh); edge = way & ~((A < dw - 2 * px) & (Z > base + 2 * px) & (Z < base + dh - 2 * px)); D = np.where(way, np.where(edge, -.95, -1.1), D)
    n = np.array([normal[0], normal[1], 0.]); n /= np.linalg.norm(n); t = np.array([-n[1], n[0], 0])
    P = np.array(at)[None, None] + U[..., None] * t + D[..., None] * n + Z[..., None] * np.array([0, 0, 1.])
    camp.sheet(name, P[..., 0], P[..., 1], P[..., 2], mat, keep=D > -1., attrs={'worn': wear * .8, 'run': np.clip(.18 + .5 * np.exp(-np.maximum(0, zc - Z) / (.8 * q)) * (Z < zc) + .35 * (Z > zc + ch * .5), 0, 1)})
    return dict(at=np.array(at, float), n=n, t=t, w=w, h=h)


def carve(o, fronts, seed=4):
    """Cut the wall back to each front, so it stands in a dressed recess with living rock all round it."""
    def f(x, y, z):
        P = np.stack([x, y, z], -1).astype(np.float64); fresh = np.zeros(len(P), F32)
        for i, T in enumerate(fronts):
            q = P - T['at']; u, d, v = q @ T['t'], q @ T['n'], q[:, 2]; hw, hh = T['w'] / 2 + .05, T['h'] + .05; near = (np.abs(d) < 4.5) & (np.abs(u) < hw + 1.6) & (v < hh + 1.7) & (v > -2)
            out = np.maximum(np.abs(u) - hw, v - hh); rim = .40 + .20 * fbm(u * .7, v * .7 + 9 * i, octaves=4, seed=seed + i); k = smooth(1 - out / 1.5); d2 = np.where(out > 0, d * (1 - k) + np.maximum(d, rim) * k, d); s = smooth((out + .05) / .06); d2 = d2 * s + (-.04) * (1 - s); d2 = np.where(out > .02, np.maximum(d2, rim * np.minimum(1, k * 3)), d2)
            P = np.where(near[:, None], P + (d2 - d)[:, None] * T['n'], P); fresh = np.where(near & (out < .12), 1, fresh)
        f.fresh = fresh; return P.T
    camp.edit(o, f); a = o.data.attributes['varn']; v = np.zeros(len(a.data), F32); a.data.foreach_get('value', v); a.data.foreach_set('value', np.where(f.fresh > 0, -.3, v).astype(F32)); return o


# ------------------------------------------------------------------ the ground
FIRES = ((-1.78, 8.35, .85, .62), (1.78, 8.35, .85, .62), (-5.0, -5.1, -.045, .86), (5.0, -5.1, -.045, .86))      # x, y, foot, size; hegra.js burns the same
CIST = (-8.15, -5.95, -3.6, 2.6)          # the cistern: x0, x1, y0, y1
def inside(x, y): return np.minimum(np.minimum(x - CIST[0], CIST[1] - x), np.minimum(y - CIST[2], CIST[3] - y))

def ground(x, y):
    """Sand over the court's ledge of rock, heaped against the walls and thinning towards the front."""
    out = np.maximum(np.abs(x) - 5.5, np.maximum(-y - 5.9, y - 9)); near = smooth(1 - out / 1.2)
    z = -.16 + .10 * fbm(x * .22, y * .22, octaves=4, seed=21) + .035 * fbm(x * .9, y * .9, octaves=4, seed=22) - .55 * smooth((-y - 6.2) / 3.5) + .13 * np.maximum(0, np.abs(x) - 7.8) ** 1.1 * smooth((y + 3) / 4) + .55 * smooth((y - 7.6) / 2.2) * smooth((np.abs(x) - 2.6) / 2.2)
    z = z * (1 - near) + near * (-.115 + .02 * fbm(x * .8, y * .8, octaves=3, seed=23)); d = inside(x, y); return np.where(d > -.30, np.where(d > -.05, -1.6, np.minimum(z, -.12)), z)


def build():
    s = start(); s.cycles.max_bounces = 7; s.cycles.diffuse_bounces = 4; light_groups('day', 'fire')
    sky(SUN, strength=.62, sun=6.2, size=.010, colour=(1., .90, .74), zenith=(.10, .27, .66), horizon=(.62, .66, .74), power=.5)
    R = rng(5); wallm = rock('rock'); cutm = rock('dressed', cut=True); block = rock('block', obj=True, block=True); sandm = desert()
    pale = stone('pale', (.80, .60, .42), (.64, .45, .29), stain=(.33, .17, .09), rough=.84, dust=.22, pits=.55, island=.42, crack=.35, edge=.3); trim = stone('trim', (.50, .245, .13), (.34, .145, .075), stain=(.15, .06, .035), scale=1.2, dust=.30, pits=.8, island=.5, crack=.5)
    way = stone('way', (.63, .385, .23), (.46, .25, .135), stain=(.22, .10, .055), scale=.9, dust=.50, island=.5, sandy=-.13, crack=.6)

    # ---- the court, its paving and the stair to the tomb
    court_floor(pale, trim)
    C, S = [], []
    def lay(x0, x1, y0, y1, w, z=-.125):
        y = y0
        while y < y1 - .05:
            d = min(R.uniform(.75, 1.2), y1 - y); d = y1 - y if y1 - y - d < .3 else d; x = x0
            while x < x1 - .05:
                e = min(R.uniform(.8, 1.4) * w, x1 - x); e = x1 - x if x1 - x - e < .3 else e
                C.append((x + e / 2, y + d / 2, z + R.normal(0, .008))); S.append((e - .025, d - .025, .16)); x += e
            y += d
    lay(3.95, 5.5, -5.6, 5.7, 1.); lay(-5.5, -3.95, -5.6, 5.7, 1.); lay(-3.95, 3.95, 4.72, 5.7, 1.1); lay(-3.95, 3.95, -5.6, -4.72, 1.1)
    blocks('paving', C, S, way, wear=.024, bump=.008, cuts=(6, 6, 3), seed=3, chip=.55); joint_bed(-5.6, 5.6, -5.7, 5.8, sandm, z=-.085)
    C, S = [], []
    for i in range(5):
        y0 = 5.75 + i * .40; w = 2.7 - .10 * i; cu = np.sort(np.concatenate([[-w, w], np.linspace(-w, w, 6)[1:-1] + R.normal(0, .12, 4)]))
        for a, b in zip(cu[:-1], cu[1:]): C.append(((a + b) / 2, y0 + 1.0, .17 * (i + 1) - .24)); S.append((b - a - .010, 2.0, .48))
    blocks('stair', C, S, way, wear=.030, bump=.010, cuts=(8, 8, 5), seed=6, chip=.7)
    mesh('terrace', [(-2.3, 7.35, .845), (2.3, 7.35, .845), (2.3, 11.6, .845), (-2.3, 11.6, .845)], [(0, 1, 2, 3)], way)

    # ---- the tomb fronts, and the wall they are cut from
    big = tomb('tomb', 8.2, 7.6, cutm, 11, (0, 9.75, 0), (0, -1), base=.85, door=(1.40, 1.90), px=.0105)
    nl, nr = (.86, -.51), (-.86, -.51)
    left = tomb('tomb-l', 4.3, 5.35, cutm, 23, (-8.95, 4.15, 0), nl, grand=False, base=.45, door=(.92, 1.50), half=True, words=False)
    right = tomb('tomb-r', 4.3, 5.35, cutm, 37, (8.95, 4.15, 0), nr, grand=False, base=.45, door=(.92, 1.50), half=False, words=False)
    small = tomb('tomb-s', 3.0, 3.9, cutm, 41, (11.7, -.9, -.05), (-.84, -.54), grand=False, base=.30, door=(.72, 1.15), half=False, words=False)
    path = [(-24, -6.5), (-19, -5.6), (-15.2, -4.6), (-12.6, -2.6), (-11.2, .2), (-9.6, 3.0), (-8.0, 6.0), (-6.7, 8.6), (-4.8, 9.5), (-2.4, 9.5), (0, 9.5), (2.4, 9.5), (4.8, 9.5), (6.7, 8.6), (8.0, 6.0), (9.6, 3.0), (11.2, .2), (12.6, -2.4), (15.4, -4.2), (19, -5.0), (24, -5.5)]
    w = canyon.wall('cliff', path, wallm, 131, high=10.2, ds=.045 * DRAFT, side=-1, lean=.05, major=(3.2, 6.8), bulge=1.0, foot=-1.0, flare=.7, varnish=-.02, top=(.90, 1.), scale=.8, low=((0, 6, 11, 15, 20, 24, 40, 44, 49, 53, 60), (.42, .50, .62, .66, .80, 1.12, 1.12, .84, .70, .60, .45)))
    carve(w, [big, left, right, small])
    for T, dw, dh, b in ((big, 1.5, 1.95, .85), (left, 1., 1.55, .45), (right, 1., 1.55, .45), (small, .8, 1.2, .3)):      # the chambers behind the doors
        c, n, t = T['at'], T['n'], T['t']; p = lambda u, d, z: tuple(c + u * t + d * n + np.array([0, 0, z])); W = dw * .5 + .9
        mesh('room', [p(-W, -1.0, b), p(W, -1.0, b), p(W, -4.4, b), p(-W, -4.4, b), p(-W, -1.0, b + dh + .5), p(W, -1.0, b + dh + .5), p(W, -4.4, b + dh + .5), p(-W, -4.4, b + dh + .5)], [(0, 1, 2, 3), (2, 3, 7, 6), (0, 3, 7, 4), (1, 2, 6, 5), (4, 5, 6, 7)], block)
    return s, dict(R=R, stonem=rock('loose', obj=True, block=True), dressed=rock('godblock', obj=True, block=True), wall=wallm, cut=cutm, block=block, sand=sandm, trim=trim, way=way, pale=pale, big=big, left=left, right=right, small=small)


def dress(s, m):
    R = m['R']; block, sandm, trim, way, cutm = (m[k] for k in ('block', 'sand', 'trim', 'way', 'cut'))
    g = .055 * DRAFT
    X, Y = np.meshgrid(np.arange(-26, 26, g), np.arange(-15, 12, g)); sheet('ground', X, Y, ground(X, Y), sandm, {'open': smooth((np.maximum(np.abs(X) - 7.5, -Y - 7)) / 4)})
    # behind the walls the desert goes on, with more outcrops standing in it
    def far(x, y):
        z = 3.6 + .8 * fbm(x * .10, y * .10, octaves=5, seed=61) + .2 * fbm(x * .5, y * .5, octaves=4, seed=62)
        for cx, cy, rx, ry, hh, sd in ((-20, 34, 7, 5, 7, 1), (17, 38, 9, 6, 8, 2), (-38, 46, 9, 8, 11, 3), (40, 40, 8, 9, 9, 4), (2, 52, 10, 6, 8, 5), (-27, 20, 4, 5, 4, 6), (29, 19, 5, 4, 4.5, 7)):
            d = np.hypot((x - cx) / rx, (y - cy) / ry) + .22 * fbm(x * .35, y * .35, octaves=5, seed=70 + sd); z = z + hh * smooth((1 - d) / .28) * (1 + .12 * fbm(x * .8, y * .8, octaves=4, seed=80 + sd))
        return np.where((np.abs(x) < 9.5 + np.maximum(0, 6 - y) * 9) & (y < 14.5), -6, z)
    X, Y = np.meshgrid(np.arange(-60, 60, .16 * DRAFT), np.arange(2, 78, .16 * DRAFT)); Z = far(X, Y); f = np.zeros_like(Z, F32); sheet('far', X, Y, Z, m['wall'], {'varn': f, 'lam': f, 'fresh': f, 'crev': f, 'tone': f})
    # a dome of rock over the right-hand cliff, where its top would show how thin it is
    X, Y = np.meshgrid(np.arange(11.6, 30, .06 * DRAFT), np.arange(-5.5, 12, .06 * DRAFT)); d = np.hypot((X - 20.5) / 7.6, (Y - 3.2) / 7.4) + .10 * fbm(X * .4, Y * .4, octaves=5, seed=95); d = np.maximum(d, 0); f = np.zeros_like(X, F32)
    Z = 4.6 + 5.6 * np.sqrt(np.clip(1 - d ** 2.4, 0, 1)); q = Z + .5 * fbm(X * .25, Y * .25, octaves=3, seed=96); Z = Z + .16 * (np.floor(q * 1.3) + smooth(((q * 1.3) % 1) / .30) - q * 1.3) + .22 * fbm(X * .8, Y * .8, octaves=6, seed=97)
    camp.sheet('dome', X, Y, Z, m['wall'], keep=d < 1.02, attrs={'varn': f + .1, 'lam': f, 'fresh': f, 'crev': f, 'tone': f})
    # ---- the cistern the Nabataeans were known for: cut in the rock, filled by a channel
    x0, x1, y0, y1 = CIST; bed = stone('bed', (.34, .24, .14), (.17, .13, .08), dust=0, pits=.3, island=0, edge=0, damp=-.35); pool = water('pool', (.34, .60, .52), wave=.09, depth=.85)
    q = lambda z: [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    mesh('bed', q(-1.15), [(0, 1, 2, 3)], bed); mesh('pool', q(-.36), [(0, 1, 2, 3)], pool, index=1)
    C, S = [], []
    for i in range(3):
        z = -.93 + i * .33
        for xx in np.arange(x0 + .5, x1, 1.0): C += [(xx + .1 * (i % 2), y0 - .12, z), (xx, y1 + .12, z)]; S += [(.99, .36, .325)] * 2
        for yy in np.arange(y0 + .5, y1, 1.0): C += [(x0 - .12, yy, z), (x1 + .12, yy + .1 * (i % 2), z)]; S += [(.36, .99, .325)] * 2
    blocks('cistern', C, S, bed, wear=.03, bump=.012, cuts=(6, 6, 5), seed=31, chip=.6)
    C, S = [], []
    for yy in np.arange(y0 - .1, y1 + .3, .98): C += [(x0 - .22, yy, -.045), (x1 + .22, yy, -.045)]; S += [(.50, .965, .17)] * 2
    for xx in np.arange(x0 + .32, x1, .92): C += [(xx, y0 - .22, -.045), (xx, y1 + .22, -.045)]; S += [(.90, .50, .17)] * 2
    blocks('coping', C, S, trim, wear=.035, bump=.012, cuts=(7, 7, 4), seed=33, chip=.7)

    gz = lambda x, y: float(ground(np.array([x * 1.]), np.array([y * 1.]))[0]); from sealeddoor import rubble as chips
    # ---- what has come off the cliffs
    def foot(R):
        q = R.random() * 14; sg = R.choice((-1, 1)); x, y = (np.interp(q, [0, 4, 8, 11, 14], [14., 11.6, 9.2, 7.4, 4.4]), np.interp(q, [0, 4, 8, 11, 14], [-4.6, -.8, 3.6, 7.2, 8.9])); d = R.random() ** 2 * 1.7; return sg * (x - d * .8 - .1), y - d * .5
    chips('talus', 330, foot, block, (.04, .62), 5, gz); chips('grit', 700, lambda R: (R.choice((-1, 1)) * R.uniform(5.6, 13), R.uniform(-11, 7)), block, (.015, .13), 6, gz); chips('front', 260, lambda R: (R.uniform(-13, 13), R.uniform(-12, -6)), block, (.015, .16), 7, gz)
    chips('swept', 90, lambda R: (R.choice((-1, 1)) * R.uniform(3.95, 5.5), R.uniform(-5.6, 5.6)), block, (.010, .05), 8, lambda x, y: -.045)
    kit = [canyon.fallen('boulder', 700 + i, m['stonem'], 30) for i in range(5)]
    for i, (x, y, r_) in enumerate(((-10.6, -1.7, .85), (-11.6, -3.0, .5), (12.9, -4.6, .8), (10.3, .9, .5), (-7.4, 6.7, .5), (6.6, 8.0, .42), (-14.5, -7.2, 1.2), (14.6, -8.0, 1.0), (-9.4, -8.8, .55), (8.6, -9.6, .45))): instance(kit[i % 5], (x, y, gz(x, y) + r_ * .22), (R.normal(0, .2), R.normal(0, .2), i * 1.9), r_)

    # ---- fire for the dead: horned altars at the corners of the court and at the tomb's sill
    coal = glow('coal', (1., .20, .03), 5); ash = plain('ash', (.10, .085, .075), .95)
    def altar(x, y, z, k_):
        blocks('altar', [(x, y, z + a * k_) for a in (.07, .40, .74, .83)], [(a * k_, a * k_, b * k_) for a, b in ((.62, .14), (.44, .56), (.54, .10), (.62, .10))], cutm2, wear=.022, bump=.004, cuts=(7, 7, 6), seed=int(abs(x * 7 + y)) + 1)
        blocks('horns', [(x + a * .25 * k_, y + b * .25 * k_, z + .93 * k_) for a in (-1, 1) for b in (-1, 1)], (.11 * k_, .11 * k_, .13 * k_), cutm2, wear=.03, bump=.003, cuts=(5, 5, 5), seed=3); blocks('ash', [(x, y, z + .885 * k_)], (.42 * k_, .42 * k_, .03), ash, wear=.01, bump=.006, cuts=(7, 7, 3))
        chips('coals', 34, lambda R: (x + R.normal(0, .09) * k_, y + R.normal(0, .09) * k_), coal, (.03, .085), 3, lambda a, b: z + .90 * k_); lamp((x, y, z + 1.35 * k_), 26, (1., .56, .22), .12)
    cutm2 = m['trim']
    for x, y, z, k_ in FIRES: altar(x, y, z, k_)
    # ---- the Tablet of Destinies, standing where the dead man should be
    lap = Nodes('lapis'); q = lap.mix(lap.noise(5, 7, .6), (.010, .040, .20), (.03, .13, .42)); q = lap.mix(lap.ramp(lap.noise(30, 5, .7), .64, .70), q, (.62, .42, .14)); lap = lap.finish(lap.principled(**{'Base Color': q, 'Roughness': .30})); gold = metal('gold', (.95, .60, .18), (.35, .19, .06), .24, .3); sign = glow('sign', (1., .60, .17), 1.5)
    ty, tz = 9.15, .86; blocks('tablet', [(0, ty, tz + .95)], (.74, .13, 1.12), lap, wear=.05, bump=.003, cuts=(8, 4, 10), seed=4); blocks('stand', [(0, ty, tz + .10), (0, ty, tz + .28)], [(1.02, .46, .20), (.86, .36, .17)], trim, wear=.03, bump=.005, cuts=(8, 5, 4), seed=5)
    blocks('frame', [(sg * .40, ty - .01, tz + .95) for sg in (-1, 1)] + [(0, ty - .01, tz + .38), (0, ty - .01, tz + 1.53)], [(.07, .19, 1.22)] * 2 + [(.88, .19, .07)] * 2, gold, wear=.02, bump=.002, cuts=(4, 4, 8), seed=6)
    C, S = [], []; g2 = rng(12)
    for i in range(11):
        x = -.29
        while x < .28: a = g2.uniform(.018, .06); C.append((x + a / 2, ty - .069, tz + 1.42 - i * .092 + g2.normal(0, .004))); S.append((a, .012, g2.uniform(.012, .045))); x += a + .014
    blocks('signs', C, S, sign, wear=.003, bump=0, cuts=(3, 3, 3)).lightgroup = 'fire'
    lamp((0, 10.3, 2.35), 45, (1., .60, .26), .2); lamp((0, 8.7, 2.2), 8, (1., .70, .36), .15)
    for T in (m['left'], m['right'], m['small']): lamp(tuple(T['at'] - T['n'] * 2.2 + np.array([0, 0, 1.1])), 26, (1., .55, .22), .15)

    # ---- the god-blocks: three plain standing stones, which is how the Nabataeans pictured a god
    for i, (x, h_, w_) in enumerate(((-4.35, 1.05, .46), (-3.72, 1.42, .54), (-3.08, .92, .42))): blocks('betyl', [(x, 8.55, .28 + h_ / 2)], (w_, .34, h_), m['dressed'], wear=.03, bump=.008, cuts=(8, 6, 14), seed=70 + i)
    blocks('betyl-step', [(-3.72, 8.5, .10), (-3.72, 8.55, .23)], [(2.3, .95, .30), (2.0, .70, .14)], way, wear=.03, bump=.010, cuts=(12, 7, 5), seed=74)

    # ---- the cistern's jars, and the caravan resting
    clay = stone('clay', (.60, .30, .165), (.40, .175, .09), scale=3, dust=.3, pits=.2, island=0, crack=.15, edge=.1)
    jar = lathe('jar', [(.05, 0), (.17, .04), (.30, .28), (.33, .52), (.25, .78), (.12, .90), (.11, .98), (.16, 1.04), (.13, 1.04), (.09, .95), (.02, .8)], clay, 44, .03); jug = lathe('jug', [(.10, 0), (.13, .02), (.22, .20), (.23, .34), (.15, .50), (.07, .58), (.07, .68), (.10, .72), (.08, .72), (.05, .66), (.02, .5)], clay, 40, .03)
    for o in (jar, jug): o.location = (0, 0, -700)
    for o, x, y, a, k_ in ((jar, -8.75, -2.2, 0, .9), (jar, -9.15, -1.55, .05, 1.0), (jug, -8.7, -1.45, 0, 1.), (jug, -5.55, 2.2, 0, .85), (jar, -8.6, 1.9, 1.35, .85), (jar, 5.9, 6.0, .04, .95), (jar, 6.5, 6.35, -.05, .8), (jug, 5.75, 5.45, 0, .9)): z = -.045 if -5.6 < x < 0 else gz(x, y); instance(o, (x, y, z + (.25 if a > 1 else -.02)), (a, 0, x), k_)
    BL, CR, RD, OC, IN = (.022, .015, .012), (.52, .42, .29), (.33, .028, .018), (.50, .235, .055), (.030, .062, .105); goat = weave('tent', [(0, BL), (.74, CR), (.79, BL), (.84, CR), (.89, BL)], 'y', .95, .12); wood = camp.stone('pole', (.30, .19, .11), (.15, .085, .05), scale=3, dust=.2, pits=.1, edge=0, island=.4, crack=.3); cord = camp.rope_mat('cord')
    post = [((7.3, -.9), 1.75), ((10.6, -1.7), 1.9), ((10.4, 1.4), 2.15), ((7.1, 2.0), 1.95)]; tops = [(x, y, gz(x, y) + h_) for (x, y), h_ in post]; awning('awning', tops, goat, .42, 5, 2)
    for ((x, y), h_), (cx, cy) in zip(post, ((-1, -1), (1, -1), (1, 1), (-1, 1))): z = gz(x, y); tube('pole', [(x, y, z - .2), (x + .02, y, z + h_ * .5), (x, y, z + h_ + .12)], .045, wood, 9); camp.rope('guy', np.array([(x, y, z + h_), (x + cx * .95, y + cy * .8, gz(x + cx * .95, y + cy * .8))]), .014, cord)
    rug = weave('rug', [(0, RD), (.30, BL), (.35, OC), (.43, BL), (.48, RD), (.62, CR), (.66, IN), (.80, CR), (.84, RD)], 'x', .66, .3); u, v = np.meshgrid(np.linspace(7.9, 9.9, 90), np.linspace(-.7, 1.1, 80)); sheet('rug', u, v, ground(u, v) + .035 + .012 * fbm(u * 2, v * 2, octaves=3, seed=3), rug)
    sack = weave('sack', [(0, (.36, .22, .12)), (.62, BL), (.70, RD), (.80, BL), (.88, (.36, .22, .12))], 'x', .9, .3)
    for i, (x, y, a, k_, z) in enumerate(((9.5, .95, .3, .62, 0), (8.85, 1.25, -.2, .66, 0), (9.2, 1.1, .1, .6, .36), (10.0, .2, 1.4, .60, 0))): o = canyon.fallen('sack', 900 + i, sack, 22); o.location = (x, y, gz(x, y) + z + .20 * k_); o.rotation_euler = (0, 0, a); o.scale = (.62 * k_ / .6, .5 * k_ / .6, .62 * k_ / .6)
    camels = [camp.make_camel(camp.coat('coat', (.23, .105, .042), (.56, .32, .145)), 1), camp.make_camel(camp.coat('coat2', (.34, .195, .095), (.66, .46, .27)), 2)]
    cloths = [weave('cloth', [(0, RD), (.34, BL), (.40, CR), (.46, OC), (.56, CR), (.62, BL), (.68, RD)], 'x', .46, .22), weave('cloth2', [(0, IN), (.30, OC), (.35, BL), (.40, RD), (.50, BL), (.55, OC), (.60, IN)], 'x', .44, .22)]
    def blanket(o, mat):
        me = o.data; v = np.zeros(len(me.vertices) * 3, F32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); q = np.zeros(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', q); q = q.reshape(-1, 4); nn = np.zeros_like(v); fn = np.cross(v[q[:, 2]] - v[q[:, 0]], v[q[:, 3]] - v[q[:, 1]])
        for i in range(4): np.add.at(nn, q[:, i], fn)
        nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; nn *= np.sign((nn * (v - (0, 0, .5))).sum(1).mean()); w = .02 * fbm(v[:, 0] * 6, v[:, 1] * 6, v[:, 2] * 6, 3, 9); keep = (np.abs(v[:, 0] + .09) < .44 + w) & (v[:, 2] > .46 + w); c = camp.thicken(mesh('blanket', v + nn * .022, q[keep[q].all(1)], mat, smooth=True), .02); c.location = (0, 0, -670); return c
    robes = [blanket(c, k_) for c, k_ in zip(camels, cloths)]
    for x, y, a, i, k_ in ((8.4, -3.5, 2.55, 0, 1.12), (10.6, -4.5, 2.2, 1, 1.06), (9.9, -6.6, 2.9, 0, 1.02), (-9.6, -5.3, .35, 1, 1.05)): z = gz(x, y) - .03; instance(camels[i], (x, y, z), (0, 0, a), k_); instance(robes[i], (x, y, z), (0, 0, a), k_)

    # ---- umbrella thorns, the tree of this valley
    from housestone import msasa, leaf_mat, bark_mat
    leaf = leaf_mat('thorn', (.075, .100, .030), (.165, .185, .060), (.26, .22, .085)); bark = bark_mat('bark', (.10, .065, .045), (.25, .17, .115))
    tree = [msasa(31, bark, leaf, 3.9, 2.6, 26000), msasa(57, bark, leaf, 3.3, 2.1, 20000)]
    for x, y, i, a, k_ in ((-12.2, -7.4, 0, .4, 1.05), (12.9, -7.6, 1, 2.2, 1.1), (-7.2, 7.3, 1, 1.2, .62)): instance(tree[i], (x, y, gz(x, y)), (0, 0, a), k_)


if __name__ == '__main__':
    which, height, samples, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    crop = tuple(map(float, sys.argv[5].split(','))) if len(sys.argv) > 5 and sys.argv[5] else None
    import time; t = time.time(); s, m = build(); dress(s, m); print('built', round(time.time() - t, 1), flush=True)
    shoot(ARENA, which, height, out, samples, crop); print('done', round(time.time() - t, 1))
