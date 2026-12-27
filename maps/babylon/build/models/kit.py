"""A small modelling kit for the Babylon map. Shapes are built as plain polygons, painted by procedural materials in Blender,
then colour and soft shadow are baked into one picture and the lot is written as a small GLB that Vassalia can read.

    pip install bpy numpy pillow      (Blender 5 as a Python module)

Axes while modelling: x right, y away from the viewer, z up. One unit is about ten metres.
"""
import json, math, os, struct, io
import bpy, numpy as np
from mathutils import Matrix, Vector
from PIL import Image

T, pi = math.tau, math.pi

class Shape:
    """Polygons with a material name each, and picture coordinates where a material needs them."""
    def __init__(s): s.v, s.f, s.m, s.uv, s.smooth = [], [], [], [], []; s.M = Matrix(); s.stack = []
    def push(s, x=0, y=0, z=0, turn=0, k=1): s.stack.append(s.M.copy()); s.M = s.M @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Scale(k, 4); return s
    def tilt(s, a, axis='X'): s.M = s.M @ Matrix.Rotation(a, 4, axis); return s
    def pop(s): s.M = s.stack.pop(); return s
    def poly(s, pts, mat, uv=None, smooth=False):
        b = len(s.v); s.v += [tuple(s.M @ Vector(p)) for p in pts]; s.f.append(tuple(range(b, b + len(pts)))); s.m.append(mat); s.uv.append(uv); s.smooth.append(smooth)
    def mesh(s, pts, faces, mat, smooth=True):
        b = len(s.v); s.v += [tuple(s.M @ Vector(p)) for p in pts]
        for f in faces: s.f.append(tuple(b + i for i in f)); s.m.append(mat); s.uv.append(None); s.smooth.append(smooth)
    # a box standing on z, tapered by t (top size over bottom size); faces may be left out with skip
    def box(s, x, y, z, w, d, h, mat, t=1, top=None, turn=0, skip='b', ty=None):
        ty = t if ty is None else ty; s.push(x, y, z, turn); a, b, c, e = w / 2, d / 2, w / 2 * t, d / 2 * ty
        B, Tt = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)], [(-c, -e, h), (c, -e, h), (c, e, h), (-c, e, h)]
        for i, n in enumerate('frkl'):
            if n in skip: continue
            j = (i + 1) % 4; s.poly([B[i], B[j], Tt[j], Tt[i]], mat)
        if 't' not in skip: s.poly(Tt, top or mat)
        if 'b' not in skip: s.poly(B[::-1], mat)
        s.pop()
    def cyl(s, x, y, z, r, h, mat, n=16, r2=None, top=None, cap=True, sm=True, a0=0):
        r2 = r if r2 is None else r2; A = [a0 + T * i / n for i in range(n)]
        lo, hi = [(x + r * math.cos(a), y + r * math.sin(a), z) for a in A], [(x + r2 * math.cos(a), y + r2 * math.sin(a), z + h) for a in A]
        if r2 > 1e-5: s.mesh(lo + hi, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], mat, sm)
        else: s.mesh(lo + [(x, y, z + h)], [(i, (i + 1) % n, n) for i in range(n)], mat, sm)
        if cap and r2 > 1e-5: s.poly(hi, top or mat)
    # a surface of revolution: prof is [(radius, height)...]
    def turn(s, x, y, z, prof, mat, n=20, sm=True, a0=0, a1=T):
        full = abs(a1 - a0 - T) < 1e-6; m = n if full else n + 1; P = [(x + r * math.cos(a0 + (a1 - a0) * i / n), y + r * math.sin(a0 + (a1 - a0) * i / n), z + h) for r, h in prof for i in range(m)]; F = []
        for j in range(len(prof) - 1):
            for i in range(n): k = (i + 1) % m; F.append((j * m + i, j * m + k, (j + 1) * m + k, (j + 1) * m + i))
        s.mesh(P, F, mat, sm)
    def tube(s, pts, r, mat, n=6, r2=None, sm=True, ends=False):
        pts = [Vector(p) for p in pts]; P, F, m = [], [], len(pts); r2 = r if r2 is None else r2
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, m - 1)] - pts[max(i - 1, 0)]).normalized(); u = d.cross(Vector((0, 0, 1)) if abs(d.z) < .95 else Vector((1, 0, 0))).normalized(); w = u.cross(d); q = r + (r2 - r) * i / (m - 1)
            P += [tuple(p + (u * math.cos(T * k / n) + w * math.sin(T * k / n)) * q) for k in range(n)]
        for i in range(m - 1):
            for k in range(n): F.append((i * n + (k + 1) % n, i * n + k, (i + 1) * n + k, (i + 1) * n + (k + 1) % n))
        s.mesh(P, F, mat, sm)
        if ends: s.poly(P[:n], mat); s.poly(P[-n:][::-1], mat)
    # a wall in the x-z plane, d thick, with arched openings [(centre x, half width, height of the straight part, rise)]; uv=True gives the front a 0..1 picture
    def wall(s, x0, x1, z0, z1, y, d, mat, holes=(), inner=None, front=None, n=10, back=True, sides=True, top=True, uvbox=None):
        inner = inner or mat; front = front or mat; xs = [x0]
        def arch(h, k): a = pi * k / n; return (h[0] - h[1] * math.cos(a), z0 + h[2] + h[3] * math.sin(a))
        U = uvbox or (x0, x1, z0, z1); uv = lambda p: ((p[0] - U[0]) / (U[1] - U[0]), (p[1] - U[2]) / (U[3] - U[2]))
        def panel(q):
            s.poly([(a, y, b) for a, b in q], front, [uv(p) for p in q])
            if back: s.poly([(a, y + d, b) for a, b in q[::-1]], mat, [uv(p) for p in q[::-1]])
        c = x0
        for h in sorted(holes):
            if h[0] - h[1] > c + 1e-6: panel([(c, z0), (h[0] - h[1], z0), (h[0] - h[1], z1), (c, z1)])
            A = [arch(h, k) for k in range(n + 1)]
            for k in range(n): panel([A[k], A[k + 1], (A[k + 1][0], z1), (A[k][0], z1)])
            for p, q in zip([(h[0] - h[1], z0)] + A, A + [(h[0] + h[1], z0)]): s.poly([(p[0], y, p[1]), (p[0], y + d, p[1]), (q[0], y + d, q[1]), (q[0], y, q[1])], inner)
            c = h[0] + h[1]
        if x1 > c + 1e-6: panel([(c, z0), (x1, z0), (x1, z1), (c, z1)])
        if sides: s.poly([(x0, y + d, z0), (x0, y, z0), (x0, y, z1), (x0, y + d, z1)], mat); s.poly([(x1, y, z0), (x1, y + d, z0), (x1, y + d, z1), (x1, y, z1)], mat)
        if top: s.poly([(x0, y, z1), (x1, y, z1), (x1, y + d, z1), (x0, y + d, z1)], mat)
    # the stepped battlements of Babylon along a line
    def merlons(s, a, b, z, w, h, d, mat, gap=.45, cap=None, steps=3):
        a, b = Vector(a), Vector(b); L = (b - a).length; n = max(1, round(L / (w * (1 + gap)))); ang = math.atan2(b.y - a.y, b.x - a.x)
        for i in range(n):
            p = a.lerp(b, (i + .5) / n); s.push(p.x, p.y, z, ang)
            pts = [];
            for k in range(steps): q = w / 2 * (1 - k / steps * .86); pts += [(q, h * k / steps), (q, h * (k + 1) / steps)]
            out = [(x, z_) for x, z_ in pts] + [(-x, z_) for x, z_ in pts[::-1]]
            # drawn as a stack of slabs so that every face is flat and convex
            for k in range(steps): q = w * (1 - k / steps * .86); s.box(0, 0, h * k / steps, q, d, h / steps, mat, top=cap or mat)
            s.pop()
    def rows(s, x, y, z, w, d, h, mat, **k):  # a parapet with battlements on all four sides
        for A, B in (((-w / 2, -d / 2, 0), (w / 2, -d / 2, 0)), ((w / 2, -d / 2, 0), (w / 2, d / 2, 0)), ((w / 2, d / 2, 0), (-w / 2, d / 2, 0)), ((-w / 2, d / 2, 0), (-w / 2, -d / 2, 0))):
            s.push(x, y, z); s.merlons(A, B, 0, k.get('mw', .16), h, k.get('mt', .06), mat, k.get('gap', .45), k.get('cap'), k.get('steps', 3)); s.pop()
    # a date palm: ringed trunk, a skirt of dry fronds, a crown of feathered leaves that droop, and dates
    def palm(s, x, y, z, h, rng, k=1, dates=True, leaves=16):
        lean, a = rng.uniform(.0, .12) * h, rng.uniform(0, T); top = Vector((x + lean * math.cos(a), y + lean * math.sin(a), z + h))
        P = [Vector((x, y, z)).lerp(top, t) - Vector((math.cos(a), math.sin(a), 0)) * lean * .35 * math.sin(pi * t) for t in (0, .25, .5, .75, 1)]
        s.tube(P, .052 * k, 'trunk', 7, .038 * k)
        for i in range(leaves + 2):
            ring = i % 3; b = i * 2.399963 + rng.uniform(-.15, .15); up = (1.05, .5, -.1)[ring] + rng.uniform(-.12, .12); L = k * (.4 + .1 * (ring > 0)) * rng.uniform(.9, 1.1); u = Vector((math.cos(b), math.sin(b), 0)); w = Vector((-math.sin(b), math.cos(b), 0))
            q, d = top.copy(), up; C = [q.copy()]
            for j in range(5): q = q + (u * math.cos(d) + Vector((0, 0, math.sin(d)))) * L / 5; d -= .36 + .1 * j; C.append(q.copy())
            W = [.012, .062, .038, .062, .03, .002]; up_ = Vector((0, 0, .03 * k)); m = 'frond' if i % 4 else 'frond2'
            Pp = [tuple(c + w * W[j] * k * sgn - (up_ * .9 if sgn else Vector())) for j, c in enumerate(C) for sgn in (-1, 0, 1)]
            F = [(j * 3 + e, j * 3 + e + 1, j * 3 + e + 4, j * 3 + e + 3) for j in range(5) for e in (0, 1)]
            s.mesh(Pp, F, m); s.mesh([p for i, p in enumerate(Pp) if i % 3 != 1], [(j * 2 + 2, j * 2 + 3, j * 2 + 1, j * 2) for j in range(5)], 'frondback')
        if dates:
            for i in range(4): b = rng.uniform(0, T); s.cyl(top.x + .06 * k * math.cos(b), top.y + .06 * k * math.sin(b), top.z - .11 * k, .012 * k, .09 * k, 'dates', 5, .028 * k)
    # a flat-roofed house of mud brick: parapet, roof poles, a door, small high windows, sometimes a stair or an awning
    def house(s, x, y, z, w, d, h, rng, turn=0, mat='plaster', door=True, extra=True):
        s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, mat, .985, top='roof'); t = .035; e = .055
        u, v = w * .985, d * .985
        for a in ((0, -v / 2 + t / 2, u, t), (0, v / 2 - t / 2, u, t), (-u / 2 + t / 2, 0, t, v - 2 * t), (u / 2 - t / 2, 0, t, v - 2 * t)): s.box(a[0], a[1], h, a[2], a[3], e, mat)
        n = max(2, int(w / .13))
        for i in range(n): s.box((i + .5) / n * w * .9 - w * .45, -d / 2 - .012, h - .06, .018, .06, .018, 'wood', skip='k')
        if door:
            q = rng.uniform(-.22, .22) * w; s.box(q, -d / 2 - .001, 0, .13, .02, .22, 'wood', skip='kb'); s.box(q, -d / 2 - .006, .22, .17, .03, .022, 'wood', skip='kb'); s.box(q, -d / 2 - .02, 0, .17, .05, .015, 'stone', skip='kb')
        for i in range(max(1, int(w / .3))): s.box((i + .5) / max(1, int(w / .3)) * w * .8 - w * .4 + .04, -d / 2 + .0, h * .64, .05, .012, .06, 'dark', skip='kb')
        for q in (-1, 1): s.box(q * (w / 2 - .0), rng.uniform(-.2, .2) * d, h * .6, .012, .05, .06, 'dark')
        if extra and rng.random() < .45:  # an upper room
            u, v = w * rng.uniform(.4, .55), d * rng.uniform(.5, .7); s.push((w - u) / 2 * rng.choice([-1, 1]) * .93, (d - v) / 2 * .93, h); s.box(0, 0, 0, u, v, h * .7, mat, .98, top='roof'); s.box(0, -v / 2, 0, .1, .012, .17, 'dark', skip='kb'); s.box(0, 0, h * .7, u * .99, v * .99, .025, mat, top='roof'); s.pop()
        elif extra and rng.random() < .6:  # an awning of palm matting on the roof
            u = w * .45; s.push(-w * .2, 0, h)
            for a in (-1, 1):
                for b in (-1, 1): s.box(a * u * .42, b * d * .26, 0, .015, .015, .2, 'wood')
            s.box(0, 0, .2, u, d * .62, .018, 'mat'); s.pop()
        s.pop()
    def jars(s, x, y, z, n, rng, k=1):
        for i in range(n): r = .035 * k * rng.uniform(.8, 1.2); s.turn(x + rng.uniform(-.1, .1) * k, y + rng.uniform(-.07, .07) * k, z, [(r * .5, 0), (r, r * 1.1), (r * .95, r * 1.6), (r * .45, r * 2.2), (r * .55, r * 2.5)], 'pot', 8)
    def person(s, x, y, z, rng, k=1, cloth=None, turn=0):
        c = cloth or rng.choice(['cloth1', 'cloth2', 'cloth3', 'cloth4']); s.turn(x, y, z, [(.034 * k, 0), (.03 * k, .06 * k), (.02 * k, .1 * k), (.026 * k, .125 * k), (.012 * k, .145 * k)], c, 8); s.turn(x, y, z + .14 * k, [(.004 * k, 0), (.017 * k, .012 * k), (.017 * k, .026 * k), (.002 * k, .04 * k)], 'skin', 8)
        s.turn(x, y, z + .157 * k, [(.0185 * k, 0), (.016 * k, .017 * k), (.002 * k, .028 * k)], 'hair', 8)

# ---------- materials: name -> (kind, colours, scale) ----------
def lin(h): h = h.lstrip('#'); return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))) + (1,)
PAINT = {
    'plaster': ('wash', '#c79c68', '#a97c4c', 2.2), 'plaster2': ('wash', '#d6b283', '#b38a58', 2.0), 'plaster3': ('wash', '#b98a59', '#98693f', 2.4), 'white': ('wash', '#ece2cd', '#cdbd9e', 2.0),
    'brick': ('brick', '#bd7f4c', '#a0653a', '#8a6a4a'), 'brick2': ('brick', '#cc955e', '#ae7746', '#8f7150'), 'burnt': ('brick', '#a8603a', '#87472a', '#6f5038'), 'ruin': ('brick', '#b98c5c', '#97704a', '#8a6a48'),
    'lapis': ('brick', '#1d4fb0', '#143a8c', '#0f2c66'), 'lapis2': ('brick', '#2c69cc', '#1c4ba0', '#14387a'), 'turq': ('brick', '#2fa7ad', '#1f8792', '#175f6a'), 'gold': ('wash', '#e3b04a', '#b98428', 6), 'ochre': ('brick', '#d49a35', '#b87c26', '#80571f'), 'black': ('brick', '#33302e', '#262423', '#1c1a19'), 'red': ('brick', '#a5402c', '#873221', '#5f261a'), 'silver': ('wash', '#cfd3d6', '#a3a9ae', 5),
    'roof': ('wash', '#b48a5a', '#94693f', 3), 'earth': ('wash', '#b08a58', '#8d6a3e', 1.4), 'earth2': ('wash', '#9a8a50', '#76703a', 1.6), 'stone': ('wash', '#c6bba4', '#9f937c', 3), 'basalt': ('wash', '#5a5753', '#3d3b39', 4), 'pave': ('tiles', '#d4c3a2', '#bda886', '#96835f'), 'pavered': ('tiles', '#b9694d', '#a25840', '#7c4732'),
    'wood': ('wash', '#7a5433', '#553820', 7), 'trunk': ('rings', '#8d6c48', '#5e452b', 34), 'mat': ('weave', '#c9a866', '#a08045', 130), 'reed': ('weave', '#bda562', '#8a7c40', 110), 'pitch': ('wash', '#3a332d', '#26211d', 6),
    'frond': ('wash', '#8db552', '#658f3c', 5), 'frond2': ('wash', '#b3bf62', '#83a048', 5), 'frondback': ('wash', '#6f9446', '#557a36', 5), 'dates': ('wash', '#a8562a', '#7a3417', 20), 'leaf': ('wash', '#7ba352', '#5a843c', 7), 'crop': ('rows', '#93a04c', '#6a8238', 30), 'gold crop': ('rows', '#d3ae58', '#ad883b', 30), 'sesame': ('rows', '#7fa64c', '#5c8238', 26), 'flower': ('wash', '#d1568a', '#b23a6c', 9),
    'water': ('wash', '#2b7f92', '#1b5f78', 1.6), 'canal': ('wash', '#2159a6', '#184687', 2.2), 'pot': ('wash', '#c0774a', '#94522f', 8), 'dark': ('flat', '#2a1d14'), 'shade': ('flat', '#4a3422'), 'fire': ('glow', '#ff9a3a'), 'soot': ('wash', '#4a3c32', '#2d2520', 4), 'steel': ('wash', '#aab4b8', '#7f8b91', 5), 'concrete': ('wash', '#cbc6ba', '#a5a094', 2), 'glass': ('flat', '#3f5f78'),
    'skin': ('flat', '#b98258'), 'hair': ('flat', '#231a15'), 'cloth1': ('flat', '#efe4cc'), 'cloth2': ('flat', '#a4342c'), 'cloth3': ('flat', '#2b57a4'), 'cloth4': ('flat', '#cf9a35'), 'wool': ('wash', '#efe6d2', '#cfc2a6', 14), 'wooldark': ('wash', '#5a4636', '#3f3026', 14), 'awning1': ('stripes', '#2b4f8c', '#e3d3ae', 9), 'awning2': ('stripes', '#b5803a', '#e3d3ae', 9), 'cream': ('flat', '#efe2c2'), 'greywall': ('brick', '#b7a88c', '#9b8c72', '#85775f'),
}
PIC = {}  # name -> PIL picture, for materials that carry a drawing
def material(name):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear()
    out, b = N.new('ShaderNodeOutputMaterial'), N.new('ShaderNodeBsdfPrincipled'); L.new(b.outputs[0], out.inputs[0]); b.inputs['Roughness'].default_value = .85; b.inputs['Specular IOR Level'].default_value = .2
    def node(t, **k):
        n = N.new(t)
        for a, v in k.items(): setattr(n, a, v)
        return n
    if name in PIC:
        im = bpy.data.images.new(name, *PIC[name].size, alpha=False); im.pixels.foreach_set((np.asarray(PIC[name].convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM), dtype='f4') / 255).ravel()); im.pack()
        t = node('ShaderNodeTexImage', image=im); u = node('ShaderNodeUVMap', uv_map='img'); L.new(u.outputs[0], t.inputs[0]); L.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .35; return m
    kind, *c = PAINT[name]; co = node('ShaderNodeTexCoord').outputs['Object']
    if name in ('lapis', 'lapis2', 'turq'): b.inputs['Roughness'].default_value = .3; b.inputs['Specular IOR Level'].default_value = .5
    if name in ('gold', 'silver'): b.inputs['Metallic'].default_value = .0; b.inputs['Roughness'].default_value = .4
    def noise(scale, detail=4, src=None): n = node('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; L.new(src or co, n.inputs['Vector']); return n.outputs[0]
    def mix(f, a, d, mode='MIX'):
        n = node('ShaderNodeMix', data_type='RGBA', blend_type=mode); I = [i for i in n.inputs if i.enabled and i.name in ('Factor', 'A', 'B')]
        for s, v in zip(I, (f, a, d)): L.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
        return [o for o in n.outputs if o.enabled][0]
    def ramp(f, a, d): n = node('ShaderNodeMapRange'); n.inputs[1].default_value = a; n.inputs[2].default_value = d; L.new(f, n.inputs[0]); return n.outputs[0]
    if kind == 'flat': b.inputs['Base Color'].default_value = lin(c[0]); return m
    if kind == 'glow': b.inputs['Base Color'].default_value = lin(c[0]); b.inputs['Emission Color'].default_value = lin(c[0]); b.inputs['Emission Strength'].default_value = 4; return m
    if kind == 'wash':
        col = mix(ramp(noise(c[2], 6), .32, .7), lin(c[0]), lin(c[1])); col = mix(ramp(noise(c[2] * 9, 3), .35, .75), col, mix(.35, col, lin(c[1])))
    elif kind == 'brick' or kind == 'tiles':
        # courses follow the height; the sideways coordinate follows whichever way the wall faces
        g = node('ShaderNodeNewGeometry'); sp, sn = node('ShaderNodeSeparateXYZ'), node('ShaderNodeSeparateXYZ'); L.new(co, sp.inputs[0]); L.new(g.outputs['True Normal'], sn.inputs[0])
        ab = lambda v: (lambda n: (L.new(v, n.inputs[0]), n.outputs[0])[1])(node('ShaderNodeMath', operation='ABSOLUTE')); gt = node('ShaderNodeMath', operation='GREATER_THAN'); L.new(ab(sn.outputs[0]), gt.inputs[0]); L.new(ab(sn.outputs[1]), gt.inputs[1])
        fl = node('ShaderNodeMath', operation='GREATER_THAN'); L.new(ab(sn.outputs[2]), fl.inputs[0]); fl.inputs[1].default_value = .8
        def pick(f, a, d): n = node('ShaderNodeMix', data_type='FLOAT'); I = [i for i in n.inputs if i.enabled]; L.new(f, I[0]); L.new(a, I[1]); L.new(d, I[2]); return [o for o in n.outputs if o.enabled][0]
        cv = node('ShaderNodeCombineXYZ'); L.new(pick(gt.outputs[0], sp.outputs[0], sp.outputs[1]), cv.inputs[0]); L.new(pick(fl.outputs[0], sp.outputs[2], sp.outputs[1]), cv.inputs[1])
        k = node('ShaderNodeTexBrick'); L.new(cv.outputs[0], k.inputs['Vector']); k.inputs['Scale'].default_value = 1; tile = kind == 'tiles'; k.inputs['Brick Width'].default_value = .12 if tile else .085; k.inputs['Row Height'].default_value = .12 if tile else .032; k.inputs['Mortar Size'].default_value = .004 if tile else .0028; k.inputs['Bias'].default_value = 0
        for i, q in zip(('Color1', 'Color2', 'Mortar'), c): k.inputs[i].default_value = lin(q)
        col = mix(ramp(noise(1.7, 5), .35, .72), k.outputs[0], mix(.45, k.outputs[0], lin(c[2]))); col = mix(ramp(noise(26, 2), .5, .8), col, mix(.3, col, lin(c[1])))
    elif kind in ('rings', 'weave', 'rows', 'stripes'):
        sp = node('ShaderNodeSeparateXYZ'); L.new(co, sp.inputs[0])
        def wave(ax, f, d=0): n = node('ShaderNodeMath', operation='MULTIPLY'); L.new(sp.outputs[ax], n.inputs[0]); n.inputs[1].default_value = f; s = node('ShaderNodeMath', operation='SINE'); L.new(n.outputs[0], s.inputs[0]); return ramp(s.outputs[0], -.6, .6)
        if kind == 'rings': col = mix(wave(2, c[2] * T / 2), lin(c[1]), lin(c[0]))
        elif kind == 'weave': col = mix(wave(0, c[2] * 2), lin(c[1]), lin(c[0])); col = mix(wave(1, c[2] * 2), col, mix(.4, col, lin(c[1])))
        elif kind == 'rows': col = mix(wave(0, c[2] * 2), lin(c[1]), lin(c[0])); col = mix(ramp(noise(9, 3), .3, .7), col, mix(.5, col, lin(c[1])))
        else: st = node('ShaderNodeMath', operation='GREATER_THAN'); w = wave(0, c[2] * 2); L.new(w, st.inputs[0]); st.inputs[1].default_value = .5; col = mix(st.outputs[0], lin(c[0]), lin(c[1]))
    L.new(col, b.inputs['Base Color']); return m

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 24; s.cycles.use_denoising = False; s.view_settings.view_transform = 'Standard'
    # only what stands close by throws a baked shadow: the sun and sky are the game's own
    s.world = bpy.data.worlds.new('w'); s.world.light_settings.distance = .32; return s
def to_object(sh, name='model'):
    me = bpy.data.meshes.new(name); me.from_pydata(sh.v, [], sh.f); names = sorted(set(sh.m))
    for n in names: me.materials.append(material(n))
    me.polygons.foreach_set('material_index', [names.index(n) for n in sh.m]); me.polygons.foreach_set('use_smooth', sh.smooth)
    if any(sh.uv):
        l = me.uv_layers.new(name='img')
        for p, uv in zip(me.polygons, sh.uv):
            if uv:
                for i, q in zip(p.loop_indices, uv): l.data[i].uv = q
    me.validate(); ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); return ob
def tris(sh): return sum(len(f) - 2 for f in sh.f)

def bake(sh, path, size=1024, footprint=1.0, ao=.72, quality=84, samples=48, up=1.0):
    """Unwrap, bake colour and shadow, and write the GLB: widest side of the footprint = 1, standing on y = 0."""
    s = reset(); ob = to_object(sh); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    me = ob.data; b = me.uv_layers.new(name='bake'); me.uv_layers.active = b
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.1, island_margin=1.6 / size, area_weight=.2, scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=2.0 / size, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
    # a floor under it, so that the shadow gathers where it stands
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.002)); floor = bpy.context.object; floor.select_set(False); ob.select_set(True); bpy.context.view_layer.objects.active = ob
    got = {}
    for kind in ('DIFFUSE', 'AO', 'EMIT'):
        if kind == 'EMIT' and 'fire' not in sh.m: continue
        im = bpy.data.images.new(kind, size, size, alpha=False, float_buffer=False); im.colorspace_settings.name = 'sRGB' if kind != 'AO' else 'Non-Color'
        for m in me.materials: n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = im; m.node_tree.nodes.active = n
        s.cycles.samples = {'DIFFUSE': 6, 'EMIT': 1, 'AO': samples}[kind]
        bpy.ops.object.bake(type=kind, pass_filter={'COLOR'} if kind == 'DIFFUSE' else set(), margin=max(3, size // 170), uv_layer='bake')
        a = np.empty(size * size * 4, 'f4'); im.pixels.foreach_get(a); got[kind] = a.reshape(size, size, 4)[::-1, :, :3]
    A = got['AO'].mean(2, keepdims=True); A = np.clip((A - .06) / .8, 0, 1) ** .8; A = 1 - ao * (1 - A)
    c = got['DIFFUSE']; leaf = (c[..., 1:2] > c[..., :1] * 1.06) & (c[..., 1:2] > c[..., 2:] * 1.2); A = np.where(leaf, .8 + .2 * A, A)   # light passes between leaves
    warm = np.array([1, .93, .86]) ** ((1 - A) * 1.6)   # shadow on brick is warm, not grey
    out = np.clip(got['DIFFUSE'] * A * warm * up, 0, 1)
    if 'EMIT' in got: out = np.maximum(out, np.clip(got['EMIT'], 0, 1))
    pic = Image.fromarray((out * 255 + .5).astype('u1')); buf = io.BytesIO(); pic.save(buf, 'WEBP', quality=quality, method=6)
    write_glb(ob, path, buf.getvalue(), footprint); return ob

def write_glb(ob, path, pic, footprint=1.0):
    me = ob.data; me.calc_loop_triangles(); nl = len(me.loops); vi = np.empty(nl, 'i4'); me.loops.foreach_get('vertex_index', vi); co = np.empty(len(me.vertices) * 3, 'f4'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    no = np.empty(nl * 3, 'f4'); me.corner_normals.foreach_get('vector', no); no = no.reshape(-1, 3); uv = np.empty(nl * 2, 'f4'); me.uv_layers['bake'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    p = co[vi][:, [0, 2, 1]] * (1, 1, -1); n = no[:, [0, 2, 1]] * (1, 1, -1); lo, hi = p.min(0), p.max(0); k = footprint / max(hi[0] - lo[0], hi[2] - lo[2]); p = (p - [(lo[0] + hi[0]) / 2, min(0, lo[1]) if lo[1] > -.2 else 0, (lo[2] + hi[2]) / 2]) * k
    R = float(np.abs(p).max()); q = np.round(p / R * 32767).astype('i2'); qn = np.round(n * 127).astype('i1'); qu = np.round(np.clip(np.c_[uv[:, 0], 1 - uv[:, 1]], 0, 1) * 65535).astype('u2')
    key = np.c_[q, qn, qu.astype('i4')]; _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); t = np.empty(len(me.loop_triangles) * 3, 'i4'); me.loop_triangles.foreach_get('loops', t); ix = inv[t].reshape(-1, 3); ix = ix[(ix[:, 0] != ix[:, 1]) & (ix[:, 1] != ix[:, 2]) & (ix[:, 0] != ix[:, 2])]
    V = len(first); I = ix.astype('u2' if V < 65536 else 'u4'); P = np.zeros((V, 4), 'i2'); P[:, :3] = q[first]; N = np.zeros((V, 4), 'i1'); N[:, :3] = qn[first]
    parts, off, views = [], 0, []
    for a, stride, target in ((P.tobytes(), 8, 34962), (N.tobytes(), 4, 34962), (qu[first].tobytes(), 4, 34962), (I.tobytes(), 0, 34963), (pic, 0, 0)):
        v = {'buffer': 0, 'byteOffset': off, 'byteLength': len(a)}; v.update({'byteStride': stride} if stride else {}); v.update({'target': target} if target else {}); views.append(v); a += b'\0' * (-len(a) % 4); parts.append(a); off += len(a)
    mm = P[:, :3] / 32767; j = {'asset': {'version': '2.0', 'generator': 'Concord, maps/babylon/build/models'}, 'extensionsUsed': ['EXT_texture_webp', 'KHR_mesh_quantization'], 'extensionsRequired': ['KHR_mesh_quantization', 'EXT_texture_webp'], 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0, 'scale': [R, R, R]}],
        'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'TEXCOORD_0': 2}, 'indices': 3, 'material': 0}]}], 'materials': [{'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0, 'roughnessFactor': .8}}],
        'textures': [{'extensions': {'EXT_texture_webp': {'source': 0}}}], 'images': [{'bufferView': 4, 'mimeType': 'image/webp'}], 'buffers': [{'byteLength': off}], 'bufferViews': views,
        'accessors': [{'bufferView': 0, 'componentType': 5122, 'normalized': True, 'count': V, 'type': 'VEC3', 'min': P[:, :3].min(0).tolist(), 'max': P[:, :3].max(0).tolist()}, {'bufferView': 1, 'componentType': 5120, 'normalized': True, 'count': V, 'type': 'VEC3'}, {'bufferView': 2, 'componentType': 5123, 'normalized': True, 'count': V, 'type': 'VEC2'}, {'bufferView': 3, 'componentType': 5123 if V < 65536 else 5125, 'count': int(I.size), 'type': 'SCALAR'}]}
    js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * (-len(js) % 4); body = b''.join(parts)
    open(path, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(js) + len(body)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(body), 0x004E4942) + body)
    print(f'{os.path.basename(path)}: {len(ix)} triangles, {V} points, {os.path.getsize(path) // 1024} KB, height {float(p[:, 1].max()):.2f}')
