"""Two free community camels from Meshy (CC0, see ../../SOURCES.md) written for the board in our own small format.
python meshy.py <folder with caravan-camel-far.glb and camel-far.glb>"""
import os, sys, bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K
from PIL import Image
import numpy as np, math
def take(src, name, credit, size=512):
    K.reset(1); bpy.ops.import_scene.gltf(filepath=src); o = next(x for x in bpy.data.objects if x.type == 'MESH')
    for x in list(bpy.data.objects):
        if x is not o: bpy.data.objects.remove(x)
    o.data.transform(o.matrix_world); o.matrix_world.identity(); o.parent = None
    im = max((i for i in bpy.data.images if i.size[0]), key=lambda i: i.name.lower().count('base') * 10 + i.size[0] / 1e4); px = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(px); px = px.reshape(im.size[1], im.size[0], 4)[::-1, :, :3]
    pic = Image.fromarray((np.clip(px * 1.12, 0, 1) * 255).astype(np.uint8)).resize((size, size), Image.LANCZOS)
    o.data.transform(K.Matrix.Rotation(math.pi / 2, 4, 'Z')); bpy.context.view_layer.objects.active = o; o.select_set(True)
    K.write(o, pic, os.path.join(K.OUT, 'sau-%s.glb' % name), credit=credit + ', Meshy community, CC0')
if __name__ == '__main__':
    d = sys.argv[1]
    for a, b, by in (('caravan-camel-far', 'camel', 'Drift Lab 60'), ('camel-far', 'camel2', 'luka.artist75')): take(os.path.join(d, a + '.glb'), b, by)
