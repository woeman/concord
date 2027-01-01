"""python make.py <output folder> [names, or all] [--look folder]       needs: pip install bpy pillow numpy
Makes the painted models of the Jordan map. IRAN_TEX is where the surface pictures are kept (drawn on the first run)."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, parts, paint, textures, kit
MODS = []
for n in ('moab', 'north', 'south', 'desert', 'trial'):
    try: MODS.append(importlib.import_module(n))
    except ModuleNotFoundError as e:
        if e.name != n: raise
def look(path, png, az, el, px=1000):
    """photograph a finished .glb as the board will show it: from the south, high up, low sun from the west-south-west, and with faces that point the wrong way left out, as the game leaves them out"""
    from mathutils import Vector; from math import sin, cos; bpy = kit.bpy
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.ops.import_scene.gltf(filepath=path); sc = bpy.context.scene; ob = [o for o in sc.objects if o.type == 'MESH'][0]; B = [ob.matrix_world @ Vector(c) for c in ob.bound_box]; lo, hi = [Vector(f(c[i] for c in B) for i in range(3)) for f in (min, max)]; R = max((hi - lo).x, (hi - lo).y * .9, (hi - lo).z * 1.2) / 2
    for m in ob.data.materials: N, L = m.node_tree.nodes, m.node_tree.links; o = [n for n in N if n.type == 'OUTPUT_MATERIAL'][0]; a = o.inputs[0].links[0].from_socket; g, t, x = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeMixShader'); L.new(g.outputs['Backfacing'], x.inputs[0]); L.new(a, x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; m = bpy.data.materials.new('g'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.56, .41, .22, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; g.data.materials.append(m)
    s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3.9; s.data.angle = .02; s.data.color = (1, .86, .66); s.rotation_euler = (Vector((.80, .37, -.55))).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(s)
    w = sc.world; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .70, .92, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = 60; t = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, hi.z * .3)); D = R * 3.75; c.location = t + Vector((sin(az) * cos(el), -cos(az) * cos(el), sin(el))) * D; c.rotation_euler = (t - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(c); sc.camera = c
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 20; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = px, int(px * .8); sc.view_settings.view_transform = 'Standard'; sc.render.filepath = png; bpy.ops.render.render(write_still=True)
if '--only-look' in sys.argv:
    os.makedirs(sys.argv[4], exist_ok=True)
    for k in sys.argv[2].split(','): look(f'{sys.argv[1]}/{k}.glb', f'{sys.argv[4]}/{k}-low.png', .10, .45)
    sys.exit()
kit.bpy.ops.preferences.addon_enable(module='cycles')
out = sys.argv[1]; names = sys.argv[2].split(',') if len(sys.argv) > 2 else ['all']; view = sys.argv[sys.argv.index('--look') + 1] if '--look' in sys.argv else None
os.makedirs(out, exist_ok=True); textures.surfaces(kit.TEX); paint.surfaces(kit.TEX)
ALL = {k: f for M in MODS for k, f in vars(M).items() if callable(f) and f.__doc__ and getattr(f, '__module__', '') == M.__name__ and not f.__code__.co_argcount}
for k in (ALL if names == ['all'] else names):
    t = time.time(); m, size = ALL[k](); r = kit.bake(m, out, size); print(k, r, f'{time.time() - t:.0f}s', flush=True)
    if view: look(f'{out}/{m.name}.glb', f'{view}/{k}.png', *([.10, .45] if '--low' in sys.argv else [.0, .84]))
