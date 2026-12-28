"""python make.py <output folder> [names, or all] [--look folder]       needs: pip install bpy pillow numpy
Makes the painted models of the Hatti map. IRAN_TEX is where the surface pictures are kept (drawn on the first run)."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, parts, paint, textures, kit
MODS = [importlib.import_module(n) for n in ('capital', 'highland', 'cities') if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), n + '.py'))]
kit.bpy.ops.preferences.addon_enable(module='cycles')
out = sys.argv[1]; names = sys.argv[2].split(',') if len(sys.argv) > 2 else ['all']; view = sys.argv[sys.argv.index('--look') + 1] if '--look' in sys.argv else None
os.makedirs(out, exist_ok=True); paint.surfaces(kit.TEX); textures.surfaces(kit.TEX)  # ours first: where two share a name, ours is used
ALL = {k: f for M in MODS for k, f in vars(M).items() if callable(f) and f.__doc__ and getattr(f, '__module__', '') == M.__name__ and not f.__code__.co_argcount}
for k in (ALL if names == ['all'] else names):
    t = time.time(); m, size = ALL[k](); r = kit.bake(m, out, size); print(k, r, f'{time.time() - t:.0f}s', flush=True)
    if view: kit.look(f'{out}/{m.name}.glb', f'{view}/{k}.png', far=2.9, aim=.12)
