// How the headwaters look and play in Vassalia. A plain script: runs after js/easy-rules.js, before js/easy.js (docs/MAPS.md).
// Cold high country: grey stone, black basalt, snowmelt and silver. Every table is checked before it is touched, so the bot
// tests can run this file without a page. All art is drawn here or in build/; the landmarks are in sights.js.
(() => {
  const ID = 'tig';

  // ---------- the quick game ----------
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = 0; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'older name';

  // ---------- the land ----------
  if (typeof BIOMES !== 'undefined') Object.assign(BIOMES, {
    tigsnow:   { a: '#8f948c', b: '#a9ada3', trees: { conifer: 1 }, dens: 0.08, hills: 0.7 },                    // bare stone and old snow, above the trees
    tigpine:   { a: '#6d7c62', b: '#8b9478', trees: { conifer: 0.7, poplar: 0.3 }, dens: 0.4, hills: 0.7 },      // the wooded valleys of the upper Euphrates
    tigmeadow: { a: '#84946a', b: '#a3aa80', trees: { poplar: 0.8, broad: 0.2 }, dens: 0.1, hills: 0.5 },        // wet summer pasture
    tigbasalt: { a: '#77776a', b: '#8f8d78', trees: { poplar: 0.7, broad: 0.3 }, dens: 0.09, hills: 0.35 },      // black lava fields and wheat, round Diyarbakır
    tigplain:  { a: '#a49c80', b: '#b8ae90', trees: { olive: 0.6, poplar: 0.4 }, dens: 0.08, hills: 0.35 },      // pale limestone, falling away to the south
  });
  if (typeof THEMES !== 'undefined') THEMES[ID] = {
    biome: { TIG: 'tigbasalt', EUP: 'tigpine', PLA: 'tigplain', LAK: 'tigsnow', HIG: 'tigmeadow' },
    build: 'tigstone', landmark: 'dome', accent: '#2f566f', accent2: '#b9c7d0', sea: ['#0e3448', '#24708c', '#8cc7d2'],
  };
  if (typeof BUILD !== 'undefined') BUILD.tigstone = { wall: '#a9a499', roof: '#8a8377', roof2: '#756f66', tower: '#6b6a69', top: 'crenel', stone: '#8d8a84', flat: 1, walls: ['#a9a499', '#c2b8a2', '#8e8b86'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    'Diyarbakır': 'tigbasalt', Batman: 'tigbasalt', Mardin: 'tigplain', Siirt: 'tigmeadow', 'Şırnak': 'tigpine', Malatya: 'tigplain', 'Elazığ': 'tigbasalt', Tunceli: 'tigpine', Erzincan: 'tigpine',
    'Bingöl': 'tigmeadow', 'Muş': 'tigmeadow', Bitlis: 'tigsnow', Van: 'tigsnow', Hakkari: 'tigsnow', 'Ağrı': 'tigsnow', 'Iğdır': 'tigmeadow', Kars: 'tigmeadow', Ardahan: 'tigpine', Erzurum: 'tigsnow',
  };
  if (typeof PROD_FX !== 'undefined') PROD_FX.push(['quarry', /jet stone/i], ['urban', /kilims/i]);

  // ---------- rivers and lying snow, painted into the ground ----------
  // Vassalia paints the whole country on one canvas and hands it to three.js as a texture. This adds to that canvas on the way.
  // The rivers are Natural Earth's, traced onto this map's grid by build/prepare.py. Real courses: the first one is the Tigris.
  const RIVERS = [
    { n: 'Tigris', w: 1.0, p: [[63.6,92.9],[65.1,92.6],[66.1,91.7],[67.5,91.3],[68.6,90.7],[69.9,90.2],[71.1,90.7],[72.4,91.2],[73.5,92.2],[74.3,93.6],[75.4,94.4],[77.0,93.9],[78.3,94.1],[79.6,94.1],[81.5,94.6],[83.1,97.3],[84.8,98.5],[85.4,99.9],[84.5,101.2],[85.9,101.6],[87.2,102.3],[86.9,104.1],[86.8,106.3],[88.8,109.4],[90.4,110.0],[92.6,109.2],[96.0,109.0],[97.3,109.8],[99.1,109.5],[100.2,109.5],[102.3,110.2],[103.4,110.9],[104.7,110.7],[106.0,111.2],[107.4,111.7],[109.1,111.9],[111.0,112.0],[113.8,111.8],[116.2,111.2],[118.1,111.5],[119.8,111.7],[120.6,113.4],[120.8,114.7],[121.5,116.0],[120.9,118.6],[120.9,120.1],[122.2,120.8],[124.9,120.4],[126.5,121.4],[127.9,122.3],[129.0,123.3],[130.3,124.8],[131.8,125.7],[131.7,127.7],[132.2,129.4]] },
    { n: 'Tigris', w: 1.0, p: [[132.6,130.7],[133.1,131.9],[134.3,133.4],[135.5,133.2],[135.4,134.6],[136.1,136.2],[137.1,137.2],[138.6,138.3],[140.2,138.9],[140.9,139.8],[142.7,141.0],[144.0,141.8],[142.6,142.3],[141.7,143.7],[140.8,144.9],[140.7,146.2],[142.5,146.3],[144.4,146.5],[145.5,146.9],[146.1,148.8],[147.8,149.1],[148.8,150.0],[150.1,152.2],[150.5,153.6],[151.9,155.5],[152.4,157.6],[153.1,158.8],[153.3,160.4],[153.3,161.9],[153.8,163.5],[152.9,165.5],[152.7,165.9]] },
    { n: 'Murat', w: 0.75, p: [[78.5,85.6],[77.8,86.5],[76.7,87.0],[75.1,86.5],[73.8,86.4],[72.5,86.3],[71.3,86.4],[70.4,85.2],[70.3,83.8],[68.6,83.1],[67.5,82.2],[66.1,81.6],[64.3,80.8],[62.3,80.3],[60.0,79.7],[58.2,79.9],[55.9,80.3]] },
    { n: 'Murat', w: 0.75, p: [[158.7,65.4],[159.5,64.1],[160.5,62.9],[160.5,61.6],[158.2,60.1],[155.6,59.7],[154.2,59.0],[153.0,58.3],[151.0,58.2],[148.6,57.2],[147.2,57.1],[146.3,58.8],[145.1,60.0],[144.4,60.9],[142.9,61.8],[141.1,62.2],[139.8,62.8],[139.0,64.1],[137.5,65.8],[136.1,68.7],[136.2,70.0],[135.9,72.2],[134.6,72.3],[133.2,72.3],[132.1,72.2],[130.0,72.5],[128.7,72.4],[127.1,73.1],[125.8,73.4],[124.8,74.3],[123.6,74.4],[122.5,75.0],[120.9,75.3],[118.7,75.8],[116.7,75.3],[115.3,74.8],[114.5,76.6],[114.7,78.1],[114.3,79.5],[114.8,80.5],[113.4,80.5],[112.7,81.4],[111.1,81.2],[109.8,81.1],[108.1,81.5],[107.2,82.3],[106.6,83.6],[102.8,81.1],[101.9,80.0],[100.5,80.3],[97.9,81.3],[96.6,81.4],[94.9,82.4],[94.0,83.2],[92.0,84.2],[90.8,84.7],[86.9,84.1],[85.7,84.0],[84.6,83.7],[82.7,83.9],[81.6,84.8],[79.8,85.5]] },
    { n: 'Euphrates', w: 0.95, p: [[54.9,82.1],[55.9,80.3],[55.1,79.5],[55.2,78.2],[54.9,76.4],[54.3,75.0]] },
    { n: 'Euphrates', w: 0.95, p: [[48.5,84.1],[48.3,85.4],[47.0,85.9],[46.2,87.5],[46.2,89.2],[46.7,90.2],[47.9,90.9],[50.0,91.6],[51.0,92.2],[53.2,93.0],[55.1,92.5],[56.3,92.8],[57.4,94.4],[59.0,95.5],[61.5,95.0]] },
    { n: 'Euphrates', w: 0.95, p: [[59.5,107.4],[59.3,108.8],[57.7,110.1],[58.9,110.9],[57.8,111.5],[58.2,112.6],[55.6,113.1],[57.1,114.3],[52.3,115.1],[51.2,116.2],[49.5,118.2],[46.4,119.0],[45.7,118.7]] },
    { n: 'Euphrates', w: 0.95, p: [[112.8,44.1],[112.0,45.8],[110.9,47.0],[110.1,48.7],[108.9,49.6],[103.6,50.2],[101.1,51.2],[98.7,51.1],[97.5,50.9],[96.3,51.3],[91.5,50.4],[89.9,50.7],[88.0,50.8],[85.3,51.7],[84.4,52.7],[85.0,53.8],[86.2,54.9],[87.0,56.7],[86.3,57.8],[85.5,59.1],[85.4,60.4],[83.6,61.3],[81.3,61.2],[79.5,60.6],[76.0,59.0],[74.3,58.7],[73.2,58.0],[71.4,57.4],[69.6,57.4],[68.1,58.0],[67.0,59.1],[65.1,59.5],[63.3,59.7],[60.9,59.8],[59.4,60.4],[57.9,60.6],[56.2,61.4],[55.0,61.6],[54.1,62.6],[53.0,62.9],[50.9,63.1],[49.6,64.2],[48.2,64.3],[47.0,65.0],[46.3,66.6],[47.5,68.0],[48.9,69.2],[50.9,70.6],[51.4,71.8],[53.1,72.1],[53.7,73.3],[54.3,74.7]] },
    { n: 'Euphrates', w: 0.95, p: [[54.9,82.1],[53.8,83.0],[52.2,82.9],[50.6,83.8],[49.3,83.6],[48.5,84.1]] },
    { n: 'Euphrates', w: 0.95, p: [[61.5,95.0],[62.7,95.5],[63.1,96.8],[62.4,99.3],[64.7,99.0],[65.4,100.4],[64.7,102.1],[63.1,104.1],[61.8,104.5],[61.1,105.4],[60.8,106.7],[59.4,107.3]] },
    { n: 'Euphrates', w: 0.95, p: [[45.4,118.8],[44.1,119.8],[42.8,119.8],[41.1,120.4],[39.8,120.3],[36.8,121.6],[35.9,122.7],[34.9,125.0],[35.6,125.9],[34.9,126.8],[35.5,128.2],[35.7,129.4],[35.8,130.9],[37.4,131.0],[37.6,132.4],[38.5,133.6],[39.1,135.5],[38.8,136.4]] },
  ];
  if (typeof THREE !== 'undefined' && typeof document !== 'undefined') {
    const Texture = THREE.CanvasTexture, h = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
    const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), p = h(i, j), q = h(i + 1, j), r = h(i, j + 1), s = h(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; };
    const paint = cv => {
      const M = MAPS[ID], R = cv.width / M.W, g = cv.getContext('2d'), cells = atob(M.g), G = []; for (let i = 0; i < cells.length; i += 2) for (let k = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); k < n; k++) G.push(v);
      const line = (r, w, c, dx = 0) => { g.strokeStyle = c; g.beginPath(); r.p.forEach(([x, y], i) => { const n = r.p[i + 1]; if (!i) return g.moveTo(x * R + dx, y * R + dx); if (n) g.quadraticCurveTo(x * R + dx, y * R + dx, (x + n[0]) / 2 * R + dx, (y + n[1]) / 2 * R + dx); else g.lineTo(x * R + dx, y * R + dx); }); g.lineWidth = w * r.w * R; g.stroke(); };
      g.save(); g.lineCap = g.lineJoin = 'round';
      for (const [w, c] of [[1.75, 'rgba(92,98,78,.28)'], [1.25, 'rgba(178,174,154,.8)'], [0.95, '#2d6579'], [0.7, '#4c94a8'], [0.26, 'rgba(190,226,232,.55)']]) for (const r of RIVERS) line(r, w, c);
      g.restore();
      // snow: thick in the high provinces, broken by noise, never on water or on the towns
      const S = 4, W = M.W * S, H = M.H * S, m = document.createElement('canvas'); m.width = W; m.height = H; const q = m.getContext('2d'), im = q.createImageData(W, H), D = im.data, land = { tigsnow: 0.5, tigpine: 0.3, tigmeadow: 0.24 }, of = M.p.map(p => (PROV_LAND[ID][p.n] in land ? land[PROV_LAND[ID][p.n]] : p.h ? 0.2 : 0));
      const deep = new Float32Array(M.W * M.H); for (let y = 2; y < M.H - 2; y++) for (let x = 2; x < M.W - 2; x++) { let s = 0; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const v = G[(y + j) * M.W + x + i]; s += v && v < 255 ? of[v - 1] : 0; } deep[y * M.W + x] = s / 25; }
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = x / S, Y = y / S, k = (Y | 0) * M.W + (X | 0), v = G[k]; if (!v || v === 255 || !deep[k]) continue;
        const p = M.p[v - 1], town = Math.min(1, Math.max(0, (Math.hypot(X - p.lx, Y - p.ly) - 2.6) / 2)), n = soft(X * 0.23, Y * 0.23) * 0.55 + soft(X * 0.7 + 9, Y * 0.7) * 0.3 + soft(X * 2.1, Y * 2.1 + 5) * 0.15, a = Math.min(1, Math.max(0, (n - (0.86 - deep[k] * 0.75)) / 0.1)) * town, o = (y * W + x) * 4;
        D[o] = 232; D[o + 1] = 239; D[o + 2] = 243; D[o + 3] = 215 * a;
      }
      q.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(m, 0, 0, cv.width, cv.height);
    };
    THREE.CanvasTexture = function (cv, ...rest) { if (typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID && cv && cv.width > MAPD.W * 3 && cv.width / MAPD.W === cv.height / MAPD.H) paint(cv); return new Texture(cv, ...rest); };
    THREE.CanvasTexture.prototype = Texture.prototype;
  }

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  // Whole addresses, because this page's own address is the game's, not this folder's.
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // slate and basalt, silver for gold, and an accent of meltwater
      '--en:#3f6b84;--en2:#1f3b4d;--disp:"Cinzel","Times New Roman",serif;--ts:.94',
      '--c0:#0a0e12;--c1:#10161c;--c2:#171f27;--c2b:#1c2630;--c3:#25323e;--c4:#33444f;--c5:#4c6474;--k0:10,14,18;--k1:18,26,33',
      '--kg:176,193,204;--gold:#b4c3cd;--gold2:#eef5f8;--gold-d:#6d7d89;--acc:#86cbe0;--mut:#a9b5bd',
    ].join(';') + '}';
    document.head.append(tag);
  }

  // ---------- line ornaments: the knotted stonework of the Artuqids, the double-headed bird, and ice ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const flake = (x, y, r, w = 0.9) => motifRot(x, y, 6, () => P(`M${x} ${y}V${y - r}M${x} ${y - r * 0.55}L${x - r * 0.26} ${y - r * 0.8}M${x} ${y - r * 0.55}L${x + r * 0.26} ${y - r * 0.8}`, w));
    const wing = 'M0 -4C6 -10 14 -10 20 -4L17 -3L18 0L14 .4L14.6 3.4L10.4 3L10 6L6 4.6L4.6 8L0 6';
    const eagle = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${P(wing, 1.3)}<g transform="scale(-1 1)">${P(wing, 1.3)}</g>${P('M-3 -4C-3 -9 -6 -10 -8 -8C-8 -12 -3 -13 -1 -9L0 -7L1 -9C3 -13 8 -12 8 -8C6 -10 3 -9 3 -4M-2.6 6L-5 13H5L2.6 6', 1.2)}${C(-5, -10, 0.7, 1, true)}${C(5, -10, 0.7, 1, true)}</g>`;
    MOTIFS[ID] = {
      band: [36, motifRules(36) + P('M0 3.6L9 10.4L18 3.6L27 10.4L36 3.6M0 10.4L9 3.6L18 10.4L27 3.6L36 10.4', 1.1) + [9, 27].map(x => C(x, 7, 1.2, 1, true)).join('') + P('M18 5.4L19.6 7L18 8.6L16.4 7ZM0 5.4L1.6 7L0 8.6M36 5.4L34.4 7L36 8.6', 0.9)],
      corner: P('M4 60V4H60M8 60V8H60M8 34H20V20H34V8M8 26H14V14H26V8', 1, 0.8) + flake(33, 33, 14, 1.3) + C(33, 33, 2, 1, true) + C(46, 14, 1.4, 1, true) + C(14, 46, 1.4, 1, true),
      pattern: [48, P(motifStar(24, 24, 15, 8.7, 6, -90), 0.9) + P(motifStar(24, 24, 8.7, 5, 6, -60), 0.7, 0.8) + P('M24 0V9M24 39V48M0 24H11M37 24H48', 0.8, 0.7) + [[0, 0], [48, 0], [0, 48], [48, 48]].map(([x, y]) => P(motifStar(x, y, 9, 5.2, 6, -90), 0.8)).join('')],
      emblem: C(32, 32, 29, 0.8) + C(32, 32, 26, 0.45) + motifRot(32, 32, 16, () => P('M29.6 5.2L32 9L34.4 5.2', 0.9)) + eagle(32, 32, 0.92),
    };
    if (typeof SKY !== 'undefined') {
      const G = 48, r = (x, y, w, q) => `M${x} ${y}h${w}v${q}h${-w}Z`, tower = (x, w, q) => r(x, G - q, w, q) + r(x - 1, G - q - 2, w + 2, 2) + [0, 1, 2].map(i => r(x - 1 + i * (w + 2) / 2.6, G - q - 4, (w + 2) / 5, 2)).join('');
      const poplar = (x, q) => `M${x} ${G}C${x - 2.6} ${G - q * 0.5} ${x - 1.4} ${G - q * 0.9} ${x} ${G - q}C${x + 1.4} ${G - q * 0.9} ${x + 2.6} ${G - q * 0.5} ${x} ${G}Z`;
      SKY[ID] = F(`M0 ${G}V38L20 27L32 33L58 10L66 14L72 9L104 34L128 24L146 33L168 16L176 20L182 15L212 36L240 30V${G}Z`, 0.26) + F('M48 19L58 10L66 14L72 9L82 17L76 16L72 20L66 17L60 21L56 17Z M160 23L168 16L176 20L182 15L190 21L184 20L180 24L172 21Z', 0.62)
        + F(r(20, G - 12, 96, 12) + [20, 42, 66, 90, 110].map((x, i) => tower(x, 8, [19, 17, 23, 17, 20][i])).join(''), 0.82)
        + F(`M132 ${G}V${G - 5}L166 ${G - 17}Q170 ${G - 18} 174 ${G - 17}L208 ${G - 5}V${G}H188C188 ${G - 11} 170 ${G - 19} 170 ${G - 14}C170 ${G - 19} 152 ${G - 11} 152 ${G}Z`, 0.75) + F([124, 128, 214, 219, 224, 229].map((x, i) => poplar(x, [15, 18, 20, 16, 19, 14][i])).join(''), 0.6);
    }
  }

  // ---------- arms: a round-topped steel shield under a ring of towers, with a carved bird on each side ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const STEEL = 'url(#hgSteel)', DARK = '#10161c', defs = `<linearGradient id="hgSteel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4fafc"/><stop offset=".35" stop-color="#a9b8c2"/><stop offset=".6" stop-color="#dfe8ed"/><stop offset="1" stop-color="#5d6d79"/></linearGradient>`;
    HERALD.NATION[ID] = {
      shape: 'heater', band: 'hpInlay', bandCol: '#24465c', metal: STEEL, charge: '#e6f1f5',
      crown: () => `<defs>${defs}</defs><path d="M31 25V15H34V12H37V15H40V12H43V15H45V8H48V5H52V8H55V15H57V12H60V15H63V12H66V15H69V25Z" fill="${STEEL}" stroke="${DARK}" stroke-width=".7"/><path d="M31.6 20.5H68.4" stroke="#24465c" stroke-width="2"/>${[36, 43, 50, 57, 64].map(x => `<circle cx="${x}" cy="20.5" r=".9" fill="#d7f0f7"/>`).join('')}<path d="M48 14v-2.4q2-2.4 4 0V14z" fill="${DARK}"/>`,
      sides: () => { const bird = `<path d="M0 34L-3 28C-10 26 -13 16 -10 6L-7 10L-6 2L-3 7L-1 -1C3 -5 8 -3 8 1L5 1.4C8 9 9 24 0 34Z" fill="${STEEL}" stroke="${DARK}" stroke-width=".7"/><path d="M-6.4 12C-6 20 -4 25 0 29M-3 10C-2 18 0 22 2 25" fill="none" stroke="#24465c" stroke-width="1"/><circle cx="3.6" cy="-.2" r=".8" fill="${DARK}"/>`; return `<g transform="translate(9 54)">${bird}</g><g transform="translate(91 54) scale(-1 1)">${bird}</g>`; },
      jewels: [[50, 98.5, 'hgTurq'], [21.5, 72, 'hgPearl'], [78.5, 72, 'hgPearl']],
    };
    Object.assign(HERALD.H, {
      Artuqids: ['#d9dee2', 'chevron', 'star8'], Urartians: ['#2a2018', 'orle', ''], Commagene: ['#5a2a14', 'chief', 'star8'], Osroene: ['#2f2a4a', 'quarterly', 'roundel'],
      Saltukids: ['#12323a', 'bend', 'star8'], Bagratids: ['#f0e6cf', 'pily', ''], 'Shah-Armens': ['#d9cfae', 'fess', 'lozenge'], Mengujekids: ['#3a1c0a', 'wavy', 'star8'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Artuqids: 'eagle', Urartians: 'lion', Commagene: 'mountain', Osroene: 'waves', Saltukids: 'dome', Bagratids: 'wall', 'Shah-Armens': 'gateArch', Mengujekids: 'horse',
    'Balak of Harput': 'pincer', 'Tigranes the Great': 'star', 'Argishti I': 'lion', 'Ammianus Marcellinus': 'wall', 'Shalmaneser III': 'cauldron', Menua: 'waves', 'Nasr al-Dawla': 'coin', 'Abgar the Great': 'scroll', 'Uzun Hasan': 'scales',
    'Thabit ibn Qurra': 'astrolabe', Suhrawardi: 'flame', Bardaisan: 'star', 'Ahmad Khani': 'pens', 'Lucian of Samosata': 'quill',
  });

  if (typeof MUSIC_SETS !== 'undefined') MUSIC_SETS[ID] = { peace: ['tur-peace-03', 'turk-1', 'tur-peace-02', 'irq-2'] };

  // ---------- the drawn scene: the bridge at Malabadi under the mountains, on a winter evening ----------
  if (typeof mapArt === 'function') {
    const others = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = ID + sx, n = v => +v.toFixed(1), rnd = k => { const v = Math.sin(k * 12.9898) * 43758.5453; return v - Math.floor(v); };
      const stars = Array.from({ length: 40 }, (_, i) => `<circle cx="${n(rnd(i + 1) * 240)}" cy="${n(rnd(i + 91) * 36)}" r="${i % 6 ? 0.35 : 0.7}" fill="#fff" opacity="${i % 3 ? 0.4 : 0.85}"/>`).join(''), snow = Array.from({ length: 60 }, (_, i) => `<circle cx="${n(rnd(i + 301) * 240)}" cy="${n(rnd(i + 401) * 98)}" r="${n(0.3 + rnd(i) * 0.6)}" fill="#fff" opacity="${n(0.25 + rnd(i + 7) * 0.5)}"/>`).join('');
      const poplar = (x, y, q) => `<path d="M${x} ${y}C${n(x - q * 0.13)} ${n(y - q * 0.5)} ${n(x - q * 0.06)} ${n(y - q * 0.9)} ${x} ${n(y - q)}C${n(x + q * 0.06)} ${n(y - q * 0.9)} ${n(x + q * 0.13)} ${n(y - q * 0.5)} ${x} ${y}Z"/>`;
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>
        <linearGradient id="${p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1622"/><stop offset=".45" stop-color="#2b4660"/><stop offset=".75" stop-color="#8fa8b8"/><stop offset="1" stop-color="#e6cdb8"/></linearGradient>
        <linearGradient id="${p}m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2f7fa"/><stop offset=".55" stop-color="#a9bac7"/><stop offset="1" stop-color="#5a6f80"/></linearGradient>
        <linearGradient id="${p}b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8cdb8"/><stop offset="1" stop-color="#7d776c"/></linearGradient>
        <linearGradient id="${p}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86a6b6"/><stop offset="1" stop-color="#1b3f52"/></linearGradient>
        <radialGradient id="${p}l"><stop offset="0" stop-color="#ffcf8a" stop-opacity=".8"/><stop offset="1" stop-color="#ffcf8a" stop-opacity="0"/></radialGradient></defs>
        <rect width="240" height="100" fill="url(#${p}s)"/>${stars}<circle cx="196" cy="20" r="6.4" fill="#f4f7f8"/><circle cx="193.6" cy="18.6" r="5.6" fill="#22394f"/>
        <path d="M0 74V52L22 38L36 46L66 14L76 21L82 16L112 46L132 34L150 47L176 24L186 30L192 25L222 50L240 44V74Z" fill="url(#${p}m)"/><path d="M66 14L60 36L70 30L68 48L80 34L88 50L82 16L76 21ZM176 24L170 42L180 38L184 52L192 40L200 48L192 25L186 30Z" fill="#6f879a" opacity=".55"/>
        <path d="M0 78V62L40 55L80 62L118 57L160 63L200 56L240 61V78Z" fill="#33485a"/><g fill="#1c2b38">${[14, 19, 25, 206, 212, 218, 226].map((x, i) => poplar(x, 78, [18, 24, 20, 22, 26, 19, 23][i])).join('')}</g>
        <path d="M0 76Q60 71 120 77T240 75V100H0Z" fill="#dfe8ed"/><path d="M88 100C96 90 92 82 108 76H132C126 84 146 90 158 100Z" fill="url(#${p}w)"/><path d="M112 80h14M108 86h22M104 93h34" stroke="#e8f4f8" stroke-opacity=".6" stroke-width=".7"/>
        <path fill-rule="evenodd" d="M46 82V73L112 45Q120 42.6 128 45L194 73V82H160C160 62 134 50 120 48.6C106 50 80 62 80 82ZM60 82V77Q63.6 71 67 77V82ZM172 82V77Q175.6 71 179 77V82Z" fill="url(#${p}b)" stroke="#4c473f" stroke-width=".5"/><path d="M46 73L112 45Q120 42.6 128 45L194 73" fill="none" stroke="#f3f7f8" stroke-width="1.3"/>
        ${[84, 156].map(x => `<circle cx="${x}" cy="64" r="8" fill="url(#${p}l)"/><path d="M${x - 1.1} 66v-2.6q1.1-1.5 2.2 0V66z" fill="#ffe2ae"/>`).join('')}<g fill="#22303b">${[98, 101.5, 105, 138].map((x, i) => `<path d="M${x} ${[47.6, 46.2, 44.8, 45.8][i]}c-.9 0-1.2 1-1.3 3.4h2.6c-.1-2.4-.4-3.4-1.3-3.4z"/><circle cx="${x}" cy="${[46.9, 45.5, 44.1, 45.1][i]}" r=".8"/>`).join('')}</g>${snow}</svg>`;
    };
  }

  // ---------- 3D towns: the grey keep and the mud-brick quarters that suit flat-roofed stone country. Each file loads once ----------
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need) {
    const need = MODELS3D.need, versions = MODELS3D.versions, MIX = { castle: ['gbr'], house: ['irq'], mine: ['gbr'], farm: ['irq'], village: ['irq'], town: ['irq'] };
    let asked = null;
    MODELS3D.versions = (id, piece) => id === ID ? [...new Set((MIX[piece] || []).flatMap(c => versions(c, piece)))] : versions(id, piece);
    MODELS3D.need = id => id !== ID ? need(id) : asked || (asked = Promise.all([...new Set(Object.values(MIX).flat())].map(c => need(c))).then(() => { MODELS3D.done[ID] = true; if (MODELS3D.onReady) MODELS3D.onReady(ID); }));
  }
})();
