"""python guests.py <folder of community .glb files> <to folder>
Takes the few animals and figures that came from Meshy's free community models (CC0, credited in NOTES.md), keeps the shape and the colour picture, and packs them like the rest."""
import gzip, io, json, os, struct, sys
from PIL import Image
WANT = {'lamassu': 'lamassu-far', 'horseman': 'horseman-far', 'leopard': 'leopard-far', 'goat': 'goat-far', 'camel': 'caravan-camel-far'}
src, dst = sys.argv[1:3]
for name, f in WANT.items():
    b = open(f'{src}/{f}.glb', 'rb').read(); n = struct.unpack_from('<I', b, 12)[0]; j = json.loads(b[20:20 + n]); body = b[28 + n:]; part = lambda i: body[j['bufferViews'][i].get('byteOffset', 0):][:j['bufferViews'][i]['byteLength']]
    pr = j['meshes'][0]['primitives'][0]; mat = j['materials'][pr['material']]['pbrMetallicRoughness']['baseColorTexture']['index']; im = Image.open(io.BytesIO(part(j['images'][j['textures'][mat]['source']]['bufferView']))).convert('RGB').resize((512, 512), Image.LANCZOS); o = io.BytesIO(); im.save(o, 'WEBP', quality=84, method=6)
    out, views, acc = b'', [], []
    for key in ('POSITION', 'NORMAL', 'TEXCOORD_0', None):
        a = dict(j['accessors'][pr['attributes'][key] if key else pr['indices']]); p = part(a['bufferView']); a['bufferView'] = len(views); a.pop('byteOffset', None); views.append({'buffer': 0, 'byteOffset': len(out), 'byteLength': len(p)}); acc.append(a); out += p + b'\0' * (-len(p) % 4)
    p = o.getvalue(); views.append({'buffer': 0, 'byteOffset': len(out), 'byteLength': len(p)}); out += p + b'\0' * (-len(p) % 4)
    g = {'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}], 'nodes': [{'mesh': 0}], 'meshes': [{'primitives': [{'attributes': {'POSITION': 0, 'NORMAL': 1, 'TEXCOORD_0': 2}, 'indices': 3, 'material': 0}]}], 'materials': [{'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0}}], 'textures': [{'source': 0}], 'images': [{'bufferView': 4, 'mimeType': 'image/webp'}], 'accessors': acc, 'bufferViews': views, 'buffers': [{'byteLength': len(out)}]}
    h = json.dumps(g, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); z = gzip.compress(struct.pack('<4sIIII', b'glTF', 2, 28 + len(h) + len(out), len(h), 0x4E4F534A) + h + struct.pack('<II', len(out), 0x4E4942) + out, 9, mtime=0)
    open(f'{dst}/{name}.glbz', 'wb').write(z); print(name, len(z) // 1024, 'KB', acc[0]['min'], acc[0]['max'])
