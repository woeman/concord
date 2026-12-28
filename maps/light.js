// The light on every Concord map: a low sun, haze and mist, living water, painted ground and feathered trees, in colours of
// each map's own. One file for all six. A plain script for Vassalia's page. It goes straight after js/look3d.js: the game
// makes its lens as js/ui.js loads, so anything later is too late. It changes how the board is drawn and nothing else: no rule, no place, no piece. docs/LIGHT.md explains it.
//
// It works by adding to the game's own shaders as they are made (js/world3d.js, js/boardfx.js, js/look3d.js). Each addition
// first looks for the line it hangs on. If Vassalia changes that line, the addition is left out and the board looks as before.
const MAPLIGHT = window.THREE && typeof LOOK3D !== 'undefined' && typeof BOARDFX !== 'undefined' && (() => {
  const T = THREE, lin = h => new T.Color(h).convertSRGBToLinear(), V = h => ({ value: lin(h) }), N = v => ({ value: v });

  // ---------- one palette for each map ----------
  // sun: direction (x, up, z), colour, strength. sky: top, horizon, ground, and how strongly it lights the shade.
  // haze: far colour, colour towards the sun, amount. mist: colour, amount, lying low on the water.
  // shade, glow: what the grade does to dark and light parts. water: deep, shallow, edge, then foam and sky shine.
  // land: tint of low damp ground, tint of rises, how strong, how much relief. sat: how much of the game's own green to keep. dull: the same for the trees. cloud: how thick the clouds round the board are. bank: top, foot. rim: the dark beyond the board.
  const LOOKS = {
    bab: { // late sun on a clay tablet, lapis water, and the night sky the Babylonians charted lying all round it
      sun: [-0.84, 0.40, 0.18], sunCol: '#ffd3a2', sunK: 4.5, sky: ['#3f69c4', '#c3bcc0', '#5d4a3a'], skyK: 0.92,
      haze: ['#a3a3b4', '#f4c390', 0.27], mist: ['#cfc8cc', 0.18], shade: [0.88, 0.94, 1.18], glow: [1.05, 1.0, 0.91],
      water: ['#04123a', '#0b3479', '#2f8a8c'], foam: 0.26, shine: ['#1f4a9a', '#d9d2b4', 0.55],
      land: [[0.56, 0.71, 0.49], [1.12, 1.00, 0.76], 0.90, 0.60], sat: 1.0, bank: ['#8a6640', '#2c1c10'], leaf: '#d8c06a', wind: ['#f0d9a2', '#e2bd76', '#cfa25c'],
      rim: { at: [78.5, 78.5], from: 63, to: 112, col: '#0b1533', k: 0.92 }, stars: 104, trees: ['palm', 'broad', 'oak', 'scrub'],
    },
    ahw: { // the marshes just after dawn: the sun low behind the reeds, silver water, mist lying in the channels
      sun: [0.60, 0.46, -0.46], sunCol: '#ffe3b8', sunK: 3.7, sky: ['#7fa3b8', '#d5d8cc', '#4c5240'], skyK: 1.0,
      haze: ['#b9c8c4', '#f2e3bd', 0.42], mist: ['#e4ebe4', 0.46], shade: [0.88, 1.00, 1.10], glow: [1.03, 1.01, 0.92],
      water: ['#1d3f42', '#47706c', '#8aa58c'], foam: 0.30, shine: ['#7f9fae', '#eef0df', 0.95],
      land: [[0.52, 0.74, 0.58], [1.06, 1.04, 0.80], 0.75, 0.55], cloud: 0.4, sat: 0.92, bank: ['#6f6040', '#231f14'], leaf: '#d3d27a', wind: ['#dfe3c0', '#c3cc98', '#e9e2c0'], trees: ['broad', 'oak'],
    },
    tig: { // the headwaters on a clear cold morning: slate, snow with blue shadows, meltwater
      sun: [-0.84, 0.50, -0.06], sunCol: '#fff0de', sunK: 2.5, sky: ['#3f74c0', '#c4d6e6', '#4a4f55'], skyK: 0.72,
      haze: ['#9db6cf', '#dbe3e6', 0.38], mist: ['#dfe9f0', 0.05], shade: [0.80, 0.95, 1.28], glow: [1.02, 1.00, 0.98],
      water: ['#04202f', '#0f5a72', '#7cc4c6'], foam: 0.55, shine: ['#2f6ca8', '#a9c9d6', 0.34],
      land: [[0.56, 0.68, 0.56], [1.02, 1.00, 0.94], 0.80, 0.70], sat: 0.80, bank: ['#6e6c68', '#22252a'], leaf: '#9fa878', dull: 0.3, wind: ['#e8eef2', '#cfdbe2', '#b9c49a'], trees: ['broad', 'oak', 'poplar', 'cypress', 'scrub'],
    },
    phe: { // Phoenicia late in the afternoon: a clear gold sun off the sea, white stone, violet shade, water that goes from turquoise to indigo
      sun: [-0.74, 0.54, 0.30], sunCol: '#ffe6c0', sunK: 2.9, sky: ['#4f6fc8', '#dcc4c8', '#5a4a58'], skyK: 0.88,
      haze: ['#a99cc4', '#f6cda0', 0.28], mist: ['#e6d6e0', 0.06], shade: [0.90, 0.93, 1.20], glow: [1.03, 1.0, 0.94],
      water: ['#0a2154', '#137f9e', '#86e2cf'], foam: 0.46, shine: ['#2f6cae', '#e8cfc0', 0.36],
      land: [[0.72, 0.82, 0.70], [1.03, 1.03, 0.96], 0.62, 0.72], sat: 1.0, bank: ['#c4ab84', '#4a3040'], leaf: '#cfd07a', wind: ['#f4e2c0', '#d9b4d0', '#b6dcd8'], trees: ['palm', 'broad', 'oak', 'olive', 'poplar', 'cypress', 'scrub', 'conifer'],
    },
    hat: { // the high plateau with a storm coming over the passes: one cold bright break of sun, slate shadows, bleached grass
      sun: [-0.80, 0.46, 0.20], sunCol: '#ffeccd', sunK: 2.9, sky: ['#4a5f86', '#b9c2c8', '#4c4a4a'], skyK: 0.80,
      haze: ['#8495a8', '#e6d3a8', 0.36], mist: ['#cdd6dc', 0.06], shade: [0.84, 0.95, 1.20], glow: [1.03, 1.0, 0.93],
      water: ['#071c2a', '#1d4f63', '#83b8b8'], foam: 0.56, shine: ['#48698a', '#c9ccc0', 0.36],
      land: [[0.66, 0.74, 0.72], [1.02, 1.00, 0.92], 0.66, 0.85], cloud: 1.25, sat: 0.84, bank: ['#7a7a78', '#24282e'], leaf: '#b9b070', dull: 0.2, wind: ['#efe3bd', '#d3c79a', '#dfe6ea'], trees: ['broad', 'oak', 'olive', 'poplar', 'cypress', 'conifer', 'scrub'],
    },
    irn: { // Iran as the sun goes down: saffron land, violet in every shadow, turquoise like the tiles
      sun: [-0.78, 0.48, 0.12], sunCol: '#ffe4c2', sunK: 2.75, sky: ['#5a62b4', '#d9b8a8', '#5c4c58'], skyK: 0.85,
      haze: ['#b39bb4', '#f8bf86', 0.32], mist: ['#ecd0bc', 0.05], shade: [0.92, 0.93, 1.18], glow: [1.02, 1.0, 0.95],
      water: ['#04283f', '#0b7482', '#5fd0c0'], foam: 0.45, shine: ['#1f6f98', '#d9c0a0', 0.32],
      land: [[0.74, 0.82, 0.82], [1.00, 1.05, 1.00], 0.62, 0.65], sat: 1.0, bank: ['#a07048', '#38202a'], leaf: '#e0b860', wind: ['#f2d9a0', '#e8a96a', '#d9768a'], trees: ['palm', 'broad', 'oak', 'olive', 'poplar', 'cypress', 'scrub'],
    },
    sau: { // Arabia in the last hot light: red sandstone, gold sand, shadows the colour of wine, a clear green sea
      sun: [0.76, 0.50, 0.22], sunCol: '#ffe8cc', sunK: 2.75, sky: ['#4a78b8', '#e0c4a4', '#6a4a40'], skyK: 0.90,
      haze: ['#b9a3a6', '#f0d3a6', 0.30], mist: ['#f0d0a8', 0.05], shade: [0.92, 0.93, 1.16], glow: [1.02, 1.0, 0.95],
      water: ['#033540', '#0a7a80', '#74d6c0'], foam: 0.45, shine: ['#1f7f94', '#e2c79c', 0.30],
      land: [[0.80, 0.70, 0.68], [1.00, 1.04, 0.98], 0.70, 0.80], sat: 0.84, bank: ['#8c5238', '#351a16'], leaf: '#d8c05a', wind: ['#f0d29a', '#e0a868', '#c98452'], trees: ['palm', 'broad', 'oak', 'olive', 'scrub'],
    },
    irq: { // Iraq in the middle of the morning: wheat, date green and brown river water, plain and warm
      sun: [-0.76, 0.50, 0.24], sunCol: '#ffe9c4', sunK: 3.1, sky: ['#4f8cc8', '#dcd9c4', '#6a5a3e'], skyK: 0.72,
      haze: ['#a9b6be', '#efdcb0', 0.26], mist: ['#ebe4d0', 0.08], shade: [0.88, 0.95, 1.16], glow: [1.03, 1.0, 0.93],
      water: ['#0a3440', '#256a70', '#a5b890'], foam: 0.45, shine: ['#4f8fae', '#dcdcc0', 0.32],
      land: [[0.74, 0.70, 0.52], [1.02, 0.94, 0.78], 0.80, 0.75], sat: 1.12, bank: ['#94744a', '#33241a'], leaf: '#d6cc6c', wind: ['#e8cf9a', '#d9b77a', '#f1dfb8'], trees: ['palm', 'broad', 'oak', 'poplar', 'scrub'],
    },
  };
  // The finale (match 10) is played on Babylon by night, with the water coming up: moonlight, black lapis, silver on the river.
  if (window.CONCORD?.session_?.()?.n === 10) Object.assign(LOOKS.bab, {
    sun: [-0.62, 0.60, -0.34], sunCol: '#b4c8ff', sunK: 2.2, sky: ['#263c84', '#4e5a88', '#26242f'], skyK: 0.66,
    haze: ['#33426e', '#7f8fc0', 0.34], mist: ['#8fa0c8', 0.34], shade: [0.76, 0.88, 1.36], glow: [1.0, 1.02, 1.10],
    water: ['#020817', '#0a1f49', '#3f7f9a'], foam: 0.60, shine: ['#16306e', '#dfe8ff', 0.80], wind: ['#c4d0f0', '#93a6d6', '#dfe6fa'], leaf: '#7f98a0', sat: 0.55, land: [[0.44, 0.58, 0.62], [0.80, 0.84, 0.92], 0.90, 0.60], night: true,
  });
  // The player can choose a material for the whole table (look/places.js), and the sea leans towards it: the same light and dark,
  // less blue. sea: the colour it leans to, how far, and how much it is lifted towards that colour's own lightness.
  const steep = hex => {
    const sea = document.documentElement.dataset.look && window.CONCORD_WEAR?.(1).sea; if (!sea) return hex;
    const at = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), lum = c => c[0] * .3 + c[1] * .59 + c[2] * .11, c = at(hex), s = at(sea[0]), k = lum(c) / lum(s);
    return '#' + c.map((v, i) => { const x = v + (s[i] * k - v) * sea[1]; return Math.round(Math.max(0, Math.min(255, x + (s[i] - x) * (sea[2] || 0)))).toString(16).padStart(2, '0'); }).join('');
  };
  const now = () => typeof MAPD !== 'undefined' ? LOOKS[MAPD.id] : null;
  const swap = (s, from, to) => { if (!s.includes(from)) { console.warn('Map light: not found', from.slice(0, 60)); return s; } return s.replace(from, () => to); };
  const after = (mat, key, f) => { const was = mat.onBeforeCompile, old = mat.customProgramCacheKey; mat.onBeforeCompile = (sh, r) => { was.call(mat, sh, r); f(sh); }; mat.customProgramCacheKey = () => 'light-' + key + (old ? old.call(mat) : ''); mat.needsUpdate = true; return mat; };

  // ---------- the ground: drifts of damp and dry colour, and low relief for the sun to rake across ----------
  // What the ground is made of, seen from close by: grit, small stones and wind ripples where it is bare, blades and tufts where it is
  // green. One picture that repeats: how the surface tilts (red, green), how light the sand is (blue), how light the grass is (alpha).
  // From high up it averages out to nothing, so the view from there does not change.
  let fineT = null;
  function fine() {
    if (fineT) return fineT; const S = 512, R = rnd(8123), D = new Uint8Array(S * S * 4);
    const sheet = draw => { const cv = document.createElement('canvas'); cv.width = cv.height = S; const g = cv.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#808080'; g.fillRect(0, 0, S, S); draw(g); return g.getImageData(0, 0, S, S).data; };
    const wrap = (x, y, r, f) => { for (const a of [0, x < r ? S : x > S - r ? -S : null]) for (const b of [0, y < r ? S : y > S - r ? -S : null]) if (a !== null && b !== null) f(x + a, y + b); };
    const sand = sheet(g => {
      for (let i = 0; i < 260; i++) { const x = R() * S, y = R() * S, r = 14 + R() * 46, v = R() < 0.5 ? 255 : 0; wrap(x, y, r, (a, b) => { const q = g.createRadialGradient(a, b, 0, a, b, r); q.addColorStop(0, `rgba(${v},${v},${v},.10)`); q.addColorStop(1, `rgba(${v},${v},${v},0)`); g.fillStyle = q; g.fillRect(a - r, b - r, 2 * r, 2 * r); }); }
      g.lineCap = 'round'; for (let k = 0; k < 26; k++) for (const [dy, c] of [[0, 'rgba(255,255,255,.13)'], [6, 'rgba(0,0,0,.13)']]) { g.strokeStyle = c; g.lineWidth = 6; g.beginPath(); for (let x = -8; x <= S + 8; x += 8) { const a = x / S * Math.PI * 2, y = (k + 0.5) * S / 26 + dy + 9 * Math.sin(a * 2 + k * 0.5) + 5 * Math.sin(a * 5 + k * 1.3); g[x < 0 ? 'moveTo' : 'lineTo'](x, y); } g.stroke(); }
      for (let i = 0; i < 620; i++) { const x = R() * S, y = R() * S, r = 1.6 + R() * R() * 8, l = 95 + R() * 120, t = R() * 3; wrap(x, y, r * 2, (a, b) => { g.fillStyle = 'rgba(0,0,0,.34)'; g.beginPath(); g.ellipse(a + r * 0.35, b + r * 0.4, r * 1.1, r * 0.8, t, 0, 7); g.fill(); g.fillStyle = `rgb(${l},${l},${l})`; g.beginPath(); g.ellipse(a, b, r, r * 0.72, t, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,.35)'; g.beginPath(); g.ellipse(a - r * 0.25, b - r * 0.25, r * 0.5, r * 0.34, t, 0, 7); g.fill(); }); }
      for (let i = 0; i < 9000; i++) { g.fillStyle = R() < 0.5 ? 'rgba(255,255,255,.22)' : 'rgba(0,0,0,.22)'; g.fillRect(R() * S, R() * S, 1.5, 1.5); }
    });
    const grass = sheet(g => { g.lineCap = 'round'; for (let i = 0; i < 720; i++) { const x = R() * S, y = R() * S, n = 6 + R() * 8, q = 7 + R() * 9; wrap(x, y, 24, (a, b) => { g.fillStyle = 'rgba(0,0,0,.10)'; g.beginPath(); g.ellipse(a, b, q * 0.8, q * 0.5, 0, 0, 7); g.fill(); }); for (let k = 0; k < n; k++) { const t = -1.57 + (R() - 0.5) * 2.3, l = q * (0.6 + R() * 0.6), v = 60 + R() * 190 | 0, o = (R() - 0.5) * q * 0.7; wrap(x, y, 24, (a, b) => { g.strokeStyle = `rgba(${v},${v},${v},.62)`; g.lineWidth = 1.3 + R(); g.beginPath(); g.moveTo(a + o, b); g.quadraticCurveTo(a + o + Math.cos(t) * l * 0.4, b + Math.sin(t) * l * 0.7, a + o + Math.cos(t) * l, b + Math.sin(t) * l * 0.9); g.stroke(); }); } } });
    let ms = 0, mg = 0; for (let i = 0; i < S * S; i++) { ms += sand[i * 4]; mg += grass[i * 4]; } ms /= S * S; mg /= S * S; // both average to the middle, so nothing is lighter or darker for it
    const c = v => Math.max(0, Math.min(255, v)), H = (x, y) => { const i = ((y + S) % S * S + (x + S) % S) * 4; return sand[i] + grass[i] * 0.5; };
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const i = (y * S + x) * 4; D[i] = c(128 + (H(x + 1, y) - H(x - 1, y)) * 0.7); D[i + 1] = c(128 + (H(x, y + 1) - H(x, y - 1)) * 0.7); D[i + 2] = c(sand[i] - ms + 128); D[i + 3] = c(grass[i] - mg + 128); }
    fineT = new T.DataTexture(D, S, S, T.RGBAFormat); fineT.wrapS = fineT.wrapT = T.RepeatWrapping; fineT.magFilter = T.LinearFilter; fineT.minFilter = T.LinearMipmapLinearFilter; fineT.generateMipmaps = true; fineT.anisotropy = 4; fineT.needsUpdate = true; return fineT;
  }
  function ground(m, L) {
    if (m.userData.lit) return; m.userData.lit = true;
    after(m, 'land', sh => {
      Object.assign(sh.uniforms, { uLow: N(new T.Vector3(...L.land[0])), uHigh: N(new T.Vector3(...L.land[1])), uLandK: N(new T.Vector3(L.land[2], L.land[3], L.sat)), uFine: { value: fine() } });
      let s = 'uniform vec3 uLow, uHigh, uLandK; uniform sampler2D uFine;\n' + sh.fragmentShader;
      s = swap(s, '#include <color_fragment>', `#include <color_fragment>
        vec4 gA = texture2D(uNoise, vDetW.xz * 0.0135 + 0.13), gB = texture2D(uNoise, vDetW.xz * 0.047 + 0.31), gC = texture2D(uNoise, vDetW.xz * 0.20), gD = texture2D(uNoise, vDetW.xz * 0.83), gS = texture2D(uNoise, vec2(vDetW.x * 0.10 + vDetW.z * 0.06, vDetW.z * 0.62 - vDetW.x * 0.37)); // read once, used for the colour here and the relief below
        { float a = gA.b, b = gB.b, c = gC.b;
          float h = smoothstep(0.30, 0.68, a * 0.50 + b * 0.34 + c * 0.16);
          float l = dot(diffuseColor.rgb, vec3(0.3, 0.59, 0.11));
          vec3 wash = mix(vec3(l), diffuseColor.rgb, uLandK.z) * mix(uLow, uHigh, h);              // washes of colour, as if laid on wet paper
          wash *= 1.0 - 0.20 * smoothstep(0.050, 0.0, abs(b - 0.52)) * (0.4 + 0.6 * c);   // a darker line where one wash dried against the next
          wash *= 0.90 + 0.42 * (gS.b - 0.28) * (0.5 + gA.b);                               // long dry brush strokes
          diffuseColor.rgb = mix(diffuseColor.rgb, wash, uLandK.x * uDetK); }
        vec4 fA = texture2D(uFine, vDetW.xz * 0.19), fB = texture2D(uFine, mat2(0.8, -0.6, 0.6, 0.8) * vDetW.xz * 0.53 + 0.3);
        float green = smoothstep(0.84, 1.02, diffuseColor.g / max(diffuseColor.r, 0.001)), part = 0.35 + 0.9 * gC.b;   // stones lie thick in one place and thin in the next
        { vec2 f = vec2(mix(fA.b, fA.a, green), mix(fB.b, fB.a, green)) - 0.502; diffuseColor.rgb *= 1.0 + (f.x * 1.45 * part + f.y * 1.15) * uDetK; }`);
      const grit = s.match(/\{ float e = 1\.0 \/ 256\.0;[^}]*\* dk\); \}/); if (grit) s = s.replace(grit[0], ''); // the game's own grit takes four more looks at a texture; one does here
      s = swap(s, '#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { vec2 r = (gD.rg - 0.502) * 0.34 + (gA.rg - 0.502) * 0.42 + (gB.rg - 0.502) * 0.62 + (gC.rg - 0.502) * 0.42 - (fA.rg - 0.502) * 1.2 * part - (fB.rg - 0.502) * 0.85;
          normal = normalize(normal - (viewMatrix * vec4(r.x, 0.0, r.y, 0.0)).xyz * uLandK.y * uDetK); }`);
      sh.fragmentShader = s;
    });
  }
  // the game cuts its banks in flat panels: share the light between neighbours, so they turn like worn earth
  function round(g) {
    const P = g.attributes.position, N = g.attributes.normal, I = g.index, G = g.groups.find(q => q.materialIndex === 1); if (!P || !N || !G || g.userData.round) return; g.userData.round = true;
    const sum = new Map(), key = i => Math.round(P.getX(i) * 50) + ',' + Math.round(P.getY(i) * 50) + ',' + Math.round(P.getZ(i) * 50), at = j => I ? I.getX(j) : j, seen = new Set(), all = [];
    for (let j = G.start; j < Math.min(G.start + G.count, I ? I.count : P.count); j++) { const i = at(j); if (seen.has(i)) continue; seen.add(i); all.push(i); const k = key(i), v = sum.get(k) || [0, 0, 0]; v[0] += N.getX(i); v[1] += N.getY(i); v[2] += N.getZ(i); sum.set(k, v); }
    for (const i of all) { const v = sum.get(key(i)), l = Math.hypot(...v); if (l > 0.01 && (v[0] * N.getX(i) + v[1] * N.getY(i) + v[2] * N.getZ(i)) / l > 0.35) N.setXYZ(i, v[0] / l, v[1] / l, v[2] / l); }
    N.needsUpdate = true;
  }
  // the owner's colour along a border: a fine inlaid line and a stain in the soil. Land nobody owns has only a trace of one
  function border(m) {
    if (m.userData.lit) return; m.userData.lit = true;
    after(m, 'edge', sh => { sh.fragmentShader = sh.fragmentShader.replace(/float q = 1\.0 - vEdge;[^\n]*/, `float q = 1.0 - vEdge, hi = max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b)), own = smoothstep(0.42, 0.60, (hi - min(diffuseColor.r, min(diffuseColor.g, diffuseColor.b))) / max(hi, 0.001)), ln = smoothstep(0.905, 0.925, q);
          diffuseColor.a *= mix(q * q * q * 0.40, 0.92, ln) * mix(0.20, 1.0, own); diffuseColor.rgb *= mix(0.55, 0.92, ln);`); });
  }
  // the leaves painted on ready-made models are the green of a toy: bring them down to the green of these trees
  function tone(m) {
    if (m.userData.lit) return; m.userData.lit = true;
    after(m, 'tone', sh => { sh.fragmentShader = swap(sh.fragmentShader, '#include <color_fragment>', `#include <color_fragment>
        { vec3 c = diffuseColor.rgb; float k = smoothstep(1.05, 1.35, c.g / max(c.r, 0.001)) * smoothstep(1.5, 2.2, c.g / max(c.b, 0.001)); diffuseColor.rgb = mix(c, vec3(c.g * 0.50, c.g * 0.58, c.g * 0.22), k); }`); });
  }
  // the river banks: beds of silt laid down one on another, dark and wet at the foot
  function bank(m, L) {
    if (m.userData.lit) return; m.userData.lit = true;
    after(m, 'bank', sh => {
      Object.assign(sh.uniforms, { uTopC: V(L.bank[0]), uFoot: V(L.bank[1]), uNoise: BOARDFX.U.uNoise });
      sh.vertexShader = 'varying vec3 vBk;\n' + swap(sh.vertexShader, '#include <begin_vertex>', '#include <begin_vertex>\n vBk = (modelMatrix * vec4(transformed, 1.0)).xyz;');
      let s = 'uniform vec3 uTopC, uFoot; uniform sampler2D uNoise; varying vec3 vBk;\n' + sh.fragmentShader;
      s = swap(s, '#include <color_fragment>', `#include <color_fragment>
        float bU = vBk.x * 0.8 + vBk.z * 0.9; vec4 bA = texture2D(uNoise, vec2(bU * 0.055, vBk.y * 0.14)), bB = texture2D(uNoise, vec2(bU * 0.19, vBk.y * 0.7 + 0.4));
        { float u = bU, y = vBk.y; vec4 a = bA, b = bB;
          float bed = 0.5 + 0.5 * sin(y * 17.0 + a.b * 7.0), fine = b.b;
          vec3 c = mix(uFoot, uTopC, smoothstep(0.10, 1.15, y + (a.b - 0.5) * 0.5)); c *= 0.74 + 0.30 * bed + 0.42 * (fine - 0.4);
          c *= 1.0 - 0.45 * smoothstep(0.60, 0.80, texture2D(uNoise, vec2(u * 0.11, y * 0.03)).b);   // gullies where the rain runs down
          c = mix(c, uFoot * 0.55, 1.0 - smoothstep(0.02, 0.24, y)); diffuseColor.rgb = c; }`);
      s = swap(s, '#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        { vec2 r = (bA.rg - 0.502) * 1.5 + (bB.rg - 0.502) * 0.7;
          normal = normalize(normal + (viewMatrix * vec4(r.x * 0.7, r.y * 0.6, -r.x * 0.7, 0.0)).xyz); }`);
      sh.fragmentShader = s;
    });
  }

  // ---------- water ----------
  const SKYSHINE = `vec3 skyShine(vec3 R, vec3 sun, vec3 zen, vec3 hor){ float s = max(dot(R, sun), 0.0); return mix(hor, zen, pow(clamp(R.y, 0.0, 1.0), 0.42)) + vec3(1.0, 0.66, 0.34) * (pow(s, 5.0) * 0.45 + pow(s, 40.0) * 1.1); }\n`;
  const sea = BOARDFX.seaMaterial;
  BOARDFX.seaMaterial = o => {
    const L = now(), m = sea(o); if (!L) return m;
    LOOK3D.SUN_DIR.set(...L.sun).normalize(); // the game stands its sun here once the board is built
    const u = m.uniforms; u.uSun.value.copy(LOOK3D.SUN_DIR); u.uZen = N(0); u.uHor = N(0);
    const dye = () => { [u.uDeep.value, u.uShallow.value, u.uCoast.value, u.uZen.value, u.uHor.value] = [...L.water, L.shine[0], L.shine[1]].map(c => lin(steep(c))); }; dye(); addEventListener('concord-look', dye);
    u.uShine = N(L.shine[2]); u.uFoamK = N(L.foam); u.uBankC = V(L.bank[0]); const R = L.rim; if (R) { u.uRim = N(new T.Vector4(R.at[0], R.at[1], L.stars || 1e6, 0)); u.uNight = V(R.col); }
    let s = 'uniform vec3 uZen, uHor, uBankC; uniform float uShine, uFoamK;\n' + (R ? 'uniform vec4 uRim; uniform vec3 uNight;\n' : '') + m.fragmentShader; s = swap(s, 'void main(){', SKYSHINE + 'void main(){');
    s = swap(s, 'col = mix(col, uFog * 1.15, fr * 0.42);', `{ float calmer = INLAND; float g1 = 1.0 - max(dot(N, V), 0.0); vec3 R = reflect(-V, normalize(vec3(-slope.x * calmer, 1.0, -slope.y * calmer))); R.y = abs(R.y);
            col = mix(col, skyShine(R, uSun, uZen, uHor), clamp(0.05 + g1 * g1 * 1.25, 0.0, 0.85) * uShine * (1.0 - 0.5 * cl));
            // the bank stands on its head in the water: follow the mirrored line of sight and see if it meets land, low, then higher, then among the palms
            float shore = SHORELINE; if (dw < shore + 5.0 && fp < 0.5) { vec2 h = R.xz / max(R.y, 0.28); float lo = 1.0 - smoothstep(shore, shore + 0.28, texture2DLodEXT(uDist, (p + h * 0.42) / uSize, 0.0).r), md = 1.0 - smoothstep(shore, shore + 0.28, texture2DLodEXT(uDist, (p + h * 1.05) / uSize, 0.0).r), hi = 1.0 - smoothstep(shore, shore + 0.5, texture2DLodEXT(uDist, (p + h * 1.9) / uSize, 0.0).r);
              float leaf = smoothstep(0.44, 0.60, n2.b + r3.x * 0.12); vec3 br = mix(uBankC * 0.95, uBankC * 0.30, lo); float k = max(md, hi * leaf * 0.8); br = mix(vec3(0.030, 0.050, 0.014), br, md);
              col = mix(col, br, k * (0.58 + 0.4 * g1) * (1.0 - smoothstep(0.3, 0.5, fp))); } }`);
    s = swap(s, 'pow(sf, 700.0) * 1.3)', 'pow(sf, 700.0) * 1.3 + pow(max(dot(normalize(vec3(-slope.x * 1.5 - (r3.x + r4.x) * 0.75, 1.0, -slope.y * 1.5 - (r3.y + r4.y) * 0.75)), Hs), 0.0), 420.0) * 2.2)');
    s = swap(s, 'foam *= 0.90 + 0.10 * froth;', 'foam *= (0.90 + 0.10 * froth) * uFoamK;');
    if (MAPD.id === 'bab') s = swap(s, 'float foam = 0.0, sand = 0.0; vec3 wet = uSand;', `float foam = 0.0, sand = 0.0; vec3 wet = uSand;
          { float inland = 1.0 - smoothstep(55.5, 58.0, length(p - uRim.xy)); col = mix(col, uCoast * vec3(0.62, 0.66, 0.55), inland * (1.0 - smoothstep(5.35, 6.5, dw + r2.x * 0.5)) * 0.72); }   // the rivers run clear in the middle and green with silt along the banks`);
    // past the edge of the tablet there is no sea, only the night. It is drawn first, so none of the water's work is done for it
    if (R && L.stars) s = swap(s, '// distance to the shore, in board units;', `{ float r = length(p - uRim.xy); if (r > 70.0) { vec4 a = N4(p * 0.0042 + 0.3), b = N4(p * 0.015); float cloud = smoothstep(0.42, 0.85, a.b * 0.7 + b.b * 0.3);
              vec3 n = uNight * (0.55 + 1.5 * cloud) + vec3(0.10, 0.07, 0.03) * cloud * cloud; vec2 c = floor(p * 0.42), f = fract(p * 0.42) - 0.5; float h = fract(sin(dot(c, vec2(127.1, 311.7))) * 43758.5453), k = fract(h * 57.3);
              vec2 o = vec2(fract(h * 13.7), fract(h * 91.3)) * 0.7 - 0.35; float d = length(f - o), w = max(fp * 0.30, 0.03 + 0.05 * k * k), dim = 1.0 - smoothstep(0.25, 1.1, fp);
              if (h > 0.55) n += mix(vec3(1.0, 0.82, 0.52), vec3(0.72, 0.84, 1.0), step(0.7, k)) * smoothstep(w, 0.0, d) * dim * (0.35 + 1.6 * k * k) * (0.75 + 0.25 * sin(uTime * (0.6 + k) + h * 40.0)); gl_FragColor = vec4(n, 1.0);
              #include <tonemapping_fragment>
              #include <encodings_fragment>
              return; } }
          //`);
    if (R && L.stars) s = swap(s, 'gl_FragColor = vec4(mix(col, uFog, smoothstep(uFogNear, uFogFar, away)), 1.0);', 'gl_FragColor = vec4(col, 1.0);');
    s = s.replace('SHORELINE', MAPD.id === 'bab' ? 'mix(0.06, 5.44, 1.0 - smoothstep(55.5, 58.0, length(p - uRim.xy)))' : '0.06');
    s = s.replace('INLAND', MAPD.id === 'bab' ? 'mix(1.2, 0.35, 1.0 - smoothstep(55.5, 58.0, length(p - uRim.xy)))' : '1.0');
    m.fragmentShader = s; m.needsUpdate = true; m.userData.sea = true; return m;
  };
  // narrow water a map digs for itself (canals, ponds): ripples running along it, the sky in it, weed at the edges.
  // The mesh needs an attribute "run": across from -1 to 1, and how far along.
  let streamMat = null;
  function stream() {
    const L = now(); if (!L) return null; if (streamMat) return streamMat;
    const w = lin(L.water[1]).lerp(lin(L.water[2]), 0.35);
    return streamMat = new T.ShaderMaterial({ side: T.DoubleSide, uniforms: { uNoise: BOARDFX.U.uNoise, uTime: BOARDFX.U.uTime, uCloud: BOARDFX.U.uCloud, uFlow: BOARDFX.U.uFlow, uSun: { value: LOOK3D.SUN_DIR }, uDeep: { value: lin(L.water[0]).lerp(w, 0.35) }, uMid: { value: w }, uEdge: { value: lin(L.water[2]).multiply(new T.Color(0.42, 0.44, 0.30)) }, uZen: V(L.shine[0]), uHor: V(L.shine[1]), uShine: N(L.shine[2]) },
      vertexShader: 'attribute vec2 run; varying vec2 vR; varying vec3 vP; void main(){ vR = run; vec4 w = modelMatrix * vec4(position, 1.0); vP = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }',
      fragmentShader: `uniform sampler2D uNoise; uniform float uTime, uCloud, uFlow, uShine; uniform vec3 uSun, uDeep, uMid, uEdge, uZen, uHor; varying vec2 vR; varying vec3 vP;
        ${SKYSHINE}
        void main(){ float t = uTime * uFlow, e = abs(vR.x); vec2 f = vec2(vR.y * 0.10 - t * 0.012, vR.x * 0.05), a = texture2D(uNoise, f).rg * 2.0 - 1.004, b = texture2D(uNoise, vP.xz * 0.31 + vec2(-t * 0.02, t * 0.013)).rg * 2.0 - 1.004;
          float reed = texture2D(uNoise, vP.xz * 0.33).b; vec3 V = normalize(cameraPosition - vP), n = normalize(vec3((a.x + b.x) * 0.16, 1.0, (a.y + b.y) * 0.16));
          vec3 c = mix(uDeep, uMid, smoothstep(0.05, 0.72, e)); c = mix(c, uEdge, smoothstep(0.52, 0.96, e + (reed - 0.5) * 0.5));
          float g = 1.0 - max(dot(n, V), 0.0); vec3 R = reflect(-V, n); R.y = abs(R.y);
          float cl = smoothstep(0.50, 0.70, texture2D(uNoise, vP.xz * 0.0062 + t * vec2(0.0036, 0.0013)).b) * uCloud;
          c = mix(c, skyShine(R, uSun, uZen, uHor), clamp(0.08 + g * g * 1.3, 0.0, 0.8) * uShine * (1.0 - smoothstep(0.75, 1.0, e) * 0.7));
          c += vec3(1.0, 0.78, 0.5) * pow(max(dot(n, normalize(V + uSun)), 0.0), 320.0) * 1.4 * (1.0 - cl); c *= mix(vec3(1.0), vec3(0.60, 0.67, 0.80), cl);
          gl_FragColor = vec4(c, 1.0);
          #include <tonemapping_fragment>
          #include <encodings_fragment>
        }` });
  }

  // ---------- trees: a palm with feathered fronds, and crowns made of leaves instead of balls ----------
  const rnd = s => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
  function leafy() { const o = { p: [], n: [], c: [], m: [] };
    o.tri = (a, b, c, n, f, col, w = 1) => { const k = col ? lin(col) : { r: 1, g: 1, b: 1 }; [a, b, c].forEach((v, i) => { const g = Array.isArray(f) ? f[i] : f, q = Array.isArray(n[0]) ? n[i] : n, l = Math.hypot(...q) || 1; o.p.push(...v); o.n.push(q[0] / l, q[1] / l, q[2] / l); o.c.push(k.r * g, k.g * g, k.b * g); o.m.push(w, g); }); };
    o.done = () => { const g = new T.BufferGeometry(); for (const [k, a, z] of [['position', o.p, 3], ['normal', o.n, 3], ['color', o.c, 3], ['mixw', o.m, 2]]) g.setAttribute(k, new T.Float32BufferAttribute(a, z)); g.computeBoundingBox(); g.computeBoundingSphere(); return g; };
    // a tapering stem through a list of points [x, y, z, radius]
    o.stem = (pts, col, sides = 5, ring = 0.16) => { for (let i = 0; i < pts.length - 1; i++) for (let s = 0; s < sides; s++) { const at = (q, j, k = 1) => { const a = j / sides * 6.2832 + i * 0.3; return [q[0] + Math.cos(a) * q[3] * k, q[1], q[2] + Math.sin(a) * q[3] * k]; }, nm = j => { const a = j / sides * 6.2832 + i * 0.3; return [Math.cos(a), 0.15, Math.sin(a)]; }, A = pts[i], B = pts[i + 1], f = 0.8 + (i % 2) * ring;
      o.tri(at(A, s, 1.12), at(B, s), at(B, s + 1), [nm(s), nm(s), nm(s + 1)], f, col, 0); o.tri(at(A, s, 1.12), at(B, s + 1), at(A, s + 1, 1.12), [nm(s), nm(s + 1), nm(s + 1)], f * 0.86, col, 0); } };
    return o; }
  const MAKE = {
    palmfar: () => MAKE.palm(4), // the same tree with fewer, broader leaves, for a map with a great many
    palm(K = 7) { // a date palm: a rough trunk, grey-green plumes that rise and fall, and a skirt of dry ones under them
      const o = leafy(), R = rnd(733), tx = 0.05, ty = 0.70; o.stem([[0, -0.02, 0, 0.036], [0.004, 0.16, 0, 0.027], [0.012, 0.34, 0, 0.024], [0.026, 0.52, 0, 0.023], [tx, ty, 0, 0.026]], '#7d6547', 5, 0.2);
      const frond = (a, L, rise, fall, f, dry) => { const c = Math.cos(a), s = Math.sin(a), at = u => [tx + c * L * u * (1 - 0.10 * u * u), ty + rise * Math.sin(u * 1.9) - fall * u * u, s * L * u * (1 - 0.10 * u * u)], wide = K < 7 ? 1.5 : 1, step = 1.4 / K;
        for (let k = 0; k < K; k++) { const u = 0.10 + k / K * 0.86, q = at(u), r = at(Math.min(1.04, u + step)), b = at(u + step * 0.475), w = 0.112 * wide * Math.pow(Math.sin(Math.PI * Math.min(1, 0.20 + u * 0.72)), 0.8) * (0.9 + R() * 0.25);
          for (const d of [-1, 1]) { const tip = [r[0] - s * w * d, r[1] - 0.030 - 0.035 * u + (dry ? -0.03 : 0), r[2] + c * w * d]; o.tri(q, b, tip, [c * 0.25 - s * d * 0.35, 0.92, s * 0.25 + c * d * 0.35], [f * (0.52 + 0.3 * u), f * (0.60 + 0.3 * u), f * (0.92 + 0.35 * u)], dry ? '#a98a52' : null, dry ? 0 : 1); } } };
      for (let i = 0; i < 8; i++) frond(i / 8 * 6.2832 + R() * 0.3, 0.33 + R() * 0.05, 0.115, 0.20 + R() * 0.05, 0.92);
      for (let i = 0; i < 5; i++) frond(i / 5 * 6.2832 + 0.35 + R() * 0.3, 0.28 + R() * 0.04, 0.20, 0.13, 1.08);
      for (let i = 0; i < 4; i++) frond(i / 4 * 6.2832 + R(), 0.17 + R() * 0.04, 0.0, 0.17, 0.75, true);
      return o.done(); },
    crown(balls, trunk, seed, n = 34) { // each clump is a dark heart with leaves standing off it, all lit as one crown
      const o = leafy(), R = rnd(seed), lo = Math.min(...balls.map(b => b[1] - b[3])), hi = Math.max(...balls.map(b => b[1] + b[3])); if (trunk) o.stem(trunk, '#5d4932', 5);
      const nm = (x, y, z) => [x * 1.6, (y - (lo + hi) / 2) * 1.7 + 0.13, z * 1.6], sh = y => 0.52 + 0.58 * (y - lo) / (hi - lo);
      for (const [x, y, z, r, sy = 0.86] of balls) { const S = 6, Q = 4, pt = (i, j) => { const t = j / Q * Math.PI, a = i / S * 6.2832; return [x + Math.sin(t) * Math.cos(a) * r * 0.80, y + Math.cos(t) * r * 0.80 * sy, z + Math.sin(t) * Math.sin(a) * r * 0.80]; };
        for (let j = 0; j < Q; j++) for (let i = 0; i < S; i++) { const a = pt(i, j), b = pt(i + 1, j), c = pt(i, j + 1), d = pt(i + 1, j + 1), k = v => sh(v[1]) * 0.66; if (j) o.tri(a, b, d, [nm(...a), nm(...b), nm(...d)], [k(a), k(b), k(d)]); if (j < Q - 1) o.tri(a, d, c, [nm(...a), nm(...d), nm(...c)], [k(a), k(d), k(c)]); }
        for (let i = 0; i < n; i++) { const v = 1 - (i + 0.5) / n * 1.8, a = i * 2.39996 + R(), h = Math.sqrt(Math.max(0, 1 - v * v)), d = [h * Math.cos(a), v, h * Math.sin(a)], q = [x + d[0] * r, y + d[1] * r * sy, z + d[2] * r], z0 = r * (0.30 + R() * 0.24), t1 = R() * 6.28, up = Math.abs(d[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0];
          let e = [d[1] * up[2] - d[2] * up[1], d[2] * up[0] - d[0] * up[2], d[0] * up[1] - d[1] * up[0]]; const l = Math.hypot(...e); e = e.map(k => k / l); const g = [d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0]], P = (t, k, off) => [0, 1, 2].map(m => q[m] + (e[m] * Math.cos(t) + g[m] * Math.sin(t)) * z0 * k + d[m] * off * z0);
          const A = P(t1, 1, 0.32), B = P(t1 + 2.3, 0.62, -0.2), C = P(t1 - 2.3, 0.62, -0.2), f = sh(q[1]) * (0.84 + R() * 0.34); o.tri(A, B, C, [nm(...A), nm(...B), nm(...C)], [f * 1.12, f * 0.9, f * 0.9]); } }
      return o.done(); },
    broad: () => MAKE.crown([[0, 0.40, 0, 0.19], [0.14, 0.33, 0.06, 0.14], [-0.13, 0.35, 0.08, 0.14], [0.02, 0.33, -0.14, 0.14]], [[0, -0.02, 0, 0.04], [0.01, 0.14, 0, 0.028], [0, 0.3, 0, 0.02]], 91),
    oak: () => MAKE.crown([[0.04, 0.36, 0, 0.18, 0.74], [0.19, 0.33, -0.05, 0.14, 0.8], [-0.18, 0.33, 0.04, 0.15, 0.8], [0, 0.33, 0.17, 0.14, 0.8]], [[0, -0.02, 0, 0.05], [0, 0.14, 0, 0.034], [0, 0.28, 0, 0.024]], 57),
    olive: () => MAKE.crown([[-0.02, 0.27, 0, 0.16, 0.74], [0.12, 0.25, 0.05, 0.11, 0.8], [-0.13, 0.24, -0.04, 0.11, 0.8]], [[0, -0.02, 0, 0.045], [0.02, 0.1, 0, 0.03], [0, 0.2, 0, 0.02]], 33, 26),
    poplar: () => MAKE.crown([[0, 0.34, 0, 0.115, 1.6], [0.012, 0.56, 0.01, 0.105, 1.7], [0, 0.78, 0, 0.065, 1.8]], [[0, -0.02, 0, 0.032], [0, 0.2, 0, 0.022]], 21, 30),
    cypress: () => MAKE.crown([[0, 0.30, 0, 0.105, 2.1], [0.01, 0.55, 0.005, 0.088, 2.3], [0, 0.80, 0, 0.048, 2.6]], [[0, -0.02, 0, 0.03], [0, 0.14, 0, 0.022]], 25, 30),
    reed() { // a clump of reeds: thin blades leaning out, a few of them carrying a pale plume
      const o = leafy(), R = rnd(311); for (let i = 0; i < 15; i++) { const a = i * 2.39996 + R(), r = 0.03 + 0.10 * R(), x = Math.cos(a) * r, z = Math.sin(a) * r, h = 0.20 + R() * 0.17, l = 0.04 + R() * 0.09, w = 0.011, px = -Math.sin(a + 0.9), pz = Math.cos(a + 0.9), top = [x + Math.cos(a) * l, h, z + Math.sin(a) * l], n = [Math.cos(a) * 0.4, 0.9, Math.sin(a) * 0.4];
        o.tri([x - px * w, -0.02, z - pz * w], [x + px * w, -0.02, z + pz * w], top, n, [0.45, 0.45, 1.15]); if (i % 3 === 0) o.tri([top[0] - px * 0.014, h - 0.045, top[2] - pz * 0.014], [top[0] + px * 0.014, h - 0.045, top[2] + pz * 0.014], [top[0] + Math.cos(a) * 0.02, h + 0.05, top[2] + Math.sin(a) * 0.02], n, 1, '#cbb386', 0); }
      return o.done(); },
    scrub: () => MAKE.crown([[0, 0.05, 0, 0.10, 0.8], [0.10, 0.04, 0.04, 0.07, 0.8]], null, 17, 22),
  };
  const plant = k => LOOK3D.shapes['light-tree-' + k] || (LOOK3D.shapes['light-tree-' + k] = MAKE[k]()); // kept in the game's own list, so a rebuilt board doesn't throw them away
  const get = LOOK3D.get;
  LOOK3D.get = key => { const L = now(), k = key.startsWith('tree-') && key.slice(5); return L && k && L.trees && L.trees.includes(k) && MAKE[k] ? plant(k) : get(key); };
  // leaves are lit alike on both faces, and a low sun shines through them
  function foliage(m, L) {
    if (m.userData.lit) return; m.userData.lit = true; m.side = T.DoubleSide; m.shadowSide = T.DoubleSide;
    after(m, 'leaf', sh => {
      Object.assign(sh.uniforms, { uThru: V(L.leaf), uSunV: { value: LOOK3D.SUN_DIR } }); let s = 'uniform vec3 uThru, uSunV;\n' + sh.fragmentShader;
      s = swap(s, '#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize(vNormal);');
      s = swap(s, '#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        { float b = max(dot(normalize(-vViewPosition), normalize((viewMatrix * vec4(uSunV, 0.0)).xyz)), 0.0); totalEmissiveRadiance += diffuseColor.rgb * uThru * (0.05 + 0.9 * b * b); }`);
      s = swap(s, '#include <color_fragment>', `#include <color_fragment>\n diffuseColor.rgb *= vec3(0.80, 0.78, 0.74); diffuseColor.rgb = mix(vec3(dot(diffuseColor.rgb, vec3(0.30, 0.59, 0.11))), diffuseColor.rgb, ${(L.dull || 1).toFixed(2)});`); sh.fragmentShader = s;
    });
  }

  // ---------- lamps and hearths, one mesh for all of them. list: [x, y, z, size] ----------
  function lamps(list, col = '#ff9a3c') {
    const g = new T.InstancedBufferGeometry(), a = new Float32Array(list.length * 4); list.forEach((q, i) => a.set(q, i * 4)); g.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setAttribute('at', new T.InstancedBufferAttribute(a, 4)); g.instanceCount = list.length;
    const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: { uTime: BOARDFX.U.uTime, uCol: V(col), uOn: N(1) },
      vertexShader: 'attribute vec4 at; uniform float uTime; varying vec2 vQ; varying float vF; void main(){ vQ = position.xy; float s = at.x * 7.1 + at.z * 3.3; vF = 0.84 + 0.10 * sin(uTime * 7.0 + s) + 0.06 * sin(uTime * 17.0 + s * 2.0); vec4 v = viewMatrix * vec4(at.xyz, 1.0); float w = at.w * clamp(-v.z / 45.0, 1.0, 2.4); v.xyz *= 1.0 - at.w * 0.5 / max(1.0, -v.z); v.xy += position.xy * w; gl_Position = projectionMatrix * v; }',
      fragmentShader: 'uniform vec3 uCol; uniform float uOn; varying vec2 vQ; varying float vF; void main(){ float r = length(vQ), h = max(0.0, 1.0 - r); vec3 c = uCol * (h * h * h * 0.75 + smoothstep(0.16, 0.0, r) * 2.6) + vec3(1.0, 0.8, 0.5) * smoothstep(0.08, 0.0, r) * 2.0; gl_FragColor = vec4(c * vF * uOn, 1.0);\n#include <tonemapping_fragment>\n#include <encodings_fragment>\n}' }));
    m.frustumCulled = false; m.renderOrder = 3; m.userData.p = -1; m.raycast = () => {};
    m.onBeforeRender = () => { m.material.uniforms.uOn.value = typeof CFG === 'undefined' ? 1 : CFG.view === 'political' ? 0 : CFG.quality === 'low' ? 0.4 : 1; m.material.uniformsNeedUpdate = true; }; // out when the towns are hidden, and turned down where there is no lens to soften them
    return m;
  }

  // ---------- the air: haze with distance, mist on the water, and the grade ----------
  const lens = LOOK3D.lens, Base = T.ShaderMaterial, U = { uInv: N(new T.Matrix4()), uEye: N(new T.Vector3()), uSunD: { value: LOOK3D.SUN_DIR }, uHazeA: V('#fff'), uHazeB: V('#fff'), uAir: N(new T.Vector2()), uMistC: V('#fff'), uShadeT: N(new T.Vector3(0.9, 0.98, 1.1)), uGlowT: N(new T.Vector3(1.03, 1, 0.96)), uRimA: N(new T.Vector4(0, 0, 1e6, 2e6)), uRimC: N(new T.Vector4()), uNz: BOARDFX.U.uNoise, uTm: BOARDFX.U.uTime, uSweep: N(new T.Vector4(0, 0, 100, 0)) };
  function air(m) {
    let s = m.fragmentShader;
    s = swap(s, 'varying vec2 vUv;\n      vec3 fit', 'uniform mat4 uInv; uniform vec3 uEye, uSunD, uHazeA, uHazeB, uMistC, uShadeT, uGlowT; uniform vec2 uAir; uniform vec4 uRimA, uRimC, uSweep; uniform sampler2D uNz; uniform float uTm; varying vec2 vUv;\n      vec3 fit');
    s = swap(s, 'c += texture2D(tBloom, vUv).rgb * uGlow;', `{ vec4 h = uInv * vec4(vUv * 2.0 - 1.0, dz * 2.0 - 1.0, 1.0); vec3 P = h.xyz / h.w, D = normalize(P - uEye); float on = 1.0 - uFlat, sunny = pow(max(dot(normalize(vec3(D.x, 0.0, D.z)), normalize(vec3(uSunD.x, 0.0, uSunD.z))) * 0.5 + 0.5, 0.0), 2.5);
          float r = length(P.xz - uRimA.xy), out1 = smoothstep(uRimA.z, uRimA.w, r);
          vec3 hz = mix(uHazeA, uHazeB, sunny);
          float drift = texture2D(uNz, P.xz * 0.012 + uTm * vec2(0.0016, 0.0007)).b * 0.6 + texture2D(uNz, P.xz * 0.034 - uTm * vec2(0.0011, 0.0019)).b * 0.4;
          float lie = (1.0 - smoothstep(0.0, 1.7, P.y)) * smoothstep(0.36, 0.72, drift) * uAir.y * (1.0 - smoothstep(uRimA.z * 0.86, uRimA.z, r)), dist = max(0.0, z / uFocus - 0.95);
          float a = (1.0 - exp(-dist * uAir.x * (1.0 - smoothstep(6.0, 26.0, P.y) * 0.5))) * (1.0 - out1);
          float sw = clamp(dot(P.xz - uSweep.xy, normalize(uSunD.xz)) / uSweep.z, -1.2, 1.2); c *= mix(vec3(1.0), sw > 0.0 ? vec3(1.55, 1.24, 0.84) : vec3(0.42, 0.54, 0.86), abs(sw) * uSweep.w * on);   // one side of the picture in the sun, the other going into shade
          c = mix(c, uMistC * (0.75 + 0.35 * sunny), clamp(lie, 0.0, 0.8) * on); c = mix(c, hz, clamp(a, 0.0, 0.75) * on);
          c = mix(c, mix(c * 0.5, uRimC.rgb, 0.35), out1 * uRimC.a * on * step(0.2, P.y)); }   // the light falls away past the edge of the map
        c += texture2D(tBloom, vUv).rgb * uGlow;`);
    s = swap(s, 'mix(vec3(0.90, 0.98, 1.10), vec3(1.03, 1.00, 0.96), smoothstep(0.08, 0.72, l))', 'mix(uShadeT, uGlowT, smoothstep(0.06, 0.70, l))');
    m.fragmentShader = s; Object.assign(m.uniforms, U);
  }
  LOOK3D.lens = renderer => {
    // the game keeps its last pass to itself, so it is met as it is made
    let made = null; const from = T.ShaderMaterial; T.ShaderMaterial = class extends Base { constructor(o) { super(o); if (o && o.uniforms && o.uniforms.uMini && o.uniforms.uGlow) made = this; } };
    let L0; try { L0 = lens(renderer); } finally { T.ShaderMaterial = from; } if (!L0) return L0;
    const plain = made && made.fragmentShader; let dressed = '', env = null; if (made) air(made); const lit = made && made.fragmentShader;
    const render = L0.render;
    L0.render = (scene, camera, o) => {
      const L = now(), id = L ? MAPD.id : 'none';
      if (dressed !== id) { dressed = id; if (made) { made.fragmentShader = L ? lit : plain; made.needsUpdate = true; }
        if (L) { U.uHazeA.value = lin(L.haze[0]); U.uHazeB.value = lin(L.haze[1]); U.uAir.value.set(L.haze[2], L.mist[1]); U.uMistC.value = lin(L.mist[0]); U.uShadeT.value.set(...L.shade); U.uGlowT.value.set(...L.glow); const R = L.rim, c = lin(R ? R.col : '#000'); U.uRimA.value.set(R ? R.at[0] : 0, R ? R.at[1] : 0, R ? R.from : 1e6, R ? R.to : 2e6); U.uRimC.value.set(c.r, c.g, c.b, R ? R.k : 0);
          LOOK3D.SUN_DIR.set(...L.sun).normalize(); const keep = renderer.getRenderTarget(); env = LOOK3D.sky(renderer, Object.fromEntries(['top', 'mid', 'low'].map((k, i) => [k, '#' + new T.Color(L.sky[i]).multiplyScalar(Math.sqrt(L.skyK)).getHexString()]))); renderer.setRenderTarget(keep); renderer.shadowMap.needsUpdate = true;
          for (const l of scene.children) if (l.isDirectionalLight && l.castShadow) { U.uSweep.value.set(l.target.position.x, l.target.position.z, (R ? R.from : l.shadow.camera.right) * 1.1, L.sweep === undefined ? 0.7 : L.sweep); l.color = lin(L.sunCol); l.intensity = L.sunK; l.shadow.radius = 2.6; } else if (l.isHemisphereLight) l.intensity = 0.10; } }
      if (L) { for (const l of scene.children) if (l.isDirectionalLight && l.castShadow) { const f = l.shadow.camera; l.shadow.normalBias = Math.max(0.16, (f.right - f.left) / l.shadow.mapSize.x * 4.5); } // coarser shadows need a wider margin or they stripe the land, and the quality can change in the middle of a game
        if (env && scene.environment !== env) scene.environment = env; U.uInv.value.multiplyMatrices(camera.matrixWorld, camera.projectionMatrixInverse); U.uEye.value.copy(camera.position); o = { ...o, mini: o.mini * 0.45 }; }
      render(scene, camera, o);
    };
    return L0;
  };
  // the bank of cloud belongs to maps with a sea round them
  const clouds = LOOK3D.clouds; LOOK3D.clouds = (...a) => { const m = clouds(...a), L = now(); if (L && L.rim) m.material.uniforms.uK.value = 0; else if (L && L.cloud) { m.material.uniforms.uK.value = L.cloud; m.material.uniforms.uDim.value = lin('#d9d2bd'); } return m; };
  // a gust is a breath of dust, not a ribbon, and carries grains and chaff, not squares of paper
  const gust = BOARDFX.gustMeshes; BOARDFX.gustMeshes = id => { const g = gust(id), L = now(), m = g.children[1], a = g.children[0]; if (L && a) { a.material.fragmentShader = swap(a.material.fragmentShader, '* 0.74 *', '* 0.12 *'); a.material.vertexShader = swap(a.material.vertexShader, '(0.0046 + 0.0032 * seed.w)', '(0.0022 + 0.0016 * seed.w)'); } if (L && m && m.geometry.attributes.tint) { m.material.uniforms.uLeaf.value *= 0.22; const t = m.geometry.attributes.tint, c = L.wind.map(lin); for (let i = 0; i < t.count; i++) { const k = c[i % c.length]; t.setXYZ(i, k.r, k.g, k.b); } } return g; };

  // the game sets a few houses on some hilltops, a little too low for these models, so only their roofs showed: stand them on the grass
  let perching = false;
  function perch() {
    perching = false; const all = window.__v3 && __v3().tiles || [], ray = new T.Raycaster(), down = new T.Vector3(0, -1, 0), M4 = new T.Matrix4(), one = new T.Mesh(), up = new T.Vector3(0, 1, 0);
    for (const t of all) for (const h of t.inst || []) if (h.key.startsWith('mt-hill') && h.mesh) for (const o of t.inst) {
      if (/^(mt|tree)-/.test(o.key) || !o.mesh || Math.hypot(o.x - h.x, o.z - h.z) > h.k * 0.45) continue;
      one.geometry = h.mesh.geometry; one.material = h.mesh.material; h.mesh.getMatrixAt(h.j, M4); one.matrixWorld.copy(M4); let y = 1e9;
      for (const [a, b] of [[0, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]) { ray.set(new T.Vector3(o.x + a * o.k * 0.3, 90, o.z + b * o.k * 0.3), down); const hit = ray.intersectObject(one)[0]; if (hit) y = Math.min(y, hit.point.y); }
      o.mesh.getMatrixAt(o.j, M4); const lift = y - M4.elements[13]; if (y > 1e8 || lift < 0.02) continue; // already on top
      o.y += lift; M4.compose(new T.Vector3(o.x, M4.elements[13] + lift, o.z), new T.Quaternion().setFromAxisAngle(up, o.ry), new T.Vector3(o.k, o.sy || o.k, o.sz || o.k)); o.mesh.setMatrixAt(o.j, M4); o.mesh.instanceMatrix.needsUpdate = true;
    }
  }

  // each finished piece of the board passes through here on its way into the scene
  const add = T.Object3D.prototype.add;
  T.Object3D.prototype.add = function (...o) {
    const m = o[0], L = o.length === 1 && m && m.isMesh && now();
    if (L) try {
      if (Array.isArray(m.material) && m.userData.p === -1 && !m.material[0].map && !m.isInstancedMesh) bank(m.material[1], L); // the dark footing under all the land
      else if (Array.isArray(m.material) && m.userData.p >= 0 && !m.isInstancedMesh) { ground(m.material[0], L); bank(m.material[1], L); round(m.geometry); m.renderOrder = 1; const rb = m.children.find(c => c.geometry && c.geometry.attributes.edge); if (rb) border(rb.material); }
      else if (m.isInstancedMesh && String(m.userData.key).startsWith('tree-')) foliage(m.material, L);
      else if (Array.isArray(m.material)) { }
      else if (m.material.userData.sea) m.renderOrder = 2; // last, so the card skips the water that land hides
      else if (m.material.isMeshStandardMaterial && (m.material.map || m.material.vertexColors) && !m.material.transparent) tone(m.material);
      if (m.isInstancedMesh && !perching && String(m.userData.key).startsWith('mt-hill')) { perching = true; queueMicrotask(() => { try { perch(); } catch (e) { console.warn('Map light', e); } }); }
    } catch (e) { console.warn('Map light', e); }
    return add.apply(this, o);
  };
  return { LOOKS, stream, plant, lamps, now, air: U };
})();
