# Lays a thinned figure's skin out afresh and paints it from the dense sculpture.   python -I repaint.py -- <dense.glb> <light.glb> <folder>
import bpy, sys, math
dense, light, out = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
def load(f):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); new = [o for o in bpy.data.objects if o not in old]; mesh = [o for o in new if o.type == 'MESH' and not o.name.startswith('Icosphere')]
    for o in mesh: o.data.transform(o.matrix_world); o.parent = None; o.matrix_world.identity()
    assert len(mesh) == 1; return mesh[0]
hi, lo = load(dense), load(light); span = max(hi.dimensions); s = bpy.context.scene
s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 4; s.cycles.use_denoising = False
def only(*o):
    for x in bpy.data.objects: x.select_set(x in o)
    bpy.context.view_layer.objects.active = o[0]
only(lo); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0015, area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT')
lo.data.shade_smooth(); lo.data.materials.clear(); mat = bpy.data.materials.new('skin'); mat.use_nodes = True; lo.data.materials.append(mat); T = mat.node_tree.nodes.new('ShaderNodeTexImage'); mat.node_tree.nodes.active = T
src = hi.data.materials[0].node_tree; bsdf = next(n for n in src.nodes if n.type == 'BSDF_PRINCIPLED'); output = next(n for n in src.nodes if n.type == 'OUTPUT_MATERIAL'); glow = src.nodes.new('ShaderNodeEmission'); images = [n for n in src.nodes if n.type == 'TEX_IMAGE']
def behind(sock):      # the picture that feeds this input
    todo = [sock]
    while todo:
        k = todo.pop()
        for l in k.links:
            if l.from_node.type == 'TEX_IMAGE': return l.from_node
            todo += list(l.from_node.inputs)
def paint(name, size, kind, tex=None, data=True):
    im = bpy.data.images.new(name, size, size, alpha=False, is_data=data); T.image = im
    if tex: src.links.new(tex.outputs['Color'], glow.inputs['Color']); src.links.new(glow.outputs[0], output.inputs['Surface'])
    else: src.links.new(bsdf.outputs[0], output.inputs['Surface'])
    lo_first = (lo, hi); only(*lo_first); bpy.ops.object.bake(type=kind, use_selected_to_active=True, cage_extrusion=span * .008, max_ray_distance=span * .02, margin=6, normal_space='TANGENT')
    im.filepath_raw = f'{out}/{name}.png'; im.file_format = 'PNG'; im.save(); print('BAKED', name)
paint('normal', 2048, 'NORMAL'); paint('colour', 2048, 'EMIT', behind(bsdf.inputs['Base Color']), False); paint('surface', 1024, 'EMIT', behind(bsdf.inputs['Roughness']))
mat.node_tree.nodes.remove(T); only(lo); bpy.ops.export_scene.gltf(filepath=f'{out}/painted.glb', use_selection=True, export_materials='EXPORT', export_yup=True); print('PAINTED')
