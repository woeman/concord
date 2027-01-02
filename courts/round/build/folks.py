"""Every person and beast in folk.py stood in rows, to look at closely."""
from place import *; import folk
s = Place('folks', sun=(.72, .58, .36), sky=dict(top='#4f92d6', low='#dbe8ee', ground='#8a7a58', light=.75, cloud=.5)); s.mat['f'] = mats.paving('f', '#c4b088'); folk.add(s)
with s.on('floor'): s.prism(rect(-8, -8, 8, 8), -.5, .5, 'f')
for i, n in enumerate(folk.KINDS):
    s.put(n, (i % 6 - 2.5) * (.75 if i < 6 else 1.1), [-2, 0, 2.2][i // 6], 0, [0, .9, .4][i // 6], 1, ['#a8322a', '#2f5d8a', '#8c2f86', '#b0623c'][i % 4])
    print(n, len(s.kinds[n][4]))
s.finish()
