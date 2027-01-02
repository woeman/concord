#!/usr/bin/env python3
"""Paints the land and packs it for the page.
    python3 paint_ground.py <scratch folder with height.npz> ../land [--fast]
ground.webp  the board's colour: rock by its beds, soil by its slope and water, fields, scrub, rivers and the white road
normal.webp  which way each grain of it faces, finer than the mesh can show
round.webp   the same land carried on past the board, in less detail;   land.bin: the heights, then the heights round it"""
import json, sys, os, struct
import numpy as np
from scipy import ndimage as nd
from PIL import Image
from geo import *
src, out = sys.argv[1], sys.argv[2]; FAST = '--fast' in sys.argv; os.makedirs(out, exist_ok=True)
d = np.load(src + '/height.npz', allow_pickle=True); X0, Y0, K = [int(v) for v in d['origin']]; Z0 = d['Z'].astype('f4'); road = d['road']; ny, nx = Z0.shape
TOWN = {p['n']: (p['lx'] + .5, p['ly'] + .5) for p in json.load(open('board.json'))['provinces']}; SEATS = json.load(open(src + '/seats.json'))
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'f4') / 255
def paint(x0, y0, x1, y1, R, fine):
    w, h = int((x1 - x0) * R), int((y1 - y0) * R); yy, xx = np.mgrid[0:h, 0:w].astype('f4'); X = (xx + .5) / R + x0; Y = (yy + .5) / R + y0; co = [(Y - Y0) * K, (X - X0) * K]
    up = lambda a, o=1: nd.map_coordinates(a.astype('f4'), co, order=o, mode='nearest', output='f4')
    seed = [0]
    def N(cell, octs=1, sx=1, sy=1): # noise made fast: small grids stretched up
        o = np.zeros((h, w), 'f4'); a = 1; t = 0; seed[0] += 1
        for i in range(octs): # one grid for the whole land, so that the board and the land round it match where they meet
            c = cell / 2 ** i; r = np.random.default_rng(seed[0] * 97 + i)
            if c * R < 1.3: q = r.standard_normal((h, w)).astype('f4') * .6
            else: g = r.standard_normal((int((ny / K) / c / sy) + 4, int((nx / K) / c / sx) + 4)).astype('f4'); q = np.array(Image.fromarray(g).resize((w, h), Image.BICUBIC, box=((x0 - X0) / c / sx + 1, (y0 - Y0) / c / sy + 1, (x1 - X0) / c / sx + 1, (y1 - Y0) / c / sy + 1)))
            o += a * q; t += a; a *= .5
        return o / t / .62
    S = lambda a, b, v: smooth(a, b, v).astype('f4'); mix = lambda c, e, k: c + (np.asarray(e, 'f4') - c) * k[..., None]
    Z = up(Z0, 3); u = up(d['u']); t = up(d['t']); red0 = up(d['red']); gorge = up(d['gorge']); head = up(d['head']); A = np.log2(up(np.maximum(1, nd.gaussian_filter(d['A'], .6)))); outs = up(d['outs']); seam = up(d['sea'].astype('f4'))
    if fine: # drawn again at full size, so that no bank shows the grid
        sea_ = up(d['shore']) < 0 if 'shore' in d else DEAD(X, Y) | GULF(X, Y); outs = (nd.distance_transform_edt(~sea_) / R).astype('f4'); seam = np.clip(nd.distance_transform_edt(sea_) / R * 4, 0, 1).astype('f4')
    L_ = d['lines'].astype('f4'); riv = np.full((h, w), 1e3, 'f4')
    for wd in np.unique(L_[:, 2]):
        m = np.ones((h, w), bool); p = L_[L_[:, 2] == wd][:, :2]; ii = ((p - [x0, y0]) * R).astype(int); ok = (ii[:, 0] >= 0) & (ii[:, 1] >= 0) & (ii[:, 0] < w) & (ii[:, 1] < h); m[ii[ok][:, 1], ii[ok][:, 0]] = 0; q = nd.gaussian_filter(nd.distance_transform_edt(m).astype('f4') / R, R * .12) / wd; riv = np.minimum(riv, q)
    gy, gx = np.gradient(Z, 1 / R); slope = np.hypot(gx, gy)
    # fine relief: fluted cliffs, ledges, scree, furrows
    cl = S(.55, 1.5, slope); n1, n2, n3 = N(1.1, 3), N(.45, 2), N(.16, 2); bedn = N(9, 2) * .10 + n2 * .02
    Zf = Z + cl * (n1 * .10 + (1 - np.abs(n2)) * .10 + n3 * .035) + (1 - cl) * (n1 * .022 + n3 * .009); Zf -= cl * .030 * np.sin(6.283 * (Z + bedn) / .155) + cl * .018 * np.sin(6.283 * (Z + bedn) / .071)
    Zs1, Zs2 = nd.gaussian_filter(Z0, 1.0 * K), nd.gaussian_filter(Z0, 3.2 * K); ao = np.clip(.55 * (up(Zs1) - Z) + .30 * (up(Zs2) - Z), -.5, 1.1)
    # where things are
    big = N(16, 3); mid_ = N(5, 3); sm_ = N(1.6, 3); gr = N(.3, 2); warpX = X + big * 3 + mid_ * 1.2; warpY = Y + mid_ * 3
    north = S(56, 30, warpY) * S(112, 84, warpX); south = S(146, 158, warpY + (X - 60) * -.05); east = S(head + 30, head + 52, u + big * 5 + mid_ * 2); bas = S(-7, 6, (X - 112) * .62 - (Y - 20) * .55 + big * 5 + mid_ * 3) * S(74, 56, warpY); uu = X - mid(np.clip(Y, -20, 210)) + big * 1.2 + sm_ * .5; valley = S(13.5, 8.5, uu) * S(-16, -12, uu); wet = S(8, 4.5, riv + sm_ * .6) * 0 + S(2.3, .7, riv + sm_ * .35)
    red = np.clip(np.maximum(red0, south * S(.3, .9, slope)), 0, 1); west_ = S(-10, -15, u)
    # ---- soils ----
    col = np.zeros((h, w, 3), 'f4') + rgb('#cda95c')
    col = mix(col, rgb('#b98f3e'), .55 * S(-.4, .9, mid_)); col = mix(col, rgb('#e2c67f'), .5 * S(.1, 1.3, sm_ + big * .4))
    col = mix(col, rgb('#9da552'), .62 * S(-.1, .9, big * .7 + mid_ * .7) * (1 - east) * (1 - south)) # spring green still in the hollows
    hill = rgb('#7f8f4f') * 1.02; col = mix(col, hill, north * .80); col = mix(col, rgb('#5f7540'), north * .6 * S(-.1, 1, mid_ + sm_ * .5)); col = mix(col, rgb('#b9a65c'), north * .45 * S(.3, 1.2, sm_ - mid_ * .3))
    des = mix(np.zeros_like(col) + rgb('#dcb987'), rgb('#c69a63'), .75 * S(-.5, .9, mid_ + big * .5)); des = mix(des, rgb('#8b7560'), .55 * S(.25, 1.1, N(7, 4))); des = mix(des, rgb('#ecd3a6'), .6 * S(.6, 1.5, sm_ + mid_ * .5)); col = mix(col, des, east)
    sand = mix(np.zeros_like(col) + rgb('#d09468'), rgb('#e3ba8e'), S(-.6, .9, mid_)); sand = mix(sand, rgb('#bd7654'), .5 * S(.2, 1.2, big)); col = mix(col, sand, south * (1 - .55 * east))
    lava = mix(np.zeros_like(col) + rgb('#4a4544'), rgb('#6a6050'), S(-.5, .8, sm_)); lava = mix(lava, rgb('#8d8350'), .55 * S(.2, 1.2, mid_)); lava = mix(lava, rgb('#2f2e31'), .6 * S(.5, 1.3, gr + sm_ * .5)); col = mix(col, lava, bas * (.55 + .4 * S(-.6, .6, mid_ + sm_ * .4)))
    jordan = S(56, 44, Y); vs = mix(np.zeros_like(col) + rgb('#cdb583'), rgb('#93a354'), jordan * S(-.9, .6, sm_ + mid_)); vs = mix(vs, rgb('#e6dcc4'), (1 - jordan) * .55 * S(128, 118, Y) * S(-.3, .9, mid_)); vs = mix(vs, rgb('#d6a877'), S(126, 142, Y) * .8); col = mix(col, vs, valley)
    # dry streams drain the steppe in pale threads, with a little green along them
    str_ = S(5.6, 9.5, A) * (1 - cl) * (1 - S(.9, .2, riv)) * (1 - .5 * valley); col = mix(col, rgb('#8d9650') , str_ * .5 * (1 - south) * S(.9, .4, str_)); col = mix(col, rgb('#efdcb4'), .62 * S(.35, .9, str_))
    # pans of pale clay at Jafr and Azraq
    for (px, py), rx_, ry_, c in [((126, 156), 9.5, 4.6, '#eadfc8'), ((152, 52.5), 6.2, 3.6, '#e3d9bd')]: q = np.hypot((warpX - px) / rx_, (Y + sm_ * .7 - py) / ry_); col = mix(col, rgb(c), .88 * S(1.05, .80, q + n1 * .05)); col = mix(col, rgb('#b99f76'), .5 * S(.08, .0, np.abs(q - 1.0)) )
    # ---- fields: long strips on the tableland and the plains ----
    if True:
        from scipy.spatial import cKDTree
        r = np.random.default_rng(9); pts = r.uniform([X0, Y0], [X0 + nx / K, Y0 + ny / K], (int(nx * ny / K / K / 5.2), 2)); tr = cKDTree(pts * [1, 1.7]); sub = 3; qx, qy = (X + n1 * .10)[::sub, ::sub], (Y + n1 * .10)[::sub, ::sub]; D_, I_ = tr.query(np.c_[qx.ravel(), qy.ravel() * 1.7], k=2)
        hh, ww = qx.shape; bord = (D_[:, 1] - D_[:, 0]).reshape(hh, ww).astype('f4'); who = I_[:, 0].reshape(hh, ww); rep = lambda a, m: np.array(Image.fromarray(a).resize((w, h), m)); bord = rep(bord, Image.BILINEAR); who = np.array(Image.fromarray(who.astype('i4')).resize((w, h), Image.NEAREST))
        rv = r.random((len(pts), 4)).astype('f4'); pal = np.array([rgb(c) for c in ('#dcbb66', '#cda650', '#bb9043', '#a9ab5c', '#919b52', '#c9b577', '#a98052', '#e6cf8c')]); ci = (rv[:, 0] * 8).astype(int); fc = pal[ci][who]; ang = (rv[:, 1] * 3.14)[who]
        fur = np.sin((X * np.cos(ang) + Y * np.sin(ang)) * 6.283 / .34 + n2 * .5); keep = (rv[:, 2] < .80)[who]
        farm = S(.42, .18, nd.gaussian_filter(slope, R * .4)) * np.clip(S(-.9, -.1, big * .5 + mid_ * .6 + .55) * (1 - east * 1.15) * (1 - south) * (1 - bas * .45) * (1 - valley * (1 - jordan)) * (1 - gorge), 0, 1); farm = S(.35, .6, farm) * keep * S(2.4, 3.2, outs)
        for n, (tx, ty) in TOWN.items(): farm *= S(1.9, 2.6, np.hypot(X - tx, Y - ty))
        col = mix(col, fc * (1 + .06 * fur[..., None]) * (1 + .05 * (rv[:, 3][who] - .5))[..., None], farm * .74); edge = farm * S(.16, .03, bord); col = mix(col, rgb('#7f7a46'), edge * .55); Zf += farm * fur * .006 + edge * .03
    # ---- rock ----
    def beds(z, cs, p): # level layers, each with its own colour
        k = (z / p) % len(cs); i = np.floor(k).astype(int); f = S(.78, 1.0, k - i); cs = np.array([rgb(c) for c in cs]); return cs[i] * (1 - f[..., None]) + cs[(i + 1) % len(cs)] * f[..., None]
    zz = Z + bedn * 1.6; lime = beds(zz, ['#e3cda0', '#c79f6e', '#eadbb6', '#b98d60', '#d9bd8b', '#a9764f', '#e6d2a6', '#cba877'], .21); low = beds(zz, ['#a9764f', '#b3623f', '#c98a5c', '#8a4d3a', '#b9794f', '#d2a070'], .20); lime = lime + (low - lime) * (S(2.3, 1.1, Z + mid_ * .15) * .85)[..., None]
    rose = beds(zz + n1 * .03, ['#bd6c50', '#a95843', '#cb8a68', '#8f4634', '#c27a5b', '#ddb08a', '#99503f', '#7a4b52', '#bd6c50'], .24); black = beds(zz, ['#3b3a3c', '#55524f', '#45413f'], .3)
    rock = lime + (rose - lime) * red[..., None]; rock = rock + (black - rock) * (bas * .85 * (1 - gorge * .6))[..., None]; rock *= .90 * (1 + n1 * .07 + n2 * .06 + n3 * .05)[..., None]
    far_ = np.zeros_like(col) + rgb('#c9ac86'); rock = rock + (far_ - rock) * (west_ * .45)[..., None]
    k = np.clip(S(.50, .95, slope + n1 * .10 + n2 * .06), 0, 1); k = np.maximum(k, red0 * S(.25, .6, slope) ); k = np.maximum(k, red0 * .72)
    scree = S(.34, .6, slope + n2 * .08) * (1 - k); col = mix(col, rock * .55 + np.array(rgb('#d8bf94')) * .45, scree * .6); col = mix(col, rock, k)
    grn = (1 - k) * S(.25, .9, slope) * (1 - east) * (1 - south); col = mix(col, rgb('#8f9a55'), grn * .30 * S(-.2, .8, sm_))
    # ---- water and its banks ----
    zar = S(1.6, .5, riv) * S(.9, .5, slope); col = mix(col, rgb('#6d8a45'), zar * (.55 + .3 * S(-.3, .7, n1)) * (1 - seam)); bed = S(.34, .22, riv + n2 * .03); col = mix(col, rgb('#e9dcc0'), .75 * S(.55, .38, riv + n1 * .05) * (1 - seam)); col = mix(col, rgb('#3f9a96'), bed * .92); col = mix(col, rgb('#a9dcd0'), bed * .5 * S(.16, .05, np.abs(riv - .10) + np.abs(n2) * .05)); Zf -= bed * .05
    jx = np.abs(X - np.interp(Y, *zip(*[(at(*p)[1], at(*p)[0]) for p in RIVERS[0][1]])) - np.sin(Y * 1.1) * .55 - np.sin(Y * .47) * .8); onj = S(55, 52, Y) * (Y > -60); col = mix(col, rgb('#55763c'), onj * S(1.9, .9, jx + n1 * .25) * .9); b2 = onj * S(.50, .36, jx); col = mix(col, rgb('#4c9a92'), b2)
    dead = (Y > 30) & (Y < 140); salt = S(1.35, .35, outs + sm_ * .35 + n1 * .12) * dead * (1 - seam); col = mix(col, rgb('#f6efe6'), salt * .92); ring = dead * S(.10, .0, np.abs((outs + sm_ * .2) % .62 - .31)) * S(3.0, 1.0, outs); col = mix(col, rgb('#fbf6ec'), ring * .45 * (1 - seam)); col = mix(col, rgb('#efd3a0'), S(1.5, .3, outs) * (Y > 170) * .8 * (1 - seam)); col = mix(col, rgb('#3f8f96'), seam * .8)
    # ---- scrub, oaks and stones, each with its little shadow ----
    if fine:
        r = np.random.default_rng(31); M = np.zeros((h, w), 'f4'); SH = np.zeros((h, w), 'f4'); ST = np.zeros((h, w), 'f4')
        n_ = int((x1 - x0) * (y1 - y0) * 9); px, py = r.integers(6, w - 7, n_), r.integers(6, h - 7, n_); dens = (north * .75 * (1 - farm) + grn * .55 + zar * .6 + str_ * .35 * (1 - south) + .07 * (1 - farm) + .05 * east)[py, px] * (1 - seam[py, px]) * (slope[py, px] < 1.5); ok = r.random(n_) < dens * .8; px, py = px[ok], py[ok]; rad = (.07 + .13 * r.random(len(px)) ** 1.6) * R
        for x_, y_, q in zip(px, py, rad):
            a = int(q + 2); yy_, xx_ = np.ogrid[-a:a + 1, -a:a + 1]; 
            if x_ < a + 4 or y_ < a + 4 or x_ > w - a - 5 or y_ > h - a - 5: continue
            b = np.clip(q + .6 - np.sqrt(xx_ ** 2 + yy_ ** 2), 0, 1); s_ = np.s_[y_ - a:y_ + a + 1, x_ - a:x_ + a + 1]; np.maximum(M[s_], b * (.72 + .28 * np.clip((-xx_ - yy_ * .2) / q, -1, 1)), out=M[s_]); o = int(q * .9) + 1; s2 = np.s_[y_ - a - o // 3:y_ + a + 1 - o // 3, x_ - a + o:x_ + a + 1 + o]; np.maximum(SH[s2], b * .8, out=SH[s2])
        col *= (1 - .42 * SH * (1 - (M > .3)))[..., None] * np.array([1, .98, 1.06], 'f4') ** SH[..., None]; leaf = mix(np.zeros_like(col) + rgb('#5c6f3b'), rgb('#8d9a5c'), S(-.5, .9, sm_ + gr * .5)); leaf = mix(leaf, rgb('#9a8f5d'), east * .7); col = mix(col, leaf * (.55 + .65 * M[..., None]), np.clip(M * 2.2, 0, 1)); Zf += np.clip(M, 0, 1) * .05
    # ---- the white road ----
    from scipy.spatial import cKDTree
    m = np.zeros((h, w), bool); ii = np.clip(((road - [x0, y0]) * R).astype(int), 0, [w - 1, h - 1]); m[ii[:, 1], ii[:, 0]] = 1; rd = nd.distance_transform_edt(~m) / R if fine else np.full((h, w), 9., 'f4')
    col = mix(col, rgb('#a5854f'), .55 * S(.48, .28, rd + n1 * .05 + n2 * .03)); col = mix(col, rgb('#f2e6cb'), S(.30, .20, rd + n1 * .03 + n2 * .025) * (.90 - .18 * S(.2, 1.2, n1))); col *= (1 - .10 * S(.05, .0, np.abs(rd - .11)) * (n1 > -.4))[..., None]; Zf = Zf + .02 * S(.32, .22, rd)
    # trodden ground round the towns and the landmarks
    if fine:
        for n in TOWN:
            for (a, b, q) in [(*TOWN[n], 1.9), (*SEATS[n][:2], SEATS[n][2] * .74)]: e = S(1.25, .55, np.hypot(X - a, Y - b) / q + n1 * .10 + sm_ * .07); base_ = rgb('#dcc393') * (1 - south[int((b - y0) * R) % h, int((a - x0) * R) % w] * .0); col = mix(col, rgb('#d9a273') if b > 150 and a < 110 else rgb('#a79a7c') if n in ('Bostra', 'Umm el-Jimal') else rgb('#dcc596'), e * .62)
    # ---- shade that lies in the hollows, and light on the edges ----
    dark = np.clip(ao, 0, 1); lit = np.clip(-ao, 0, .5); col = col * (1 - .62 * dark)[..., None] ** np.array([1.08, 1.0, .80], 'f4'); col = mix(col, col * 1.18 + .02, np.clip(lit * 1.5, 0, 1)); col *= (1 + gr * .028 + n3 * .03)[..., None]
    gy, gx = np.gradient(Zf, 1 / R); nn = np.dstack([-gx, np.ones_like(gx), -gy]); nn /= np.linalg.norm(nn, axis=2)[..., None]
    return np.clip(col, 0, 1), nn
if __name__ == '__main__':
    R = 7 if FAST else 16; c, n = paint(0, 0, W, H, R, True); save = lambda a, f, q: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('u1')).save(f'{out}/{f}', quality=q, method=4)
    save(c, 'ground.webp', 84); nh = np.array(Image.fromarray(((n * .5 + .5) * 255).astype('u1')).resize((W * 9, H * 9), Image.LANCZOS)) / 255 if not FAST else n * .5 + .5; save(nh, 'normal.webp', 80)
    ey, ex = (ny - 1) / K + Y0, (nx - 1) / K + X0; c2, n2 = paint(X0, Y0, ex, ey, 6, False)
    L = np.clip(n2 @ (np.array([-.80, .42, .38]) / np.linalg.norm([-.80, .42, .38])), 0, 1)[..., None]; save(c2, 'round.webp', 80)
    # heights: the board at half cells, then everything at two cells
    b = Z0[-Y0 * K:(-Y0 + H) * K + 1, -X0 * K:(-X0 + W) * K + 1]; q = nd.gaussian_filter(Z0, 1.2)[::4, ::4]; enc = lambda a: np.clip((a + 2) * 4000, 0, 65535).astype('<u2')
    open(out + '/land.bin', 'wb').write(struct.pack('<6i', b.shape[1], b.shape[0], q.shape[1], q.shape[0], X0, Y0) + enc(b).tobytes() + enc(q).tobytes()); print({f: os.path.getsize(f'{out}/{f}') // 1024 for f in os.listdir(out)})
