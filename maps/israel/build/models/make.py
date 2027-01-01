"""python make.py <output folder> [names with commas, or all] [--look folder]       needs: pip install bpy pillow numpy scipy
Makes the painted models of the Israel map. IRAN_TEX is where the surface pictures are kept (drawn on the first run).
--look takes two pictures of each: from the game's height, and low and near."""
import sys, time, os, importlib, glob
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import parts, paint, textures, kit
kit.bpy.ops.preferences.addon_enable(module='cycles')
out = sys.argv[1]; names = sys.argv[2].split(',') if len(sys.argv) > 2 else ['all']; view = sys.argv[sys.argv.index('--look') + 1] if '--look' in sys.argv else None
os.makedirs(out, exist_ok=True); view and os.makedirs(view, exist_ok=True); paint.surfaces(kit.TEX); textures.surfaces(kit.TEX)  # ours first: where two share a name, ours is kept
ALL = {}
for f in sorted(glob.glob(D + '/set_*.py')):  # one file for each group of models; a broken file only matters when its own models are asked for
    try: M = importlib.import_module(os.path.basename(f)[:-3])
    except Exception as e: print('could not read', f, e); continue
    ALL.update({k: g for k, g in vars(M).items() if callable(g) and g.__doc__ and getattr(g, '__module__', '') == M.__name__ and not g.__code__.co_argcount})
for k in (ALL if names == ['all'] else names):
    t = time.time(); m, size = ALL[k](); print(k, sum(len(f) - 2 for f in m.f), 'faces', flush=True); r = kit.bake(m, out, size, samples=32, reach=.28, dark=.42, quality=90); print(k, r, f'{time.time() - t:.0f}s', flush=True)
    if view: kit.look(f'{out}/{m.name}.glb', f'{view}/{k}.png', px=820, far=2.15, el=.78, az=0, aim=.12); kit.look(f'{out}/{m.name}.glb', f'{view}/{k}-near.png', px=820, far=1.5, el=.42, az=-.6, aim=.12)
