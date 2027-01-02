"""the kit's own bake, cut into short runs: python3 stage.py name uv | col | ao <i> | fin   (same steps, same numbers; the shade is the mean of 4 runs of 12 samples)"""
import sys, os, inspect, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/concord/maps/jordan/build/models'); os.environ['IRAN_TEX'] = '/tmp/jor/tex'
import parts, moab, kit, numpy as np
bpy = kit.bpy; bpy.ops.preferences.addon_enable(module='cycles'); name, st = sys.argv[1:3]; W = '/tmp/jor/moab/work'; os.makedirs(W, exist_ok=True); blend = f'{W}/{name}.blend'; t = time.time()
S = inspect.getsource(kit.bake); cut = S.index("    im = bpy.data.images.new('bake'"); loop = S.index("    for kind, n in (('DIFFUSE'"); rest = S.index("    for m in me.materials: m.node_tree.nodes.remove")
ns = vars(kit)
if st == 'uv':
    m, size = getattr(moab, name)(); exec(S[:cut] + "    return ob\n", ns); ob = ns['bake'](m, W, size); ob['size'] = size; ob.name = 'THE'; bpy.ops.wm.save_as_mainfile(filepath=blend); [os.remove(f'{W}/{f}') for f in os.listdir(W) if f.startswith(name + '-')]
else:
    bpy.ops.wm.open_mainfile(filepath=blend); sc = bpy.context.scene; ob = bpy.data.objects['THE']; size = ob['size']; me = ob.data; bpy.context.view_layer.objects.active = ob; head = "def part(ob, me, sc, size, samples=48, reach=.35, dark=.38, quality=86, kind=None, n=0, s=None, out=None):\n"
    if st in ('col', 'ao'):
        body = S[cut:loop] + S[loop:rest].replace("for kind, n in (('DIFFUSE', 4), ('AO', samples)):", "for kind, n in ((kind, n),):"); exec(head + body + "    return px[kind]\n", ns); i = int(sys.argv[3]) if st == 'ao' else 0; sc.cycles.seed = i
        bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); np.save(f'{W}/{name}-{st}{i}.npy', ns['part'](ob, me, sc, size, kind='AO' if st == 'ao' else 'DIFFUSE', n=12 if st == 'ao' else 4))
    else:
        px = {'DIFFUSE': np.load(f'{W}/{name}-col0.npy'), 'AO': np.mean([np.load(f'{W}/{name}-ao{i}.npy') for i in range(4)], 0)}; fin = S[S.index("    from PIL import ImageFilter"):]
        class N: pass
        N.name = name; exec("def last(px, me, s, out, size, dark=.38, quality=86):\n" + fin, ns); print(name, ns['last'](px, me, N, '/tmp/jor/moab/out', size))
print(name, st, f'{time.time() - t:.0f}s', flush=True)
