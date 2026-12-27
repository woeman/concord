"""Close pictures of a model from its own source, to judge it by.   python3 look.py <walls> <out.png> <name> [turn degrees] [height degrees] [size]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, kit, models
from PIL import Image
from mathutils import Vector
walls, out, name, *r = sys.argv[1:]; a, e, size = [float(v) for v in (r + [None] * 3)[:3] if v] + [-28, 28, 900][len([v for v in r[:3] if v]):]
for f in ('tower', 'front', 'street', 'inner'): kit.PIC[f] = Image.open(f'{walls}/{f}.png').convert('RGB')
sh = models.MODELS[name][0](); s = kit.reset(); ob = kit.to_object(sh); P = [Vector(v) for v in sh.v]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; c = (lo + hi) / 2; R = max((p - c).length for p in P)
bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -.03)); bpy.context.object.data.materials.append(kit.material('earth'))
L = bpy.data.lights.new('sun', 'SUN'); L.energy = 4; L.angle = .02; L.color = (1, .9, .74); o = bpy.data.objects.new('sun', L); o.rotation_euler = (.75, .1, -.7); bpy.context.collection.objects.link(o)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.42, .6, .9, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
cam = bpy.data.cameras.new('c'); cam.lens = 60; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); a, e = math.radians(a), math.radians(e); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); co.location = c + d * R * 2.75; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.camera = co
s.render.resolution_x = s.render.resolution_y = int(size); s.cycles.samples = 40; s.cycles.use_denoising = True; s.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True); print(name, kit.tris(sh), 'triangles')
