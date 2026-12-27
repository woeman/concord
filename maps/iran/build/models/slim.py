"""python slim.py <from folder> <to folder> [picture size, 768] [quality, 80]
Makes the files small enough to send: the same shapes, with each picture shrunk and the whole file zipped (.glbz). The baked originals keep full size for close looks."""
import glob, gzip, io, json, os, struct, sys
from PIL import Image
src, dst = sys.argv[1:3]; size = int(sys.argv[3]) if len(sys.argv) > 3 else 768; q = int(sys.argv[4]) if len(sys.argv) > 4 else 80
os.makedirs(dst, exist_ok=True); total = 0
for f in sorted(glob.glob(src + '/*.glb')):
    b = open(f, 'rb').read(); n = struct.unpack_from('<I', b, 12)[0]; j = json.loads(b[20:20 + n]); body = b[28 + n:]; v = j['bufferViews'][j['images'][0]['bufferView']]; assert v is j['bufferViews'][-1]
    im = Image.open(io.BytesIO(body[v['byteOffset']:v['byteOffset'] + v['byteLength']])).convert('RGB')
    if im.width > size: im = im.resize((size, size), Image.LANCZOS)
    o = io.BytesIO(); im.save(o, 'WEBP', quality=q, method=6); p = o.getvalue(); v['byteLength'] = len(p); body = body[:v['byteOffset']] + p; body += b'\0' * (-len(body) % 4); j['buffers'][0]['byteLength'] = len(body)
    h = json.dumps(j, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4); out = struct.pack('<4sIIII', b'glTF', 2, 28 + len(h) + len(body), len(h), 0x4E4F534A) + h + struct.pack('<II', len(body), 0x4E4942) + body
    z = gzip.compress(out, 9, mtime=0); open(os.path.join(dst, os.path.basename(f) + 'z'), 'wb').write(z); total += len(z)
print(f'{total / 1e6:.1f} MB')
