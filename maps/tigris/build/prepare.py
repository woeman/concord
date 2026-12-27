#!/usr/bin/env python3
"""Cut the upper Tigris out of Natural Earth, for ../../iran/build/grid.py, and trace the rivers onto the finished grid.

    python3 prepare.py cut settings.json east.geojson             before grid.py: the 22 provinces, under their Turkish names
    python3 prepare.py rivers settings.json out.json rivers.json  after it: each river as points on the grid

Run it in a folder holding Natural Earth's 10m states and provinces, countries, lakes and river centre lines (all public domain).
"""
import json, math, sys, unicodedata
plain = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.replace('ı', 'i')) if not unicodedata.combining(c))
C = json.load(open(sys.argv[2])); want = {plain(n): n for n in C['cities']}
if sys.argv[1] == 'cut':
    keep = []
    for f in json.load(open('ne_10m_admin_1_states_provinces.geojson'))['features']:
        p = f['properties']; n = want.get(plain(p['name'] or ''))
        if p['adm0_a3'] == 'TUR' and n: keep.append({'type': 'Feature', 'properties': {'name': n}, 'geometry': f['geometry']})
    assert len(keep) == len(want), set(want.values()) - {f['properties']['name'] for f in keep}
    json.dump({'type': 'FeatureCollection', 'features': keep}, open(sys.argv[3], 'w'), ensure_ascii=False)
else:
    g = json.load(open(sys.argv[3])); west, south, east, north = g['box']; m, size = C['margin'], C['size']
    squeeze = math.cos(math.radians((south + north) / 2)); per = (size - 2 * m) / max((east - west) * squeeze, north - south)
    out = []
    for f in json.load(open('ne_10m_rivers_lake_centerlines.geojson'))['features']:
        p, geo = f['properties'], f['geometry']
        if not geo or p['name'] not in ('Tigris', 'Dicle', 'Murat', 'Euphrates', 'Firat'): continue
        for line in [geo['coordinates']] if geo['type'] == 'LineString' else geo['coordinates']:
            pts = [(round((x - west) * squeeze * per + m, 1), round((north - y) * per + m, 1)) for x, y, *_ in line]
            pts = [q for i, q in enumerate(pts) if i == 0 or math.dist(q, pts[i - 1]) > .4]
            if any(0 < x < g['W'] and 0 < y < g['H'] for x, y in pts): out.append({'n': p['name'], 'p': pts})
    json.dump(out, open(sys.argv[4], 'w')); print([(r['n'], len(r['p'])) for r in out])
