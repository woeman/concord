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
    tigsnow:   { a: '#b9c0c0', b: '#d3d9d9', trees: { conifer: 1 }, dens: 0.08, hills: 0.7 },                    // bare stone and old snow, above the trees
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
    { n: 'Tigris', w: 1.0, p: [[70.6, 99.9],[72.1, 99.6],[73.1, 98.7],[74.5, 98.3],[75.6, 97.7],[76.9, 97.2],[78.1, 97.7],[79.4, 98.2],[80.5, 99.2],[81.3, 100.6],[82.4, 101.4],[84, 100.9],[85.3, 101.1],[86.6, 101.1],[88.5, 101.6],[90.1, 104.3],[91.8, 105.5],[92.4, 106.9],[91.5, 108.2],[92.9, 108.6],[94.2, 109.3],[93.9, 111.1],[93.8, 113.3],[95.8, 116.4],[97.4, 117],[99.6, 116.2],[103, 116],[104.3, 116.8],[106.1, 116.5],[107.2, 116.5],[109.3, 117.2],[110.4, 117.9],[111.7, 117.7],[113, 118.2],[114.4, 118.7],[116.1, 118.9],[118, 119],[120.8, 118.8],[123.2, 118.2],[125.1, 118.5],[126.8, 118.7],[127.6, 120.4],[127.8, 121.7],[128.5, 123],[127.9, 125.6],[127.9, 127.1],[129.2, 127.8],[131.9, 127.4],[133.5, 128.4],[134.9, 129.3],[136, 130.3],[137.3, 131.8],[138.8, 132.7],[138.7, 134.7],[139.2, 136.4]] },
    { n: 'Tigris', w: 1.0, p: [[139.6, 137.7],[140.1, 138.9],[141.3, 140.4],[142.5, 140.2],[142.4, 141.6],[143.1, 143.2],[144.1, 144.2],[145.6, 145.3],[147.2, 145.9],[147.9, 146.8],[149.7, 148],[151, 148.8],[149.6, 149.3],[148.7, 150.7],[147.8, 151.9],[147.7, 153.2],[149.5, 153.3],[151.4, 153.5],[152.5, 153.9],[153.1, 155.8],[154.8, 156.1],[155.8, 157],[157.1, 159.2],[157.5, 160.6],[158.9, 162.5],[159.4, 164.6],[160.1, 165.8],[160.3, 167.4],[160.3, 168.9],[160.8, 170.5],[159.9, 172.5],[159.7, 172.9]] },
    { n: 'Murat', w: 0.75, p: [[85.5, 92.6],[84.8, 93.5],[83.7, 94],[82.1, 93.5],[80.8, 93.4],[79.5, 93.3],[78.3, 93.4],[77.4, 92.2],[77.3, 90.8],[75.6, 90.1],[74.5, 89.2],[73.1, 88.6],[71.3, 87.8],[69.3, 87.3],[67, 86.7],[65.2, 86.9],[62.9, 87.3]] },
    { n: 'Murat', w: 0.75, p: [[165.7, 72.4],[166.5, 71.1],[167.5, 69.9],[167.5, 68.6],[165.2, 67.1],[162.6, 66.7],[161.2, 66],[160, 65.3],[158, 65.2],[155.6, 64.2],[154.2, 64.1],[153.3, 65.8],[152.1, 67],[151.4, 67.9],[149.9, 68.8],[148.1, 69.2],[146.8, 69.8],[146, 71.1],[144.5, 72.8],[143.1, 75.7],[143.2, 77],[142.9, 79.2],[141.6, 79.3],[140.2, 79.3],[139.1, 79.2],[137, 79.5],[135.7, 79.4],[134.1, 80.1],[132.8, 80.4],[131.8, 81.3],[130.6, 81.4],[129.5, 82],[127.9, 82.3],[125.7, 82.8],[123.7, 82.3],[122.3, 81.8],[121.5, 83.6],[121.7, 85.1],[121.3, 86.5],[121.8, 87.5],[120.4, 87.5],[119.7, 88.4],[118.1, 88.2],[116.8, 88.1],[115.1, 88.5],[114.2, 89.3],[113.6, 90.6],[109.8, 88.1],[108.9, 87],[107.5, 87.3],[104.9, 88.3],[103.6, 88.4],[101.9, 89.4],[101, 90.2],[99, 91.2],[97.8, 91.7],[93.9, 91.1],[92.7, 91],[91.6, 90.7],[89.7, 90.9],[88.6, 91.8],[86.8, 92.5]] },
    { n: 'Euphrates', w: 0.95, p: [[61.9, 89.1],[62.9, 87.3],[62.1, 86.5],[62.2, 85.2],[61.9, 83.4],[61.3, 82]] },
    { n: 'Euphrates', w: 0.95, p: [[55.5, 91.1],[55.3, 92.4],[54, 92.9],[53.2, 94.5],[53.2, 96.2],[53.7, 97.2],[54.9, 97.9],[57, 98.6],[58, 99.2],[60.2, 100],[62.1, 99.5],[63.3, 99.8],[64.4, 101.4],[66, 102.5],[68.5, 102]] },
    { n: 'Euphrates', w: 0.95, p: [[66.5, 114.4],[66.3, 115.8],[64.7, 117.1],[65.9, 117.9],[64.8, 118.5],[65.2, 119.6],[62.6, 120.1],[64.1, 121.3],[59.3, 122.1],[58.2, 123.2],[56.5, 125.2],[53.4, 126],[52.7, 125.7]] },
    { n: 'Euphrates', w: 0.95, p: [[119.8, 51.1],[119, 52.8],[117.9, 54],[117.1, 55.7],[115.9, 56.6],[110.6, 57.2],[108.1, 58.2],[105.7, 58.1],[104.5, 57.9],[103.3, 58.3],[98.5, 57.4],[96.9, 57.7],[95, 57.8],[92.3, 58.7],[91.4, 59.7],[92, 60.8],[93.2, 61.9],[94, 63.7],[93.3, 64.8],[92.5, 66.1],[92.4, 67.4],[90.6, 68.3],[88.3, 68.2],[86.5, 67.6],[83, 66],[81.3, 65.7],[80.2, 65],[78.4, 64.4],[76.6, 64.4],[75.1, 65],[74, 66.1],[72.1, 66.5],[70.3, 66.7],[67.9, 66.8],[66.4, 67.4],[64.9, 67.6],[63.2, 68.4],[62, 68.6],[61.1, 69.6],[60, 69.9],[57.9, 70.1],[56.6, 71.2],[55.2, 71.3],[54, 72],[53.3, 73.6],[54.5, 75],[55.9, 76.2],[57.9, 77.6],[58.4, 78.8],[60.1, 79.1],[60.7, 80.3],[61.3, 81.7]] },
    { n: 'Euphrates', w: 0.95, p: [[61.9, 89.1],[60.8, 90],[59.2, 89.9],[57.6, 90.8],[56.3, 90.6],[55.5, 91.1]] },
    { n: 'Euphrates', w: 0.95, p: [[68.5, 102],[69.7, 102.5],[70.1, 103.8],[69.4, 106.3],[71.7, 106],[72.4, 107.4],[71.7, 109.1],[70.1, 111.1],[68.8, 111.5],[68.1, 112.4],[67.8, 113.7],[66.4, 114.3]] },
    { n: 'Euphrates', w: 0.95, p: [[52.4, 125.8],[51.1, 126.8],[49.8, 126.8],[48.1, 127.4],[46.8, 127.3],[43.8, 128.6],[42.9, 129.7],[41.9, 132],[42.6, 132.9],[41.9, 133.8],[42.5, 135.2],[42.7, 136.4],[42.8, 137.9],[44.4, 138],[44.6, 139.4],[45.5, 140.6],[46.1, 142.5],[45.8, 143.4]] },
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
      const S = 4, W = M.W * S, H = M.H * S, m = document.createElement('canvas'); m.width = W; m.height = H; const q = m.getContext('2d'), im = q.createImageData(W, H), D = im.data, land = { tigsnow: 0.58, tigpine: 0.3, tigmeadow: 0.24 }, of = M.p.map(p => (PROV_LAND[ID][p.n] in land ? land[PROV_LAND[ID][p.n]] : p.h ? 0.2 : 0));
      const deep = new Float32Array(M.W * M.H); for (let y = 2; y < M.H - 2; y++) for (let x = 2; x < M.W - 2; x++) { let s = 0; for (let j = -2; j <= 2; j++) for (let i = -2; i <= 2; i++) { const v = G[(y + j) * M.W + x + i]; s += v && v < 255 ? of[v - 1] : 0; } deep[y * M.W + x] = s / 25; }
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = x / S, Y = y / S, k = (Y | 0) * M.W + (X | 0), v = G[k]; if (!v || v === 255 || !deep[k]) continue;
        const p = M.p[v - 1], town = Math.min(1, Math.max(0, (Math.hypot(X - p.lx, Y - p.ly) - 1.3) / 1.6)), n = soft(X * 0.23, Y * 0.23) * 0.55 + soft(X * 0.7 + 9, Y * 0.7) * 0.3 + soft(X * 2.1, Y * 2.1 + 5) * 0.15, a = Math.min(1, Math.max(0, (n - (0.86 - deep[k] * 0.75)) / 0.1)) * town, o = (y * W + x) * 4;
        D[o] = 222; D[o + 1] = 233; D[o + 2] = 244; D[o + 3] = 215 * a;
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
    const need = MODELS3D.need, versions = MODELS3D.versions, MIX = { castle: ['gbr'], mine: ['gbr'], farm: ['irq'], village: ['irq'], town: ['irq'] };
    let asked = null;
    MODELS3D.versions = (id, piece) => id === ID ? [...new Set((MIX[piece] || []).flatMap(c => versions(c, piece)))] : versions(id, piece);
    MODELS3D.need = id => id !== ID ? need(id) : asked || (asked = Promise.all([...new Set(Object.values(MIX).flat())].map(c => need(c))).then(() => { MODELS3D.done[ID] = true; if (MODELS3D.onReady) MODELS3D.onReady(ID); }));
  }
})();
