"""Where things are on the Jordan board. One stretch, used by the board, the land and the road."""
import numpy as np
from scipy import ndimage as nd
W, H = 184, 194
LAT = ([32.86, 31.95, 31.72, 31.08, 30.70, 29.28], [0, 37, 54, 122, 144, 194])
RIFT = ([29.3, 29.6, 30.0, 30.6, 31.0, 31.5, 32.0, 32.9], [34.96, 35.0, 35.14, 35.34, 35.44, 35.49, 35.56, 35.60])
LON = ([-.6, 0, .30, .62, 1.6, 2.4], [-26, 0, 40, 76, 126, 158]) # cells east of the rift line, by degrees
def rx(lat): return 24 + (np.interp(lat, *RIFT) - 35.3) * 34
def at(lon, lat): r = np.interp(lat, *RIFT); return float(rx(lat) + np.interp(lon - r, *LON)), float(np.interp(-lat, [-a for a in LAT[0]], LAT[1]))
def latof(y): return np.interp(y, LAT[1], LAT[0])
def noise2(cell, seed, octs=1, w=W, h=H, k=1):
    """smooth noise about -1..1 over the board; k samples to a cell"""
    out = 0; amp = 1; tot = 0
    for o in range(octs):
        r = np.random.default_rng(seed * 131 + o); c = cell / 2 ** o; g = r.standard_normal((int(h / c) + 4, int(w / c) + 4)); yy, xx = (np.mgrid[0:int(h * k), 0:int(w * k)] + .5) / k / c + 1
        out = out + amp * nd.map_coordinates(g, [yy, xx], order=3, mode='nearest'); tot += amp; amp *= .5
    return out / tot / .75
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def wob(y, s, a=1): return a * (np.sin(y * .11 + s) * 1.5 + np.sin(y * .23 + s * 2.1) * .9 + np.sin(y * .47 + s * 3.7) * .5)
def mid(y): return rx(latof(y))                                        # the floor of the great valley
def _dead(X, Y): # the lake: its two shores, and the tongue of land (the Lisan) from the east
    y0, y1 = at(35.5, 31.76)[1], at(35.45, 31.10)[1]; t = (Y - y0) / (y1 - y0); w = np.sqrt(np.clip(t * (1 - t) * 4, 0, 1)) ** .85
    lo = mid(Y) - 9.5 * w + wob(Y, 1, .9); hi = mid(Y) + 8 * w + wob(Y, 4, .8); inb = (t > 0) & (t < 1) & (X > lo) & (X < hi)
    c = mid(Y) + 7; d = np.hypot((X - c) / 10.5, (Y - (y0 + (y1 - y0) * .70)) / 6.5) + np.sin(Y * .8) * .05; return inb & (d > 1)
DEAD = _dead
def GULF(X, Y): x, y = at(34.99, 29.50); return (Y > y + np.abs(X - x + 2 + wob(Y, 2, .5)) ** 2 * .05) & (np.abs(X - (x - 2) + (Y - y) * .32 + wob(Y, 2, .5)) < 9)
def west(Y): return mid(Y) + 1.5 + wob(Y, 3, .8) + np.where((Y > 54) & (Y < 122), 0, 0) - 1.5
def east(Y): return np.interp(Y, [0, 18, 34, 50, 66, 86, 104, 122, 140, 156, 172, 186, 194], [138, 150, 162, 172, 166, 152, 146, 148, 142, 132, 118, 100, 90]) + wob(Y, 5, 1.8)
def top(X): return np.interp(X, [0, 36, 60, 90, 120, 140, 160, 184], [6, 5, 4, 7, 3, 5, 20, 30]) + wob(X, 6, 1.2)
def foot(X): return np.interp(X, [0, 20, 50, 80, 105, 184], [189, 189, 190, 187, 182, 180]) + wob(X, 7, 1)
RIVERS = [
 ('jordan', [(35.60, 32.86), (35.585, 32.6), (35.57, 32.4), (35.555, 32.2), (35.56, 32.0), (35.53, 31.85), (35.52, 31.75)], .9),
 ('yarmouk', [(36.28, 32.72), (36.05, 32.76), (35.85, 32.74), (35.68, 32.73), (35.585, 32.66)], .6),
 ('jabbok', [(35.96, 32.0), (36.1, 32.06), (36.13, 32.14), (36.0, 32.2), (35.85, 32.19), (35.7, 32.15), (35.555, 32.07)], .7),
 ('arnon', [(36.34, 31.27), (36.2, 31.34), (36.08, 31.325), (35.97, 31.365), (35.88, 31.335), (35.79, 31.375), (35.70, 31.355), (35.62, 31.40), (35.545, 31.41)], .8),
 ('zered', [(36.05, 30.88), (35.9, 30.9), (35.75, 30.92), (35.62, 30.97), (35.5, 31.03), (35.45, 31.08)], .6),
]
def ROAD(prov):
    p = {q['n']: (q['lx'] + .5, q['ly'] + .5) for q in prov}; s = ['Bostra', 'Gerasa', 'Rabbath Ammon', 'Heshbon', 'Madaba', 'Dhiban', 'Arnon Gorge', 'Areopolis', 'Karak', 'Tannur', 'Bozrah', 'Shobak', 'Petra', 'Humayma', 'Ezion-Geber']; return [p[n] for n in s]
