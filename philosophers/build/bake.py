# How shut-in each part of the figure is (soft shadow in every fold), and where each part of his picture sits on him.
#   python3 bake.py <draped.npz> <out.npz>
import sys, numpy as np, bpy
z = np.load(sys.argv[1]); R, F, U, VF, V = (z[k] for k in ('R', 'F', 'U', 'VF', 'V'))
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; b = lambda P: np.c_[P[:, 0], -P[:, 2], P[:, 1]]
m = bpy.data.meshes.new('m'); m.from_pydata(b(R).tolist(), [], VF.tolist()); m.shade_smooth(); uv = m.uv_layers.new(); l = F.ravel(); uv.data.foreach_set('uv', np.c_[U[l, 0], 1 - U[l, 1]].ravel())
at = m.attributes.new('was', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', V.astype(np.float32).ravel())
o = bpy.data.objects.new('m', m); s.collection.objects.link(o); bpy.ops.mesh.primitive_plane_add(size=6)
o.select_set(True); bpy.context.view_layer.objects.active = o; [x.select_set(x is o) for x in s.objects]
mat = bpy.data.materials.new('a'); mat.use_nodes = True; nt = mat.node_tree; m.materials.append(mat); s.render.engine = 'CYCLES'; res = {}
A = nt.nodes.new('ShaderNodeAttribute'); A.attribute_name = 'was'; E = nt.nodes.new('ShaderNodeEmission'); nt.links.new(A.outputs['Vector'], E.inputs[0]); out = nt.nodes['Material Output']; ti = nt.nodes.new('ShaderNodeTexImage'); nt.nodes.active = ti
w = bpy.data.worlds.new('w'); s.world = w; w.light_settings.distance = .5; s.render.bake.margin = 14
for name, kind, n, size in (('was', 'EMIT', 1, 1024), ('ao', 'AO', 48, 1024)):
    im = bpy.data.images.new(name, size, size, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; ti.image = im; s.cycles.samples = n
    if kind == 'EMIT': nt.links.new(E.outputs[0], out.inputs[0])
    bpy.ops.object.bake(type=kind); p = np.empty(size * size * 4, np.float32); im.pixels.foreach_get(p); res[name] = p.reshape(size, size, 4)[::-1, :, :3]
np.savez_compressed(sys.argv[2], was=res['was'].astype(np.float16), ao=(res['ao'][..., 0] * 255).clip(0, 255).astype(np.uint8)); print('ao', np.percentile(res['ao'], [1, 10, 50, 90]).round(2), 'pos', res['was'].reshape(-1, 3).min(0), res['was'].reshape(-1, 3).max(0))
