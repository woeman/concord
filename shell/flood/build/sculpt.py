"""Carves what stands in the flood on Concord's first page, one file for each place, plus the thing in the storm.

    pip install numpy numba scikit-image fast-simplification
    python3 shell/flood/build/sculpt.py [name ...]

Each piece is a distance field: a formula that says how far any point is from the stone. That is meshed, thinned out, and
given its true normals and its own shade (how much sky each point sees). A small copy of the field goes in the same file, so
the page can cast the lamp's shadows and find where the waves break. x is right, y is up, z is towards the viewer, in metres.
The waterline is y = 0. The plans are simplified and larger or smaller than life where the picture needs it.
"""
import gzip, json, math, os, struct, sys, time
import numpy as np
from numba import njit, prange
from skimage.measure import marching_cubes
import fast_simplification as fs

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
J = dict(fastmath=True, cache=False)

# ---------------------------------------------------------------- the tools
@njit(**J)
def h3(i, j, k):
    n = (i * 374761393 + j * 668265263 + k * 2147483647 * 3 + 1274126177) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1103515245) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535.0
@njit(**J)
def vn(x, y, z):
    i, j, k = math.floor(x), math.floor(y), math.floor(z); u, v, w = x - i, y - j, z - k; i, j, k = int(i), int(j), int(k)
    u, v, w = u*u*(3-2*u), v*v*(3-2*v), w*w*(3-2*w)
    a = h3(i,j,k)*(1-u)+h3(i+1,j,k)*u; b = h3(i,j+1,k)*(1-u)+h3(i+1,j+1,k)*u
    c = h3(i,j,k+1)*(1-u)+h3(i+1,j,k+1)*u; d = h3(i,j+1,k+1)*(1-u)+h3(i+1,j+1,k+1)*u
    return ((a*(1-v)+b*v)*(1-w)+(c*(1-v)+d*v)*w)*2-1
@njit(**J)
def fbm(x, y, z, o=4):
    s, a = 0.0, .5
    for _ in range(o): s += a*vn(x, y, z); x, y, z, a = x*2.03+7.1, y*2.03+3.7, z*2.03+1.9, a*.5
    return s
@njit(**J)
def ridge(x, y, z, o=5):
    s, a, w = 0.0, .5, 1.0
    for _ in range(o):
        n = 1-abs(vn(x, y, z)); n = n*n*w; w = min(1.0, max(0.0, n*1.6)); s += a*n; x, y, z, a = x*2.07+7.1, y*2.07+3.7, z*2.07+1.9, a*.5
    return s
@njit(**J)
def ss(a, b, x): t = min(1.0, max(0.0, (x-a)/(b-a))); return t*t*(3-2*t)
@njit(**J)
def box(x, y, z, a, b, c):
    x, y, z = abs(x)-a, abs(y)-b, abs(z)-c
    return math.sqrt(max(x,0.)**2+max(y,0.)**2+max(z,0.)**2)+min(max(x,max(y,z)),0.)
@njit(**J)
def smin(a, b, k): h = max(k-abs(a-b), 0.)/k; return min(a, b)-h*h*k*.25
@njit(**J)
def smax(a, b, k): return -smin(-a, -b, k)
@njit(**J)
def ell(x, y, z, a, b, c):
    k = math.sqrt((x/a)**2+(y/b)**2+(z/c)**2); g = math.sqrt((x/a/a)**2+(y/b/b)**2+(z/c/c)**2)+1e-6
    return k*(k-1)/g
@njit(**J)
def cap(x, y, z, ax, ay, az, bx, by, bz, r0, r1):
    px, py, pz, ex, ey, ez = x-ax, y-ay, z-az, bx-ax, by-ay, bz-az
    t = min(1., max(0., (px*ex+py*ey+pz*ez)/(ex*ex+ey*ey+ez*ez)))
    return math.sqrt((px-ex*t)**2+(py-ey*t)**2+(pz-ez*t)**2)-(r0+(r1-r0)*t)
@njit(**J)
def tri(x, p): return abs(((x/p) % 1.0)-.5)*2  # 0 in the middle of each repeat, 1 at its ends
@njit(**J)
def merlon(x, y, z, p, h, d, steps):  # a row of stepped battlements along x, standing on y = 0
    u = abs(((x/p) % 1.0)-.5)*p; best = 1e9
    for s in range(steps):
        w = p*.44*(1-s/steps); best = min(best, box(u, y-h*(s+.5)/steps, z, w, h*.5/steps+.02, d))
    return best

# ---------------------------------------------------------------- the great ziggurat of Ur
@njit(**J)
def tier(x, y, z, y0, y1, a, b, bat, p, dep):
    t = y-y0; hx, hz = a-t*bat, b-t*bat
    bx = dep*ss(.42, .50, tri(x, p)); bz = dep*ss(.42, .50, tri(z+p*.5, p))  # shallow buttresses, wide, with narrow gaps
    return smax(box(x, y-(y0+y1)/2, z, hx-(dep-bx if abs(z)/hz >= abs(x)/hx else 0), (y1-y0)/2, hz-(0 if False else 0))*.98, max(abs(z)-(hz-dep+bx), abs(x)-(hx-dep+bz)), .12)
@njit(**J)
def ur(x, y, z):
    n = fbm(x*.35, y*.35, z*.35); big = fbm(x*.09+5, y*.09, z*.09, 3)
    d = tier(x, y, z, -8., 6.2, 21., 14., .17, 2.6, .5)
    d = min(d, box(x, y-6.5, z, 18.5, .38, 11.7))                       # the parapet of the first stage
    d = max(d, -box(x, y-6.9, z, 17.7, .36, 10.9))
    d = min(d, tier(x, y, z+.6, 6., 11.6, 13.2, 8.0, .15, 2.2, .4))
    d = min(d, max(box(x, y-11.8, z+.6, 12.4, .3, 7.2), -box(x, y-12.2, z+.6, 11.8, .4, 6.6)))
    d = min(d, tier(x, y, z+1., 11., 15.6, 7.6, 4.9, .13, 1.9, .32))
    t = box(x, y-17.6, z+1.2, 4.1, 2.4, 2.9); t = max(t, -box(x, y-17.9, z+1.2, 3.4, 3.2, 2.2)); t = max(t, -box(x, y-17.0, z-1.6, .85, 1.7, 1.2))
    t = min(t, box(x, y-19.95, z-1.75, 1.7, .28, .22)); t = max(t, y-(19.7+1.2*vn(x*.7, 3., z*.7)-1.8*ss(.5, 4., x)))  # the shrine on top, its roof gone
    d = min(d, t)
    # three stairs that meet at one gate
    st = lambda v, s: math.floor(v/s)*s+s*.5
    q = z-13.2; h = 6.6-(q-1.)*.62; hs = 6.6-(math.floor((q-1.)/.42)*.42+.2)*.62
    c = max(max(abs(x)-1.75, y-hs), -q-3.); cw = max(max(abs(abs(x)-2.05)-.34, y-h-.75), -q-3.); d = min(d, max(min(c, cw), z-36.))
    for s in (-1., 1.):
        u = x*s; hh = 6.6-(u-2.)*.44; hs = 6.6-(math.floor((u-2.)/.42)*.42+.2)*.44
        c = max(max(abs(z-14.9)-1.2, y-hs), -u); w = max(max(abs(z-16.25)-.3, y-hh-.7), -u); d = min(d, max(min(c, w), u-24.))
    g = box(x, y-6.4, z-14.2, 3.4, 4.0, 2.5); g = max(g, -box(x, y-7.6, z-14.4, 1.45, 2.1, 4.)); g = max(g, -max(math.hypot(x, y-9.4)-1.45, -(y-9.4)))
    g = min(g, merlon(x+.0, y-10.35, z-16.45, 1.13, .75, .24, 3) if abs(x) < 3.5 else 9.); g = max(g, abs(x)-3.4); d = min(d, max(g, abs(x)-3.4))
    q = z-6.6; hs = 12.-(math.floor(q/.42)*.42)*.92; d = min(d, max(max(abs(x)-1.45, y-hs), max(-q-1., 6.2-y)))
    q = z-3.2; hs = 15.7-(math.floor(q/.4)*.4)*1.02; d = min(d, max(max(abs(x)-1.1, y-hs), max(-q-1., 11.6-y)))
    # four thousand years: worn edges, slumped corners, bites out of the walls
    d = smax(d, -(ell(x-15.5+n, y-8.8, z-9.5, 7.5, 5.2, 6.)+n*2.4), .8); d = smax(d, -(ell(x+11.5, y-13., z-5.5+n, 3.6, 2.8, 4.)+n*1.8), .6)
    rub = y-(1.2+2.6*fbm(x*.25, 1., z*.25)-1.0*max(0., math.hypot(x-19., z-13.)-3.)); d = smin(d, max(rub, math.hypot(x-19., z-13.)-7.)+.3*n, 1.)
    return (d+.30*max(0., n)+.35*max(0., big)+.10*fbm(x*1.7, y*1.7, z*1.7, 3))*.86

# ---------------------------------------------------------------- Birkleyn: the crag, the river cave, a broken bridge
CREST = np.array([  # from x, z, height to x, z, height, and how steeply it falls
  [-15., -13., 13., -5., -12., 25., 1.7], [-5., -12., 25., 5., -11., 37., 1.75], [5., -11., 37., 13., -12., 27., 1.8], [13., -12., 27., 21., -10., 31., 1.75], [21., -10., 31., 31., -11., 13., 1.6],
  [5., -11., 36., 2., -3., 22., 1.7], [2., -3., 22., -2., 5., 11., 1.6], [21., -10., 30., 17., -2., 17., 1.7], [17., -2., 17., 14., 6., 9., 1.6], [-5., -12., 24., -9., -4., 13., 1.7], [-9., -4., 13., -11., 3., 4., 1.5],
  [2., -3., 21., 9., 2., 14., 1.5], [9., 2., 14., 10., 8., 9., 1.5], [21., -9., 26., 26., 0., 9., 1.6]])
@njit(**J)
def shrine(x, y, z):
    wx, wz = x+2.6*vn(x*.13, 4., z*.13)+1.0*vn(x*.4, 2., z*.4), z+2.6*vn(x*.13, 9., z*.13)+1.0*vn(x*.4, 6., z*.4)
    hgt = -9.; r2 = ridge(x*.13+4, 7., z*.13, 5)                    # crests, each falling away on both sides; the highest wins
    for i in range(len(CREST)):
        ax, az, ah, bx, bz, bh, sl = CREST[i]; ex, ez = bx-ax, bz-az; t = min(1., max(0., ((wx-ax)*ex+(wz-az)*ez)/(ex*ex+ez*ez))); q = math.hypot(wx-ax-ex*t, wz-az-ez*t)
        hgt = max(hgt, ah+(bh-ah)*t+1.6*vn(t*7.+i*3, 1., 1.)-sl*q)
    hgt += 4.2*(r2-.45)
    d = (y-hgt)*.46; lean = 1.0*ridge(x*.16+3, y*.07, z*.16, 4)+.6*fbm(x*.55, y*.32, z*.55, 4); d -= lean*.5-.4
    st = y*.9+.5*x*.25+1.2*vn(x*.15, y*.15, z*.15); d += .12*ss(.1, .5, abs((st % 1.9)/1.9-.5))   # beds of limestone
    cz = z-7.; cx = x-4.-.9*math.sin(cz*.2)                                     # the cave, tall and pointed, going back into the hill
    a = math.hypot(cx/4.4, max(0., y-1.)/8.2) if y > 1. else abs(cx)/4.4; w = (a-1.)*3.6+.9*fbm(x*.35, y*.35, z*.35)
    d = smax(d, -max(w, -(z+9.)), 1.4)
    # Malabadi's kind of bridge: one great pointed arch, and the river has taken half of it
    bx, bz = x+17.5, z-11.5-.12*(x+17.5); ax = abs(bx)
    top = 9.8-ax*.34; arch = max(math.hypot(bx-2.6, y+2.5)-10.4, math.hypot(bx+2.6, y+2.5)-10.4)
    b = max(max(y-top, abs(bz)-1.25), -arch); b = max(b, ax-15.); b = min(b, max(max(abs(ax-10.6)-1.7, y-top+.0), abs(bz)-2.0+.10*max(0., y)))
    b = max(b, -max(math.hypot(ax-10.6, y-3.4)-1.0, -4.)); par = max(max(abs(abs(bz)-1.12)-.16, y-top-.62), top-.2-y); b = min(b, max(par, ax-15.))
    gap = bx-(1.6+1.5*fbm(x*.6, y*.6, z*.6)+.22*y); gap2 = 8.6-bx+1.1*fbm(x*.7, y*.7, z*.7)
    b = max(b, -max(-gap, -gap2)) if y > -3 and bx > -6. else b
    b = max(b, bx-12.5) if bx > 0 and y > 7.5+.8*vn(x, y, z) else b
    b += .12*fbm(x*1.3, y*1.3, z*1.3, 3)
    return min(d, b*.9)

# ---------------------------------------------------------------- Hegra: one tomb cut in one rock
@njit(**J)
def tomb(x, y, z):
    n = fbm(x*.17, y*.17, z*.17, 4); f = fbm(x*.7, y*.5, z*.7, 4)
    hx, hz = 11.2, 8.5; t = y/20.; w = 1.-.30*max(0., t)**2.2+.05*math.sin(y*.42)
    k = (abs(x/(hx*w))**3.+abs((z+1.)/(hz*w))**3.+abs(max(0., y)/21.)**4.)**(1/3.2)
    d = (k-1.)*8.+1.7*n+.35*f+.10*math.sin(y*2.4+3.*n)+.05*math.sin(y*6.1+4.*n)
    # the face, cut back flat
    fz = 6.4; cut = max(max(abs(x)-7.0, fz-z), max(y-17.2-.5*vn(x*.6, 0., 3.), -8.-y)); d = smax(d, -cut, .35)
    d = smin(d, max(d, 0.), .1)
    q = z-fz; F = max(max(abs(x)-6.7, y-16.6), -(q+2.)); s = q-.0
    for c in (-5.9, -2.05, 2.05, 5.9): s = min(s, max(box(x-c, y-2., q, .78, 8.6, .42), y-10.6))     # four pilasters
    for c in (-5.9, -2.05, 2.05, 5.9):                                                               # and their horned capitals
        s = min(s, box(x-c, y-10.95, q, .95+.5*ss(10.6, 11.5, y)+.35*ss(.35, 0., abs(y-11.25)), .52, .62))
    s = min(s, box(x, y-11.75, q, 6.9, .24, .72)); s = min(s, box(x, y-12.3, q, 6.6, .32, .45)); s = min(s, box(x, y-12.95, q, 7.1, .34, .62+.45*ss(12.5, 13.3, y)))
    for sg in (-1., 1.):                                                                              # five steps up on each side, a valley between
        for i in range(5): u = x*sg; s = min(s, box(u-(1.2+i*1.25+3.3), y-(13.2+.32*i+.3), q, 3.3, .34+.32*i, .34))
    door = box(x, y-.6, q, 1.75, 4.6, .55); ped = max(q-.5, max(y-7.0+abs(x)*.42, 5.4-y)); ped = max(ped, abs(x)-2.3); s = min(s, min(door, ped)); s = min(s, box(x, y-5.3, q, 2.3, .22, .72))
    s = max(s, -box(x, y-.4, q, 1.05, 4.2, 5.)); s += .05*f+.16*max(0., n)*ss(9., -2., y)              # sand has eaten the lower half
    d = min(d, max(F, s)); d = max(d, -box(x, y-.4, z-4., 1.05, 4.2, 6.)); d = max(d, -box(x, y-1., z-.5, 3.4, 4.5, 3.4))
    for a, b, r, h, sd in ((-19.5, -5., 6.2, 11., 1.), (19., -9., 7.5, 14., 2.), (16.5, 6., 3.4, 4.6, 3.), (-14.5, 7., 2.4, 2.6, 4.)):
        m = fbm(x*.22+sd*9, y*.22, z*.22, 4); e = ((abs((x-a)/r)**2.6+abs((z-b)/r)**2.6+abs(max(0., y)/h)**3.)**(1/2.7)-1.)*r*.7+1.5*m+.3*f+.10*math.sin(y*2.4+3.*m)
        d = min(d, e)
    return d*.8

# ---------------------------------------------------------------- Susa: the audience hall, its columns and their bulls
COLS = np.array([[-15.,-7.,19.,1],[-9.,-7.,19.,1],[-3.,-7.,11.5,0],[3.,-7.,19.,1],[9.,-7.,19.,1],[15.,-7.,14.6,0],
                 [-15.,-1.,8.4,0],[-9.,-1.,19.,1],[-3.,-1.,19.,1],[3.,-1.,5.2,0],[9.,-1.,19.,1],[15.,-1.,19.,1],
                 [-15.,5.,3.2,0],[-9.,5.,13.2,0],[-3.,5.,19.,1],[3.,5.,19.,1],[9.,5.,7.2,0],[15.,5.,2.4,0]])
@njit(**J)
def bull(x, y, z):  # two foreparts, back to back, along x; y = 0 is the top of the shaft
    u = abs(x); s = ell(u-1.0, y-1.25, z, 1.55, .78, .72); s = smin(s, ell(u-2.0, y-1.35, z, .72, .85, .66), .35)     # body and chest
    s = smin(s, cap(u, y, z, 2.05, 1.7, 0., 2.55, 2.75, 0., .60, .42), .3)                                          # neck
    s = smin(s, cap(u, y, z, 2.55, 2.9, 0., 3.35, 2.45, 0., .40, .24), .18)                                         # head, looking down a little
    a = abs(z); s = min(s, cap(u, y, a, 2.5, 3.15, .28, 2.45, 3.62, .72, .13, .10)); s = min(s, cap(u, y, a, 2.45, 3.62, .72, 2.72, 4.12, .60, .10, .03))
    s = min(s, cap(u, y, a, 2.35, 3.0, .38, 2.2, 2.95, .80, .12, .05))                                              # ears
    s = smin(s, cap(u, y, a, 2.35, 1.05, .42, 2.75, .62, .44, .24, .17), .12); s = smin(s, cap(u, y, a, 2.75, .62, .44, 2.0, .28, .46, .17, .13), .08)  # folded forelegs
    return min(s, max(box(x, y-1.75, z, .62, .5, .85), -box(x, y-2.3, z, .42, .4, 1.2)))
@njit(**J)
def court(x, y, z):
    n = fbm(x*.4, y*.4, z*.4); f = fbm(x*1.5, y*1.5, z*1.5, 3); d = 1e9
    for i in range(COLS.shape[0]):
        cx, cz, H, whole = COLS[i]; u, w = x-cx, z-cz; r = math.hypot(u, w)
        if r > 6.: d = min(d, r-5.); continue
        top = 13.6 if whole else H-1.1+1.3*vn(x*1.1+i*7, 0., z*1.1)
        s = max(r-(.98-.020*y), y-top); s = min(s, max(r-1.75+.35*abs(y-.2), abs(y-.2)-.85)); s = min(s, max(math.hypot(r-1.12, y-1.25)-.24, -9.))
        s = min(s, max(r-2.05, abs(y+1.2)-.7))
        if whole:
            c = max(r-(.78+.42*ss(13.4, 14.6, y)), abs(y-14.)-.7); c = min(c, max(r-(1.25-.4*ss(14.5, 15.6, y)), abs(y-15.1)-.55))
            sq = max(abs(u), abs(w)); a = min(abs(u), abs(w)); c = min(c, max(sq-.86, max(abs(y-16.3)-.8, a-.62)))
            s = min(s, c)
            if y > 15.5: s = min(s, bull(u, (y-16.95), w))
        d = min(d, s)
    # what is left of the roof, the terrace, a doorway, and a column that has come down
    b = min(box(x+6., y-19.25, z+7., 4.7, .5, .55), box(x+12., y-19.25, z+7., 4.4, .5, .55)); b = max(b, -(x+2.6+.8*n)); d = min(d, b)
    d = min(d, box(x-12., y-19.25, z+4., .55, .5, 4.2))
    t = box(x, y+2.6, z+1., 20., 2.0, 10.5); t = min(t, box(x, y+3.6, z+1., 21.5, 2.0, 12.)); d = min(d, t)
    g = box(x+21., y-3., z-3., 2.5, 7.2, 1.); g = max(g, -box(x+21., y-1.6, z-3., 1.35, 6.4, 3.)); g = min(g, box(x+21., y-9.6, z-3., 2.9, .42, 1.3)); d = min(d, g)
    k = cap(x, y, z, 5., .1, 10.6, 17.5, .7, 12.4, .92, .80); k = max(k, -max(abs(x-11.4-.4*n)-.22, -9.)); d = min(d, k)
    return (d+.06*max(0., f)+.12*max(0., n))*.85

# ---------------------------------------------------------------- Babylon: the Ishtar Gate and what is left of its walls
@njit(**J)
def gatehouse(x, y, z, W, a, H, h, dep):  # two towers W apart with an arch between, front face at z = 0
    u = abs(x)-W; t = box(u, y-(H-8.)/2, z+a*.9, a, (H+8.)/2, a*.9)
    c = box(x, y-(h-8.)/2, z+dep/2+.9, W, (h+8.)/2, dep/2)
    r = W-a-.55; arch = max(abs(x)-r, y-6.2) if y < 6.2 else math.hypot(x, (y-6.2)*.92)-r
    c = max(c, -max(arch, -30.)); c2 = max(max(arch-.45, -(arch)), abs(z+.75)-.35); c = min(c, max(c2, y-12.))
    for yy, e in ((H-.9, .22), (H-3.1, .14), (1.6, .14)): t = min(t, box(u, y-yy, z+a*.9, a+e, .16, a*.9+e))
    c = min(c, box(x, y-(h-.8), z+dep/2+.9, W, .16, dep/2+.18))
    m = merlon(u+a*.0, y-H, z-.0+.32, a*2/4., 1.35, .30, 4); m = max(m, abs(u)-a)
    m2 = merlon(z+a*.9, y-H, abs(u)-a+.32, a*1.8/4., 1.35, .30, 4); m2 = max(m2, abs(z+a*.9)-a*.9)
    m3 = merlon(x, y-h, z+1.2, 1.25, 1.2, .28, 4); m3 = max(m3, abs(x)-W+a)
    return min(min(t, c), min(m, min(m2, m3)))
@njit(**J)
def ishtar(x, y, z):
    n = fbm(x*.3, y*.3, z*.3); f = fbm(x*1.4, y*1.4, z*1.4, 3)
    d = gatehouse(x, y, z-5., 5.0, 2.35, 15.2, 12.6, 3.)
    b = gatehouse(x, y, z+4.5, 6.6, 3.0, 21., 17.4, 4.); b = max(b, -(ell(x-10.5+n, y-22., z+4., 4.6, 7., 7.)+n*2.2)); d = min(d, b)
    pas = min(box(abs(x)-3.1, y-1., z-.4, .8, 9.6, 4.), 1e9); d = min(d, pas)
    # the city wall, running off both ways and falling into the water
    ax = abs(x); H = 10.8+(-7.5*ss(13., 27., x) if x > 0 else -4.5*ss(17., 30., -x))+2.6*fbm(x*.22, 2., .0, 4)
    w = max(max(y-H, abs(z+4.5)-2.3+.03*y), max(6.-ax, ax-31.)); m = merlon(x, y-10.8, z+2.5, 1.9, 1.3, .35, 3); m = max(m, max(6.-ax, y-H-1.6+3.*ss(9., 14., ax)*0.)); m = max(m, (10.8-H)*2.)
    tw = 1e9
    for c, h in ((-17., 14.), (15.5, 9.5), (-27., 7.)): q = box(x-c, y-(h-8.)/2, z+3.6, 2.5, (h+8.)/2+1.2*n, 3.4); tw = min(tw, max(q, y-h-1.6*fbm(x*.5, 5., z*.5)))
    w = min(min(w, m), tw); w = smax(w, -(ell(x-21., y-9., z+4., 4.5, 5.5, 6.)+2.*n), .5)
    w += .18*max(0., n)+.22*ss(.5, .0, tri(x+.6, 2.4))*(1. if abs(z+4.5) > 1.6 else 0.)*.6
    r = max(y-(1.5+2.4*fbm(x*.3, 1., z*.3)-.62*max(0., math.hypot((x-20.)*.8, z-1.)-2.)), math.hypot(x-20., z-1.)-9.)
    d = min(d, min(w, r*.7)); return (d+.05*max(0., f)+.07*max(0., n))*.86

# ---------------------------------------------------------------- Qurna: halls of bound reeds on an island of cut reeds
@njit(**J)
def hall(x, y, z, L, W, H, ribs):  # length along z, front at z = 0
    v = (abs(x/W)**2.3+max(0., y/H)**2.0)**.47 if y > 0 else abs(x)/W
    sh = (v-1.)*min(W, H)*.92; zz = z+L/2
    body = max(sh, abs(zz)-L/2+.35); body = max(body, -(max(sh+.32, abs(zz)-L/2)))
    p = L/(ribs-1); u = ((-z)/p+.5) % 1.0-.5; rib = math.hypot(sh-.10, u*p)-.36; rib = max(rib, abs(zz)-L/2-.4); rib += .035*math.cos(max(abs(x), y)*5.)
    d = min(body, rib)
    lat = max(max(sh, abs(z+.55)-.10), -.1*0); hole = max(max(abs(x)-.85, y-2.6), -5.) ; g = max(abs((x % .7)-.35)-.21, abs(((y+.2) % .8)-.4)-.26)
    lat = max(lat, -hole); lat = max(lat, -max(g, 2.9-y)) if y > 2.9 else lat; d = min(d, lat)
    for c, r, h in ((-W*.92, .52, H*1.18), (W*.92, .52, H*1.18), (-1.35, .42, H*1.12), (1.35, .42, H*1.12)):
        q = cap(x, y, z, c, -1., .15, c*.97, h, .15, r, r*.52); q += .05*math.cos(y*5.2); d = min(d, q)
    return d
@njit(**J)
def confluence(x, y, z):
    n = fbm(x*.3, y*.3, z*.3); f = fbm(x*1.8, y*1.8, z*1.8, 3)
    c, s = math.cos(.42), math.sin(.42); a, b = (x-1.)*c-(z-7.)*s, (x-1.)*s+(z-7.)*c
    d = hall(a, y-.9, b, 21., 5.0, 8.2, 8)
    c2, s2 = math.cos(-.5), math.sin(-.5); a, b = (x+16.)*c2-(z+6.)*s2, (x+16.)*s2+(z+6.)*c2; d = min(d, hall(a, y-.6, b, 12., 3.0, 5.0, 6))
    c2, s2 = math.cos(.9), math.sin(.9); a, b = (x-20.)*c2-(z+8.)*s2, (x-20.)*s2+(z+8.)*c2; d = min(d, hall(a, y-.5, b, 10., 2.6, 4.3, 5))
    for ax, az, rx, rz, h in ((-1., -2., 12.5, 13.5, .95), (-17., -10., 6.5, 8.5, .65), (22., -10., 6., 7., .55), (-10., 9., 3.2, 2.2, .3)):
        e = math.hypot((x-ax)/rx, (z-az)/rz); g = (e-1.)*min(rx, rz)+1.6*n; d = min(d, smax(g*.8, y-h-.25*n-.12*f, .5))
    return d*.8

# ---------------------------------------------------------------- what is in the storm
@njit(**J)
def bez(t, a, b, c, d): m = 1-t; return m*m*m*a+3*m*m*t*b+3*m*t*t*c+t*t*t*d
@njit(**J)
def deep(x, y, z):
    d, px, py, pz = 1e9, 0., 0., 0.; n = fbm(x*.16, y*.16, z*.16)
    for i in range(41):  # the neck, up out of the sea and over
        t = i/40.; qx, qy, qz = bez(t, 26., 34., -16., -20.), bez(t, -14., 42., 78., 40.), bez(t, -8., -4., 2., 14.)
        if i: d = smin(d, cap(x, y, z, px, py, pz, qx, qy, qz, 7.2-4.2*(t-.025), 7.2-4.2*t), .8)
        if i > 3 and i % 2 == 0:  # the crest along its back
            dx, dy = qx-px, qy-py; l = math.hypot(dx, dy)+1e-6; ux, uy = dy/l, -dx/l; r = 7.0-4.2*t; d = smin(d, cap(x, y, z, qx+ux*r*.8, qy+uy*r*.8, qz, qx+ux*(r+4.6-2.2*t)-dx*1.1, qy+uy*(r+4.6-2.2*t)-dy*1.1, qz, 1.1, .12), .6)
        px, py, pz = qx, qy, qz
    hx, hy, hz = x+20., y-40., z-14.
    h = cap(hx, hy, hz, 1., 2., -1., -6., -5.5, 5., 3.7, 2.3); h = smin(h, cap(hx, hy, hz, -6., -5.5, 5., -11.5, -11., 9., 2.2, 1.15), 1.6)
    h = smin(h, cap(hx, hy, hz, -1., -3.5, 1.5, -7.6, -13.2, 7., 1.9, .75), .8)                    # the jaw, open
    d = smin(d, h, 1.5)
    for s in (-1., 1.):
        d = smin(d, cap(hx, hy, hz, .5, 3.5, s*2.4-1., 7., 11., s*6.-3., 1.15, .7), .7); d = smin(d, cap(hx, hy, hz, 7., 11., s*6.-3., 5., 19., s*7.5-1., .72, .08), .3)
        d = smin(d, cap(hx, hy, hz, 2., .5, s*3.0-1., 9., 1.5, s*7.-5., .8, .06), .5)
    for cx, cz, R, r in ((58., -22., 15., 5.2), (-46., -26., 13., 4.4), (-74., -10., 8.5, 3.)):    # coils, coming up further off
        q = math.hypot(math.hypot(x-cx, y+3.)-R, z-cz)-r*(1.-.2*abs(x-cx)/R); d = min(d, q)
        for k in range(7): a = .35+k*.41; d = smin(d, cap(x, y, z, cx+math.cos(a)*(R+r*.7), -3.+math.sin(a)*(R+r*.7), cz, cx+math.cos(a+.09)*(R+r+2.4), -3.+math.sin(a+.09)*(R+r+2.4), cz, .9, .1), .5)
    return (d+.5*n)*.8

# name: field, box (x0 x1 y0 y1 z0 z1), voxel, triangles, field box, field size
WORK = {
  'ur': (ur, (-24, 26, -3, 20.6, -15, 27), .125, 52000),
  'shrine': (shrine, (-35, 36, -3, 43, -26, 19), .19, 58000),
  'treasury': (tomb, (-28, 29, -3, 21.5, -19, 12), .125, 50000),
  'court': (court, (-25, 23, -3, 21.6, -13, 15), .105, 66000),
  'ishtar': (ishtar, (-33, 32, -3, 23, -14, 11), .115, 60000),
  'confluence': (confluence, (-26, 30, -3, 12, -24, 14), .105, 56000),
  'deep': (deep, (-90, 82, -4, 66, -36, 32), .5, 16000),
}
def grid(f, B, v):
    xs, ys, zs = (np.arange(B[i], B[i+1]+v, v) for i in (0, 2, 4))
    @njit(parallel=True, fastmath=True)
    def run(xs, ys, zs):
        o = np.empty((len(xs), len(ys), len(zs)), np.float32)
        for i in prange(len(xs)):
            for j in range(len(ys)):
                for k in range(len(zs)): o[i, j, k] = f(xs[i], ys[j], zs[k])
        return o
    return run(xs, ys, zs)
def light(f, P, eps):
    rng = np.random.default_rng(3); D = rng.normal(size=(40, 3)); D /= np.linalg.norm(D, axis=1)[:, None]
    @njit(parallel=True, fastmath=True)
    def run(P, D):
        N = np.empty_like(P); A = np.empty(len(P))
        for i in prange(len(P)):
            x, y, z = P[i]; g = np.array([f(x+eps, y, z)-f(x-eps, y, z), f(x, y+eps, z)-f(x, y-eps, z), f(x, y, z+eps)-f(x, y, z-eps)]); g /= math.sqrt((g**2).sum())+1e-9; N[i] = g
            s = w = 0.
            for d in D:
                c = d[0]*g[0]+d[1]*g[1]+d[2]*g[2]; q = d if c > 0 else -d; c = abs(c)
                if q[1] < -.25: q = np.array([q[0], -q[1]*.3, q[2]])
                t, o = eps*3, 1.
                for _ in range(9):
                    h = f(x+g[0]*eps*2+q[0]*t, y+g[1]*eps*2+q[1]*t, z+g[2]*eps*2+q[2]*t); o = min(o, max(0., .5+.5*h/(.22*t))); t += max(.18, h) ;
                    if t > 9. or o <= 0.: break
                s += o*c; w += c
            A[i] = s/w
        return N, A
    return run(P, D)

def make(name):
    f, B, v, tris = WORK[name]; t0 = time.time(); g = grid(f, B, v)
    # cap the sides of the block, then keep only what can be seen
    g[0] = g[-1] = 1; g[:, -1] = 1; g[:, :, 0] = g[:, :, -1] = 1
    V, F, _, _ = marching_cubes(g, 0, spacing=(v, v, v)); V += np.array([B[0], B[2], B[4]])
    V, F = fs.simplify(V.astype(np.float32), F.astype(np.int32), target_reduction=1-tris/len(F), agg=4)
    N, A = map(np.nan_to_num, light(f, V.astype(np.float64), v*.6))
    bad = np.linalg.norm(N, axis=1) < .5; fnn = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); acc = np.zeros_like(V); [np.add.at(acc, F[:, k], fnn) for k in range(3)]; acc *= np.sign((acc*N).sum()); acc /= np.linalg.norm(acc, axis=1)[:, None]+1e-9; N[bad] = acc[bad]
    # throw away small floating crumbs and what lies too deep to show; wind every face outwards
    cn = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); flip = (cn*N[F].sum(1)).sum(1) < 0; F[flip] = F[flip][:, ::-1]
    F = F[V[F][:, :, 1].max(1) > -2.2]
    used, F = np.unique(F, return_inverse=True); F = F.reshape(-1, 3); V, N, A = V[used], N[used], A[used]
    # order the faces so that neighbours sit together in the file: it squeezes smaller and draws faster
    c = V[F].mean(1); q = ((c-c.min(0))/(np.ptp(c, 0)+1e-6)*63).astype(int); key = sum(((q[:, a] >> b) & 1) << (b*3+a) for a in range(3) for b in range(6)); F = F[np.argsort(key, kind='stable')]
    _, first = np.unique(F.ravel(), return_index=True); order = np.argsort(first); rank = np.empty(len(order), int); rank[order] = np.arange(len(order)); F = rank[F]; V, N, A = V[order], N[order], A[order]
    S = max(abs(np.array(B, float)))/32000; P = np.round(V/S).astype('<i2'); n8 = np.round(N*127).astype('i1'); a8 = np.round(np.clip(A, 0, 1)*255).astype('u1')
    # the small field: 8 bits, from -2 m inside to 6 m outside
    FB = (B[0]-6, B[1]+6, -4, B[3]+4, B[4]-6, B[5]+6); size = (96, 44, 72); ax = [np.linspace(FB[2*i], FB[2*i+1], size[i]*2+1)[1::2] for i in range(3)]
    @njit(parallel=True)
    def fld(X, Y, Z):
        o = np.empty((len(Z), len(Y), len(X)), np.float32)
        for k in prange(len(Z)):
            for j in range(len(Y)):
                for i in range(len(X)): o[k, j, i] = f(X[i], Y[j], Z[k])
        return o
    fl = np.round(np.clip((fld(*ax)+2)/8, 0, 1)*255).astype('u1'); wide = len(V) > 65535
    # columns of bytes squeeze better than rows; the indices are kept as differences
    d = np.diff(P.astype(int), axis=0, prepend=0).astype('<i2'); idx = np.diff(F.ravel().astype(np.int64), prepend=0).astype('<i4')
    b = lambda a: a.tobytes(); hl = lambda a: b(a.view('u1').reshape(-1, a.itemsize).T)
    parts = [*[hl(d[:, i].copy()) for i in range(3)], *[b(n8[:, i].copy()) for i in range(3)], b(a8), hl(idx.copy()), b(np.diff(fl.astype(np.int16), axis=2, prepend=0).astype('u1'))]
    head = json.dumps({'v': len(V), 'i': int(F.size), 's': S, 'box': FB, 'size': size}).encode(); head += b' '*(-len(head) % 4)
    data = gzip.compress(struct.pack('<I', len(head))+head+b''.join(parts), 9, mtime=0); open(os.path.join(OUT, name+'.bin'), 'wb').write(data)
    print(f'{name}: {len(V)} points, {len(F)} faces, {len(data)//1024} KB, {time.time()-t0:.0f} s', flush=True)

if __name__ == '__main__':
    for k in sys.argv[1:] or WORK: make(k)
