"""The buildings again for pictures: no baked plants, a picture twice as sharp, and a note of where each plant stood.
python bare.py <model>...  ->  $BARE/sau-<model>.glb and .json  (scenes.py plants real leaves there)"""
import os, sys, json
import bpy, numpy as np
import __main__
import kit as K
from kit import *
OUTB = os.environ.get('BARE', '/tmp/bare'); os.makedirs(OUTB, exist_ok=True)
src = open(os.path.join(K.HERE, 'make.py')).read(); src = src[:src.index("if __name__ == '__main__':")]
exec(compile(src.replace('import land, places, life, wild', ''), 'make.py', 'exec'), __main__.__dict__)
def palm(at, h=.5, *a, **k):   # a marker in place of the tree: its foot and its height
    x, y, z = at; bm = bmesh.new(); bm.faces.new([bm.verts.new(v) for v in ((x, y, z), (x, y, z + h), (x + .001, y, z))]); K.obj(bm, 'plain:#ff00ff', False)
__main__.palm = palm
import land, places, life, wild   # noqa
write = K.write
for n in sys.argv[1:]:
    f, size, samples, k = __main__.MODEL[n]; K.reset(len(n) * 7); f(); plants = []
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        m = o.data.materials[0].name if o.data.materials else ''; co = [o.matrix_world @ v.co for v in o.data.vertices]
        if m.startswith('plain:#ff00ff'): plants.append(['palm', *co[0], (co[1] - co[0]).length])
        elif m.startswith('leaf'): lo = Vector(map(min, *co)); hi = Vector(map(max, *co)); plants.append(['bush', (lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z, max(hi.x - lo.x, hi.y - lo.y)])
        else: continue
        bpy.data.objects.remove(o)
    def w(o, pic, dst, quality=92, plants=plants):
        P = K.arrays(o)[0]; lo, hi = P.min(0), P.max(0); s = 1 / max(hi[0] - lo[0], hi[2] - lo[2]); cx, cz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
        json.dump([[q[0], float((q[1] - cx) * s), float((q[2] + cz) * s), float(q[3] * s), float(q[4] * s)] for q in plants], open(dst[:-3] + 'json', 'w')); write(o, pic, dst, quality)
    K.write = w; K.bake('sau-' + n, size * 2, 22, 92, out=os.path.join(OUTB, 'sau-%s.glb' % n), **k)
