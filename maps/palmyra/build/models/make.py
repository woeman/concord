"""python3 make.py <out folder> name[,name...] [--draft] [--size 1536] [--nolook]      (pip install bpy pillow numpy scipy; no Blender window)
Sculpts and bakes the named models from the modules listed in MODELS, then photographs each finished file as <out>/<name>.jpg:
as the board shows it, close from the front, from the right, from above, and tiny. Faces that point the wrong way are left out, as the game leaves them out.
--draft: small picture, few samples, for judging shape. Surfaces are kept in $IRAN_TEX, which all runs can share."""
import importlib, math, os, sys, time
os.environ.setdefault('IRAN_TEX', '/tmp/palmyra/tex'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MODELS = {
    'hero': 'bel colonnade tombs oasis'.split(),
    'euphrates': 'dura halabiye mari circesium raqqa rusafa camp caravan siege'.split(),
    'west': 'emesa hama apamea laodicea antarados beroea damascus bostra'.split(),
    'country': 'ebla cyrrhus hierapolis beehives springs nagar station quarry trachon safa tents'.split(),
    'pieces': 'house1 house2 town village farm castle1 castle2 market mine boat'.split(),
}
import stone, kit; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # this folder's country.py, not Iran's
import hero; hero._closebake()
from kit import bpy, Vector, Image, sin, cos
def look(path, out, tiny=90):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.ops.import_scene.gltf(filepath=path); sc = bpy.context.scene; ob = [o for o in sc.objects if o.type == 'MESH'][0]; R = 1.05
    for m in ob.data.materials:
        nt = m.node_tree; o = [n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'][0]; s = o.inputs[0].links[0].from_socket; g = nt.nodes.new('ShaderNodeNewGeometry'); t = nt.nodes.new('ShaderNodeBsdfTransparent'); x = nt.nodes.new('ShaderNodeMixShader')
        nt.links.new(g.outputs['Backfacing'], x.inputs[0]); nt.links.new(s, x.inputs[1]); nt.links.new(t.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, .0)); p = bpy.context.object; m = bpy.data.materials.new('g'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.55, .34, .19, 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 1; p.data.materials.append(m)
    sun = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); sun.data.energy = 4.2; sun.data.angle = .02; sun.data.color = (1, .86, .66); sun.rotation_euler = (.95, 0, .9); sc.collection.objects.link(sun)
    w = sc.world = sc.world or bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.56, .64, .9, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .62
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = 60; sc.collection.objects.link(c); sc.camera = c; sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'Standard'; top = ob.dimensions.z; ims = []
    for az, el, D, aim, px in ((0, .85, 4.6, .3, 900), (-.35, .5, 2.6, .35, 900), (1.35, .45, 4.0, .35, 600), (.02, 1.45, 4.6, 0, 600)):
        t = Vector((0, -.05, top * aim)); c.location = t + Vector((sin(az) * cos(el), -cos(az) * cos(el), sin(el))) * D * R; c.rotation_euler = (t - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.resolution_x, sc.render.resolution_y = px, int(px * .75); sc.render.filepath = out + '.part.png'; bpy.ops.render.render(write_still=True); ims.append(Image.open(out + '.part.png').convert('RGB').copy())
    os.remove(out + '.part.png'); S = Image.new('RGB', (1800, 675 + 450), '#8a6a4c'); S.paste(ims[0], (0, 0)); S.paste(ims[1], (900, 0)); S.paste(ims[2], (0, 675)); S.paste(ims[3], (600, 675)); S.paste(ims[0].resize((tiny, int(tiny * .75)), Image.LANCZOS), (1300, 820)); S.paste(ims[0].resize((tiny * 2, int(tiny * 1.5)), Image.LANCZOS), (1500, 800)); S.save(out, quality=90)
if __name__ == '__main__':
    a = sys.argv[1:]; out, names = a[0], a[1].split(','); os.makedirs(out, exist_ok=True); stone.surfaces(kit.TEX); draft = '--draft' in a; size = int(a[a.index('--size') + 1]) if '--size' in a else None; bpy.context.scene.render.threads_mode = 'FIXED'; bpy.context.scene.render.threads = int(os.environ.get('THREADS', 2))
    for n in names:
        mod = next(k for k, v in MODELS.items() if n in v); t = time.time(); m, px = getattr(importlib.import_module(mod), n)(); tri = sum(len(f) - 2 for f in m.f); hi = max(max(abs(v[0]), abs(v[1])) for v in m.v); print(n, tri, 'triangles, reaches', round(hi, 2), 'tall', round(max(v[2] for v in m.v), 2), flush=True)
        r = kit.bake(m, out, 768 if draft else size or px, samples=6 if draft else 24, reach=.22, dark=.42, quality=90); print('baked', r, round(time.time() - t), 's', flush=True)
        if '--nolook' not in a: look(f'{out}/{n}.glb', f'{out}/{n}.jpg'); print('look', f'{out}/{n}.jpg', round(time.time() - t), 's', flush=True)
