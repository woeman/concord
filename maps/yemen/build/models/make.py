"""blender -b --factory-startup -P make.py -- <output> [all or comma-separated names]
Set YEM_LIB to a matching Python site-packages containing Pillow if necessary.
Use the Concord kit for Cycles baking, quantisation and the WebP texture."""
import importlib, sys, os, time
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root),str(root.parents[2]/'iran/build/models')]
if os.getenv('YEM_LIB'): sys.path.append(os.environ['YEM_LIB'])
import kit, textures
from kit import bpy
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
out=Path(args[0]).resolve()
out.mkdir(exist_ok=True,parents=True)
catalog={
 'water':['dam'],
 'cities':'marib shibam barran awam sirwah baraqish sanaa shabwa timna zabid'.split(),
 'landscapes':'garden terraces shaharah qana tihama aden doan incense caravan boat'.split(),
 'pieces':'house1 house2 town village farm castle1 castle2 market mine'.split()
}
byname={k:mod for mod,keys in catalog.items() for k in keys}
order=['dam','garden','marib','terraces','shibam']
names=order+[k for k in byname if k not in order] if len(args)<2 or args[1]=='all' else args[1].split(',')
textures.surfaces(kit.TEX)
for name in names:
    start=time.monotonic()
    module=importlib.import_module(byname[name])
    if hasattr(module,'surfaces'): module.surfaces(kit.TEX)
    m,res=getattr(module,name)()
    assert m.name==name
    print('Sculpt',name,sum(len(f)-2 for f in m.f),'triangles',flush=True)
    result=kit.bake(m,str(out),res,samples=24,reach=.24,dark=.43,quality=91)
    print('Packed',name,result,round(time.monotonic()-start,1),flush=True)
