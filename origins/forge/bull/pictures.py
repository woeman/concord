# saves the pictures inside a plain glb beside it: python3 pictures.py tep.glb
import io,os,sys
from PIL import Image
from dump import G
g=G(sys.argv[1]);at=os.path.dirname(sys.argv[1]) or '.'
for i in g.j['images']:
    v=g.j['bufferViews'][i['bufferView']];o=v.get('byteOffset',0);Image.open(io.BytesIO(g.b[o:o+v['byteLength']])).save(f"{at}/{i['name']}.png")
