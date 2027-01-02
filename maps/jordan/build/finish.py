# run by terrain.py: the sandstone of the south, the lakes, level ground for towns and landmarks, the road
SEATR = {'Bostra': 4.7, 'Gadara': 3.5, 'Arbela': 3.0, 'Pella': 3.4, 'Ajlun': 3.9, 'Gerasa': 4.7, 'Umm el-Jimal': 4.0, 'Succoth': 3.4, 'Rabbath Ammon': 4.2, 'Heshbon': 3.2, 'Nebo': 3.3, 'Madaba': 3.8, 'Ataroth': 3.3, 'Dhiban': 5.4, 'Arnon Gorge': 3.3, 'Mephaat': 3.4, 'Areopolis': 3.4, 'Karak': 5.0, 'Lejjun': 4.0, 'Zoar': 3.4, 'Tannur': 3.4, 'Bozrah': 3.5, 'Feynan': 3.6, 'Shobak': 4.0, 'Petra': 5.2, 'Maan': 3.2, 'Humayma': 3.4, 'Rum': 3.2, 'Ezion-Geber': 4.0, 'Kharana': 3.6, 'Azraq': 4.4, 'Bayir': 3.2, 'Jafr': 3.2}
HAND = json.load(open('seats.json')) if __import__('os').path.exists('seats.json') else {}
g = np.frombuffer(b''.join(bytes([c]) * n for c, n in zip(*[iter(base64.b64decode(B['g']))] * 2)), 'u1').reshape(H, W) if (base64 := __import__('base64')) else 0
names = [p['n'] for p in B['provinces']]; seats = {}
cy, cx = np.mgrid[0:H, 0:W] + .5; near = lambda x, y: (int(round((y - Y0) * K)), int(round((x - X0) * K)))
slope = sm(np.hypot(*np.gradient(Z, 1 / K)), 1.5)
for i, n in enumerate(names):
    r = SEATR[n]; tx, ty = TOWN[n]; e = nd.distance_transform_edt(np.pad(g == i + 1, 1))[1:-1, 1:-1]; d = np.hypot(cx - tx, cy - ty)
    sl = slope[np.round((cy - Y0) * K).astype(int), np.round((cx - X0) * K).astype(int)]
    cost = np.maximum(0, r * .95 - e) * 3 + np.maximum(0, r + 2.6 - d) * 4 + np.maximum(0, d - r - 3.5) * .25 + np.maximum(0, cy - ty + 1) * .5 + sl * 1.2; cost[g != i + 1] = 1e9
    k = np.unravel_index(cost.argmin(), cost.shape); seats[n] = [float(cx[k]), float(cy[k]), r]
    if n in HAND: seats[n] = HAND[n]
# red towers standing in sand, and the folded domes of Petra
ROCKS = [(66, 174.5, 3.6, 3.0), (71, 187, 2.6, 1.7), (92, 175.5, 4.4, 3.6), (97.5, 182, 3.0, 2.6), (88, 187.5, 2.2, 1.3), (103, 176, 3.0, 2.2), (78.5, 171.8, 3.4, 3.2), (64, 183.5, 2.3, 1.6), (106, 169, 2.4, 1.5), (84, 171, 2.2, 2.4),
         (43, 154, 4.0, 1.7), (40, 161.5, 3.6, 1.5), (58, 151.5, 3.2, 1.2), (45, 168.5, 2.8, 1.3), (51, 148.5, 4.2, 2.0), (36, 156, 3.2, 1.6), (49, 173, 2.6, 1.3), (66, 168.6, 2.2, 1.2), (37, 172, 3.0, 1.4), (30, 176, 3.0, 1.5), (34, 189, 2.6, 1.6), (42, 177.5, 2.4, 1.3), (54, 183.5, 2.8, 1.6)]
wx, wy = N(3.2, 81, 2) * 1.0, N(3.2, 82, 2) * 1.0; red = np.zeros_like(Z); fold = ridge(2.6, 300, 3)
for x, y, r, h in ROCKS:
    q = np.hypot((X + wx - x) / r, (Y + wy - y) / (r * 1.15)); q = q + (fold - .6) * .35
    up = np.interp(q, [0, .45, .72, .86, .97, 1.35, 1.9], [1, .93, .80, .60, .16, .05, 0]); up = up * (.86 + .28 * (1 - fold)); Z = np.maximum(Z, Z * (1 - smooth(.1, .5, up)) + up * h + sm(Z, 2) * smooth(.1, .5, up)); red = np.maximum(red, smooth(.06, .3, up))
# pale flat-topped hills out in the steppe
for x, y, r, h in [(150, 78, 3.4, .9), (158, 86, 2.6, .7), (141, 96, 3.0, .8), (134, 108, 2.4, .7), (143, 116, 3.4, 1.0), (128, 140, 2.8, .8), (118, 160, 2.6, .7), (108, 158, 2.2, .6), (132, 62, 2.6, .6), (140, 67, 2.0, .5), (160, 62, 2.6, .7), (122, 122, 2.6, .6), (166, 46, 2.4, .7), (154, 100, 4, 1.1), (164, 108, 3.5, 1), (150, 134, 4, 1.2), (160, 124, 3, .9), (140, 150, 3.6, 1), (128, 172, 4, 1.3), (118, 176, 3, 1.6), (170, 76, 4, 1), (178, 92, 4, 1.2), (172, 140, 5, 1.2)]:
    q = np.hypot((X + wx * 1.3 - x) / r, (Y + wy * 1.3 - y) / (r * .7)) + (fold - .6) * .3; Z = Z + h * np.interp(q, [0, .62, .8, .92, 1.5, 2.1], [1, .97, .8, .32, .07, 0])
# level ground
def pad(x, y, r, lift=0, hard=1.45):
    global Z; q = np.hypot(X - x, Y - y) + N(4, 90, 2) * .35; lv = float(Z[q < r].mean() * .5 + np.median(Z[q < r]) * .5) + lift; Z = Z + (lv - Z) * (1 - smooth(r, r * hard + 1, q)); return lv
bedg = None
for n in names:
    x, y = TOWN[n]
    if n == 'Arnon Gorge': continue
    pad(x, y, 2.9, 0, 1.3)
for n in names:
    x, y, r = seats[n]
    if n != 'Arnon Gorge': pad(x, y, r * .86, .06, 1.25)
# ---------- shores ----------
sea = (DEAD(X, Y) | GULF(X, Y)); far_gulf = (Y > H - 2) & (np.abs(X - (at(34.99, 29.5)[0] - 2) + (Y - at(34.99, 29.5)[1]) * .32 + 1.5 * np.sin(Y * .2)) < 9 + .12 * (Y - H)); sea |= far_gulf
ins = nd.distance_transform_edt(sea) / K; outs = nd.distance_transform_edt(~sea) / K
shore = np.clip(.16 + outs * .055 + .10 * np.sin(outs * 5.5) * np.exp(-outs / 3) * .4, 0, 9); Z = np.where(sea, -.06 - .5 * smooth(0, 5, ins), np.where(outs < 9, np.minimum(Z, shore + np.maximum(0, outs - 2.2) ** 1.5 * .28 + .0), Z))
# ---------- the King's Highway ----------
@njit
def walk(z, bad, a, b, hard):
    ny, nx = z.shape; N = ny * nx; best = np.full(N, 1e18); prev = np.full(N, -1, np.int64); hp = [(0.0, a)]; best[a] = 0
    moves = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (1, -2), (3, 1), (1, 3), (3, -1), (1, -3), (3, 2), (2, 3), (3, -2), (2, -3)]
    while len(hp):
        c, k = heapq.heappop(hp)
        if c > best[k]: continue
        if k == b: break
        i, j = k // nx, k % nx
        for di, dj in moves:
            for sg in (-1, 1):
                ii, jj = i + sg * di, j + sg * dj
                if ii < 0 or jj < 0 or ii >= ny or jj >= nx: continue
                l = .5 * np.hypot(di, dj); gr = abs(z[ii, jj] - z[i, j]) / l; m = ii * nx + jj; e = c + l * (1 + (gr / hard) ** 3) * (1 + bad[ii, jj])
                if e < best[m]: best[m] = e; prev[m] = k; heapq.heappush(hp, (e, m))
    p = [b]
    while p[-1] != a: p.append(prev[p[-1]])
    return np.array(p[::-1])
stops = ['Bostra', 'Gerasa', 'Rabbath Ammon', 'Heshbon', 'Madaba', 'Dhiban', 'Arnon Gorge', 'Areopolis', 'Karak', 'Tannur', 'Bozrah', 'Shobak', 'Petra', 'Humayma', 'Ezion-Geber']
bad = np.where(sea, 50, 0) + .25 * np.clip(N(6, 77, 2), 0, 2)
for n in names: x, y, r = seats[n]; bad = bad + 12 * (np.hypot(X - x, Y - y) < r + .7)
for n in names: bad = bad + 1.5 * (np.hypot(X - TOWN[n][0], Y - TOWN[n][1]) < 2.0) * (n not in stops)
road = []; zs = sm(Z, .5)
for a, b in zip(stops, stops[1:]):
    off = lambda n: (TOWN[n][0] + .2, TOWN[n][1] + (1.7 if n == 'Arnon Gorge' else 2.3)) # the road passes in front of each town, never under its token
    if 'Arnon Gorge' in (a, b): # down into the gorge and up again in long bends, as the Roman milestones show it went
        x, y = TOWN['Arnon Gorge']; dx, dy = x - 82.5, y - 93; w_ = [off(a)] + [(px + dx, py + dy) for px, py in ([(84.5, 82.5), (87.3, 84.4), (86.6, 85.6), (80.6, 86.2), (80, 87.2), (81, 87.9), (87, 88.2), (87.6, 89.2), (86.4, 90), (85.2, 91.4), (84.6, 93.6)] if b == 'Arnon Gorge' else [(83.6, 95.6), (82.4, 97), (77.6, 97.4), (76.6, 98.4), (77.6, 99.3), (83, 99.4), (84, 100.4), (83, 101.4), (79.5, 102.2)])] + [off(b)]
        q = np.array(w_[1:-1] if b == 'Arnon Gorge' else w_[1:]) if road else np.array(w_)
        if b == 'Arnon Gorge': q = np.r_[[off(a)], q]
        road += [q[1:]]; continue
    q = walk(zs, bad, *[near(*off(n))[0] * nx + near(*off(n))[1] for n in (a, b)], .15 if 'Arnon Gorge' in (a, b) else .24); q = np.c_[q % nx / K + X0, q // nx / K + Y0]; road += [q if not road else q[1:]]
road = np.concatenate(road); dd_ = np.r_[0, np.cumsum(np.hypot(*np.diff(road, axis=0).T))]; s_ = np.arange(0, dd_[-1], .2); road = np.c_[np.interp(s_, dd_, road[:, 0]), np.interp(s_, dd_, road[:, 1])]; road = np.c_[nd.gaussian_filter1d(road[:, 0], 2.4), nd.gaussian_filter1d(road[:, 1], 2.4)]
rz = nd.map_coordinates(Z, [(road[:, 1] - Y0) * K, (road[:, 0] - X0) * K], order=1); inn = np.hypot(road[:, 0] - gx, road[:, 1] - gy) < 11; rz = np.where(inn, nd.gaussian_filter1d(rz, 16), nd.gaussian_filter1d(rz, 5)); rz = nd.gaussian_filter1d(rz, 4)
from scipy.spatial import cKDTree
m = nd.distance_transform_edt(~np.isin(np.arange(ny * nx), (np.round((road[:, 1] - Y0) * K) * nx + np.round((road[:, 0] - X0) * K)).astype(int)).reshape(ny, nx)) / K < 2.5; d, k = cKDTree(road).query(np.c_[X[m], Y[m]]); w = 1 - smooth(.34, np.where(inn[k], .80, 1.1), d); z_ = Z[m]; Z[m] = z_ + (rz[k] - z_) * w
# hard beds and soft beds: cliffs become steps
sl = np.hypot(*np.gradient(sm(Z, .3), 1 / K)); st = smooth(.45, 1.1, sl) * (1 - .6 * red) * (u > 0); p = .62; Z = Z - st * .8 * p / 6.283 * np.sin(6.283 * (Z + N(14, 95, 2) * .18) / p); Z = np.where(~sea, np.maximum(Z, .13), Z)
np.savez_compressed(out + '/height.npz', Z=Z.astype('f4'), A=A.astype('f4'), gorge=gorge.astype('f4'), water=water.astype('f4'), t=t.astype('f4'), u=u.astype('f4'), red=red.astype('f4'), head=(head * np.ones_like(Z)).astype('f4'), sea=sea, outs=outs.astype('f4'), base=base.astype('f4'), road=road, lines=np.concatenate([np.c_[q[::2], np.full(len(q[::2]), {'arnon': 1.15, 'jabbok': 1, 'yarmouk': 1, 'zered': .8}.get(n, .55))] for n, q in lines.items()]), origin=[X0, Y0, K])
json.dump({n: [round(v, 2) for v in s] for n, s in seats.items()}, open(out + '/seats.json', 'w')); print('road', round(s_[-1]), 'cells; height', Z.min().round(2), Z.max().round(2)); print({n: [round(v, 1) for v in s] for n, s in seats.items()})
