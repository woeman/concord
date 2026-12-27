"""See finished models up close: python look.py name[,name...] out.png  - reads the GLB files themselves, as the game would."""
import sys, io, json, struct, math, os
import bpy, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import OUT
import tempfile

def read(path):
    b = open(path, 'rb').read(); jl = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + jl]); B = b[28 + jl:]
    v = lambda i: B[j['bufferViews'][i]['byteOffset']:][:j['bufferViews'][i]['byteLength']]
    P = np.frombuffer(v(0), np.int16).reshape(-1, 4)[:, :3] / 32767 * j['nodes'][0]['scale']; N = np.frombuffer(v(1), np.int8).reshape(-1, 4)[:, :3] / 127; U = np.frombuffer(v(2), np.uint16).reshape(-1, 2) / 65535; I = np.frombuffer(v(3), np.uint16).reshape(-1, 3)
    return P, N, U, I, Image.open(io.BytesIO(v(4))).convert('RGB')

def shot(name, az=-28, el=28, w=640, h=480, samples=20):
    bpy.ops.wm.read_factory_settings(use_empty=True); P, N, U, I, pic = read(os.path.join(OUT, name + '.glb')); me = bpy.data.meshes.new(name)
    me.from_pydata([(p[0], -p[2], p[1]) for p in P.tolist()], [], I.tolist()); uv = me.uv_layers.new(); uv.data.foreach_set('uv', np.stack([U[I.ravel(), 0], 1 - U[I.ravel(), 1]], 1).astype(np.float32).ravel())
    for p in me.polygons: p.use_smooth = True
    me.normals_split_custom_set([(n[0], -n[2], n[1]) for n in N[I.ravel()].tolist()]); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o)
    t = tempfile.mktemp('.png'); pic.save(t); m = bpy.data.materials.new('m'); m.use_nodes = True; nt = m.node_tree; tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(t); nt.links.new(tx.outputs[0], nt.nodes['Principled BSDF'].inputs['Base Color']); nt.nodes['Principled BSDF'].inputs['Roughness'].default_value = .85; me.materials.append(m)
    bpy.ops.mesh.primitive_plane_add(size=20); g = bpy.data.materials.new('g'); g.use_nodes = True; g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .36, .19, 1); bpy.context.object.data.materials.append(g)
    H = P[:, 1].max(); s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.6; s.data.angle = .02; s.data.color = (1, .88, .72); s.rotation_euler = (math.radians(48), 0, math.radians(-44)); bpy.context.collection.objects.link(s)
    from mathutils import Vector
    d = max(1.0, H * 1.25) * 2.35; a, e = math.radians(az), math.radians(el); c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = 60; c.location = (math.sin(a) * math.cos(e) * d, -math.cos(a) * math.cos(e) * d, math.sin(e) * d + H * .42); c.rotation_euler = (Vector((0, 0, H * .42)) - c.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(c)
    sc = bpy.context.scene; sc.camera = c; sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = w, h; wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; wd.node_tree.nodes['Background'].inputs[0].default_value = (.55, .68, .85, 1); wd.node_tree.nodes['Background'].inputs[1].default_value = .55
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; f = tempfile.mktemp('.png'); sc.render.filepath = f; bpy.ops.render.render(write_still=True); im = Image.open(f).convert('RGB'); os.remove(f); os.remove(t); return im

if __name__ == '__main__':
    names = sys.argv[1].split(','); el = float(sys.argv[3]) if len(sys.argv) > 3 else 28; az = float(sys.argv[4]) if len(sys.argv) > 4 else -28
    if len(names) == 1: shot(names[0], az, el).save(sys.argv[2]); sys.exit()
    import subprocess; from concurrent.futures import ThreadPoolExecutor   # one process each: Blender dislikes being reset many times
    k = min(3, len(names)); W = Image.new('RGB', (k * 640, (len(names) + k - 1) // k * 480)); t = [tempfile.mktemp('.png') for _ in names]
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda q: subprocess.run([sys.executable, __file__, q[0], q[1], str(el), str(az)], capture_output=True), zip(names, t)))
    for i, f in enumerate(t):
        if os.path.exists(f): W.paste(Image.open(f), (i % k * 640, i // k * 480)); os.remove(f)
    W.save(sys.argv[2])
