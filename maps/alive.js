// What moves on the Concord maps, and how the day goes by. A plain script for Vassalia's page, straight after maps/light.js, which
// says how each map looks when a match opens. This file moves the sun on a little each round, and adds smoke, birds, boats and
// caravans, each map with its own. It changes how the board is drawn and nothing else: no rule, no place, no piece. docs/ALIVE.md explains it.
//
// Every kind of thing is one draw call however many there are, and almost all of it is worked out on the graphics card.
// A player who asks for reduced motion gets a still map. The day still moves on, one step at the start of each round.
const MAPALIVE = typeof MAPLIGHT === 'object' && MAPLIGHT && MAPLIGHT.air && (() => {
  const T = THREE, TAU = Math.PI * 2, A = MAPLIGHT.air, FX = BOARDFX.U, lin = h => new T.Color(h).convertSRGBToLinear(), HERE = document.currentScript ? document.currentScript.src : location.href;
  const U = { uT: { value: 0 }, uNoise: FX.uNoise, uSunD: { value: LOOK3D.SUN_DIR }, uWarm: { value: new T.Color(1, 1, 1) }, uDusk: { value: 0 } };
  A.uTm = { value: 0 }; // the mist on the water has a clock of its own, a little quicker, so that it is seen to drift

  // ---------- the last round of a match on each map. The first round is the map's entry in light.js ----------
  // sun, sunCol, sunK, haze, mist, shade, glow: as in light.js. hor: the sky low down, seen in the water. dim: how bright the picture is.
  const DAY = {
    bab: { sun: [-0.90, 0.27, 0.30], sunCol: '#ffae76', sunK: 4.3, haze: ['#9088b2', '#f2a77c', 0.31], mist: ['#cdb6c2', 0.34], shade: [0.82, 0.89, 1.25], glow: [1.07, 0.98, 0.90], hor: '#dba58c', dim: 0.93 },  // dusk comes to the river
    ahw: { sun: [0.40, 0.78, -0.40], sunCol: '#ffeccb', sunK: 2.45, haze: ['#b4cbd0', '#e6ecd8', 0.24], mist: ['#eaf1ec', 0.08], shade: [0.90, 1.00, 1.07], glow: [1.03, 1.02, 0.95], hor: '#dfe9e6', dim: 1.0 },      // the mist burns off the marsh
    tig: { sun: [-0.90, 0.34, 0.16], sunCol: '#ffc6a4', sunK: 2.9, haze: ['#8f9cc8', '#f0c4b8', 0.42], mist: ['#cfd3ea', 0.20], shade: [0.76, 0.90, 1.34], glow: [1.07, 0.98, 0.96], hor: '#e6bdb4', dim: 0.95 },    // the snow turns rose
    irn: { sun: [-0.86, 0.31, 0.22], sunCol: '#ffbe88', sunK: 2.9, haze: ['#9a82b0', '#f6a272', 0.38], mist: ['#e2b6b4', 0.12], shade: [0.86, 0.87, 1.27], glow: [1.07, 0.98, 0.91], hor: '#e0a184', dim: 0.93 },    // the last of the sun
    phe: { sun: [-0.90, 0.29, 0.26], sunCol: '#ffb884', sunK: 3.0, haze: ['#8a78b8', '#f6a286', 0.36], mist: ['#dcbcd0', 0.14], shade: [0.84, 0.87, 1.30], glow: [1.07, 0.98, 0.92], hor: '#e09c94', dim: 0.93 },    // the sun sets into the sea
    hat: { sun: [-0.90, 0.30, 0.24], sunCol: '#ffbf80', sunK: 3.4, haze: ['#6f7f9c', '#f4bd80', 0.40], mist: ['#c2c6d4', 0.14], shade: [0.76, 0.88, 1.32], glow: [1.09, 1.0, 0.88], hor: '#d8b48c', dim: 0.92 },    // the storm breaks and lets the low sun in under it
    sau: { sun: [0.86, 0.31, 0.32], sunCol: '#ffc292', sunK: 2.9, haze: ['#a08a9c', '#f2b384', 0.36], mist: ['#e4b698', 0.10], shade: [0.86, 0.88, 1.24], glow: [1.07, 0.98, 0.91], hor: '#e2a988', dim: 0.93 },     // the heat goes out of the rock
    irq: { sun: [-0.88, 0.34, 0.34], sunCol: '#ffcb8c', sunK: 3.3, haze: ['#a3a3b0', '#f2c68c', 0.33], mist: ['#ecd3b0', 0.16], shade: [0.85, 0.91, 1.21], glow: [1.06, 0.99, 0.90], hor: '#e6c698', dim: 0.96 },    // morning has become late afternoon
  };

  // ---------- what moves where ----------
  // smoke: how many hearths, how tall and how thick, its colour. blow: snow off the peaks. devils: whirls of dust, and the regions they walk.
  // birds: see flock() for the ways they fly. boats, walk: what goes by water and by land (which, how many herds, how many in each, and their size beside that map's own animals). fires: lamps lit as evening comes.
  const LIFE = {
    bab: { smoke: [26, 2.3, 1, '#d9cdbd', '#8d7c78'], boats: ['quffa', 7], birds: [{ way: 'wheel', n: 9, at: 'Babylon', r: 5.5, up: 4.6, size: 0.60, body: '#f6f0e4', tip: '#1d1a1c' }, { way: 'swarm', n: 34, at: 'Borsippa', r: 4.5, up: 3.6, size: 0.26, body: '#dcd6d2', tip: '#8a8c98' }] },
    ahw: { smoke: [18, 1.9, 0.8, '#eef1ec', '#9fb0b2'], boats: ['mashuf', 9], birds: [{ way: 'line', n: 9, at: 'Hammar Marsh', to: 'Central Marshes', up: 2.3, size: 0.61, body: '#f7f5ee', tip: '#2b2a2c' }, { way: 'swarm', n: 70, at: 'Central Marshes', r: 7, up: 3.6, size: 0.22, body: '#5f5a4c', tip: '#2d2b28' }] },
    tig: { smoke: [30, 2.2, 1.1, '#e9eef4', '#93a2bb'], blow: 16, walk: ['goat', 2, 11], birds: [{ way: 'wheel', n: 3, at: 'peak', r: 7, up: 3.4, size: 0.78, body: '#4a3826', tip: '#1c1612' }, { way: 'swarm', n: 22, at: 'peak', r: 4, up: 3.0, size: 0.27, body: '#17181d', tip: '#17181d' }], fires: 60 },
    irn: { smoke: [24, 2.2, 0.9, '#e3d3c4', '#8f7c90'], devils: [3, /Kerman|Semnan|Yazd|South Khorasan/], walk: ['camel', 2, 7], birds: [{ way: 'swarm', n: 44, at: 'Isfahan', r: 5, up: 3.6, size: 0.29, body: '#efe9e4', tip: '#9a96a4' }, { way: 'wheel', n: 3, at: 'peak', r: 7, up: 3.4, size: 0.83, body: '#5a4128', tip: '#20160e' }], fires: 90 },
    phe: { smoke: [22, 2.1, 0.9, '#ece2e2', '#8f8098'], blow: 8, boats: ['trader', 7], birds: [{ way: 'wheel', n: 11, at: 'Tyre', r: 6.5, up: 4.2, size: 0.42, body: '#f8f6f2', tip: '#3a3840' }, { way: 'swarm', n: 26, at: 'Berytus', r: 5, up: 3.6, size: 0.26, body: '#f3efea', tip: '#8a8c98' }, { way: 'wheel', n: 3, at: 'peak', r: 7, up: 3.4, size: 0.80, body: '#4a3826', tip: '#1c1612' }], fires: 90 },
    hat: { smoke: [30, 2.3, 1.05, '#e6e6e2', '#858d9c'], blow: 16, walk: ['goat', 3, 10], birds: [{ way: 'wheel', n: 3, at: 'peak', r: 7, up: 3.4, size: 0.82, body: '#4a3826', tip: '#1c1612' }, { way: 'line', n: 11, at: 'Salt Lake', to: 'Kanesh', up: 2.4, size: 0.60, body: '#f2b9b0', tip: '#26191b' }, { way: 'swarm', n: 30, at: 'Nenassa', r: 5, up: 3.6, size: 0.27, body: '#efece6', tip: '#8f939c' }], fires: 90 }, // flamingos come to the salt lake, pigeons to the dovecotes
    sau: { smoke: [22, 2.1, 0.8, '#e6d2ba', '#9a8280'], devils: [3, /Rub al Khali|Sharurah|Wadi ad-Dawasir/], walk: ['camel', 3, 8], birds: [{ way: 'line', n: 13, at: 'Jazan', to: 'Al Wajh', off: [-7, 0], up: 2.3, size: 0.61, body: '#f3b7ac', tip: '#26191b' }, { way: 'wheel', n: 5, at: 'AlUla', r: 6, up: 4.6, size: 0.69, body: '#4d3a2a', tip: '#191311' }], fires: 80 },
    irq: { smoke: [24, 2.2, 0.9, '#e6dccb', '#8f8a88'], devils: [2, /Anbar|Muthanna|Najaf/], walk: ['camel', 2, 7, 1.4], birds: [{ way: 'wheel', n: 8, at: 'Baghdad', r: 5.5, up: 4.6, size: 0.63, body: '#f6f1e6', tip: '#1d1b1c' }, { way: 'swarm', n: 80, at: 'Babil', r: 7, up: 3.6, size: 0.21, body: '#3a3432', tip: '#231f1f' }], fires: 90 },
  };
  if (MAPLIGHT.LOOKS.bab?.night) { // the finale by night (light.js): lamps in every town from the start, and in the last rounds the storm that brings the flood
    DAY.bab = { sun: [-0.50, 0.44, -0.50], sunCol: '#9fb4e8', sunK: 2.0, haze: ['#263252', '#56688f', 0.46], mist: ['#7488b0', 0.60], shade: [0.72, 0.90, 1.32], glow: [0.98, 1.03, 1.08], hor: '#3a4868', dim: 0.86 };
    LIFE.bab.fires = 130; LIFE.bab.lit = 1;
  }
  const here = () => typeof MAPD !== 'undefined' && MAPLIGHT.now() ? MAPD.id : null, rng = s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  const still = () => typeof reduce !== 'undefined' && reduce, clamp = (x, a, b) => Math.max(a, Math.min(b, x)), mix = (a, b, k) => a + (b - a) * k, ease = k => k * k * (3 - 2 * k);
  const quiet = m => { m.frustumCulled = false; m.raycast = () => {}; m.userData.p = -1; return m; };
  const OUT = '#include <tonemapping_fragment>\n#include <encodings_fragment>\n';

  // ---------- smoke, blown snow and dust: ribbons of one shape, bent and thinned in the shader ----------
  // each: at [x, y, z, seed], form [height, width, how far the wind carries it, how thick], kind 0 smoke, 1 snow off a peak, 2 a dust devil
  function ribbons(list, lit, dim) {
    const g = new T.InstancedBufferGeometry(), S = 9, p = [], ix = [], n = list.length; for (let i = 0; i <= S; i++) p.push(-1, i / S, 0, 1, i / S, 0); for (let i = 0; i < S; i++) { const a = i * 2; ix.push(a, a + 1, a + 3, a, a + 3, a + 2); }
    g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.instanceCount = n;
    const put = (k, w) => { const a = new Float32Array(n * w); list.forEach((q, i) => a.set([].concat(q[k]), i * w)); g.setAttribute(k, new T.InstancedBufferAttribute(a, w)); }; put('at', 4); put('form', 4); put('kind', 1); put('tint', 3);
    return quiet(Object.assign(new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: { ...U, uLit: { value: lin(lit) }, uDim: { value: lin(dim) } },
      vertexShader: `uniform float uT; attribute vec4 at, form; attribute float kind; attribute vec3 tint; varying vec2 vQ; varying float vK, vS, vA; varying vec3 vC;
        vec3 way(float t){ float s = at.w * 40.0; vec3 w = vec3(0.92, 0.0, 0.30);
          if (kind > 1.5) return at.xyz + vec3(sin(uT * 0.043 + s) * 2.6, 0.0, cos(uT * 0.031 + s * 1.7) * 2.0) + vec3(sin(t * 7.0 - uT * 2.6 + s) * 0.05 * (1.0 + t) + sin(t * 2.2 - uT * 0.5 + s) * 0.16 * t + t * t * 0.22, t, cos(t * 6.0 - uT * 2.3 + s) * 0.05 * (1.0 + t)) * form.x;
          float bend = kind > 0.5 ? t * 0.9 + 0.1 : t * t * 0.75 + t * 0.12;
          vec3 c = at.xyz + (w * bend * form.z + vec3(0.0, kind > 0.5 ? t * 0.24 - t * t * 0.34 : t * (1.0 - 0.18 * t), 0.0)) * form.x;
          float k = t * form.y; c.x += sin(t * 5.2 - uT * 0.62 + s) * k * 0.55; c.z += cos(t * 4.1 - uT * 0.47 + s) * k * 0.45; return c; }
        void main(){ float t = position.y; vec3 c = way(t), d = normalize(kind > 0.5 && kind < 1.5 ? way(0.8) - way(0.0) : way(t + 0.05) - c), e = normalize(cameraPosition - c), s = cross(d, e); float side = length(s); s /= max(side, 0.001); // snow keeps one plane, or it folds when it blows towards the eye
          float w = kind > 1.5 ? form.y * (0.22 + 0.78 * t * t) : kind > 0.5 ? form.y * (0.30 + 0.9 * sqrt(t)) : form.y * (0.14 + 0.86 * t);
          vQ = vec2(position.x, t); vK = kind; vS = at.w; vC = tint; float far = smoothstep(26.0, 60.0, distance(cameraPosition, at.xyz)); w *= 1.0 + 0.5 * far;
          vA = form.w * (kind > 1.5 ? smoothstep(-0.1, 0.5, sin(uT * 0.11 + at.w * 50.0)) : kind > 0.5 ? (0.6 + 0.4 * sin(uT * 0.21 + at.w * 30.0)) * smoothstep(0.15, 0.6, side) : 0.80 + 0.20 * sin(uT * 0.17 + at.w * 60.0));
          gl_Position = projectionMatrix * viewMatrix * vec4(c + s * position.x * w, 1.0); }`,
      fragmentShader: `uniform sampler2D uNoise; uniform float uT, uDusk; uniform vec3 uLit, uDim, uWarm; varying vec2 vQ; varying float vK, vS, vA; varying vec3 vC;
        void main(){ float t = vQ.y, run = vK > 0.5 && vK < 1.5 ? uT * 0.16 : vK > 1.5 ? uT * 0.20 : uT * 0.055; vec2 q = vec2(vQ.x * 0.09 + vS * 7.0 + (vK > 1.5 ? uT * 0.05 : 0.0), t * 0.30 - run + vS * 3.0);
          float n = texture2D(uNoise, q).b * 0.62 + texture2D(uNoise, q * 2.9 + 0.3).b * 0.38, edge = 1.0 - vQ.x * vQ.x, body = smoothstep(0.0, 0.75, edge * (1.25 - 0.45 * t) + (n - 0.52) * (0.9 + 1.5 * t));
          float a = body * edge * smoothstep(0.0, 0.07, t) * pow(1.0 - t, vK > 1.5 ? 0.7 : 0.9) * vA; if (a < 0.004) discard;
          vec3 c = mix(uDim, uLit * uWarm * 1.7, clamp(0.55 + vQ.x * -0.32 + (n - 0.5) * 1.1, 0.0, 1.0)); c = mix(c, vC * uWarm * (1.2 + 0.8 * n), vK > 0.5 ? 1.0 : 0.0); gl_FragColor = vec4(c, a);
          ${OUT}}` })), { renderOrder: 4 }));
  }

  // ---------- birds ----------
  // wheel: a few big birds turning in rising air, hardly beating. swarm: many small ones turning as one. line: a long string low over the water
  function flock(list) {
    const P3 = [], C3 = [], IX = [], v = (x, y, z, c) => { P3.push(x, y, z); C3.push(c); return P3.length / 3 - 1; };
    { const n = v(0, 0.02, 0.62, 0.25), l = v(-0.09, 0.03, 0.12, 0), r = v(0.09, 0.03, 0.12, 0), b = v(0, 0.07, 0.0, 0), t = v(0, 0.02, -0.26, 0), tl = v(-0.10, 0.02, -0.50, 0.9), tr = v(0.10, 0.02, -0.50, 0.9); IX.push(n, l, b, n, b, r, l, t, b, b, t, r, t, tl, tr); // body and tail; +z is forward
      for (const s of [-1, 1]) { const a = v(0.06 * s, 0.05, 0.20, 0), c = v(0.06 * s, 0.05, -0.14, 0.15), d = v(0.52 * s, 0.05, 0.25, 0.05), e = v(0.55 * s, 0.05, -0.12, 0.95), f = v(0.98 * s, 0.05, 0.08, 0.9), g = v(0.92 * s, 0.05, -0.13, 1); s > 0 ? IX.push(a, d, c, c, d, e, d, f, e, e, f, g) : IX.push(a, c, d, c, e, d, d, e, f, e, g, f); } }
    const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P3, 3)); g.setAttribute('part', new T.Float32BufferAttribute(C3, 1)); g.setIndex(IX);
    const at = [], fly = [], own = [], cb = [], ct = []; for (const f of list) { const R = rng(f.n * 91 + 7), b = lin(f.body), t = lin(f.tip); for (let i = 0; i < f.n; i++) for (const sh of [1, 0]) { at.push(f.x, f.y, f.z, f.a || 0); fly.push({ wheel: 0, swarm: 1, line: 2 }[f.way], f.r || 1, f.size * (0.88 + ((i * 7) % 5) * 0.06), i / f.n); own.push((i * 0.618) % 1, ((i * 0.755) % 1), ((i * 0.569) % 1), sh); cb.push(b.r, b.g, b.b); ct.push(t.r, t.g, t.b); } R(); }
    for (const [k, a, w] of [['at', at, 4], ['fly', fly, 4], ['own', own, 4], ['cBody', cb, 3], ['cTip', ct, 3]]) g.setAttribute(k, new T.InstancedBufferAttribute(new Float32Array(a), w)); g.instanceCount = at.length / 4;
    return quiet(Object.assign(new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: U,
      vertexShader: `uniform float uT; uniform vec3 uSunD; attribute vec4 at, fly, own; attribute float part; attribute vec3 cBody, cTip; varying vec3 vC; varying float vA, vL;
        vec3 where(float t){ float k = fly.x, r = fly.y;
          if (k < 0.5) { float a = t * (0.30 + 0.05 * own.x) + own.x * 6.2832, q = r * (0.55 + 0.5 * own.y); return at.xyz + vec3(sin(t * 0.021 + 1.0) * r * 0.7 + cos(a) * q, (own.z - 0.5) * 3.0 + sin(t * 0.13 + own.x * 9.0) * 0.5, cos(t * 0.017) * r * 0.5 + sin(a) * q); }
          if (k < 1.5) { float a = t * 0.42; vec3 c = vec3(cos(a) + 0.45 * sin(a * 0.37), 0.0, sin(a * 0.83) + 0.35 * cos(a * 0.51)) * r, o = own.xyz * 2.0 - 1.0; o *= 0.35 + 0.65 * abs(o.x * o.z); float s = 0.75 + 0.35 * sin(a * 1.7);
            return at.xyz + c + vec3(o.x * s * r * 0.55 + sin(a * 2.3 + own.y * 5.0) * r * 0.10, o.y * r * 0.17 + sin(a * 1.9 + own.x * 4.0 + o.x) * 0.5, o.z * r * 0.42 / s + cos(a * 2.1 + own.z * 5.0) * r * 0.10); }
          float L = r, s = mod(t * 1.35, L * 1.6) - L * 0.3 - fly.w * L * 0.0 - own.w * 0.0; float i = fly.w; vec2 d = vec2(cos(at.w), sin(at.w)), e = vec2(-d.y, d.x); s -= i * 13.0 * 0.95; float side = sin(s * 0.16) * 2.2 + abs(i - 0.42) * 3.2;
          return at.xyz + vec3(d.x * s + e.x * side, sin(t * 0.7 - i * 9.0) * 0.22, d.y * s + e.y * side); }
        void main(){ float k = fly.x; vec3 c = where(uT), f = where(uT + 0.12) - c; vec3 fw = normalize(f), rt = normalize(cross(vec3(0.0, 1.0, 0.0), fw)), up = cross(fw, rt);
          float turn = k < 0.5 ? 0.42 : k < 1.5 ? 0.35 * sin(uT * 0.42 * 1.7) : 0.0; vec3 r2 = rt * cos(turn) + up * sin(turn), u2 = up * cos(turn) - rt * sin(turn);
          float beat = k < 0.5 ? smoothstep(0.72, 0.95, sin(uT * 0.33 + own.x * 40.0)) * 0.6 : k < 1.5 ? 0.55 + 0.45 * sin(uT * 0.9 + own.y * 20.0) : 0.45 + 0.35 * smoothstep(-0.3, 0.4, sin(uT * 0.5 - fly.w * 7.0)), sp = k < 0.5 ? 5.0 : k < 1.5 ? 13.0 : 6.0, ph = uT * sp + own.x * (k > 1.5 ? 2.0 : 40.0);
          float x = abs(position.x), a1 = 0.10 + sin(ph) * 0.62 * beat, a2 = a1 * 0.5 + 0.10 + sin(ph - 0.9) * 0.62 * beat, in1 = min(x, 0.53), ou = max(0.0, x - 0.53);
          vec3 q = vec3(sign(position.x) * (in1 * cos(a1) + ou * cos(a2)), position.y + in1 * sin(a1) + ou * sin(a2), position.z); float far = distance(cameraPosition, c), z = fly.z * clamp(far / 55.0, 1.0, 2.1);
          vec3 w = c + (r2 * q.x + u2 * q.y + fw * q.z) * z; vA = 1.0; if (k > 1.5) { float s = mod(uT * 1.35, fly.y * 1.6) - fly.y * 0.3 - fly.w * 12.35; vA = smoothstep(-0.28 * fly.y, -0.1 * fly.y, s) * (1.0 - smoothstep(1.02 * fly.y, 1.2 * fly.y, s)); }
          if (own.w > 0.5) { float g = 1.85; vec3 l = uSunD / max(uSunD.y, 0.75); w = w - l * (w.y - g); w.y = g; vA *= 0.42 * clamp(1.0 - (c.y - g) / 16.0, 0.25, 1.0); vC = vec3(0.02, 0.018, 0.03); vL = 0.0; }
          else { vC = mix(cBody, cTip, smoothstep(0.70, 0.92, part)); vL = 0.62 + 0.38 * dot(u2, uSunD) + 0.12 * sin(ph) * beat; }
          gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.0); }`,
      fragmentShader: `uniform vec3 uWarm; varying vec3 vC; varying float vA, vL; void main(){ if (vA < 0.01) discard; gl_FragColor = vec4(vC * (vL > 0.0 ? uWarm * vL * 2.3 : vec3(1.0)), vA);\n${OUT}}` })), { renderOrder: 5 }));
  }

  // ---------- where things stand: used to keep a path clear of them ----------
  const cell = (x, z) => { const a = x | 0, b = z | 0; return a < 0 || b < 0 || a >= W || b >= H ? -2 : G[b * W + a]; };
  function standing(root) { // the board at half a unit, with everything that rises from it marked
    const w = W * 2, h = H * 2, M = new Uint8Array(w * h), m = new T.Matrix4(), v = new T.Vector3(), s = new T.Vector3(), q = new T.Quaternion();
    const spot = (x, z, r) => { for (let b = Math.floor((z - r) * 2); b <= (z + r) * 2; b++) for (let a = Math.floor((x - r) * 2); a <= (x + r) * 2; a++) if (a >= 0 && b >= 0 && a < w && b < h) M[b * w + a] = 1; };
    root.updateMatrixWorld(true); root.traverse(o => { if (!o.isMesh || o.userData.alive || !o.geometry || !o.geometry.attributes.position) return; const g = o.geometry, P = g.attributes.position;
      if (o.material === MAPLIGHT.stream()) { const I = g.index, n = I ? I.count : P.count, e = o.matrixWorld, c = [0, 0, 0].map(() => new T.Vector3()); for (let i = 0; i + 2 < n; i += 3) { c.forEach((p, k) => p.fromBufferAttribute(P, I ? I.getX(i + k) : i + k).applyMatrix4(e)); const K = Math.min(40, Math.ceil(Math.max(c[0].distanceTo(c[1]), c[1].distanceTo(c[2]), c[2].distanceTo(c[0])) * 2)) || 1; for (let a = 0; a <= K; a++) for (let b = 0; b <= K - a; b++) { const x = (c[0].x * a + c[1].x * b + c[2].x * (K - a - b)) / K, z = (c[0].z * a + c[1].z * b + c[2].z * (K - a - b)) / K; if (cell(x, z) > 0) spot(x, z, 0.4); } } return; } // a caravan goes round a lake or a stream on the land
      if (o.material.isShaderMaterial) return;
      if (o.isInstancedMesh) { if (o.count > 9000) return; if (!g.boundingBox) g.computeBoundingBox(); const b = g.boundingBox, r = Math.max(b.max.x - b.min.x, b.max.z - b.min.z) * 0.42; for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, m); m.premultiply(o.matrixWorld); m.decompose(v, q, s); if (s.x > 0.001 && (r * s.x > 0.42 || cell(v.x, v.z) > 0)) spot(v.x, v.z, Math.min(5, r * s.x)); } /* a boat may brush through reeds */ return; }
      if (Array.isArray(o.material) || P.count > 400000 || (o.material.transparent && !o.castShadow)) return; const e = o.matrixWorld; for (let i = 0; i < P.count; i += 2) { v.fromBufferAttribute(P, i).applyMatrix4(e); const c = cell(v.x, v.z), top = c > 0 ? V.tiles[c - 1].top + 0.07 : 0.4; if (v.y > top && v.y < 9) { const a = v.x * 2 | 0, b = v.z * 2 | 0; if (a >= 0 && b >= 0 && a < w && b < h) M[b * w + a] = 1; } } });
    return (x, z) => { const a = x * 2 | 0, b = z * 2 | 0; return a < 0 || b < 0 || a >= w || b >= h || M[b * w + a] === 1; };
  }
  // a closed path with its length worked out, read by distance: gives [x, z, heading]
  function track(pts) {
    const n = pts.length, L = [0]; for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n]; L.push(L[i] + Math.hypot(b[0] - a[0], b[1] - a[1])); } const len = L[n];
    const spot = s => { s = ((s % len) + len) % len; let a = 0, b = n; while (b - a > 1) { const c = (a + b) >> 1; if (L[c] <= s) a = c; else b = c; } const p = pts[a], q = pts[(a + 1) % n], k = (s - L[a]) / Math.max(1e-6, L[a + 1] - L[a]); return [mix(p[0], q[0], k), mix(p[1], q[1], k)]; };
    return { len, at: (s, look = 0.35) => { const p = spot(s), a = spot(s - look), b = spot(s + look); return [p[0], p[1], Math.atan2(-(b[1] - a[1]), b[0] - a[0])]; } };
  }
  const round = (p, n = 3) => { for (; n--;) p = p.flatMap((a, i) => { const b = p[(i + 1) % p.length]; return [[a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]]; }); return p; };

  // ---------- by water: out along one side of the channel and home along the other, never under a bridge ----------
  function waterways(want, busy, reach) {
    const N = W * H, D = new Float32Array(N).fill(99), R = rng(4177); let q = []; for (let k = 0; k < N; k++) if (G[k] !== 0) { D[k] = 0; q.push(k); }
    for (let h = 0; h < q.length; h++) { const k = q[h], x = k % W, y = k / W | 0; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const c = x + a, d = y + b, j = d * W + c; if (c >= 0 && d >= 0 && c < W && d < H && D[j] > D[k] + 1) { D[j] = D[k] + 1; q.push(j); } } }
    const shut = new Uint8Array(N), rim = {}; for (let k = 0; k < N; k++) if (G[k] > 0) { const x = k % W, y = k / W | 0; if (x && y && x < W - 1 && y < H - 1 && (G[k - 1] === 0 || G[k + 1] === 0 || G[k - W] === 0 || G[k + W] === 0)) (rim[G[k] - 1] || (rim[G[k] - 1] = [])).push([x, y]); }
    for (const [a, b] of SEA) { let e = 1e9, m = null; for (const p of rim[a] || []) for (const o of rim[b] || []) { const d = (p[0] - o[0]) ** 2 + (p[1] - o[1]) ** 2; if (d < e) { e = d; m = [(p[0] + o[0]) / 2, (p[1] + o[1]) / 2]; } } if (m) { const r = Math.sqrt(e) / 2 + 2.5; for (let y = Math.max(0, m[1] - r | 0); y < Math.min(H, m[1] + r); y++) for (let x = Math.max(0, m[0] - r | 0); x < Math.min(W, m[0] + r); x++) if (Math.hypot(x - m[0], y - m[1]) < r) shut[y * W + x] = 1; } }
    const wide = (x, z) => ![[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1], [0.7, 0.7], [-0.7, 0.7], [0.7, -0.7], [-0.7, -0.7]].some(([a, b]) => busy(x + a * reach, z + b * reach)); // room for the boat, not just its middle
    const free = k => G[k] === 0 && D[k] >= 2 && !shut[k] && wide((k % W) + 0.5, (k / W | 0) + 0.5), cells = []; for (let k = 0; k < N; k++) if (free(k) && D[k] < 7) cells.push(k);
    const out = [], used = new Uint8Array(N); for (let t = 0; t < 160 && out.length < want && cells.length; t++) {
      const s = cells[R() * cells.length | 0]; if (used[s] || (t < 120 && Math.hypot(s % W - W / 2, (s / W | 0) - H / 2) > W * 0.33)) continue; /* the middle of the map first */ const C = new Map([[s, 0]]), F = new Map(), heap = [[0, s]]; let far = s, fd = 0; // the cheapest way over open water, keeping to the middle
      const push = e => { heap.push(e); let i = heap.length - 1; while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } }, pop = () => { const r = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; for (let i = 0; ;) { let c = i * 2 + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[i][0] <= heap[c][0]) break; [heap[c], heap[i]] = [heap[i], heap[c]]; i = c; } } return r; };
      while (heap.length && C.size < 2600) { const [c, k] = pop(); if (c > C.get(k)) continue; const x = k % W, y = k / W | 0, d = Math.hypot(x - s % W, y - (s / W | 0)); if (d > fd && d < 26) { fd = d; far = k; } for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, 1], [1, -1], [-1, -1]]) { const u = x + a, w = y + b, j = w * W + u; if (u < 1 || w < 1 || u >= W - 1 || w >= H - 1 || used[j] || !free(j)) continue; const e = c + Math.hypot(a, b) * (1 + 9 / (D[j] * D[j])); if (e < (C.get(j) ?? 1e9)) { C.set(j, e); F.set(j, k); push([e, j]); } } }
      if (fd < 8) continue; const mid = []; for (let k = far; k !== undefined; k = F.get(k)) mid.push([k % W + 0.5, (k / W | 0) + 0.5, D[k]]); const line = mid.filter((_, i) => i % 3 === 0 || i === mid.length - 1); if (line.length < 4) continue;
      const side = s2 => line.map((p, i) => { const a = line[Math.max(0, i - 1)], b = line[Math.min(line.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, o = clamp(p[2] * 0.30, 0.42, 1.3) * s2 * (i === 0 || i === line.length - 1 ? 0.6 : 1); for (const f of [1, 0.65, 0.35]) { const x = p[0] - (b[1] - a[1]) / l * o * f, z = p[1] + (b[0] - a[0]) / l * o * f; if (wide(x, z)) return [x, z]; } return [p[0], p[1]]; });
      out.push(track(round([...side(1), ...side(-1).reverse()]))); for (const p of mid) for (let b = -3; b <= 3; b++) for (let a = -3; a <= 3; a++) { const x = (p[0] | 0) + a, y = (p[1] | 0) + b; if (x >= 0 && y >= 0 && x < W && y < H) used[y * W + x] = 1; }
    } return out;
  }
  // ---------- by land: a long loop over open ground inside one territory ----------
  function trails(want, busy, long) {
    const R = rng(9203), best = {}, roomy = P.map((p, i) => i).filter(i => V.info[i].n > 260);
    for (const short of [1, 0.7, 0.5]) { if (Object.keys(best).length >= want) break; /* crowded ground gets shorter loops */ for (let t = 0; t < 5200 && roomy.length; t++) { const i = roomy[R() * roomy.length | 0], I = V.info[i], k = I.cells[R() * I.cells.length | 0], cx = k % W + 0.5, cz = (k / W | 0) + 0.5, a = long * short * (0.5 + R() * 0.9), b = a * (0.30 + R() * 0.25), w = R() * TAU, s = R() * TAU, len = a * 4.2; if (best[i] && best[i].len >= len) continue;
      const pts = []; let ok = true; for (let j = 0; j < 36 && ok; j++) { const u = j / 36 * TAU, x = Math.cos(u) * a, z = Math.sin(u) * b + Math.sin(u * 2 + s) * b * 0.25, X = cx + x * Math.cos(w) - z * Math.sin(w), Z = cz + x * Math.sin(w) + z * Math.cos(w); for (const [m, n] of [[0, 0], [0.9, 0], [-0.9, 0], [0, 0.9], [0, -0.9]]) if (cell(X + m, Z + n) !== i + 1) ok = false; if (ok && busy(X, Z)) ok = false; pts.push([X, Z]); }
      for (let j = 0; j < 36 && ok; j++) { const [x, z] = pts[j], [u, v] = pts[(j + 1) % 36], n = Math.ceil(Math.hypot(u - x, v - z) * 3); for (let s = 0; s < n && ok; s++) for (const [m, w] of [[0, 0], [0.45, 0], [-0.45, 0], [0, 0.45], [0, -0.45]]) if (busy(mix(x, u, s / n) + m, mix(z, v, s / n) + w)) ok = false; } // nothing thin between the points either
      if (ok) best[i] = { i, len, pts }; } }
    return Object.values(best).sort((a, b) => b.len - a.len).slice(0, want).map(o => ({ i: o.i, road: track(round(o.pts, 1)) }));
  }

  // ---------- the boats and beasts themselves ----------
  function clay() { const p = [], n = [], c = [], o = { add(g, x, y, z, col, f = 1) { g = g.index ? g.toNonIndexed() : g; g.computeVertexNormals(); const P = g.attributes.position, N = g.attributes.normal, k = lin(col); for (let i = 0; i < P.count; i++) { const q = 0.92 + 0.16 * (Math.sin(P.getX(i) * 91 + P.getZ(i) * 57 + P.getY(i) * 33) * 0.5 + 0.5); p.push(P.getX(i) + x, P.getY(i) + y, P.getZ(i) + z); n.push(N.getX(i), N.getY(i), N.getZ(i)); c.push(k.r * f * q, k.g * f * q, k.b * f * q); } return o; },
    done() { const g = new T.BufferGeometry(); for (const [k, a] of [['position', p], ['normal', n], ['color', c]]) g.setAttribute(k, new T.Float32BufferAttribute(a, 3)); return g; } }; return o; }
  const MAKE = {
    quffa() { // the round boat of the Tigris and Euphrates: a basket of reed rope sealed with pitch, two men at the paddles, sacks of grain
      const c = clay(), prof = [[0.02, 0.0], [0.20, 0.01], [0.33, 0.07], [0.385, 0.16], [0.37, 0.235], [0.345, 0.25], [0.33, 0.235], [0.34, 0.16], [0.29, 0.085], [0.17, 0.05], [0.0, 0.045]].map(q => new T.Vector2(...q));
      const hull = new T.LatheGeometry(prof, 22); c.add(hull, 0, -0.05, 0, '#4a3524'); c.add(new T.TorusGeometry(0.358, 0.020, 6, 24).rotateX(Math.PI / 2), 0, 0.192, 0, '#8a6a42'); for (let k = 0; k < 11; k++) { const a = k / 11 * TAU; c.add(new T.BoxGeometry(0.018, 0.13, 0.03).rotateZ(-0.35).rotateY(-a), Math.cos(a) * 0.372, 0.11, Math.sin(a) * 0.372, '#6b4e30'); }
      const man = (a, robe, wrap) => { const x = Math.cos(a) * 0.20, z = Math.sin(a) * 0.20; c.add(new T.CylinderGeometry(0.030, 0.062, 0.20, 8), x, 0.11, z, robe); c.add(new T.SphereGeometry(0.046, 8, 6).scale(1, 0.8, 0.8), x, 0.205, z, robe); c.add(new T.SphereGeometry(0.030, 8, 6), x, 0.265, z, '#8a5a3c'); c.add(new T.SphereGeometry(0.034, 8, 5, 0, TAU, 0, 1.7), x, 0.272, z, wrap);
        const px = Math.cos(a) * 0.40, pz = Math.sin(a) * 0.40; c.add(new T.CylinderGeometry(0.008, 0.008, 0.42, 5).rotateZ(0.42).rotateY(-a), (x + px) / 2 + 0.03 * Math.cos(a), 0.14, (z + pz) / 2 + 0.03 * Math.sin(a), '#9a7a4e'); c.add(new T.SphereGeometry(0.045, 7, 5).scale(0.35, 1.3, 1), px + 0.06 * Math.cos(a), -0.03, pz + 0.06 * Math.sin(a), '#9a7a4e'); };
      man(1.5, '#d8c8a8', '#f0e8d8'); man(-1.7, '#7a4a34', '#c8b48a'); for (const [x, z, s, r] of [[0.02, 0.02, 0.085, 0.3], [0.13, -0.04, 0.07, 1.1], [-0.11, 0.03, 0.075, 2.0], [0.01, -0.12, 0.066, 0.8]]) c.add(new T.SphereGeometry(s, 8, 6).scale(1.15, 0.8, 0.85).rotateY(r), x, 0.055, z, r > 1 ? '#c9b083' : '#b59a68');
      return c.done(); },
  };
  const PAINT = () => new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.86, metalness: 0, envMapIntensity: 1.15 });
  const stock = {}; // the small painted animals made for the Saudi map serve every map
  function beast(name) { return stock[name] || (stock[name] = (async () => {
    const r = await fetch(new URL(`saudi/models/sau-${name}.glb`, HERE)); if (!r.ok) throw new Error(r.status); const buf = await r.arrayBuffer(), jl = new DataView(buf).getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), at = i => 28 + jl + (j.bufferViews[i].byteOffset || 0);
    const n = j.accessors[0].count, s = j.nodes[0].scale, p16 = new Int16Array(buf, at(0), n * 4), n8 = new Int8Array(buf, at(1), n * 4), p = new Float32Array(n * 3), m = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let c = 0; c < 3; c++) { p[i * 3 + c] = p16[i * 4 + c] / 32767 * s[c]; m[i * 3 + c] = n8[i * 4 + c] / 127; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(m, 3)); g.setAttribute('uv', new T.BufferAttribute(new Uint16Array(buf, at(2), n * 2), 2, true)); g.setIndex(new T.BufferAttribute(new Uint16Array(buf, at(3), j.accessors[3].count), 1)); g.computeBoundingBox(); g.computeBoundingSphere();
    const t = new T.Texture(); t.flipY = false; t.encoding = T.sRGBEncoding; t.anisotropy = 4; t.image = await createImageBitmap(new Blob([new Uint8Array(buf, at(4), j.bufferViews[4].byteLength)], { type: j.images[0].mimeType || 'image/webp' })); t.needsUpdate = true; return { g, t };
  })()); }
  // legs that swing from the hip, by bending the lower part of a model that was made standing still
  function gait(mat, h, stride) { mat.onBeforeCompile = sh => { sh.uniforms.uT = U.uT; sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      { float leg = 1.0 - smoothstep(0.0, ${(h * 0.52).toFixed(3)}, position.y), ph = uT * ${stride.toFixed(2)} + instanceMatrix[3].y * 91.0 + float(gl_InstanceID) * 1.9, d = step(0.0, position.x) * 3.1416 * 0.55 + step(0.0, position.z) * 3.1416;
        transformed.x += leg * 0.10 * sin(ph + d); transformed.y += leg * 0.035 * max(0.0, cos(ph + d)) + 0.008 * sin(ph * 2.0); }`); }; mat.customProgramCacheKey = () => 'alive-gait' + h + stride; return mat; }
  // soft shade under whatever moves: the board's own shadows are only drawn again when the board changes
  function shade(n) { const m = new T.InstancedMesh(new T.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new T.ShaderMaterial({ transparent: true, depthWrite: false, vertexShader: 'varying vec2 vQ; void main(){ vQ = position.xz * 2.0; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.0); }', fragmentShader: 'varying vec2 vQ; void main(){ float r = length(vQ); gl_FragColor = vec4(0.03, 0.02, 0.03, 0.50 * smoothstep(1.0, 0.25, r)); }' }), n); m.renderOrder = 3; return quiet(m); }
  // the wash behind a boat: two lines of ripple opening out from the stern
  function wash(n) { const m = new T.InstancedMesh(new T.PlaneGeometry(1, 1).rotateX(-Math.PI / 2).translate(-0.5, 0, 0), new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: U, vertexShader: 'varying vec2 vQ; varying float vS; void main(){ vQ = vec2(-position.x, position.z * 2.0); vS = instanceMatrix[3].x + instanceMatrix[3].z; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D uNoise; uniform float uT; uniform vec3 uWarm; varying vec2 vQ; varying float vS; void main(){ float t = vQ.x, y = abs(vQ.y), arm = 0.22 + 0.62 * t, n = texture2D(uNoise, vec2(t * 0.5 - uT * 0.08, vQ.y * 0.12)).b;
      float v = smoothstep(0.17, 0.0, abs(y - arm)) , in1 = smoothstep(arm, arm * 0.4, y) * (0.5 + 0.5 * sin(t * 34.0 - uT * 4.0)) * 0.30, a = (v * (0.55 + 0.8 * (n - 0.4)) + in1) * pow(1.0 - t, 1.4) * smoothstep(0.0, 0.10, t); gl_FragColor = vec4(vec3(0.80, 0.88, 0.90) * uWarm, clamp(a, 0.0, 1.0) * 0.55);\n${OUT}}` }), n); m.renderOrder = 3; return quiet(m); }

  // ---------- setting it all out, once for each board ----------
  let V = null, seen = null, life = null, movers = [], bits = [], lamps = null, seaMesh = null;
  function shifts(root) { // how far each piece really stands from where it was laid: maps/footing.js steps some in from an edge
    const laid = new Set(), homes = {}, at = {}, m = new T.Matrix4(), by = new Map(); for (const t of V.tiles) for (const o of t.inst || []) if (o.mesh) laid.add(o.mesh); root.traverse(o => { if (o.isInstancedMesh && o.userData.key && !laid.has(o)) homes[o.userData.key] = o; });
    const read = (o, mesh, j) => { if (!mesh || j >= mesh.count) return; mesh.getMatrixAt(j, m); const x = m.elements[12] - o.x, z = m.elements[14] - o.z; if (Math.hypot(x, z) < 3) by.set(o, [x, z]); };
    for (const t of V.tiles) { for (const o of t.inst || []) read(o, o.mesh, o.j); for (const o of t.homes || []) { const j = at[o.key] = (at[o.key] ?? -1) + 1; read(o, homes[o.key], j); } } return o => by.get(o) || [0, 0];
  }
  function summit(i, o) { // where a mountain's highest point really is, once it has been stretched and turned
    const g = o.mesh && o.mesh.geometry, A = g && g.attributes.position, k = o.k, m = { i, x: o.x, z: o.z, top: o.y + (o.sy || k), k }; if (!A) return m; let t = g.userData.tip; if (!t) { let b = 0; for (let j = 1; j < A.count; j++) if (A.getY(j) > A.getY(b)) b = j; t = g.userData.tip = [A.getX(b), A.getY(b), A.getZ(b)]; }
    const x = t[0] * k, z = t[2] * (o.sz || k), c = Math.cos(o.ry), s = Math.sin(o.ry); m.x += x * c + z * s; m.z += -x * s + z * c; m.top = o.y + t[1] * (o.sy || k); return m;
  }
  const place = n => P.findIndex(p => p.n === n);
  function anchor(f, peaks) { // a named place, or the tallest mountains
    if (f.at === 'peak') { const m = peaks[0]; return m ? [m.x, m.top * 0.6, m.z] : null; } const i = place(f.at); if (i < 0) { console.warn('Map alive: no place called', f.at); return null; } return [P[i].lx + 0.5, V.tiles[i].top, P[i].ly + 0.5];
  }
  function dress(id) {
    const root = V.tiles[0].mesh.parent, cfg = LIFE[id], q = V.q.deco >= 1 ? 1 : 0.65, R = rng(id.charCodeAt(0) * 331 + id.charCodeAt(1)); life = new T.Group(); life.userData.alive = true; movers = []; bits = [life]; lamps = null; seaMesh = null;
    root.traverse(o => { if (o.material && o.material.uniforms && o.material.uniforms.uDist) seaMesh = o; }); if (!cfg) return;
    const busy = standing(root), houses = [], peaks = [], shift = shifts(root); V.tiles.forEach((t, i) => { for (const o of [...t.inst || [], ...t.homes || []]) { if (/house|village|town|farm|tent/.test(o.key)) houses.push({ i, x: o.x + shift(o)[0], y: o.y, z: o.z + shift(o)[1], big: /village|town/.test(o.key) }); else if (/^mt-(alp|rock)|jebel/.test(o.key)) { const p = summit(i, o); p.x += shift(o)[0]; p.z += shift(o)[1]; peaks.push(p); } } }); peaks.sort((a, b) => b.top - a.top);
    if (!houses.length) V.tiles.forEach((t, i) => houses.push({ i, x: P[i].lx + 0.5 + (i % 2 ? 1.3 : -1.3), y: t.top, z: P[i].ly - 0.6 })); // a map that builds its own houses still has a hearth in every town
    // smoke: one hearth or two for a territory, away from the middle of its town, where the number stands
    const rib = [], per = {}, white = lin('#eef3fb'); { const [n, tall, thick] = cfg.smoke, pool = houses.map(h => [R(), h]).sort((a, b) => a[0] - b[0]).map(h => h[1]); let k = 0; for (const h of pool) { if (k >= n * q) break; if ((per[h.i] || 0) >= 2 || rib.some(o => Math.hypot(o.at[0] - h.x, o.at[2] - h.z) < 3)) continue; per[h.i] = (per[h.i] || 0) + 1; k++; rib.push({ at: [h.x, h.y + (h.big ? 0.42 : 0.30), h.z, R()], form: [tall * (0.75 + R() * 0.6), 0.62 + R() * 0.28, 0.8 + R() * 0.5, 1.0 * thick], kind: 0, tint: [1, 1, 1] }); } }
    if (cfg.blow) { const on = []; for (const p of peaks) { if (on.length >= cfg.blow * q) break; if (on.some(o => Math.hypot(o.x - p.x, o.z - p.z) < 5)) continue; on.push(p); rib.push({ at: [p.x, p.top * 0.965, p.z, R()], form: [3.8 + p.k * 0.7, 0.78 + p.k * 0.14, 1.0, 1.05], kind: 1, tint: [white.r, white.g, white.b] }); } }
    if (cfg.devils) { const dust = lin(MAPLIGHT.LOOKS[id].wind[0]), on = P.map((p, i) => i).filter(i => cfg.devils[1].test(P[i].n)); for (let k = 0; k < cfg.devils[0] && on.length; k++) { const I = V.info[on[k % on.length]]; let c = null; for (let t = 0; t < 60 && !c; t++) { const j = I.cells[R() * I.cells.length | 0], x = j % W + 0.5, z = (j / W | 0) + 0.5; if (!busy(x, z) && Math.hypot(x - I.ax, z - I.ay) > 5) c = [x, z]; } if (c) rib.push({ at: [c[0], V.tiles[on[k % on.length]].top + 0.02, c[1], R()], form: [2.6 + R(), 0.62, 1, 0.55], kind: 2, tint: [dust.r, dust.g, dust.b] }); } }
    if (rib.length) life.add(ribbons(rib, cfg.smoke[3], cfg.smoke[4]));
    const fl = []; for (const f of cfg.birds) { const a = anchor(f, peaks); if (!a) continue; const o = { ...f, n: Math.max(3, Math.round(f.n * (f.way === 'swarm' ? q : 1))), x: a[0], y: a[1] + f.up, z: a[2] }; if (f.to) { const b = anchor({ at: f.to }, peaks); if (!b) continue; o.a = Math.atan2(b[2] - a[2], b[0] - a[0]); o.r = Math.hypot(b[0] - a[0], b[2] - a[2]); if (f.off) { o.x += f.off[0]; o.z += f.off[1]; } } fl.push(o); } if (fl.length) life.add(flock(fl));
    if (cfg.boats) { const [what, n] = cfg.boats, own = `${id}-m-${what}`, sail = !MAKE[what] && what !== 'mashuf', /* a ship made for this map, with its own picture */ g = sail ? MODELS3D.geo[own] : what === 'mashuf' ? typeof AHWAR !== 'undefined' && AHWAR.get('mashuf') : MAKE[what](), ways = g ? waterways(Math.round(n * q), busy, sail ? 1.5 : what === 'mashuf' ? 0.8 : 0.55) : []; if (ways.length) { const m = new T.InstancedMesh(sail || what === 'mashuf' ? g.clone() : g, sail ? new T.MeshStandardMaterial({ map: MODELS3D.pic[own], roughness: 0.8, envMapIntensity: 1.2 }) : PAINT(), ways.length), w = wash(ways.length), size = sail ? 1.9 : what === 'mashuf' ? 1.5 : 1.55; quiet(m); m.receiveShadow = true; life.add(w, m); movers.push({ m, w, ways, size, y: () => (seaMesh ? seaMesh.position.y : 0), kind: what }); } }
    if (cfg.walk) { const [what, herds, n, big = 1] = cfg.walk, roads = trails(herds, busy, what === 'goat' ? 4.5 : 8.5), mine = V.tiles; if (roads.length) beast(what).then(({ g, t }) => { if (seen !== mine) return; for (const { i, road } of roads) { const m = new T.InstancedMesh(g.clone(), gait(new T.MeshStandardMaterial({ map: t.clone(), roughness: 0.84, metalness: 0, envMapIntensity: 1.25 }), what === 'goat' ? 0.88 : 0.92, what === 'goat' ? 7.5 : 4.2), n), s = shade(n); m.material.map.needsUpdate = true; quiet(m); m.receiveShadow = true; const G2 = new T.Group(); G2.add(s, m); G2.userData.alive = true; mine[i].mesh.add(G2); bits.push(G2); movers.push({ m, s, road, top: mine[i].top + 0.012, kind: what, big }); } }).catch(e => console.warn('Map alive:', what, e.message)); }
    if (cfg.fires) { const list = [], pool = houses.map(h => [R(), h]).sort((a, b) => a[0] - b[0]); for (const [, h] of pool.slice(0, Math.round(cfg.fires * q))) list.push([h.x + 0.1, h.y + 0.20, h.z + 0.22, 0.42 + R() * 0.25]); if (list.length) { lamps = MAPLIGHT.lamps(list); const was = lamps.onBeforeRender; lamps.onBeforeRender = (...a) => { was(...a); lamps.material.uniforms.uOn.value *= clamp((U.uDusk.value - 0.35) / 0.55, 0, 1); }; life.add(lamps); } }
    root.add(life); root.traverse(o => { if (o.userData.p === undefined && o.parent && o.parent.userData.alive) o.userData.p = -1; });
  }
  const M4 = new T.Matrix4(), E = new T.Euler(), Q = new T.Quaternion(), PV = new T.Vector3(), SV = new T.Vector3(), set = (m, i, x, y, z, ry, s, rx = 0, rz = 0, sx = s, sz = s) => { E.set(rx, ry, rz, 'YXZ'); Q.setFromEuler(E); M4.compose(PV.set(x, y, z), Q, SV.set(sx, s, sz)); m.setMatrixAt(i, M4); };
  function move(t) {
    for (const o of movers) {
      if (o.ways) { const y = o.y(); o.ways.forEach((w, i) => { const v = 0.36 + (i % 3) * 0.05, s = t * v + i * 11.3, [x, z, a] = w.at(s, 0.8), bob = Math.sin(t * 1.3 + i * 2.1), round = o.kind === 'quffa', far = o.size > 1.6 ? o.size * 0.55 : 0.4; set(o.m, i, x, y + 0.045 + bob * 0.012, z, round ? a + Math.sin(t * 0.23 + i) * 0.9 : a, o.size, bob * 0.035, Math.cos(t * 1.1 + i) * 0.03); /* a round boat turns as it goes */ set(o.w, i, x - Math.cos(a) * (round ? 0.25 : far), y + 0.03, z + Math.sin(a) * (round ? 0.25 : far), a, 1, 0, 0, 2.3, 1.7); }); o.w.instanceMatrix.needsUpdate = true; }
      else { const goat = o.kind === 'goat', gap = (goat ? 0.27 : 0.62) * o.big, k = (goat ? 0.27 : 0.52) * o.big, n = o.m.count, L = LOOK3D.SUN_DIR, sa = Math.atan2(-L.z, L.x); for (let i = 0; i < n; i++) { const row = goat ? (i * 0.618 % 1 - 0.5) * 0.75 : Math.sin(i * 2.4) * 0.05, s = t * (goat ? 0.17 : 0.26) * o.big - i * gap + (goat ? Math.sin(t * 0.21 + i * 2.3) * 0.16 : 0), [x, z, a] = o.road.at(s, 0.5), X = x + Math.sin(a) * row, Z = z + Math.cos(a) * row, z2 = k * (0.9 + (i * 0.37 % 1) * 0.2); set(o.m, i, X, o.top, Z, a, z2); const l = 0.45 / Math.max(0.35, L.y); set(o.s, i, X - L.x * l * z2 * 0.7, o.top + 0.012, Z - L.z * l * z2 * 0.7, sa, 1, 0, 0, z2 * (0.7 + l), z2 * 0.62); } o.s.instanceMatrix.needsUpdate = true; }
      o.m.instanceMatrix.needsUpdate = true;
    }
  }

  // ---------- the day ----------
  const day = { k: -1, from: 0, to: 0, t0: 0, on: null, root: null, dir: new T.Vector3() }, c1 = new T.Color(), c2 = new T.Color(), blend = (out, a, b, k) => out.copy(c1.copy(lin(a)).lerp(c2.copy(lin(b)), k));
  const share = () => typeof S !== 'undefined' && S && S.maxRounds > 1 ? clamp((S.round - 1) / (S.maxRounds - 1), 0, 1) : 0;
  let forced = null; // for pictures and tests
  function sky(scene, renderer, id, now) {
    const L = MAPLIGHT.LOOKS[id], D = DAY[id], want = forced === null ? share() : forced; if (!D) return;
    if (day.on !== id || day.k < 0 || still() || forced !== null) { day.k = day.from = day.to = want; day.on = id; } // a map opens at its own hour; with reduced motion the light steps instead of sliding
    if (want !== day.to) { day.from = day.k; day.to = want; day.t0 = now; } if (day.k !== day.to) day.k = mix(day.from, day.to, ease(clamp((now - day.t0) / 7000, 0, 1)));
    const k = day.k; U.uDusk.value = Math.max(k, LIFE[MAPD.id]?.lit || 0); let sun = null; for (const l of scene.children) if (l.isDirectionalLight && l.castShadow) sun = l; if (!sun) return;
    PV.set(...L.sun).normalize(); SV.set(...D.sun).normalize(); PV.lerp(SV, k).normalize();
    // the sun itself moves in small steps, because every step means drawing all the shadows again
    if (day.root !== seen || day.dir.angleTo(PV) > 0.007 || (day.k === day.to && !day.dir.equals(PV)) || !LOOK3D.SUN_DIR.equals(day.dir)) { day.root = seen; day.dir.copy(PV); LOOK3D.SUN_DIR.copy(PV); const r = sun.position.distanceTo(sun.target.position); sun.position.copy(sun.target.position).addScaledVector(PV, r); if (seaMesh) seaMesh.material.uniforms.uSun.value.copy(PV); renderer.shadowMap.needsUpdate = true; }
    blend(sun.color, L.sunCol, D.sunCol, k); sun.intensity = mix(L.sunK, D.sunK, k); U.uWarm.value.copy(sun.color).lerp(c1.setRGB(1, 1, 1), 0.45); { const m = Math.max(U.uWarm.value.r, U.uWarm.value.g, U.uWarm.value.b); U.uWarm.value.multiplyScalar(1 / m); }
    blend(A.uHazeA.value, L.haze[0], D.haze[0], k); blend(A.uHazeB.value, L.haze[1], D.haze[1], k); blend(A.uMistC.value, L.mist[0], D.mist[0], k); A.uAir.value.set(mix(L.haze[2], D.haze[2], k), mix(L.mist[1], D.mist[1], k) * (1 + 0.14 * Math.sin(U.uT.value * 0.07)));
    A.uShadeT.value.set(...L.shade.map((v, i) => mix(v, D.shade[i], k))); A.uGlowT.value.set(...L.glow.map((v, i) => mix(v, D.glow[i], k)));
    if (seaMesh && seaMesh.material.uniforms.uHor) blend(seaMesh.material.uniforms.uHor.value, L.shine[1], D.hor, k); const st = MAPLIGHT.stream(); if (st) blend(st.uniforms.uHor.value, L.shine[1], D.hor, k);
    return mix(1, D.dim, k);
  }

  // ---------- each picture: the lens is where the board is about to be drawn ----------
  const lens = LOOK3D.lens;
  LOOK3D.lens = renderer => { const L0 = lens(renderer); if (!L0) return L0; const render = L0.render;
    L0.render = (scene, camera, o) => {
      const id = here(); if (id) try {
        const calm = still(), t = calm ? 100 : FX.uTime.value; if (calm) FX.uTime.value = 100; U.uT.value = t; A.uTm.value = t * 1.9; V = window.__v3 && window.__v3();
        if (V && V.tiles.length && V3.built === id) { if (seen !== V.tiles) { seen = V.tiles; dress(id); } const dim = sky(scene, renderer, id, performance.now()); if (dim) o = { ...o, exposure: o.exposure * dim }; const show = !calm && !o.flat; for (const b of bits) b.visible = b === life ? !o.flat : show; if (life) for (const c of life.children) c.visible = show || c === lamps; if (show) move(t); }
      } catch (e) { if (!L0.sad) { L0.sad = true; console.warn('Map alive', e); } }
      render(scene, camera, o);
    }; return L0; };
  return { DAY, LIFE, hour: k => { forced = k; } };
})();
