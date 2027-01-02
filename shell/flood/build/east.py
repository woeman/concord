"""The three later places of the flood: Dhiban above the Arnon, Palmyra under siege, and Megiddo on its mound.

    python3 shell/flood/build/east.py [dhiban palmyra megiddo]

The tools, the measures and the file format are sculpt.py's. Each plan follows its map (maps/jordan, maps/palmyra, maps/israel).
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sculpt as S
from sculpt import njit, J, vn, fbm, ridge, ss, box, smin, smax, ell, cap, tri, merlon

@njit(**J)
def turn(x, z, a): c, s = math.cos(a), math.sin(a); return x*c-z*s, x*s+z*c
@njit(**J)
def tower(x, y, z, a, b, y0, y1, bat):  # a square tower with a walk and battlements
    t = y-y0; d = box(x, y-(y0+y1)/2, z, a-t*bat, (y1-y0)/2, b-t*bat)*.98
    d = min(d, box(x, y-y1+.25, z, a-(y1-y0)*bat+.16, .16, b-(y1-y0)*bat+.16)); ta, tb = a-(y1-y0)*bat, b-(y1-y0)*bat
    if y > y1-1.5:
        m = max(merlon(x, y-y1, abs(z)-tb+.2, ta*2/3., .85, .2, 1), abs(x)-ta); n = max(merlon(z, y-y1, abs(x)-ta+.2, tb*2/3., .85, .2, 1), abs(z)-tb); d = min(d, min(m, n))
    return d
@njit(**J)
def house(x, y, z, a, h, b):  # a flat roof with a low rim, a door and a small window
    d = max(box(x, y-h/2, z, a, h/2, b), -box(x, y-h, z, a-.22, .38, b-.22)); d = max(d, -box(x-a*.35, y-.7, z-b, .36, .95, .4)); return max(d, -box(x+a*.4, y-h*.62, z-b, .24, .26, .35))

# ---------------------------------------------------------------- Dhiban: the town of Mesha, the gorge, the King's Highway
# the road: x, y, z from the water to the gate
ROAD = np.array([[25., -.6, 9.5], [17., 1.2, 11.2], [8., 3.6, 11.6], [-1., 6.0, 10.6], [-6.5, 7.4, 8.4], [-4., 8.6, 6.2], [2.6, 10.3, 5.4]])
# where each house stands, half its width, height, half its depth, turn
HOMES = np.array([  # x, z, half its width, its height, half its depth, turn: low by the wall, stepping up towards the high house
  [-8.2, .2, 1.5, 3.2, 1.3, .2], [-5., 1.5, 1.4, 2.9, 1.2, -.1], [-1.8, 1.9, 1.3, 3.1, 1.1, .05], [7.8, 1.5, 1.4, 3.1, 1.2, -.12], [10.9, .2, 1.5, 3.4, 1.3, .15], [13.3, -3., 1.3, 3.6, 1.3, 0.],
  [-10.4, -2.8, 1.3, 3.9, 1.3, .3], [-7., -2.2, 1.7, 5.0, 1.3, .1], [-3.6, -1.1, 1.5, 5.2, 1.2, -.05], [.1, -1.3, 1.5, 4.6, 1.1, .1], [5.3, -1.1, 1.6, 4.9, 1.2, -.06], [8.9, -1.9, 1.6, 5.4, 1.3, .08], [11.8, -5., 1.5, 5.9, 1.4, 0.],
  [-9., -6., 1.5, 6.1, 1.4, .1], [-5.4, -4.6, 1.7, 7.3, 1.3, 0.], [-2., -4., 1.3, 6.6, 1.1, .1], [6.9, -4.6, 1.6, 7.4, 1.3, .05], [9.7, -7.4, 1.6, 7.2, 1.4, -.1], [-6.6, -8.2, 1.8, 8.2, 1.4, .1]])
@njit(**J)
def camel(x, y, z, load):  # walks along +x, feet at y = 0, about two metres and a half tall
    s = ell(x, y-1.62, z, 1.02, .46, .42); s = smin(s, ell(x-.02, y-2.10, z, .46, .44, .30), .25)                    # body and hump
    s = smin(s, cap(x, y, z, .85, 1.72, 0., 1.42, 1.62, 0., .30, .19), .2); s = smin(s, cap(x, y, z, 1.42, 1.62, 0., 1.72, 2.52, 0., .19, .14), .16)
    s = smin(s, cap(x, y, z, 1.70, 2.56, 0., 2.20, 2.42, 0., .17, .10), .08)
    for i in range(4):
        lx = .66 if i < 2 else -.70; st = (.26 if i % 2 == 0 else -.24)*(1 if i < 2 else -1); lz = .22 if i % 2 == 0 else -.22
        s = smin(s, cap(x, y, z, lx, 1.45, lz, lx+st*.35, .78, lz, .20, .12), .1); s = min(s, cap(x, y, z, lx+st*.35, .78, lz, lx+st, .05, lz, .115, .105))
    if load > .5: a = abs(z); s = min(s, ell(x-.02, y-1.72, a-.48, .62, .44, .28)); s = min(s, box(x-.02, y-2.22, z, .5, .17, .42)-.06)   # its packs
    else: s = smin(s, cap(x, y, z, -.1, 2.35, 0., -.02, 3.05, 0., .30, .20), .1); s = min(s, ell(x-.02, y-3.28, z, .18, .21, .18))        # or its rider
    return s
@njit(**J)
def walker(x, y, z): return min(smin(cap(x, y, z, 0., .1, 0., 0., 1.25, 0., .28, .21), ell(x, y-1.52, z, .16, .19, .16), .08), cap(x, y, z, .42, 0., .1, .36, 1.85, .1, .05, .05))
@njit(**J)
def dhiban(x, y, z):
    n = fbm(x*.16, y*.16, z*.16, 4); f = fbm(x*.8, y*.8, z*.8, 3); big = fbm(x*.07+3, 1., z*.07, 3)
    # the cliffs: hard beds stand sheer, soft ones run down in slopes, and gullies cut both
    gul = 2.6*ridge(x*.105+2., y*.012, z*.105+5., 4)+.9*ridge(x*.33, y*.03, z*.33+2., 3); bd_ = y+1.3*n
    hard = lambda q, p_: (math.floor(q/p_)+ss(.58, 1., (q/p_)%1.))*p_           # falls only in the soft part of each bed
    wid = (11.-hard(bd_, 3.1))*.50+2.0*n-gul+1.6+.10*math.sin(y*4.+5.*n)
    e = (((x-2.)/15.)**4+(abs(z+4.)/9.2)**4+1e-9)**.25; d = smax((e-1.)*9.2-wid, y-10.6-.5*n, .4)*.66
    # the gorge's other side, high on the left, and the heights behind on the right
    hi = 18.5+1.6*big; e2 = (((x+24.)/5.2)**4+(abs(z+7.)/8.5)**4+1e-9)**.25; d = min(d, smax((e2-1.)*5.2-((hi-hard(bd_+.9, 3.9))*.20+1.5*n-gul*.8+.9), y-hi-.8*n, .5)*.62)
    e3 = (((x-23.)/4.)**4+(abs(z+13.)/4.)**4+1e-9)**.25; h3 = 14.5+1.2*big; d = min(d, smax((e3-1.)*4.-((h3-hard(bd_+.4, 3.5))*.22+1.5*n-gul*.7+.8), y-h3-.7*n, .5)*.62)
    for a, b, r in ((-12.5, 12.5, 2.3), (-16., 9., 3.1), (14.5, 14.6, 1.7), (19.5, 6.5, 3.4), (-7.2, 14.6, 1.3)): d = smin(d, (math.sqrt((x-a)**2+((y+.2)*1.25)**2+(z-b)**2)-r+1.1*n+.3*f)*.75, .9)   # fallen blocks
    # the road
    rd = 1e9; side = 0.; rh = 0.
    for i in range(ROAD.shape[0]-1):
        ax, ay, az = ROAD[i]; bx, by, bz = ROAD[i+1]; ex, ez = bx-ax, bz-az; t = min(1., max(0., ((x-ax)*ex+(z-az)*ez)/(ex*ex+ez*ez))); q = math.hypot(x-ax-ex*t, z-az-ez*t)
        h = ay+(by-ay)*t; v = max(q-1.55, y-h); v = max(v, h-9.-y)
        if q < 6. and y > h+.1 and y < h+6.: d = max(d, -(max(q-1.6, y-h-5.)))                               # cut back the rock above it
        rd = min(rd, v); cu = max(abs(q-1.5)-.17, max(y-h-.52-.1*vn(x*2., 0., z*2.), h-1.-y)); cu = max(cu, 0. if (z-az)*1.+(x-ax)*-.0 > ez*t else -9.); rd = min(rd, cu)
    d = min(d, rd)
    # its wall, round the edge of the height, with towers
    wx, wz = x-2., z+4.; an = math.atan2(wz/8.1, wx/13.3); rr = math.hypot(wx/13.3, wz/8.1); wd = (rr-1.)*(8.1+5.2*math.cos(an)**2); ins = .45*(1. if (an*9.) % 2. < 1. else 0.)
    if y > 6.:
        w = max(abs(wd+.5-ins)-.62, y-12.5); m = max(max(abs(wd-.05-ins)-.2, y-13.2), (.36-tri(an, .125))*1.4); w = max(min(w, m), 8.6-y); d = min(d, w*.9)
        for i in range(9):
            a = .30+i*.698
            if i == 1 or i == 2: continue
            d = min(d, tower(*turn(wx-13.2*math.cos(a), wz-8.0*math.sin(a), 0.)[:1], y, wz-8.0*math.sin(a), 1.35, 1.35, 8., 13.9+.7*(i % 2), .02))
        # the gate: two towers, a timber lintel, a dark passage
        g = min(tower(x-.1, y, z-4.6, 1.5, 1.9, 8., 15.9, .018), tower(x-5.3, y, z-4.6, 1.5, 1.9, 8., 15.9, .018)); c = box(x-2.7, y-12.2, z-3.9, 1.6, 2.6, 1.3); c = max(c, -max(abs(x-2.7)-1.05, y-12.9)); c = min(c, box(x-2.7, y-13.15, z-5.1, 1.5, .2, .35)); c = min(c, max(merlon(x-2.7, y-14.8, z-4.95, .8, .75, .2, 1), abs(x-2.7)-1.3))
        d = max(d, -max(max(abs(x-2.7)-1.05, abs(z-3.8)-4.), max(y-12.9, 10.3-y))); d = min(d, min(g, c))
        for i in range(HOMES.shape[0]):
            hx, hz, a, h, b, r = HOMES[i]; u, v = turn(x-hx, z-hz, r)
            if u*u+v*v < 30.: d = min(d, house(u, y-10.5, v, a, h+1.1, b))
        # Mesha's high house, and the high place beside it
        k = tower(x-2.4, y, z+6.6, 3.5, 2.7, 9., 19.2, .012); k = min(k, tower(x+1.9, y, z+7.4, 1.7, 1.7, 9., 21.8, .012)); k = max(k, -box(x-2.4, y-16.9, z+3.9, .5, .9, .5)); k = max(k, -box(x-4.3, y-16.9, z+3.9, .4, .8, .5)); k = max(k, -box(x-.6, y-16.9, z+3.9, .4, .8, .5))
        d = min(d, k)
    # the black stone, far larger than life, on two steps at the water
    sx, sz = turn(x+11.2, z-16.6, -.16); sy = y-1.3
    st = max(box(sx, sy-2.3, sz, 2.05, 4.1, .55), -9.); st = max(st, math.hypot(sx, max(0., sy-4.35))-2.05); pan = max(max(abs(sx)-1.72, abs(sy-2.3)-3.75), math.hypot(sx, max(0., sy-4.35))-1.72); st = max(st, -max(pan, .47-sz)) ; st += .05*max(0., n)+.02*f
    st = max(st, -(ell(sx-2.3, sy-5.9, sz, .8, .7, 1.5)+.35*n))
    st = min(st, box(sx, y-.95, sz, 2.7, .42, 1.25)+.05*f); st = min(st, box(sx, y-.1, sz, 3.5, .5, 2.)+.08*f)
    d = min(d, st)
    # the caravan on the long climb: five camels and who leads them
    for i in range(8):
        t = .20+i*.128; q = t*3.4; j = int(q); fr_ = q-j; ax, ay, az = ROAD[j]; bx, by, bz = ROAD[j+1]; px, py, pz = ax+(bx-ax)*fr_, ay+(by-ay)*fr_, az+(bz-az)*fr_
        if (x-px)**2+(z-pz)**2 > 16. or y > py+8. or y < py-1.: continue
        r = math.atan2(bz-az, bx-ax); dx, dz = x-px, z-pz; u, v = dx*math.cos(r)+dz*math.sin(r), -dx*math.sin(r)+dz*math.cos(r); s = 1.0
        up = (y-py-(by-ay)/math.hypot(bx-ax, bz-az)*u)/s
        d = min(d, (walker(u/s, up, v/s) if i == 7 else camel(u/s, up, v/s, 0. if i == 2 or i == 5 else 1.))*s*.9)
    return (d+.05*max(0., f))*.86

# ---------------------------------------------------------------- Palmyra: the arch where the street turns, Bel's temple, Aurelian's tower
@njit(**J)
def column(x, y, z, H, r, shelf):  # Corinthian, with the bracket for a statue that only Palmyra's street has
    q = math.hypot(x, z); s = max(q-r*(1.-.13*max(0., y)/H), max(y-H*.86, -y-3.)); s = min(s, max(q-r*1.34+.3*abs(y-.3), abs(y-.3)-.5)); s = min(s, box(x, y+1.1, z, r*1.5, 1., r*1.5))
    u = (y-H*.86)/(H*.12); bell = r*(.90+.62*ss(.15, 1., u)**1.6); an = math.atan2(z, x); leaf = .10*r*(1.+math.cos(an*8.+(3.14 if u > .45 else 0.)))*(1. if (u*2.) % 1. > .25 else .3)
    s = min(s, max(q-bell-leaf, abs(y-H*.92)-H*.062)); s = min(s, box(x, y-H*.985, z, r*1.42, H*.016, r*1.42))
    if shelf != 0.:
        s = min(s, box(x, y-H*.50, z-r*1.25*shelf, r*.62, .17, r*.75)); s = smin(s, box(x, y-H*.47, z-r*.95*shelf, r*.45, .16, r*.5), .15)
        s = min(s, cap(x, y, z, 0., H*.50+.2, r*1.4*shelf, 0., H*.50+1.25, r*1.4*shelf, .27, .2)); s = min(s, ell(x, y-H*.50-1.55, z-r*1.4*shelf, .17, .21, .18))   # the statue on it
    return s
@njit(**J)
def beam(x, y, z, a, H, c):  # what the columns carry: three faces, then a cornice; along x
    return min(box(x, y-H-.42, z, a, .46, c), min(box(x, y-H-1.05, z, a+.06, .18, c+.06), max(box(x, y-H-1.40, z, a+.3, .22, c+.34), -9.)))
@njit(**J)
def row(x, y, z, L, p, H, r, shelf):  # columns every p along x, from 0 to L
    k = min(max(round((x-p*.5)/p), 0.), math.floor(L/p)-1.); d = column(x-p*.5-k*p, y, z, H, r, shelf); d = min(d, beam(x-L*.5, y, z, L*.5, H, r*1.05)); return d
@njit(**J)
def bay(x, y, w, h):  # an arched opening: inside is less than nothing
    return max(abs(x)-w, y-h) if y < h else math.hypot(x, y-h)-w
@njit(**J)
def arch(x, y, z):  # the great one in the middle, a lesser on each side; front at z = 1.5
    D = 1.7; u = abs(x); b = box(x, y-4.4, z, 3.75, 8.3, D); s = box(u-5.55, y-2.6, z, 2.15, 6.5, D*.92); m = bay(x, y, 2.3, 7.3); q = bay(u-5.5, y, 1.12, 4.3)
    d = min(b, s); d = max(d, -m); d = max(d, -q)
    for o, lim, in ((m, 9.9), (q, 5.6)): d = min(d, max(max(abs(o-.24)-.20, abs(z)-D-.13), -9.) if y > (7.3 if lim > 7. else 4.3) else max(max(abs(o-.24)-.2, abs(z)-D-.1), -9.))
    d = max(d, -max(m, -9.)); d = max(d, -q)
    d = min(d, min(box(x, y-7.2, z, 3.9, .17, D+.2) if u > 2.3 else 9., box(u-5.55, y-4.25, z, 2.25, .14, D+.1) if abs(u-5.5) > 1.12 else 9.))
    for c, h in ((3.05, 11.2), (4.02, 7.9), (7.15, 7.9)):                                                     # half columns and their heads
        for g in (-1., 1.): d = min(d, max(math.hypot(u-c, (z*g-D)*.9)-.36, y-h)); d = min(d, max(math.hypot(u-c, z*g-D)-.36-.3*ss(h-.9, h, y), abs(y-h+.45)-.45)); d = min(d, box(u-c, y-.2, z*g-D, .5, .9, .5))
    d = min(d, box(u-5.55, y-8.35, z, 2.25, .36, D+.12)); d = min(d, box(u-5.55, y-9.0, z, 2.5, .22, D+.42)); d = min(d, box(x, y-11.65, z, 3.85, .42, D+.16)); d = min(d, box(x, y-12.3, z, 4.15, .24, D+.5))
    pd = max(max(y-12.5-(4.1-u)*.44, 12.4-y), abs(z)-D-.25); pd = max(pd, -max(max(y-12.55-(3.3-u)*.42, 12.7-y), D-.1-z)); d = min(d, pd)
    return max(d, -max(q, abs(z)-4.) if u < 7. else d)
@njit(**J)
def cloth(x, y, z, w, h, k):  # a banner hung from y = 0 down, folded and lifted by the wind
    b = -y/h; zz = z-.28*math.sin(x*3.4+k)*(.3+b)-1.0*b*b*.55; return max(max(abs(zz)-.085, abs(x)-w*(1.-.08*b)), max(y, -y-h+.25*math.sin(x*2.+k)))*.72
@njit(**J)
def palmyra(x, y, z):
    n = fbm(x*.3, y*.3, z*.3); f = fbm(x*1.5, y*1.5, z*1.5, 3); d = 1e9
    # the ground it stands on, just clear of the water, and steps
    g = fbm(x*.12, 3., z*.12, 3); e = math.hypot((x-3.)/24., (z+5.)/12.5); d = min(d, smax((e-1.)*12.+2.2*g, y-.35-.5*g, .5)*.7); d = min(d, box(x-2., y+.3, z-6.5, 10.2, .55, 3.6)); d = min(d, box(x-2., y+.6, z-6.5, 11., .55, 4.5))
    u, v = turn(x-2., z-6.5, .10); d = min(d, arch(u, y-.8, v) if abs(u) < 12. and abs(v) < 9. else max(abs(u)-9., abs(v)-3.))
    # the street to the west: two rows, seen along their length
    u, v = turn(-(x+6.4), z-5.2, -.10); d = min(d, row(u, y-.5, v, 20.4, 3.4, 9.2, .50, 1.)); d = min(d, row(u+.4, y-.5, v+6.6, 20.4, 3.4, 9.2, .50, 0.))
    # and the street that runs back to the temple
    u, v = turn(x-10.6, z-4.0, 1.02); d = min(d, row(u, y-.5, v, 13.6, 3.4, 9.2, .50, 1.))
    # Bel's house, whole: a stepped base, a ring of tall columns, and the pointed steps along its top
    tx, tz = turn(x-12.5, z+12.5, .12); d = min(d, min(box(tx, y-.6, tz, 11.2, 1., 7.8), box(tx, y-1.5, tz, 10.2, .6, 6.8)))
    cel = box(tx, y-7.5, tz, 7.3, 7.4, 4.1); cel = min(cel, max(abs(abs(tx)-7.1)-.35, max(abs(abs(tz)-4.)-.35, y-14.9))); d = min(d, cel); H = 13.
    for g_ in (-1., 1.):
        k = min(max(round(tx/2.9), -3.), 3.); d = min(d, column(tx-k*2.9, y-2., tz-6.0*g_, H, .56, 0.))
        k = min(max(round(tz/3.), -2.), 2.); d = min(d, column(tx-9.1*g_, y-2., tz-k*3., H, .56, 0.))
    ring = max(box(tx, y-15.9, tz, 9.75, .85, 6.65), -box(tx, y-15.9, tz, 8.4, 1.2, 5.3)); ring = min(ring, max(box(tx, y-16.95, tz, 10.2, .24, 7.1), -box(tx, y-16.9, tz, 8.3, .6, 5.2))); d = min(d, ring); d = min(d, box(tx, y-16.0, tz, 9., .3, 6.))
    if y > 16.: d = min(d, max(merlon(tx, y-17.15, abs(tz)-6.5, 1.62, 1.75, .24, 4), abs(tx)-9.75)); d = min(d, max(merlon(tz+.2, y-17.15, abs(tx)-9.55, 1.62, 1.75, .24, 4), abs(tz)-6.6))
    # tower tombs on the far ridge
    for a, b, h, w in ((-21.5, -14., 15., 2.2), (-28., -11., 11., 1.9), (-2.6, -18., 15.5, 2.0)):
        s = box(x-a, y-h/2, z-b, w-.02*y, h/2+2., w-.02*y); s = min(s, box(x-a, y-1., z-b, w+.5, 2.2, w+.5)); s = min(s, box(x-a, y-h+.1, z-b, w+.14, .28, w+.14)); s = min(s, box(x-a, y-h*.55, z-b, w+.12, .16, w+.12)); s = max(s, -box(x-a, y-h*.66, z-b-w, .5, .85, .6)); s = max(s, -box(x-a, y-2.6, z-b-w, .6, 1.5, .6)); d = min(d, s)
    rdg = 5.5+4.*fbm(x*.09, 1., 2., 4)-.10*abs(x+22.)-.9*max(0., abs(x+17.)-9.); d = min(d, max(y-rdg*ss(13., 0., abs(z+16.))-.9*n, -z-24.)*.62 if z < -6. else 9.+z)
    # the siege: a timber tower on wheels, its bridge up, and the camp at its foot
    sx, sz = turn(x+10.6, z+9.4, -.42); sx, sz = sx/1.4, sz/1.4; y0 = y; y = (y-.4)/1.4; w = 2.15-.055*(y-1.); t = 1e9; ax, az = abs(sx), abs(sz)
    if ax < 6. and az < 6.:
        t = max(math.hypot(ax-w, az-w)-.21, abs(y-7.)-6.6)
        for i in range(5):
            yy = 1.6+i*2.75; ww = 2.15-.055*(yy-1.); t = min(t, min(box(sx, y-yy, az-ww, ww+.3, .17, .16), box(ax-ww, y-yy, sz, .16, .17, ww+.3)))
            if i < 4: fl = (1. if i % 2 == 0 else -1.); p = (y-yy)/2.75; q = (p*2.-1.)*fl*(ww-.05); t = min(t, max(max(abs(sx-q)*.72-.11, abs(az-ww)-.10), abs(y-yy-1.37)-1.37)); t = min(t, max(max(abs(sz-q)*.72-.11, abs(ax-ww)-.10), abs(y-yy-1.37)-1.37))
            if i > 0: t = min(t, box(sx, y-yy-.18, sz, ww, .07, ww))
        for k in (1, 3): yy = 1.6+k*2.75; ww = 2.2-.055*(yy-1.); hid = max(box(sx, y-yy-1.35, sz, ww+.12, 1.2, ww+.12), -box(sx, y-yy-1.4, sz, ww-.02, 2., ww-.02)); hid += .05*ss(.35, .5, abs(((sx+sz)*1.4) % 1.-.5)); t = min(t, hid)       # wet hides
        yy = 13.1; t = min(t, max(abs(y-yy-.9+ax*.45)-.13, max(ax-2.0, az-1.95))); t = min(t, box(ax-1.45, y-13.2, az-1.45, .15, .7, .15)); t = min(t, cloth(-(sx-.95), y-17.6, sz, .9, 1.25, 2.))                                                                                  # its roof
        bx_ = sx-2.1; t = min(t, max(max(abs(bx_*.55+(y-10.)*-.84)-.11, abs(bx_*.84+(y-10.)*.55-1.5)-1.6), az-1.15))                                                 # the bridge
        for g_ in (-1., 1.): t = min(t, max(math.hypot(ax-1.9, y-.85)-.92, abs(sz*g_-2.45)-.17)); t = max(t, -max(abs(math.hypot(ax-1.9, y-.85)-.5)-.14, 2.5-sz*g_))
        t = min(t, box(sx, y-1.25, sz, 2.6, .2, 2.3)); lx = sx+.9; t = min(t, max(max(abs(abs(lx)-.32)-.06, abs(sz-2.5-(1.-y/13.)*1.4)-.07), abs(y-6.5)-6.5)); t = min(t, max(max(abs(lx)-.32, abs(sz-2.5-(1.-y/13.)*1.4)-.06), max(abs((y*1.6) % 1.-.5)-.12, abs(y-6.5)-6.5)))
        t = min(t, cap(sx, y, sz, 0., 13.6, 0., 0., 17.8, 0., .09, .05))
    y = y0; d = min(d, t*1.26)
    isl = math.hypot((x+12.5)/15., (z+7.5)/8.5); d = min(d, smax((isl-1.)*5.+1.6*g, y-.55-.4*n, .5)*.75)
    for a, b, r in ((-17.6, -4.2, .5), (-4.6, -5.4, -.3)):                                                        # tents
        u, v = turn(x-a, z-b, r); q = max(max(y-.5-(1.25-abs(u))*1.25, abs(v)-1.5), .2-y); d = min(d, max(q, -max(max(y-.45-(.85-abs(u))*1.1, 1.3-v), -9.))*.75)
    for i in range(7): a = -22.5+i*.62; d = min(d, cap(x, y, z, a, -.4, 8.2+.1*i, a+.35, 1.75+.2*(i % 2), 8.8+.1*i, .10, .03)) # stakes
    # Zenobia's colours in the arch
    u, v = turn(x-2., z-6.5, .10)
    for s in (-1., 1.): d = min(d, cloth(u-5.52*s, y-8.6, v-2.35, .62, 3.4, 1.+s))
    return (d+.03*max(0., f)+.10*max(0., n)*ss(3., .0, y))*.86

# ---------------------------------------------------------------- Megiddo: the mound, the gate with its chambers, the way down to the water
TREES = np.array([  # foot x, y, z, height of the crown, its width, lean
  [-15.5, 1.1, 10.5, 4.6, 2.7, .5], [-20.5, .9, 6.5, 4.2, 2.6, -.4], [-3.2, 1.2, 13.4, 3.9, 2.3, .4], [15.8, 1.6, 9.8, 4.5, 2.7, -.4], [21.5, 1.4, 5.5, 4.4, 2.8, .3], [-14.5, 3.6, 3.2, 3.9, 2.4, .2], [5.2, 2.0, 11.0, 3.4, 2.1, -.3], [19.5, 4.0, -.5, 3.8, 2.4, .2]])
@njit(**J)
def rim(x, z, k=0.):  # the edge of the mound's flat top: under nothing inside. it steps in and out as the old wall did
    a, b = (x-2.5)/15.5, (z+6.)/9.2; return ((a*a*a*a+b*b*b*b+1e-9)**.25-1.)*9.2
@njit(**J)
def megiddo(x, y, z):
    n = fbm(x*.16, y*.16, z*.16, 4); f = fbm(x*.9, y*.9, z*.9, 3); d = 1e9; r = rim(x, z); T = 8.2
    # the mound: twenty-five towns one on another, grassed over, with low terraces and some bare earth
    h = T-max(0., r)*.74; h += .28*math.sin(h*2.1+2.*n)*ss(0., 2., r); h = min(h, T+.15*n); skirt = 1.35+.9*fbm(x*.13, 5., z*.13, 3)-.34*max(0., r-11.5); far = .5*max(0., abs(x-2.5)-25.); h = (max(h, skirt) if r > 5. else h)-far; d = (y-h-.45*n*ss(0., 3., r)-.10*f)*.72
    # the wall, in and out by turns, its stones and its walk
    cx, cz = x-2.5, z+6.; an = math.atan2(cz/9.2, cx/15.5); ins = .55*(1. if (an*8.) % 2. < 1. else 0.)
    if y > 5.:
        w = max(abs(r+.9-ins)-.75, y-T-4.0); w = min(w, max(abs(r+.9-ins)-.88, abs(y-T-3.7)-.12)); m = max(max(abs(r+.32-ins)-.2, y-T-4.95), (.42-tri(an, .0982))*1.3); w = max(min(w, m), T-2.-y); d = min(d, w*.9)
        for a, b, hh in ((-12.2, -1.2, 6.6), (-7.2, 2.7, 5.4), (17., -1., 6.6), (16.6, -12., 6.), (-12.5, -12., 6.)): d = min(d, tower(x-a, y, z-b, 1.75, 1.75, T-2.5, T+hh, .02))
    # the gate: four piers a side make its chambers; towers in front
    gx, gz = x-7.6, z-3.4; u = abs(gx)
    if u < 9. and abs(gz) < 12.:
        g = tower(u-3.1, y, gz, 1.75, 1.9, T-4.2, T+6.4, .015); bd = box(gx, y-T-1.2, gz+5.0, 4.7, 3.9, 4.0); ch = max(u-1.45, y-T-3.6); bd = max(bd, -ch)
        for i in range(3): bd = max(bd, -box(u-2.9, y-T-1.5, gz+3.+i*2.4, 1.3, 2.4, .8))
        ln = max(box(gx, y-T-3.95, gz-.2, 3., .36, 1.1), -9.); ln = min(ln, box(gx, y-T-4.9, gz-.1, 2.2, .8, .9)); ln = min(ln, max(merlon(gx, y-T-5.7, gz-.75, .95, .8, .2, 1), u-1.7)); d = max(d, -max(max(u-1.45, abs(gz+3.)-6.5), max(y-T-3.6, T-y))); d = min(d, min(g, min(bd, ln)))
        for s in (-1., 1.): d = min(d, box(gx-1.28*s, y-T-1.6, gz-1.75-.55, .09, 1.95, .75))                     # its doors, standing open
    # the paved ramp up to it, from the south
    q = z-4.6; hr = T-.05-max(0., q)*.60; u = x-7.6-.045*max(0., q)**1.6; rp = max(abs(u)-1.75, max(y-hr, hr-7.-y)); rp = min(rp, max(abs(abs(u)-1.85)-.24, max(y-hr-.7-.08*vn(x*2., 1., z*2.), hr-7.-y))); rp = max(rp, max(-q, q-15.5)); d = max(d, -max(max(abs(u)-1.7, y-hr-5.), max(-q, q-14.))) ; d = min(d, rp*.85)
    # inside: the governor's house, white, with its porch of columns; long pillared halls; homes
    if y > 7.:
        px, pz = x-1.6, z+7.6; p = box(px, y-T-4.9, pz, 4.9, 5.3, 3.1); p = max(p, -box(px, y-T-10.2, pz, 4.5, .55, 2.7)); p = max(p, -box(px+.6, y-T-2.1, pz-3., 1.9, 2.1, 1.4)); p = min(p, max(math.hypot(abs(px+.6)-.72, pz-2.9)-.24, abs(y-T-2.1)-2.1)); p = min(p, tower(px-3.9, y, pz-1.7, 1.75, 1.9, T, T+13.6, .008))
        for i in range(3): p = max(p, -box(px+3.-i*2.1, y-T-7.6, pz-3.1, .36, .62, .4))
        p = max(p, -box(px-3.9, y-T-10.6, pz-3.5, .36, .62, .5)); p = min(p, max(merlon(px+.9, y-T-10.25, abs(pz)-2.95, .9, .65, .18, 2), abs(px+.9)-3.9)); d = min(d, p)
        for a, b, L in ((-7., -6.6, 3.2), (-7., -9.9, 3.2), (11.4, -8.6, 3.)):
            s = box(x-a, y-T-1.7, z-b, L, 1.9, 1.35); s = max(s, -box(x-a, y-T-1.5, z-b-1.3, L-.3, 1.3, .7)); s = min(s, box(x-a, y-T-3.55, z-b, L+.15, .18, 1.5)); k = round((x-a)/1.1)*1.1; s = min(s, max(max(abs(x-a-k)-.15, abs(z-b-1.2)-.15), max(abs(y-T-1.6)-1.7, abs(x-a)-L))); s = min(s, box(x-a, y-T-4.1, z-b, L, .5, .55)); d = min(d, s)
        for a, b, w, hh, c in ((-4.8, -2.6, 1.5, 5.0, 1.2), (-8.6, -3.8, 1.5, 6.2, 1.2), (-1.4, -2.6, 1.4, 6.2, 1.2), (12.4, -3.6, 1.6, 5.6, 1.3), (14., -6., 1.3, 6.8, 1.2), (8.9, -10.2, 1.6, 8.4, 1.2), (-5.4, -10.5, 1.8, 8.2, 1.3)): d = min(d, house(x-a, y-T+.2, z-b, w, hh, c))
    # the mouth of the water tunnel at the south-west foot: a stone arch, steps, and the pool inside it
    mx, mz = turn(x+9.4, z-7.6, -.22); rk = ell(mx, y-1.2, mz+1.5, 5.6, 5.4, 4.6)+1.1*n+.25*f; d = smin(d, rk*.8, 1.); o = bay(mx, y, 1.9, 2.3); fc = box(mx, y-2., mz-2.55, 3.1, 4.1, .55); fc = max(fc, math.hypot(mx, max(0., y-2.3))-3.25)
    d = min(d, fc); d = min(d, max(max(abs(o-.38)-.38, abs(mz-2.7)-.72), -3.-y)); d = max(d, -max(o, max(-mz-4.5, mz-9.)))
    for i in range(4): d = min(d, box(mx, y+.95-.33*i+.0, mz-4.9+.75*i*-1.+2.2, 1.9, .3, .5) if False else 9.)
    for s in (-1., 1.): d = min(d, box(mx-2.75*s, y-.35, mz-4.5, .42, .85, 1.9))
    # stones in the grass, and the trunks: old olives twisted, almonds slighter
    for a, b, rr in ((-5.5, 11.6, 1.), (11.8, 14.2, 1.2), (-18.3, 9.6, 1.1), (18.2, 11.2, 1.3), (2.2, 13.2, .8)): d = smin(d, (math.sqrt((x-a)**2+((y-.9)*1.3)**2+(z-b)**2)-rr+.6*n+.2*f)*.75, .4)
    for i in range(TREES.shape[0]):
        a, yy, b, hh, w, le = TREES[i]; dx, dz = x-a, z-b
        if dx*dx+dz*dz > 16. or y < yy-2. or y > yy+hh+2.: continue
        tw = math.sin(y*2.2+i)*.16; olive = 1. if i % 2 == 0 or i == 7 else 0.; r0 = .46 if olive > .5 else .27; c = hh*.42
        s = cap(dx+tw, y-yy, dz, 0., -1.2, 0., le*.7, c, 0., r0*1.25, r0*.72)
        for k in range(5): an_ = k*1.257+i; s = smin(s, cap(dx+tw*.5, y-yy, dz, le*.7, c*.94, 0., le+math.cos(an_)*w*.58, hh*(.78+.1*(k % 3)), math.sin(an_)*w*.58, r0*.55, .05), .16)
        d = min(d, (s+.07*math.cos(math.atan2(dz, dx)*6.+y*2.4)*r0)*.85)
    return (d+.03*max(0., f))*.84

S.WORK.update({
  'dhiban': (dhiban, (-34, 33, -3, 23.4, -21, 20), .125, 60000),
  'palmyra': (palmyra, (-33, 25, -3, 26.2, -23, 14), .11, 80000),
  'megiddo': (megiddo, (-33, 38, -3, 23.4, -27, 21), .13, 68000),
})
if __name__ == '__main__':
    for k in sys.argv[1:] or ['dhiban', 'palmyra', 'megiddo']: S.make(k)
