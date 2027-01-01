"""python footing.py <folder of baked .glb>: does every landmark stand on its own land? Shares of each outline lying on another land or the sea.
The general footing test can't see this map's raised tiles, so this one works from the board's own cells."""
import base64, glob, json, os, re, struct, sys
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); s = open(D + '/../map.js', encoding='utf8').read(); b = base64.b64decode(re.search(r'g: "([^"]+)"', s).group(1)); G = np.repeat(np.frombuffer(b[::2], 'u1'), np.frombuffer(b[1::2], 'u1')).reshape(226, 130)
names = [json.loads(x)['n'] for x in re.findall(r'^\s+(\{"n".*?\}),?$', s, re.M)]; seats = json.load(open(D + '/seats.json')); bad = 0
for land, L in seats.items():
    for k, x, z, R, t in L:
        q = open(f'{sys.argv[1]}/{k}.glb', 'rb').read(); n = struct.unpack_from('<I', q, 12)[0]; j = json.loads(q[20:20 + n]); P = []
        for m in j['meshes']:
            for p in m['primitives']: a = j['accessors'][p['attributes']['POSITION']]; v = j['bufferViews'][a['bufferView']]; T = {5126: '<f4', 5122: '<i2', 5123: '<u2', 5120: 'i1'}[a['componentType']]; w = np.dtype(T).itemsize; st = v.get('byteStride', 3 * w) // w; f = np.frombuffer(q, T, (a['count'] - 1) * st + 3, 28 + n + v.get('byteOffset', 0) + a.get('byteOffset', 0)); P.append(f[np.arange(a['count'])[:, None] * st + np.arange(3)].astype(float))
        P = np.concatenate(P); w = np.ptp(P[:, [0, 2]], 0).max(); c, i = np.cos(t), np.sin(t); u = P[:, 0] * 2 * R / w; v = P[:, 2] * 2 * R / w; X = x + u * c + v * i; Z = z - u * i + v * c
        g = G[np.clip(Z.astype(int), 0, 225), np.clip(X.astype(int), 0, 129)]; me = names.index(land) + 1; sea = np.mean((g == 0) | (g > len(names))); off = np.mean((g != me)) - sea
        if off > .002 or sea > .002: bad += 1; print(f'{k:12s} on another land {off:5.1%}   over water {sea:5.1%}   radius {R}')
print(f'{sum(map(len, seats.values()))} landmarks, {bad} reach past their own land')
