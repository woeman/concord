// The title scene of Moab, painted from a small model of the land: the King's Highway going down into the Arnon gorge at the last
// light, Dhiban on the far lip, and the pale Dead Sea beyond. Everything is worked out here: the beds of rock, the road, the town,
// the low sun's shadows and the haze. It writes a plain picture; title.py turns it into ui/title.webp.
//   g++ -O3 -march=native -fopenmp title.cpp -o title && ./title 2400 1000 2 title.ppm      (width, height, samples each way)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
struct V { float x, y, z; };
static V operator+(V a, V b) { return { a.x + b.x, a.y + b.y, a.z + b.z }; }
static V operator-(V a, V b) { return { a.x - b.x, a.y - b.y, a.z - b.z }; }
static V operator*(V a, float k) { return { a.x * k, a.y * k, a.z * k }; }
static V operator*(V a, V b) { return { a.x * b.x, a.y * b.y, a.z * b.z }; }
static float dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static V norm(V a) { return a * (1 / sqrtf(dot(a, a))); }
static V mix(V a, V b, float t) { return a + (b - a) * t; }
static float mixf(float a, float b, float t) { return a + (b - a) * t; }
static float sat(float v) { return v < 0 ? 0 : v > 1 ? 1 : v; }
static float ss(float a, float b, float v) { v = sat((v - a) / (b - a)); return v * v * (3 - 2 * v); }
static V hex(int h) { auto f = [](int c) { return powf(c / 255.f, 2.2f); }; return { f(h >> 16 & 255), f(h >> 8 & 255), f(h & 255) }; }

static unsigned ih(int x, int y, int s) { unsigned h = x * 374761393u + y * 668265263u + s * 2147483647u; h = (h ^ (h >> 13)) * 1274126177u; return h ^ (h >> 16); }
static float rnd(int x, int y, int s = 0) { return (ih(x, y, s) & 0xffffff) / 16777216.f; }
static float noise(float x, float y, int s = 0) { int i = floorf(x), j = floorf(y); float u = x - i, v = y - j; u = u * u * u * (u * (u * 6 - 15) + 10); v = v * v * v * (v * (v * 6 - 15) + 10); return mixf(mixf(rnd(i, j, s), rnd(i + 1, j, s), u), mixf(rnd(i, j + 1, s), rnd(i + 1, j + 1, s), u), v) * 2 - 1; }
static float fbm(float x, float y, int o, int s = 0) { float a = .5, r = 0; for (int i = 0; i < o; i++) { r += a * noise(x, y, s + i); float t = x * 1.6f - y * 1.2f; y = x * 1.2f + y * 1.6f; x = t; a *= .5f; } return r; }
static float ridge(float x, float y, int o, int s = 0) { float a = .5, r = 0; for (int i = 0; i < o; i++) { float n = 1 - fabsf(noise(x, y, s + i)); r += a * n * n; float t = x * 1.6f - y * 1.2f; y = x * 1.2f + y * 1.6f; x = t; a *= .5f; } return r; }

// the gorge's own measures: u runs down it to the sea, v across it from the near lip to the far one
static const V P0 = { 8, 0, 24 };
static const float DEEP = 40, NEAR = 34, FLOOR = 42, FAR = 76;
static void uv(float x, float z, float &u, float &v) { x -= P0.x; z -= P0.z; u = -.6f * x + .8f * z; v = .8f * x + .6f * z; }
static void xz(float u, float v, float &x, float &z) { x = P0.x - .6f * u + .8f * v; z = P0.z + .8f * u + .6f * v; }

struct R3 { float u, v, h; }; // the road: where, and how far down (0 the near lip, 1 the floor, back to 0 on the far lip)
static vector<V> road; // x, height, z
static float plain(float x, float z) { float u, v; uv(x, z, u, v); return -.072f * max(0.f, u - 20) + 1.1f * fbm(x * .018f, z * .018f, 3, 40) + .05f * max(0.f, v - 90) * .6f; }

static float gorge(float u, float v, float x, float z) { // 0 on the plain, 1 on the floor, before the beds are cut
  float bend = 20 * exp(-powf((u - 96) / 21, 2)) + 9 * sinf(u * .031f + .6f) * ss(20, 120, u) + 5.5f * fbm(u * .035f, 3.1f, 3, 7);
  float wob = 7.5f * fbm(x * .045f, z * .045f, 4, 3) * (1 - .6f * exp(-powf((u - 112) / 23, 4)) * ss(44, 58, v));
  float vn = v - bend + wob * .8f, vf = v - bend * .55f + wob;
  float gully = ridge(x * .03f, z * .03f, 4, 20), g2 = ridge(x * .085f, z * .085f, 3, 28);
  float face = 1 - .86f * exp(-powf((u - 112) / 23, 4)) * ss(44, 58, v); gully = mixf(.62f, gully, face); g2 = mixf(.6f, g2, face); // the face that carries the road is a plain one
  float n = vn / NEAR, f = (FAR - vf) / (FAR - FLOOR);
  n += (.62f - gully) * .5f + (.6f - g2) * .1f; f += (gully - .62f) * .46f + (g2 - .6f) * .12f + .05f * noise(x * .22f, z * .22f, 29);
  float t = min(n, f); return sat(t);
}
static float beds(float d) { // from a smooth slope to level beds: a sheer cliff, the talus at its foot, then a bench
  static const float top[] = { 0, .17f, .26f, .41f, .50f, .67f, .76f, .90f, 1.0f };
  for (int i = 0; i < 8; i++) if (d <= top[i + 1]) { float f = (d - top[i]) / (top[i + 1] - top[i]), c = i % 2 ? .22f : .15f, g = f < c ? .68f * f / c : f < .58f ? mixf(.68f, .93f, powf((f - c) / (.58f - c), .75f)) : mixf(.93f, 1, (f - .58f) / .42f); return mixf(top[i], top[i + 1], g); }
  return 1;
}
static float sea(float u) { return ss(255, 335, u); }
static const float SEA = -82;
static float nat(float x, float z, float *dOut = 0) { // the land before people
  float u, v; uv(x, z, u, v); float p = plain(x, z), g = gorge(u, v, x, z), s = sat((u - 250 + 26 * fbm(x * .02f, z * .02f, 4, 60)) / 90 + (ridge(x * .02f, z * .02f, 4, 66) - .6f) * .8f * ss(225, 260, u));
  float deep = mixf(DEEP, 62, ss(60, 270, u)), d = beds(g);
  float h = p - d * deep; if (s > 0) h = min(h, mixf(p, SEA - 3, beds(s)) - d * deep * (1 - s)); if (dOut) *dOut = max(d, s);
  return max(h, SEA - 3);
}
struct Box { float x, z, w, d, y0, y1, c, s; int kind; }; static vector<Box> town;
static void box(float u, float v, float w, float d, float h, int kind = 0, float a = .35f) { float x, z; xz(u, v, x, z); float y = plain(x, z); town.push_back({ x, z, w / 2, d / 2, y, y + h, cosf(a), sinf(a), kind }); }

static const float GX0 = -170, GX1 = 190, GZ0 = 4, GZ1 = 420, GS = .08f; static int GW, GH; static vector<float> H, D, K, RD, RY; // height, depth in the gorge, kind (1 road, 2 building, 3 tree)
static const float TX0 = -12, TX1 = 76, TZ0 = 112, TZ1 = 190, TS = .04f; static int TW, TH; static vector<float> TG, TK; // the town again, finer
static const float FX0 = -2400, FX1 = 1400, FZ0 = 2, FZ1 = 3000, FS = 2; static int FW, FH; static vector<float> FHG;
static float samp(const vector<float> &g, int w, int h, float fx, float fz) { int i = fx, j = fz; if (i < 0 || j < 0 || i >= w - 1 || j >= h - 1) return -1e3; float a = fx - i, b = fz - j; const float *q = &g[j * w + i]; return (q[0] * (1 - a) + q[1] * a) * (1 - b) + (q[w] * (1 - a) + q[w + 1] * a) * b; }
static float height(float x, float z) { if (x > TX0 && x < TX1 && z > TZ0 && z < TZ1) return samp(TG, TW, TH, (x - TX0) / TS, (z - TZ0) / TS); if (z < GZ1 - 1 && x > GX0 + 1 && x < GX1 - 1 && z > GZ0) return samp(H, GW, GH, (x - GX0) / GS, (z - GZ0) / GS); return samp(FHG, FW, FH, (x - FX0) / FS, (z - FZ0) / FS); }

static void build() {
  // the road: over the near lip, down the spur by turns, across the ford and up to the town
  vector<R3> r = { { -24, -46, 0 }, { -6, -38, 0 }, { 14, -31, 0 }, { 34, -25, 0 }, { 54, -18, 0 }, { 68, -10, 0 }, { 75, -1, .01f }, { 69, 6, .1f }, { 57, 11, .22f }, { 66, 17, .34f }, { 53, 22, .47f }, { 65, 28, .60f }, { 56, 34, .74f }, { 66, 40, .88f }, { 76, 47, .98f }, { 90, 53, 1 }, { 104, 55, 1 }, { 118, 57, .96f }, { 134, 62, .82f }, { 114, 66.5f, .66f }, { 94, 70, .50f }, { 114, 74, .35f }, { 130, 78, .21f }, { 112, 82, .08f }, { 98, 90, .005f }, { 88, 91, 0 }, { 80, 93, 0 }, { 76, 98, 0 } };
  auto cr = [](float a, float b, float c, float d, float t) { return .5f * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t); };
  vector<R3> way; for (size_t i = 0; i + 1 < r.size(); i++) { R3 a = r[i ? i - 1 : 0], b = r[i], c = r[i + 1], d = r[min(i + 2, r.size() - 1)]; for (int k = 0; k < 60; k++) { float t = k / 60.f; way.push_back({ cr(a.u, b.u, c.u, d.u, t), cr(a.v, b.v, c.v, d.v, t), mixf(b.h, c.h, t) }); } }
  // on the far face the road lies where the slope itself has the road's height, so that it is cut into the front of the rock
  vector<R3> fit = way; for (auto &q : fit) if (q.v > 56 && q.h > .012f && q.h < .99f) { float best = q.v; for (float v = 112; v > 46; v -= .2f) { float x, z; xz(q.u, v, x, z); if (gorge(q.u, v, x, z) >= q.h) { best = v - .6f; break; } } q.v = best; }
  for (int i = 0; i < (int)way.size(); i++) { float v = 0, n = 0; for (int k = -26; k <= 26; k++) { int j = min(max(i + k, 0), (int)way.size() - 1); float w = 27 - abs(k); v += w * fit[j].v; n += w; } float u = way[i].u, x, z; v = way[i].v > 54 ? v / n : way[i].v; xz(u, v, x, z); road.push_back({ x, plain(x, z) - way[i].h * mixf(DEEP, 62, ss(60, 270, u)) * .985f, z }); }
  { vector<V> fine; for (size_t i = 0; i + 1 < road.size(); i++) for (int k = 0; k < 12; k++) fine.push_back(mix(road[i], road[i + 1], k / 12.f)); road = fine; } // no steps along its edge
  // Dhiban: a wall with towers along the lip, houses stepping up behind it to a citadel
  const float U = 84, W = 96; srand(4);
  for (int i = -4; i <= 4; i++) box(U + i * 6.1f, W - 5 + fabsf(i) * .5f, 6.6f, 1.5f, 3.6f, 1, -.9273f);
  for (int i = -4; i <= 4; i += 2) box(U + i * 6.1f - 3, W - 5.4f + fabsf(i) * .5f, 2.9f, 2.9f, 5.6f, 1, -.9273f);
  box(U - 10.6f, W - 5.6f, 2.6f, 3.2f, 6.6f, 1, -.9273f); box(U - 5.6f, W - 5.6f, 2.6f, 3.2f, 6.6f, 1, -.9273f);
  for (int q = 0; q < 4; q++) for (int i = 0; i < 11 - q; i++) { float a = rnd(i, q, 5), b = rnd(i, q, 6), c = rnd(i, q, 7); box(U + (i - (10 - q) / 2.f) * 4.2f + a * 1.6f, W + 1 + q * 4.3f + b * 1.4f, 2.8f + 1.7f * c, 2.8f + 1.5f * a, 3.2f + q * 1.75f + 2.1f * b, 0, -.9273f + (c - .5f) * .3f); }
  box(U + 3, W + 15, 12, 6.4f, 9.8f, 1, -.9273f); box(U - 3.4f, W + 13, 3.2f, 3.2f, 13.6f, 1, -.9273f); box(U + 9.4f, W + 13, 3.2f, 3.2f, 12.6f, 1, -.9273f);

  GW = (GX1 - GX0) / GS + 2; GH = (GZ1 - GZ0) / GS + 2; H.resize((size_t)GW * GH); D = K = H;
  #pragma omp parallel for schedule(dynamic, 8)
  for (int j = 0; j < GH; j++) for (int i = 0; i < GW; i++) { float d; H[(size_t)j * GW + i] = nat(GX0 + i * GS, GZ0 + j * GS, &d); D[(size_t)j * GW + i] = d; K[(size_t)j * GW + i] = 0; }
  // cut and bank the road into the slope
  vector<float> rd((size_t)GW * GH, 1e9f), ry((size_t)GW * GH, 0);
  for (auto &p : road) { int ci = (p.x - GX0) / GS, cj = (p.z - GZ0) / GS, rr = 3.4f / GS; for (int j = max(0, cj - rr); j <= min(GH - 1, cj + rr); j++) for (int i = max(0, ci - rr); i <= min(GW - 1, ci + rr); i++) { float q = hypotf(i - ci, j - cj) * GS; size_t o = (size_t)j * GW + i; if (q < rd[o]) { rd[o] = q; ry[o] = p.y; } } }
  #pragma omp parallel for
  for (size_t o = 0; o < H.size(); o++) if (rd[o] < 3.4f) { float u, v; uv(GX0 + (o % GW) * GS, GZ0 + (o / GW) * GS, u, v); bool far = v > 56; H[o] = mixf(ry[o], H[o], ry[o] > H[o] ? ss(far ? 1.5f : 1.1f, far ? 2.3f : 2.5f, rd[o]) : ss(far ? 1.5f : 1.1f, 3.2f, rd[o])); if (rd[o] < (far ? 1.45f : .85f)) K[o] = 1; else if (rd[o] < (far ? 1.6f : 1.1f)) K[o] = 1.5f; else if (far && rd[o] < 2.4f && ry[o] - H[o] > .2f) K[o] = 1.6f; }
  for (auto &b : town) { float R = b.w + b.d + 1; for (int j = (b.z - R - GZ0) / GS; j < (b.z + R - GZ0) / GS; j++) for (int i = (b.x - R - GX0) / GS; i < (b.x + R - GX0) / GS; i++) { if (i < 0 || j < 0 || i >= GW || j >= GH) continue; float x = GX0 + i * GS - b.x, z = GZ0 + j * GS - b.z, a = x * b.c + z * b.s, c = -x * b.s + z * b.c; if (fabsf(a) > b.w || fabsf(c) > b.d) continue; size_t o = (size_t)j * GW + i; float e = min(b.w - fabsf(a), b.d - fabsf(c)), y = b.y1; if (e < .42f) y += b.kind ? (fmodf((b.w - fabsf(a) < b.d - fabsf(c) ? c : a) + 90, 1.1f) < .6f ? .75f : .15f) : .3f; if (y > H[o]) { H[o] = y; K[o] = 2; } } }
  RD = rd; RY = ry;
  // trees: olives round the town and in the folds, tamarisk and oleander along the water
  for (int k = 0; k < 4200; k++) { float u, v, x, z, a = rnd(k, 1, 90), b = rnd(k, 2, 90), c = rnd(k, 3, 90), s; if (k < 900) { u = -10 + a * 250; v = 20 + b * 60; } else if (k < 2000) { u = 40 + a * 100; v = 82 + b * 70; } else { u = -20 + a * 260; v = -70 + b * 220; if (v < 0 && c < .62f) continue; } xz(u, v, x, z); int i = (x - GX0) / GS, j = (z - GZ0) / GS; if (x * x + z * z < 78 * 78 + 900 * c) continue; if (i < 20 || j < 20 || i > GW - 20 || j > GH - 20) continue; size_t o = (size_t)j * GW + i; float d = D[o]; if (K[o] || rd[o] < 1.7f || (k < 900 && d < .93f) || (k >= 900 && d > .02f && false) || fabsf(H[o] - H[o + 15]) + fabsf(H[o] - H[o + 15 * GW]) + fabsf(H[o] - H[o - 15]) + fabsf(H[o] - H[o - 15 * GW]) > 1.5f) continue; s = k < 900 ? .4f + c * .5f : .32f + c * .42f; int rr = s / GS + 1; float y = H[o]; for (int jj = -rr; jj <= rr; jj++) for (int ii = -rr; ii <= rr; ii++) { float q = hypotf(ii, jj) * GS / s; size_t oo = o + jj * (long)GW + ii; if (q >= 1) { if (q < 1.16f && K[oo] == 0) K[oo] = 3; continue; } float n = noise(ii * .9f + k, jj * .9f, 8); float t = y + s * (1.05f + .5f * b) * powf(1 - q * q, .42f) * (1 + .34f * n) + .1f; if (K[oo] != 2 && t > H[oo]) { H[oo] = t; K[oo] = 3; } } }
  TW = (TX1 - TX0) / TS + 2; TH = (TZ1 - TZ0) / TS + 2; TG.resize((size_t)TW * TH); TK = TG;
  #pragma omp parallel for
  for (int j = 0; j < TH; j++) for (int i = 0; i < TW; i++) { float x = TX0 + i * TS, z = TZ0 + j * TS, gx = (x - GX0) / GS, gz = (z - GZ0) / GS; size_t o = (size_t)j * TW + i, q = (size_t)(gz + .5f) * GW + (size_t)(gx + .5f); float k = K[q]; TG[o] = samp(H, GW, GH, gx, gz); if (k == 2) TG[o] = plain(x, z); TK[o] = k == 2 ? 0 : k;
    for (auto &b : town) { float dx = x - b.x, dz = z - b.z, a = dx * b.c + dz * b.s, c = -dx * b.s + dz * b.c; if (fabsf(a) > b.w || fabsf(c) > b.d) continue; float e = min(b.w - fabsf(a), b.d - fabsf(c)), y = b.y1; if (e < .3f) y += b.kind ? (fmodf((b.w - fabsf(a) < b.d - fabsf(c) ? c : a) + 90, .9f) < .52f ? .6f : .1f) : .3f; if (y > TG[o]) { TG[o] = y; TK[o] = 2; } } }
  FW = (FX1 - FX0) / FS + 2; FH = (FZ1 - FZ0) / FS + 2; FHG.resize((size_t)FW * FH);
  #pragma omp parallel for
  for (int j = 0; j < FH; j++) for (int i = 0; i < FW; i++) { float x = FX0 + i * FS, z = FZ0 + j * FS, u, v; uv(x, z, u, v); float h = nat(x, z), w = ss(1500, 2150, u + 260 * fbm(x * .0016f, z * .0016f, 4, 70)); if (w > 0) { h = max(h, SEA - 3 + w * (128 + 30 * fbm(x * .0022f, z * .0022f, 3, 77)) * (.86f + .22f * ridge(x * .0045f, z * .0045f, 4, 80))); } FHG[(size_t)j * FW + i] = h; }
}

static const V SUN = norm({ -.90f, .215f, .24f });
static const V CAM = { 0, 19.5f, 0 };
static V sky(V d) {
  float e = d.y, left = sat(.5f - .62f * d.x / sqrtf(d.x * d.x + d.z * d.z)); // gold towards the sun, rose and then violet away from it
  V lo = mix(hex(0xf0a78c), hex(0xffbc8a), left), mid = mix(hex(0xb4838f), hex(0xea9f84), left), hi = mix(hex(0x525d8c), hex(0x84799c), left), top = hex(0x3a4a78);
  V c = mix(lo, mid, ss(.0f, .11f, e)); c = mix(c, hi, ss(.07f, .24f, e)); c = mix(c, top, ss(.2f, .5f, e));
  float g = max(0.f, dot(d, SUN)); c = c + hex(0xffbe88) * (.55f * powf(g, 7)) + hex(0xffdcb0) * (.5f * powf(g, 40));
  if (e > .005f) { float k = 1 / (e + .05f), x = d.x * k, z = d.z * k, n = fbm(x * .34f + 3, z * 1.55f, 5, 110) + .35f * fbm(x * 1.5f, z * 5, 3, 120), m = ss(.02f, .44f, n) * ss(.02f, .1f, e) * .78f; float n2 = fbm((x - .35f) * .34f + 3, z * 1.55f, 4, 110); float lit = sat(.5f + (n - n2) * 2.2f); V cl = mix(mix(hex(0x8d7390), hex(0xc98a7c), left), mix(hex(0xf0a488), hex(0xffc99c), left), lit); c = mix(c, cl, m); }
  return c;
}
static float shadow(V p, float far) { // soft light from a low sun
  float r = 1, t = .25f; for (int i = 0; i < 260 && t < far; i++) { V q = p + SUN * t; if (q.y > 12 && q.z < 200) break; float d = q.y - height(q.x, q.z); if (d < -.02f) return 0; r = min(r, d / t * 15); t += max(.12f, min(d * .7f, 4.f)) ; } return sat(r);
}
static V rock(float h, float x, float z) { // level beds of limestone, marl and shale, in the brief's colours: thick pale cliffs, thin dark partings
  static const V c[] = { hex(0xe3cda0), hex(0xd9be90), hex(0xc79f6e), hex(0xdcc398), hex(0xb98a5f), hex(0xcfae7e), hex(0xe3cda0), hex(0xa9764f), hex(0xc99f70), hex(0xd6ba8c), hex(0xb98560), hex(0xdcc294), hex(0xa27a5c) };
  float q = h * .46f + .35f * fbm(x * .025f, z * .025f, 2, 50) + 40; int i = floorf(q); float f = q - i; V r = mix(c[(i * 5 + 3) % 13], c[((i + 1) * 5 + 3) % 13], ss(.82f, 1, f));
  float q2 = h * 1.9f + .5f * fbm(x * .03f, z * .03f, 2, 52) + 90; int k = floorf(q2); float part = ss(.80f, .9f, q2 - k) * ss(1, .94f, q2 - k); r = r * (.90f + .2f * rnd(k, 0, 53)); r = mix(r, hex(0x6d5044), part * .55f * rnd(k, 1, 54));
  float stain = fbm((x + z) * .5f, h * .05f, 3, 55) * .5f + fbm((x - z) * .7f, h * .07f, 3, 56) * .5f; return r * (1 + .32f * stain); // rain has run down the faces
}
static V field(float x, float z, float dist) { // strips of ripe wheat and green barley, with pale balks of stone between
  float a = -.62f + .25f * noise(x * .006f, z * .006f, 31), ca = cosf(a), sa = sinf(a), p = x * ca + z * sa, q = -x * sa + z * ca; p += 1.3f * fbm(x * .05f, z * .05f, 2, 32); float cw = 7.5f, cl = 30; int j = floorf(q / cl); float P = p / cw + rnd(j, 0, 33) * 3; int i = floorf(P); float e = fabsf(P - i - .5f) * 2, e2 = fabsf(q / cl - j - .5f) * 2, r = rnd(i, j, 34);
  V c = r < .36f ? hex(0xd9b45c) : r < .56f ? hex(0xb98f3e) : r < .76f ? hex(0x8fa04e) : r < .88f ? hex(0xa07c4c) : hex(0xcda75a);
  float w = sat(1.3f - dist / 260), fine = noise(p * 5.5f, q * .22f, 35) * w + .8f * noise(p * 17, q * 1.1f, 41) * sat(1.2f - dist / 70); c = c * (.88f + .2f * fine + .22f * fbm(x * .5f, z * .5f, 3, 36)); float l = max(ss(.9f, 1, e), ss(.975f, 1, e2)); c = mix(c, hex(0xc9b489) * (.8f + .3f * noise(x * 3, z * 3, 42)), l * .7f);
  float wild = ss(.12f, .3f, fbm(x * .02f, z * .02f, 3, 37)); return mix(c, mix(hex(0xc2a670), hex(0x8f8b55), sat(.5f + noise(x * .5f, z * .5f, 38))) * (.85f + .25f * noise(x * 2.2f, z * 2.2f, 39)), wild * .8f);
}
static V shade(V p, V dir, float dist) {
  bool nearG = p.z < GZ1 - 2 && p.x > GX0 + 2 && p.x < GX1 - 2; float e = nearG ? max(GS, dist * .0011f) : max(FS, dist * .003f);
  if (p.y <= SEA + .05f && !nearG || p.y <= SEA) { // the sea: pale turquoise, salt along the shore, a path of light to the sun's side
    float u, v; uv(p.x, p.z, u, v); float shore = height(p.x - 0, p.z) - (SEA - 3); float w = fbm(p.x * .02f, p.z * .006f, 4, 130); V r = { dir.x, fabsf(dir.y) + .03f, dir.z }; V c = mix(hex(0x57acb0), hex(0x93dacf), sat(.5f + w * .8f)); c = mix(c, hex(0x2f7c8c), ss(500, 1300, u) * .5f); c = c * 1.0f + sky(norm(r)) * .3f; c = mix(c, hex(0xfff0dc) * 1.25f, sat(ss(1.2f, 2.8f, shore) + ss(.17f, .3f, fbm(p.x * .03f, p.z * .012f, 3, 140)) * ss(430, 330, u))); return c; }
  float hl = height(p.x - e, p.z), hr = height(p.x + e, p.z), hd = height(p.x, p.z - e), hu = height(p.x, p.z + e); V n = norm({ hl - hr, 2 * e, hd - hu }); float slope = 1 - n.y; V alb; float k = 0, d = 1; bool tw = p.x > TX0 + .1f && p.x < TX1 - .1f && p.z > TZ0 + .1f && p.z < TZ1 - .1f; if (tw) { float g = .13f; n = norm({ height(p.x - g, p.z) - height(p.x + g, p.z), 2 * g, height(p.x, p.z - g) - height(p.x, p.z + g) }); slope = 1 - n.y; }
  if (nearG) { k = K[(size_t)((p.z - GZ0) / GS + .5f) * GW + (size_t)((p.x - GX0) / GS + .5f)]; if (tw) k = TK[(size_t)((p.z - TZ0) / TS + .5f) * TW + (size_t)((p.x - TX0) / TS + .5f)]; d = samp(D, GW, GH, (p.x - GX0) / GS, (p.z - GZ0) / GS); } else { float u, v; uv(p.x, p.z, u, v); d = u > 250 || u < -60 ? 1 : gorge(u, v, p.x, p.z); }
  float q1 = 9, q2 = 0; if (nearG && k < 2) { q1 = samp(RD, GW, GH, (p.x - GX0) / GS, (p.z - GZ0) / GS); if (q1 < 2.6f) { float u, v; uv(p.x, p.z, u, v); bool far = v > 56; q2 = RY[(size_t)((p.z - GZ0) / GS + .5f) * GW + (size_t)((p.x - GX0) / GS + .5f)]; float w = far ? 1.5f : .9f; k = q1 < w && p.y > q2 - .3f ? 1 : far && p.y < q2 - .05f && q1 < 2.5f ? 1.6f : 0; if (k == 1.6f) { float g = .55f; n = norm({ height(p.x - g, p.z) - height(p.x + g, p.z), 2 * g, height(p.x, p.z - g) - height(p.x, p.z + g) }); slope = 1 - n.y; } } else if (k >= 1) k = 0; }
  float tex = fbm(p.x * 1.1f, p.z * 1.1f + p.y * 1.7f, 4, 150);
  if (k == 2) { alb = mix(hex(0xefdfbc), hex(0xdcc49a), sat(.5f + tex)); if (n.y > .8f) alb = hex(0xf0e3c6); else { float row = p.y * 1.9f; alb = alb * (.93f + .1f * noise(floorf(row), floorf((p.x + p.z) * 1.1f + (int)floorf(row) % 2 * .5f), 152)); } }
  else if (k == 3) alb = mix(hex(0x4f5c34), hex(0x7f8f4f), sat(.5f + tex * 1.4f));
  else if (k >= 1 && k < 2) { alb = mix(hex(0xf6e9cb), hex(0xd6b983), sat(.3f + tex * 1.1f + .25f * noise(p.x * 3.1f, p.z * 3.1f, 180))); if (k == 1.5f) alb = alb * (p.z > 110 ? 1.f : .9f); if (k == 1.6f) alb = mix(rock(p.y, p.x, p.z), hex(0xe9dab8), .45f) * (.9f + .1f * noise(p.y * 3, (p.x + p.z) * .3f, 182)); alb = alb * (k == 1.6f ? 1.f : 1.12f); }
  else {
    V ro = rock(p.y, p.x, p.z), ta = mix(hex(0xc8a878), hex(0xb18d61), sat(.5f + tex)); ta = mix(ta, hex(0x8c8b56), sat(fbm(p.x * .16f, p.z * .16f, 3, 155) * 1.6f) * .5f); V cliff = mix(ta, ro, ss(.16f, .42f, slope)); V pl = field(p.x, p.z, dist); float edge = ss(.004f, .05f, d); alb = mix(pl, cliff, max(edge, ss(.25f, .5f, slope)));
    float u, v; uv(p.x, p.z, u, v); if (d > .97f && nearG) { float w = ss(.985f, 1.f, d); alb = mix(alb, mix(hex(0xd9c49a), hex(0x8a9550), sat(.5f + 1.5f * fbm(p.x * .12f, p.z * .12f, 3, 160))), w * .8f); float riv = fabsf(v - 51 - 20 * .7f * exp(-powf((u - 96) / 21, 2)) - 7 * sinf(u * .031f + .6f) * ss(20, 120, u) - 2.2f * sinf(u * .16f)); if (riv < 1.15f) alb = { -1, 0, 0 }; else alb = mix(hex(0xf0e3c6), alb, ss(1.15f, 1.9f, riv)); }
    alb = alb * (1 + .26f * tex);
    if (dist < 700) { float b = dist * .0022f; n = norm(n + V{ noise(p.x / (b + .22f), p.z / (b + .22f) + p.y * 2, 161), 0, noise(p.x / (b + .22f) + 9, p.z / (b + .22f) + p.y * 2, 162) } * (.16f * (1 - .6f * ss(.3f, .8f, slope)))); }
  }
  if (alb.x < 0) { V r = norm({ dir.x, fabsf(dir.y), dir.z }); return sky(r) * .62f + hex(0x2a7f8c) * .28f; }
  float sun = max(0.f, dot(n, SUN)); if (sun > 0) sun *= shadow(p + n * .08f, nearG ? 150 : 240);
  bool way = k >= 1 && k < 2 && p.z > 110 && p.x < 30; if (way) { alb = k == 1.6f ? alb : hex(0xfff4de) * 1.15f; if (k != 1.6f) n = norm({ -.5f, 1, -.35f }); sun = max(sun, k == 1.6f ? 0.f : .5f * shadow(p + V{ 0, .4f, 0 }, 150)); } // the road reads as one white line
  float ao = 0; for (int a = 0; a < 8; a++) { float ca = cosf(a * .785f + .3f), sa = sinf(a * .785f + .3f), m = 0; for (float q : { .8f, 2.2f, 5.5f, 13.f }) { float qq = q * (nearG ? 1 : 3); m = max(m, (height(p.x + ca * qq, p.z + sa * qq) - p.y) / qq); } ao += 1 - m / sqrtf(1 + m * m); } ao /= 8;
  V amb = mix(hex(0x6c62a0), hex(0x8588b8), sat(.5f + .5f * n.y)) * (.52f * ao * ao + .06f), warm = hex(0xe59a66) * (.17f * ao * sat(.55f - .5f * n.y + .35f * n.z * -1));
  V c = alb * (V{ 3.3f, 2.06f, 1.16f } * sun + amb + warm);
  if (k == 1) c = c * V{ 1.05f, .97f, .84f };
  if (k == 2 && n.y < .5f && sun < .25f) { int a = floorf((p.x * .8f - p.z * .6f) * .95f), b = floorf(p.y * .62f); float fx = (p.x * .8f - p.z * .6f) * .95f - a, fy = p.y * .62f - b; if (rnd(a, b, 170) > .7f && fx > .36f && fx < .6f && fy > .3f && fy < .66f) c = hex(0xffa23c) * 1.3f; }
  return c;
}
static V trace(V dir) {
  float t = 6, pt = t; float maxT = 3600; V c; bool hit = false;
  for (int i = 0; i < 2600 && t < maxT; i++) { V p = CAM + dir * t; if (p.y < SEA) { float s = (SEA - CAM.y) / dir.y; t = s; hit = true; break; } float d = p.y - height(p.x, p.z); if (d < 0) { float a = pt, b = t; for (int k = 0; k < 12; k++) { float m = (a + b) / 2; V q = CAM + dir * m; if (q.y < height(q.x, q.z)) b = m; else a = m; } t = b; hit = true; break; } if (p.y > 130 && dir.y > 0) break; pt = t; t += max(t * .0007f, min(d * .42f, t * .02f)); }
  V s = sky(norm({ dir.x, max(.012f, dir.y), dir.z })); if (!hit) return sky(dir);
  V p = CAM + dir * t; c = shade(p, dir, t); float low = ss(-4, -44, p.y) * (p.y > SEA + 1); bool wet = p.y <= SEA + .06f; float f = 1 - expf(-powf(t / (wet ? 1900 : 1150), 1.15f) - low * t / 1500); V hz = mix(s, hex(0xa193b8), .34f + .2f * low); return mix(c, hz * .92f, sat(f));
}
int main(int ac, char **av) {
  int W = atoi(av[1]), HH = atoi(av[2]), S = atoi(av[3]); build(); vector<unsigned char> o(W * HH * 3); const float foc = 1.42f, pit = -.172f, cp = cosf(pit), sp = sinf(pit); // foc: in half heights x 2
  #pragma omp parallel for schedule(dynamic, 4)
  for (int y = 0; y < HH; y++) for (int x = 0; x < W; x++) { V c = { 0, 0, 0 }; for (int j = 0; j < S; j++) for (int i = 0; i < S; i++) { float a = (x + (i + .5f) / S - W / 2.f) / HH, b = (HH / 2.f - y - (j + .5f) / S) / HH; V d = norm({ a, b * cp + foc * sp, foc * cp - b * sp }); { const float yaw = .085f, cy = cosf(yaw), sy = sinf(yaw); d = { d.x * cy + d.z * sy, d.y, d.z * cy - d.x * sy }; } V q = trace(d); q = { q.x / (1 + q.x * .25f), q.y / (1 + q.y * .25f), q.z / (1 + q.z * .25f) }; c = c + q; } c = c * (1.f / (S * S)); auto tone = [](float v) { v = max(0.f, v) * 1.18f; v = (v * (2.51f * v + .03f)) / (v * (2.43f * v + .59f) + .14f); return powf(sat(v), 1 / 2.2f); };
    // the exact curve of a film print, a touch lifted in the shade
    float r = tone(c.x * .82f), g = tone(c.y * .82f), b = tone(c.z * .82f); unsigned char *q = &o[(y * W + x) * 3]; q[0] = sat(r) * 255 + .5f; q[1] = sat(g) * 255 + .5f; q[2] = sat(b) * 255 + .5f; }
  if (getenv("PLAN")) { FILE *f = fopen(getenv("PLAN"), "wb"); fprintf(f, "P5\n%d %d\n255\n", GW, GH); for (int j = GH - 1; j >= 0; j--) for (int i = 0; i < GW; i++) { size_t q = (size_t)j * GW + i; fputc(K[q] == 1 ? 255 : sat((H[q] + 70) / 95) * 235, f); } fclose(f); }
  FILE *f = fopen(av[4], "wb"); fprintf(f, "P6\n%d %d\n255\n", W, HH); fwrite(o.data(), 1, o.size(), f); fclose(f);
}
