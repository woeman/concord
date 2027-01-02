"""Writes land/roads.json: the lines of the painted roads, for the caravans. python build/roads.py <height tiles>   (run after changing ROAD in terrain.py)"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); src = open(D + '/terrain.py').read(); src = src[:src.index('def land_masks')]
ns = {'__file__': D + '/terrain.py', '__name__': 'terrain'}; exec(compile(src, 'terrain.py', 'exec'), ns)
out = []
for L in ns['ROAD']:  # a point about every half cell is enough to walk by
    L = np.asarray(L, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; keep = np.r_[True, np.diff(s) > 1e-6]; L, s = L[keep], s[keep]; t = np.linspace(0, s[-1], int(s[-1] / .5) + 2)
    out.append([[round(float(np.interp(v, s, L[:, 0])), 2), round(float(np.interp(v, s, L[:, 1])), 2)] for v in t])
json.dump(out, open(D + '/../land/roads.json', 'w'), separators=(',', ':')); print([len(o) for o in out])
