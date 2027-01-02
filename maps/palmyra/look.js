// Palmyra • colours, sights and light for the Syria board (id syr). Gold columns at first light, one green oasis, a rose desert, black lava.
// What each land shows, and what is a guess, is in NOTES.md and SOURCES.md. This file changes how the board looks and no rule.
(() => {
  const ID = 'syr';
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 9; EASY_RULES.HEAD[ID] = 1; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';
  // ---------- the seven kinds of ground: two colours, Vassalia's own trees, how many, how hilly, and where ----------
  const palettes = {
    oasis: ['#8c6a42', '#c79b62', { palm: 1 }, 0, 0, 'Palmyra|Damascus'],
    rose: ['#b06a46', '#e3a878', { palm: 1 }, 0, 0, 'Sergiopolis|Thelsee|Heliaramia|Eastern Desert'],
    gold: ['#a8724a', '#dcae7a', { olive: 1 }, 0, 0, 'Danaba|Nazala|Oresa'],
    barley: ['#b59a4e', '#dcc57a', { olive: .6, broad: .4 }, .05, 0, 'Emesa|Epiphania|Apamea|Ebla|Beroea|Hierapolis|Balikh|Resaina|Nagar'],
    river: ['#a97a54', '#d8b184', { palm: 1 }, 0, 0, 'Barbalissos|Nicephorium|Zenobia|Circesium|Dura-Europos|Mari|Thannouris'],
    coast: ['#5d7f45', '#93a866', { olive: .6, broad: .4 }, .12, 0, 'Laodicea|Antarados|Cyrrhus'],
    lava: ['#35323a', '#6d636a', { broad: 1 }, 0, 0, 'Trachonitis|Bostra|Desert of Safa'],
  };
  const lands = {};
  for (const [k, [a, b, trees, dens, hills, places]] of Object.entries(palettes)) { if (typeof BIOMES !== 'undefined') BIOMES[ID + k] = { a, b, trees, dens, hills }; places.split('|').forEach(p => lands[p] = ID + k); }
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = lands;
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { OAS: 'syrrose', ORO: 'syrbarley', NOR: 'syrbarley', EUP: 'syrriver', JAZ: 'syrbarley', SOU: 'syrlava' }, build: 'syrstone', landmark: 'ziggurat', accent: '#37B5AC', accent2: '#E3B564', sea: ['#14375e', '#1f6a86', '#4fb0ab'] };
  if (typeof BUILD !== 'undefined') BUILD.syrstone = { wall: '#dcb47c', roof: '#ecd3a2', roof2: '#b65a3a', tower: '#cf9d63', top: 'crenel', stone: '#c59a68', flat: 1, walls: ['#dcb47c', '#c98f5c', '#e8cfa0'] };

  // First light: the sun just up in the east and a little south, so that every column throws a long violet shade towards the west.
  if (typeof MAPLIGHT !== 'undefined' && MAPLIGHT) MAPLIGHT.LOOKS[ID] = {
    sun: [.80, .50, .34], sunCol: '#FFDFBC', sunK: 2.3, sky: ['#8f93c4', '#f6cdb4', '#8a5a48'], skyK: 1.0, haze: ['#a9a0c6', '#f4cdb0', .10], mist: ['#e9c2b4', .05], shade: [.90, .92, 1.22], glow: [1.05, 1.0, .93],
    water: ['#14375e', '#1f6a86', '#4fb0ab'], foam: .4, shine: ['#1d5a7c', '#f0c9a8', .3], land: [[.84, .82, .92], [.98, .94, .88], .4, .6], sat: 1.12, bank: ['#b9855a', '#5d3a33'], leaf: '#b9c070', wind: ['#f0cda4', '#dc9f70', '#a85f4a'], trees: ['palm', 'broad', 'olive'],
  };
  if (typeof MAPALIVE !== 'undefined' && MAPALIVE) {
    MAPALIVE.DAY[ID] = { sun: [.55, .78, .36], sunCol: '#fff0d2', sunK: 2.1, haze: ['#bcc6da', '#ffe4bd', .12], mist: ['#e9d8c4', 0], shade: [.94, .99, 1.1], glow: [1.03, 1, .97], hor: '#f2dcc0', dim: 1 };   // the morning goes on to a white noon, and the army has no shade
    MAPALIVE.LIFE[ID] = { smoke: [22, 2.1, .8, '#f0dccb', '#9a8296'], devils: [3, /Eastern Desert|Heliaramia|Sergiopolis/], walk: ['camel', 2, 6],
      birds: [{ way: 'swarm', n: 60, at: 'Palmyra', r: 7, up: 4.4, size: .27, body: '#3a2c38', tip: '#1a141c' }, { way: 'line', n: 11, at: 'Nicephorium', to: 'Mari', up: 3, size: .62, body: '#f7f2e8', tip: '#26201f' }, { way: 'wheel', n: 4, at: 'Danaba', r: 6, up: 5, size: .75, body: '#5a4030', tip: '#1d1512' }] };
  }

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      '--en:#5b2a63;--en2:#32173a;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#150a19;--c1:#1d0f22;--c2:#28152f;--c2b:#2f1a37;--c3:#392141;--c4:#4f3059;--c5:#6c4876;--k0:21,10,25;--k1:29,15,34',
      '--kg:217,166,78;--gold:#E3B564;--gold2:#F6DFA6;--gold-d:#A87434;--acc:#37B5AC;--mut:#CDBBC9;--parch:#F8EBCB',
    ].join(';') + '}' + `html[data-campaign=${ID}] :is(.drawer,.box,.advise,.events){background-color:#1d0f22}`;
    document.head.append(tag);
  }

  // Line ornaments of our own, after what Palmyra carved on its tombs and wove into its silks: the vine scroll, pearls, the date palm.
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const put = (x, y, k, a, body) => `<g transform="translate(${x} ${y}) rotate(${a}) scale(${k})">${body}</g>`, both = b => b + `<g transform="scale(-1 1)">${b}</g>`;
    // a vine leaf of five lobes, its stalk at 0,0 and its point upwards, about 20 high
    const vineleaf = F('M0 0C-3-2-7-1-9-4C-7-5-7-6-10-9C-7-10-5-10-4.5-11C-5-14-3-17 0-20C3-17 5-14 4.5-11C5-10 7-10 10-9C7-6 7-5 9-4C7-1 3-2 0 0Z');
    const grapes = [[-3.6, 3], [0, 2.4], [3.6, 3], [-1.9, 6.2], [1.9, 6.2], [0, 9.4]].map(([x, y]) => C(x, y, 1.95, 1, true)).join('');
    // the date palm: seven fronds, two bunches of dates, a ringed trunk. 0,0 is the crown
    const frond = (a, l, w) => put(0, 0, 1, a, F(`M0 0C${l * .22} ${-w * 1.5} ${l * .7} ${-w * 1.5} ${l} ${w * .9}C${l * .72} ${-w * .1} ${l * .4} ${w * .5} 0 0Z`));
    const palmtree = F('M-2.2-17C-7-14-7-5 0 0C7-5 7-14 2.2-17L0-20Z') + both(frond(-52, 19, 3.4) + frond(-16, 21, 3.6) + frond(22, 19, 3.4)) +
      both(P('M1.4 1Q5 3 5.6 7', 1) + [[4.2, 8.4], [7.2, 8.8], [5.7, 11.4]].map(([x, y]) => C(x, y, 1.75, 1, true)).join('')) + F('M-1.7 1H1.7L2.9 23H-2.9Z') + F('M-8 23C-4 21.5 4 21.5 8 23L9.5 25.6H-9.5Z');
    const pearls = (x, y, r, n, q) => motifRot(x, y, n, () => C(x, y - r, q, 1, true));
    const bloom = (x, y, r, n) => motifRot(x, y, n, () => F(`M${x} ${y - r * .24}C${x - r * .34} ${y - r * .5} ${x - r * .3} ${y - r * .96} ${x} ${y - r}C${x + r * .3} ${y - r * .96} ${x + r * .34} ${y - r * .5} ${x} ${y - r * .24}Z`)) + C(x, y, r * .17, 1, true);
    MOTIFS[ID] = {
      band: [40, motifRules(40) + P('M0 7C4 2.2 16 2.2 20 7S36 11.8 40 7', 1.05) + P('M17 4.9C20 2.6 23 3 22.6 5.2M37 9.1C40 11.4 43 11 42.6 8.8M-3 9.1C0 11.4 3 11 2.6 8.8', .75) + put(10, 3.6, .66, 0, grapes) + put(30, 10.6, .4, 0, vineleaf)],
      corner: P('M4 60V10Q4 4 10 4H60', 1.3) + P('M9 58V16Q9 9 16 9H58', .7, .7) + bloom(23, 23, 11, 10) + pearls(23, 23, 14, 18, 1) + P('M37 14C44 12 50 16 47 21C44 24 40 21 43 18M14 37C12 44 16 50 21 47C24 44 21 40 18 43', 1.1) + put(48, 13, .46, 80, vineleaf) + put(13, 48, .46, 190, vineleaf),
      pattern: [60, pearls(30, 30, 17, 20, 1.15) + C(30, 30, 14, .9, false, .8) + bloom(30, 30, 11, 8) + [[0, 0], [60, 0], [0, 60], [60, 60]].map(([x, y]) => bloom(x, y, 8, 4)).join('') + P('M30 0V9M30 51V60M0 30H9M51 30H60', .8)],
      emblem: C(32, 32, 30, .9, false, 1.1) + pearls(32, 32, 26.6, 28, 1.25) + C(32, 32, 23.4, .6, false, .7) + put(32, 29.5, .98, 0, palmtree),
    };
    // The city from the desert: tower tombs on their rise, the long colonnade, the three-bayed arch, the temple on its podium, palms.
    if (typeof SKY !== 'undefined') {
      const row = (x0, n, d, y, h) => Array.from({ length: n }, (_, i) => `M${x0 + i * d} 48V${y}h-.5v-1h2.6v1h-.5V48Z`).join('') + `M${x0 - 1} ${y - 1}V${y - 3}H${x0 + (n - 1) * d + 3}V${y - 1}Z`;
      const tower = (x, w, y) => `M${x} 48L${x + .5} ${y}H${x + w - .5}L${x + w} 48ZM${x - .5} ${y}v-1.4h${w + 1}v1.4Z`;
      const tree = (x, y, k) => `<g transform="translate(${x} ${y}) scale(${k})">` + F('M-.7 0L-.4 16H1L.6 0Z', .8) + [-165, -130, -90, -50, -15, 15, 165].map(a => `<g transform="rotate(${a})">${F('M0 0C2-2 6-2 8.6 1C6-.2 3 .8 0 0Z', .8)}</g>`).join('') + '</g>';
      SKY[ID] = F('M0 38L18 27L30 29L48 21L70 31L96 35L128 29L158 33L186 25L206 29L226 23L240 28V48H0Z', .24) +
        F(tower(9, 8, 16) + tower(21, 7, 22) + tower(31, 9, 11) + tower(44, 6, 25) + 'M4 48L12 41L40 39L54 43L58 48Z' + row(61, 11, 6, 28) +
          'M129 48V24H127.6V21.6H160.4V24H159V48H154.4V36a2.6 2.6 0 0 0-5.2 0V48H148.6V33a4.6 4.6 0 0 0-9.2 0V48H138.8V36a2.6 2.6 0 0 0-5.2 0V48ZM131 21.6V19H157V21.6Z' +
          row(165, 4, 5, 31) + 'M184 48V41H236V48ZM188 41V22H232V41H229V25H226V41H222V25H219V41H215V25H212V41H208V25H205V41H201V25H198V41H194V25H191V41ZM186 22V19.6H234V22ZM188 19.6' + Array.from({ length: 9 }, (_, i) => `M${188.4 + i * 4.9} 19.6v-2h1v-1.6h1.6v1.6h1v2Z`).join(''), .78) +
        tree(60, 33, .9) + tree(122, 30, 1.05) + tree(127, 35, .74) + tree(180, 31, 1) + tree(237, 30, 1.1);
    }
  }

  // The crest's own furniture. (HERALD.H and EMBLEM, the houses, are in look.js.)
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const gold = 'url(#hgGold)', edge = '#2a1208';
    HERALD.NATION[ID] = {
      shape: 'round', band: 'hpTurq', bandCol: '#32173a', metal: gold, charge: '#F8EBCB',
      // three palm fronds and two scrolls rising from a band of pearls
      crown: () => `<g stroke="${edge}" stroke-width=".9" stroke-linejoin="round" fill="${gold}"><path d="M50 23C44 15 45 5 50-2C55 5 56 15 50 23Z"/>` + [1, -1].map(q => `<g transform="translate(50 0) scale(${q} 1)"><path d="M1 23C2 12 10 4 20 3C16 7 17 9 13 11C15 13 11 14 9 16C10 19 5 19 1 23Z"/><path d="M4 24C10 15 22 11 33 15C28 16 28 19 23 18C22 21 17 20 15 22C12 25 8 23 4 24Z"/></g>`).join('') +
        `<path d="M27 21.5Q50 28.5 73 21.5L72 27.5Q50 34 28 27.5Z"/></g>` + [32, 38, 44, 50, 56, 62, 68].map(x => `<circle cx="${x}" cy="${(27.9 - ((x - 50) / 18) ** 2 * 2.9).toFixed(1)}" r="1.7" fill="${x === 50 ? '#37B5AC' : '#FFF6DF'}" stroke="${edge}" stroke-width=".5"/>`).join(''),
      // a vine climbing either side: leaf, grapes, leaf
      sides: () => [1, -1].map(q => `<g transform="translate(50 54) scale(${q * .89} .96)" stroke="${edge}" stroke-width=".7" stroke-linejoin="round"><path d="M17 41C34 37 45 22 43 4C43-4 40-10 37-14" fill="none" stroke="${edge}" stroke-width="3.6" stroke-linecap="round"/><path d="M17 41C34 37 45 22 43 4C43-4 40-10 37-14" fill="none" stroke="${gold}" stroke-width="2.2" stroke-linecap="round"/><g fill="${gold}">` +
        [[42, -2, 24, .52], [40, 20, 78, .56], [28, 35, 130, .5]].map(([x, y, a, k]) => `<path transform="translate(${x} ${y}) rotate(${a}) scale(${k})" stroke-width="1.3" d="M0 0C-3-2-7-1-9-4C-7-5-7-6-10-9C-7-10-5-10-4.5-11C-5-14-3-17 0-20C3-17 5-14 4.5-11C5-10 7-10 10-9C7-6 7-5 9-4C7-1 3-2 0 0Z"/>`).join('') + '</g><g fill="#7b3a8c">' + [[46, 9], [49.4, 9.6], [47.6, 12.6], [50.4, 13], [49, 16]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1.9"/>`).join('') + '</g></g>').join(''),
      jewels: [[50, 98.5, 'hgTurq'], [21.5, 74, 'hgTurq'], [78.5, 74, 'hgTurq']],
    };
  }

  // The title picture, drawn back to front as a painter would: sky, far range, tombs, the city against the sun, its oasis, the besiegers.
  // The sun stands behind the arch, so every stone is dark towards us with a bright edge, and each layer is paler the further off it is.
  if (typeof mapArt === 'function') {
    const previousArt = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return previousArt(id, sx);
      const uid = (id + sx).replace(/[^a-zA-Z0-9_-]/g, ''), ref = k => `url(#${uid}${k})`, n = v => +v.toFixed(2), times = (k, f) => Array.from({ length: k }, (_, i) => f(i)).join('');
      const rnd = (i, s = 0) => { const a = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return a - Math.floor(a); };
      const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)), mix = (a, b, t) => { const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
      const f = (d, c, x = '') => `<path d="${d}" fill="${c}" ${x}/>`, l = (d, c, w, o = 1) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-opacity="${o}" stroke-linecap="round" stroke-linejoin="round"/>`, g = (t, s) => `<g transform="${t}">${s}</g>`;
      const grad = (k, stops, a = 'x2="0" y2="1"') => `<linearGradient id="${uid}${k}" ${a}>${stops.map(([o, c, p]) => `<stop offset="${o}" stop-color="${c}"${p === undefined ? '' : ` stop-opacity="${p}"`}/>`).join('')}</linearGradient>`;
      const glow = (k, stops, a = '') => `<radialGradient id="${uid}${k}" ${a}>${stops.map(([o, c, p]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${p}"/>`).join('')}</radialGradient>`;
      const SUN = [151, 46], AIR = '#f2b183', RIM = '#ffe2a0', DUSK = '#3b2140';

      // ---- far off
      const ridge = (pts, base) => 'M' + pts.map(p => p.join(' ')).join('L') + `L240 ${base}H0Z`;
      const jag = (y, a, s, k) => times(k + 1, i => { const x = 240 * i / k; return `${i ? 'L' : 'M'}${n(x)} ${n(y(x) + a * (rnd(i, s) - .5) + a * .5 * Math.sin(i * .9 + s))}`; });
      const range = (y, a, s, k, c, x = '') => f(jag(y, a, s, k) + 'V70H0Z', c, x) ;
      const streak = (x, y, w, h, c, o) => f(`M${n(x - w / 2)} ${y}C${n(x - w * .25)} ${n(y - h * .9)} ${n(x - w * .1)} ${n(y - h * .35)} ${x} ${n(y - h * .8)}S${n(x + w * .28)} ${n(y - h * .3)} ${n(x + w / 2)} ${n(y + h * .1)}C${n(x + w * .2)} ${n(y + h * .55)} ${n(x - w * .2)} ${n(y + h * .5)} ${n(x - w / 2)} ${y}Z`, c, `opacity="${o}"`);
      const clouds = [[28, 13, 62, 2.4], [92, 8, 74, 2], [64, 19, 44, 1.5], [200, 10, 66, 2.4], [222, 20, 44, 1.7], [112, 25.5, 40, 1.2], [186, 28, 46, 1.2], [36, 27, 42, 1.2], [90, 32, 30, .9]].map(([x, y, w, h], i) => streak(x, y, w, h, y > 18 ? '#b8728a' : '#7f5488', .7) + streak(x + w * .05, n(y + h * .42), w * .7, h * .42, y > 18 ? '#ffd79a' : '#f0a287', .8) + streak(x - w * .16, n(y + h * 1.1), w * .4, h * .35, '#ffc08a', .45)).join('');

      // ---- stone against the light: a body, a bright right or left edge towards the sun, a bright top
      const block = (x, y, w, h, c, k = 1, side = x + w / 2 < SUN[0] ? 1 : -1) => f(`M${n(x)} ${n(y)}h${n(w)}v${n(h)}h${n(-w)}Z`, c) + f(`M${n(side > 0 ? x + w - .7 * k : x)} ${n(y)}h${n(.7 * k)}v${n(h)}h${n(-.7 * k)}Z`, RIM, 'opacity=".75"') + f(`M${n(x)} ${n(y)}h${n(w)}v${n(.42 * k)}h${n(-w)}Z`, RIM, 'opacity=".9"');
      const tomb = (x, y, w, h, t) => { const c = mix('#6d4058', AIR, t); return f(`M${x} ${y}L${n(x + w * .07)} ${n(y - h)}H${n(x + w * .93)}L${x + w} ${y}Z`, c) + f(`M${n(x + w * .8)} ${y}L${n(x + w * .77)} ${n(y - h)}H${n(x + w * .93)}L${x + w} ${y}Z`, RIM, 'opacity=".62"') + block(x - w * .04, y - h - w * .1, w * 1.08, w * .12, mix('#8a5560', AIR, t), .6, 1) + [0, .33, .6].map(q => f(`M${n(x + w * .02)} ${n(y - h * (.3 + q))}H${n(x + w * .97)}v.5H${n(x + w * .02)}Z`, RIM, 'opacity=".3"')).join('') + f(`M${n(x + w * .36)} ${y}v${n(-h * .17)}a${n(w * .12)} ${n(w * .12)} 0 0 1 ${n(w * .24)} 0V${y}Z`, DUSK, 'opacity=".75"') + f(`M${n(x + w * .4)} ${n(y - h * .5)}v${n(-h * .09)}a${n(w * .09)} ${n(w * .09)} 0 0 1 ${n(w * .18)} 0v${n(h * .09)}Z`, DUSK, 'opacity=".6"'); };
      const tombs = tomb(5, 54, 7.5, 21, .3) + tomb(17, 55.5, 5.4, 13.5, .42) + tomb(27, 54, 6.4, 17.5, .36) + tomb(38.5, 56, 4.4, 10, .5);

      // ---- the great street, drawn towards its vanishing point under the sun
      const V = [151, 59], at = (x, y, s) => [V[0] + x * s, V[1] + y * s];
      const pillar = (X, s, tall, t) => { // one column with its bracket and statue; s: how near
        const [x, y] = at(X, 15, s), top = at(X, -tall, s)[1], r = 2.15 * s, c = mix('#4a2a44', AIR, t), m = mix('#8a5257', AIR, t), b = top + 4.6 * s, q = y + (top - y) * .58;
        return f(`M${n(x - r * 1.5)} ${n(y)}h${n(r * 3)}v${n(-r * .6)}h${n(-r * .5)}v${n(-r * .6)}h${n(-r * 2)}v${n(r * .6)}h${n(-r * .5)}Z`, c) + f(`M${n(x - r)} ${n(y - r)}L${n(x - r * .84)} ${n(b)}H${n(x + r * .84)}L${n(x + r)} ${n(y - r)}Z`, c) + f(`M${n(x - r * .1)} ${n(y - r)}L${n(x)} ${n(b)}H${n(x + r * .84)}L${n(x + r)} ${n(y - r)}Z`, m) + f(`M${n(x + r * .5)} ${n(y - r)}L${n(x + r * .44)} ${n(b)}H${n(x + r * .84)}L${n(x + r)} ${n(y - r)}Z`, RIM, 'opacity=".92"') +
          f(`M${n(x - r * .84)} ${n(b)}C${n(x - r * .9)} ${n(b - r * 1.2)} ${n(x - r * 1.6)} ${n(b - r * 1.1)} ${n(x - r * 1.5)} ${n(top)}H${n(x + r * 1.5)}C${n(x + r * 1.6)} ${n(b - r * 1.1)} ${n(x + r * .9)} ${n(b - r * 1.2)} ${n(x + r * .84)} ${n(b)}Z`, m) + f(`M${n(x + r * .3)} ${n(b)}C${n(x + r * .5)} ${n(b - r)} ${n(x + r)} ${n(b - r)} ${n(x + r * .9)} ${n(top)}H${n(x + r * 1.5)}C${n(x + r * 1.6)} ${n(b - r * 1.1)} ${n(x + r * .9)} ${n(b - r * 1.2)} ${n(x + r * .84)} ${n(b)}Z`, RIM, 'opacity=".8"') +
          (s > .3 ? f(`M${n(x + r * .8)} ${n(q)}h${n(r * 1.9)}v${n(r * .5)}l${n(-r * 1.9)} ${n(r * .6)}Z`, m) + f(`M${n(x + r * 1.1)} ${n(q)}l${n(r * .2)} ${n(-r * 2)}q${n(r * .1)} ${n(-r * .8)} ${n(r * .5)} ${n(-r * .8)}t${n(r * .5)} ${n(r * .8)}l${n(r * .2)} ${n(r * 2)}Z`, c) + `<circle cx="${n(x + r * 1.8)}" cy="${n(q - r * 3.3)}" r="${n(r * .46)}" fill="${c}"/>` + l(`M${n(x + r * 2.3)} ${n(q - r * .3)}l${n(-r * .2)} ${n(-r * 1.8)}q0 ${n(-r * 1.1)} ${n(-r * .1)} ${n(-r * 1.3)}`, RIM, r * .22, .9) : ''); };
      const S = Array.from({ length: 15 }, (_, i) => 1 / (.75 + .27 * i)), air = s => Math.min(.72, .74 * Math.max(0, 1 - s) ** 1.5);
      const beam = (X, y0, y1, c, o = 1) => { const a = at(X, y0, 1.6), b = at(X, y1, 1.6), d = at(X, y1, S[14] * .97), e = at(X, y0, S[14] * .97); return f(`M${a.map(n)}L${e.map(n)}L${d.map(n)}L${b.map(n)}Z`, c, `opacity="${o}"`); };
      const rowOf = X => S.slice().reverse().map(s => pillar(X, s, 38, air(s))).join('') + beam(X, -43.5, -38, ref('beam')) + beam(X + 1.4, -45.2, -43.4, ref('beamlit')) + beam(X, -40.5, -40, RIM, .5);
      const shops = S.slice(0, 12).map((s, i) => { const q = S[i + 1], top = -[21, 29, 18, 26, 32, 22, 30, 20, 27, 24, 30, 22][i], X = -172, t = air(s), a = at(X, 15, s * 1.04), b = at(X, top, s * 1.04), c = at(X, top, q * 1.04), d = at(X, 15, q * 1.04), lit = i % 3 === 1, m = k => s + (q - s) * k, pane = (k0, k1, y0, y1, col, o) => f(`M${at(X, y0, m(k0)).map(n)}L${at(X, y1, m(k0)).map(n)}L${at(X, y1, m(k1)).map(n)}L${at(X, y0, m(k1)).map(n)}Z`, col, `opacity="${o}"`);
        return f(`M${a.map(n)}L${b.map(n)}L${c.map(n)}L${d.map(n)}Z`, mix(['#47294a', '#523050', '#3f2444'][i % 3], AIR, t)) + f(`M${b.map(n)}L${c.map(n)}L${at(X, top + 1.1, q * 1.04).map(n)}L${at(X, top + 1.1, s * 1.04).map(n)}Z`, RIM, 'opacity=".75"') + pane(.2, .62, 15, 0, lit ? '#ffb55e' : DUSK, lit ? .8 : n(.75 - i * .05)) + pane(.16, .7, 0, -1.6, '#b9705f', .7) + pane(.25, .42, -8, -13, i % 2 ? '#ffc476' : DUSK, .7) + pane(.6, .76, -8, -13, DUSK, .6); }).reverse().join('');

      // ---- the arch with three bays, and the sun in the middle one
      const bay = (x, w, h, y = 64) => `M${n(x - w / 2)} ${y}V${n(y - h + w / 2)}A${n(w / 2)} ${n(w / 2)} 0 0 1 ${n(x + w / 2)} ${n(y - h + w / 2)}V${y}Z`, A = [[151, 11.5, 25], [136.4, 6, 14], [165.6, 6, 14]];
      const wallOf = (dx, c, o = 1) => g(`translate(${dx} 0)`, f('M129 64V33H173V64Z' + A.map(a => bay(...a)).join(''), c, `fill-rule="evenodd" opacity="${o}"`));
      const arch = wallOf(1.5, '#ffcf87') + wallOf(.75, '#c77c5e') + wallOf(0, ref('arch')) + A.map(([x, w, h]) => l(`M${n(x - w / 2 - .7)} ${n(64 - h + w / 2)}A${n(w / 2 + .7)} ${n(w / 2 + .7)} 0 0 1 ${n(x + w / 2 + .7)} ${n(64 - h + w / 2)}`, '#ffdf9f', .5, .9)).join('') + [130.6, 142.6, 159.4, 171.4].map(x => f(`M${x - 1.1} 64V36h2.2V64Z`, '#7b4756') + f(`M${n(x < 151 ? x + .5 : x - 1.1)} 64V36h.6V64Z`, RIM, 'opacity=".85"') + f(`M${x - 1.8} 36.4L${x - 1.1} 38.6h2.2L${x + 1.8} 36.4Z`, '#b57560')).join('') +
        block(127.4, 33, 47.2, 2.3, '#8a5260', .8) + block(129.6, 27.6, 42.8, 5.4, '#6a3d55', .8) + block(128, 25.8, 46, 1.9, '#94595f', .8) + times(10, i => f(`M${n(132.4 + i * 4.1)} 31.8v-2.6h2.2v2.6Z`, '#4f2c49', 'opacity=".7"'));

      // ---- the temple on its high court, to the right
      const temple = f('M176 65V52.5H240V65Z', ref('court')) + f('M176 52.5H240v.6H176Z', RIM) + times(16, i => f(`M${177.5 + i * 4} 65v-8.5a1.2 1.2 0 0 1 2.4 0V65Z`, DUSK, 'opacity=".38"')) + f('M192.6 52.5V28.6H232.6V52.5Z', '#3f2443') + times(8, i => f(`M${n(193 + i * 5.45)} 52.5V29.6h2.3V52.5Z`, '#7d4a58') + f(`M${n(193 + i * 5.45)} 52.5V29.6h.75V52.5Z`, RIM, 'opacity=".95"') + f(`M${n(192.3 + i * 5.45)} 29.2h3.7l-.8 2.2h-2.1Z`, '#e5a84e')) + block(190.8, 26, 43.6, 3.2, '#8a5260', .9) + block(190.2, 24.9, 44.8, 1.2, '#a5675f', .9) + times(13, i => f(`M${n(190.8 + i * 3.42)} 24.9v-1.3h.7v-1.2h1.1v1.2h.7v1.3Z`, '#75455a') + l(`M${n(190.8 + i * 3.42)} 24.7v-1.1h.7v-1.2h1`, RIM, .28, .9)) + f('M189 52.5v-1.5h47v1.5Z', '#8f5960') + f('M189 51h47v.4H189Z', RIM);
      const homes = [[176.5, 7, 8], [183, 6, 10.5], [188, 7, 7.5], [110, 7, 6], [116, 6, 8.6], [121.4, 6.4, 6.4], [224, 8, 7], [231, 9, 10]].map(([x, w, h], i) => block(x, 66 - h, w, h + 2, mix('#5a3450', AIR, .12 + .16 * rnd(i)), .7) + f(`M${n(x + w * .4)} ${n(66 - h * .55)}h1v1.5h-1Z`, rnd(i, 2) > .4 ? '#ffc46e' : DUSK)).join('');

      // ---- palms. Every frond is a curved blade with its leaflets hanging from it
      const frond = (a, L, droop, c, w) => { const P = []; for (let i = 0; i <= 9; i++) { const t = i / 9; P.push([L * t * Math.cos(a), -L * t * Math.sin(a) + droop * L * t * t]); } const s = Math.cos(a) < 0 ? -1 : 1; let d = `M0 0L${P.map(p => p.map(n).join(' ')).join('L')}`; for (let i = 9; i > 0; i--) { const p = P[i], q = P[i - 1], k = L * .25 * Math.sin(Math.PI * Math.min(1, i / 9 * .82 + .16)); d += `L${n(p[0] - s * k * .1)} ${n(p[1] + k)}L${n((p[0] + q[0]) / 2)} ${n((p[1] + q[1]) / 2 + k * .22)}`; } return f(d + 'Z', c) + (w ? l(`M${P.slice(1).map(p => p.map(n).join(' ')).join('L')}`, w, L * .035, .85) : ''); };
      const palm = (x, y, h, c, rim, seed) => { const b = (rnd(seed) - .5) * h * .28, r = h * .036; return g(`translate(${x} ${y})`, f(`M${n(-r * 1.5)} 0C${n(-r)} ${n(-h * .4)} ${n(b - r)} ${n(-h * .7)} ${n(b - r * .8)} ${n(-h)}H${n(b + r * .8)}C${n(b + r)} ${n(-h * .7)} ${n(r)} ${n(-h * .4)} ${n(r * 1.5)} 0Z`, c) + (rim ? l(`M${n((x < SUN[0] ? 1 : -1) * r * 1.2)} 0C${n((x < SUN[0] ? 1 : -1) * r)} ${n(-h * .4)} ${n(b + (x < SUN[0] ? 1 : -1) * r)} ${n(-h * .7)} ${n(b + (x < SUN[0] ? 1 : -1) * r * .7)} ${n(-h)}`, rim, h * .016, .8) : '') + g(`translate(${n(b)} ${n(-h)})`, [200, -20, 172, 8, 148, 32, 122, 58].map((q, i) => frond((q + 10 * (rnd(i, seed) - .5)) * Math.PI / 180, h * (.5 + .08 * rnd(i, seed + 3)), .62 - .1 * (i % 2), c, i > 1 ? rim : 0)).join('') + [-1, 1].map(s => f(`M${n(s * h * .03)} 0q${n(s * h * .07)} ${n(h * .04)} ${n(s * h * .05)} ${n(h * .15)}q${n(-s * h * .06)} ${n(-h * .02)} ${n(-s * h * .05)} ${n(-h * .15)}Z`, '#b4582a')).join(''))); };
      const KIND = [['a', '#737a55', '#ffdc9c', 3], ['b', '#3c5a3a', '#ffcf80', 5], ['c', '#1b3327', '#ffc873', 8]], palms = KIND.map(([k, c, rim, s]) => [0, 1, 2].map(v => `<g id="${uid}${k}${v}">${palm(0, 0, 20, c, rim, s + v * 4)}</g>`).join('')).join('');
      const tree = (k, x, y, h, v) => `<use href="#${uid}${k}${v % 3}" transform="translate(${n(x)} ${n(y)}) scale(${n((x < SUN[0] ? 1 : -1) * h / 20)} ${n(h / 20)})"/>`;
      const grove = (k, count, x0, x1, y, h, s) => Array.from({ length: count }, (_, i) => [x0 + (x1 - x0) * (i + .7 * rnd(i, s)) / count, y + 2.4 * (rnd(i, s + 1) - .5), h * (.66 + .6 * rnd(i, s + 2)), i]).sort((a, b) => a[1] - b[1]).map(([x, yy, hh, i]) => tree(k, x, yy, hh, i)).join('');
      const scrub = (y, c, s, h = 3, rim) => { let d = `M-2 ${y + 14}V${y}`, e = '', x = -2, at0 = 0; for (let i = 0; x < 242; i++) { const w = 1.3 + 3.6 * rnd(i, s), k = h * (.35 + .95 * rnd(i, s + 1)) * (.7 + .5 * Math.sin(i * .37 + s)); d += `c${n(w * .1)} ${n(-k)} ${n(w * .8)} ${n(-k * 1.15)} ${n(w)} ${n(h * .7 * (rnd(i, s + 6) - .5) - at0)}`; if (rim && rnd(i, s + 2) > .45) e += `M${n(x + w * .3)} ${n(y - k * .8)}q${n(w * .3)} ${n(-k * .22)} ${n(w * .5)} ${n(k * .3)}`; x += w; at0 = h * .7 * (rnd(i, s + 6) - .5); } return f(d + `V${y + 14}Z`, c) + (rim ? l(e, rim, .3, .5) : ''); };

      // ---- the besiegers, nearly black, with the dawn along their edges
      const INKY = '#170c1b', tent = (x, y, w, h, t = 0) => { const c = mix(INKY, '#5d3346', t), s = x < SUN[0] ? 1 : -1, X = q => n(x + s * q * w); return f(`M${X(-.5)} ${y}L${X(-.44)} ${n(y - h * .3)}L${X(-.1)} ${n(y - h)}L${X(.36)} ${n(y - h * .94)}L${X(.56)} ${n(y - h * .28)}L${X(.6)} ${y}Z`, c) + f(`M${X(-.1)} ${n(y - h)}L${X(.36)} ${n(y - h * .94)}L${X(.56)} ${n(y - h * .28)}L${X(.16)} ${n(y - h * .3)}Z`, mix('#7d4038', '#b5695a', t)) + f(`M${X(.16)} ${n(y - h * .3)}L${X(.56)} ${n(y - h * .28)}L${X(.6)} ${y}H${X(.2)}Z`, mix('#4b2634', '#8a5050', t)) + l(`M${X(-.1)} ${n(y - h)}L${X(.36)} ${n(y - h * .94)}L${X(.56)} ${n(y - h * .28)}`, '#ffcf86', n(h * .028), .95) + f(`M${X(-.24)} ${y}L${X(-.12)} ${n(y - h * .74)}L${X(0)} ${y}Z`, '#09040b') + l(`M${X(-.1)} ${n(y - h)}v${n(-h * .1)}M${X(-.44)} ${n(y - h * .3)}L${X(-.68)} ${y}M${X(.56)} ${n(y - h * .28)}L${X(.78)} ${y}`, c, n(h * .022)); };
      const standard = (x, y, h, w) => { const T = y - h; return l(`M${x} ${y}V${n(T)}`, INKY, h * .022) + l(`M${n(x + h * .012)} ${y}V${n(T)}`, '#ffcf86', h * .006, .9) + f(`M${n(x - w / 2)} ${n(T + h * .1)}H${n(x + w / 2)}V${n(T + h * .36)}l${n(-w / 8)} ${n(h * .03)}l${n(-w / 8)} ${n(-h * .03)}l${n(-w / 8)} ${n(h * .03)}l${n(-w / 8)} ${n(-h * .03)}l${n(-w / 8)} ${n(h * .03)}l${n(-w / 8)} ${n(-h * .03)}l${n(-w / 8)} ${n(h * .03)}l${n(-w / 8)} ${n(-h * .03)}Z`, ref('cloth')) + l(`M${n(x - w * .6)} ${n(T + h * .1)}H${n(x + w * .6)}`, '#e6a550', h * .018) + f(`M${n(x - w * .3)} ${n(T + h * .19)}h${n(w * .6)}v${n(h * .025)}h${n(-w * .6)}ZM${n(x - w * .3)} ${n(T + h * .26)}h${n(w * .6)}v${n(h * .012)}h${n(-w * .6)}Z`, '#ffd68a', 'opacity=".8"') + f(`M${x} ${n(T - h * .07)}l${n(h * .022)} ${n(h * .05)}l${n(-h * .022)} ${n(h * .03)}l${n(-h * .022)} ${n(-h * .03)}Z`, '#ffd68a') + [.44, .5, .56].map(q => `<circle cx="${x}" cy="${n(T + h * q)}" r="${n(h * .022)}" fill="#8a5a2c" stroke="#ffcf86" stroke-width="${n(h * .006)}"/>`).join(''); };
      const guard = (x, y, h, s = 1, spear = true) => g(`translate(${x} ${y}) scale(${n(s * h / 20)} ${n(h / 20)})`, (spear ? l('M5.2 0V-26', INKY, .5) + f('M5.2-29.5l.8 2.6-.8 1.4-.8-1.4Z', '#ffcf86') : '') + f('M-2.9 0L-1.9-5.6-2.6-9C-3-12-2.8-14-1.4-15.2L1.6-15.2C3.2-14.4 3.6-12 3.2-9L2.8-5.6 3.9-.2H1.9L.7-4.8-.9 0Z', INKY) + f('M-2.2-15.2C-2.4-18 -1.4-19.5.3-19.5 1.9-19.5 2.5-18 2.2-16L2.9-14.9H-2.8Z', '#3a2430') + f('M-2.2-19.3C-1.8-22 2.2-22.4 3.3-19.9 2.4-20.3 1.9-19.9 1.5-19.3Z', '#b02a34') + f('M-6.4-13.4Q-4.2-14.3-2-13.4L-1.6-4Q-4.2-3-6.8-4Z', '#8a1e2a') + f('M-6.4-13.4Q-4.2-14.3-4.2-13.9V-3.4Q-5.6-3.5-6.8-4Z', '#4f1220') + '<circle cx="-4.2" cy="-8.7" r="1" fill="#f0b45a"/>' + l('M-6.4-13.4Q-4.2-14.3-2-13.4L-1.6-4M2.2-18.8C2.7-17.4 2.5-16.4 2.4-15.4M3.3-12.4C3.5-10 3-8 2.8-5.6L3.7-.6', '#ffcf86', .38, .95));
      const CAM = 'M-21-31C-23-25-22-20-24-14L-26-2L-28 0H-21.5L-20-13L-16-22L-15-13L-19-2L-20.5 0H-14L-11-13L-9.5-22C-4-20 4-20 9-22L10-12L8.5-2L7.5 0H13.5L14.5-12L16-20L18-12L20-2L19.5 0H25.5L24-3L22-14L22-25C26-26 30-29 32-34C34-40 33-45 35-48C38-47 42-47 44.5-48.5C45.5-50.5 43-52 40.5-52.5C39-55.5 35-56.5 32.5-54.5L31.5-57L30-53.5C27.5-50 28-45 26.5-41C25-37.5 22-36.5 19-37C14-39 10-46 2-46C-6-46-10-40-14-38C-18-37-20-35-21-31ZM-21-31C-25-29-26-25-26-20L-27.5-17L-26.5-22C-26-27-24-31-21-33Z';
      const camel = (x, y, h, s, silk, lit) => g(`translate(${x} ${y}) scale(${n(s * h / 57)} ${n(h / 57)})`, f(CAM, INKY) + f('M-15-27C-18-37-14-42-8-43L10-43C16-41 18-36 15-27C10-23-10-23-15-27Z', silk) + f('M-9-43C-9-49-4-52 1-52S10-49 10-43Z', mix(silk, '#000000', .35)) + l('M-15-34C-6-31 7-31 16-34M-6-43C-9-37-9-30-7-24.5M7-43C10-37 10-30 8-24.5', INKY, 1) + l('M-14-39C-11-43-8-43-8-43C-8-49-4-52 1-52S10-49 10-43C14-42 16-39 16.5-36', lit, 1, .95) + l('M19-37C22-36.5 25-37.5 26.5-41C28-45 27.5-50 30-53.5M32.5-54.5C35-56.5 39-55.5 40.5-52.5L44.5-49M-21-31C-20-35-18-37-15-38', lit, .9, .9) + l('M44-48.5C36-40 30-34 24-32', '#3a2024', .8));
      const driver = (x, y, h, s, c) => g(`translate(${x} ${y}) scale(${n(s * h / 20)} ${n(h / 20)})`, f('M-3 0C-2.8-5-3.4-10-2-14.6C-.8-16 .8-16 2-14.6C3-11 3.2-5 3.6 0Z', INKY) + f('M-3-.2C-2.8-5-3.2-10-2-14L1-6Z', c, 'opacity=".55"') + '<circle cx=".2" cy="-17.4" r="2.1" fill="#170c1b"/>' + f('M-2.2-17C-2.4-20.6 2.6-20.8 2.6-17.6L3-14.4-2.4-14.2Z', '#2a1622') + l('M2.4-19C3-17 2.8-15 2.4-14.4C3.2-11 3.2-5 3.6-.4', '#ffcf86', .4, .95) + l('M1.6-11L7-9.4M7.4-17V0', INKY, .8));
      const knoll = (d, c, w) => f(d + 'V101H0Z', c) + l(d, '#ffc27a', w, .8);

      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>` +
        grad('sky', [[0, '#3f3a72'], [.22, '#7c5388'], [.4, '#c97580'], [.54, '#f4a873'], [.66, '#ffd68d']]) + glow('sun', [[0, '#fffbe2', 1], [.08, '#fff0b8', .95], [.26, '#ffd083', .6], [.6, '#ff9f68', .2], [1, '#ff9f68', 0]], `gradientUnits="userSpaceOnUse" cx="${SUN[0]}" cy="${SUN[1]}" r="74"`) +
        glow('halo', [[0, '#fff8d6', .95], [.3, '#ffe3a0', .5], [.65, '#ffc27a', .16], [1, '#ffb070', 0]]) + glow('fire', [[0, '#ffe9a0', 1], [.2, '#ff9d3c', .7], [.55, '#e0482a', .22], [1, '#c02a2a', 0]]) + grad('smoke', [[0, '#d9b4c0', 0], [1, '#4a3048', .5]]) + grad('beam', [[0, '#4d2b46'], [.7, '#96605f'], [1, '#e2a27b']], 'x2="1" y2="0"') + grad('beamlit', [[0, '#ffcf86'], [1, '#ffe9b8']], 'x2="1" y2="0"') + grad('shop', [[0, '#3d2240'], [.7, '#8f5a62'], [1, '#e2a27b']], 'x2="1" y2="0"') +
        grad('arch', [[0, '#5d354f'], [.55, '#7d4957'], [1, '#b97661']]) + grad('court', [[0, '#764558'], [1, '#c48267']]) + grad('cloth', [[0, '#d23a35'], [.55, '#a81f2b'], [1, '#6a1222']]) +
        grad('street', [[0, '#ffe3a1'], [.3, '#eda873'], [1, '#8a4f54']]) + grad('sand', [[0, '#e49c72'], [1, '#6d3f50']]) + grad('mist', [[0, '#ffd9a2', 0], [.5, '#ffcf98', .62], [1, '#f7b98b', 0]]) + grad('cool', [[0, '#c7a6c0', 0], [.5, '#b898b8', .42], [1, '#b898b8', 0]]) +
        grad('pool', [[0, '#fff0bd'], [.4, '#6fd0c2'], [1, '#1f6f78']]) + grad('ray', [[0, '#fff3c0', .75], [.5, '#ffdf9a', .28], [1, '#ffdf9a', 0]]) + grad('foot', [[0, '#170c1b', 0], [1, '#0c0610', .9]]) +
        `<filter id="${uid}soft" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="1.5"/></filter>${palms}</defs>` +
        `<rect width="240" height="100" fill="${ref('sky')}"/>${times(16, i => `<circle cx="${n(240 * rnd(i, 7))}" cy="${n(14 * rnd(i, 8))}" r="${n(.16 + .16 * rnd(i, 9))}" fill="#fff" opacity="${n(.3 + .4 * rnd(i, 5))}"/>`)}${clouds}<rect width="240" height="100" fill="${ref('sun')}"/><circle cx="${SUN[0]}" cy="${SUN[1]}" r="5.4" fill="#fffdf0"/>` +
        range(x => 50 - 9 * Math.exp(-(((x - 40) / 46) ** 2)) - 7 * Math.exp(-(((x - 214) / 34) ** 2)), 2.6, 1, 60, '#d28c8a', 'opacity=".75"') + range(x => 55.5 - 7 * Math.exp(-(((x - 18) / 30) ** 2)) - 3 * Math.exp(-(((x - 232) / 20) ** 2)), 2, 4, 48, '#b16f78', 'opacity=".9"') +
        `<rect y="44" width="240" height="18" fill="${ref('mist')}"/>` + f('M0 54C12 50 30 51 46 55.5S90 60 130 61H240V76H0Z', ref('sand')) + tombs + `<rect x="-4" y="49" width="100" height="12" fill="${ref('mist')}" filter="${ref('soft')}"/>` +
        homes + temple + `<rect x="174" y="54" width="70" height="15" fill="${ref('mist')}"/>` + arch + `<circle cx="${SUN[0]}" cy="${SUN[1]}" r="27" fill="${ref('halo')}"/>` +
        f(`M147 63.5H155L186 84H-10V74Z`, ref('street')) + S.slice(0, 9).map(s => { const a = at(-118, 15, s), b = at(-118, 15, s * .9); return f(`M${a.map(n)}L${n(a[0] - 26 * s)} ${n(a[1] + 9 * s)}L${n(b[0] - 30 * s)} ${n(b[1] + 9 * s)}L${b.map(n)}Z`, '#5a3048', 'opacity=".5"'); }).join('') + shops + rowOf(-150) + `<g opacity=".97">${rowOf(-118)}</g>` +
        f('M146 62H156L196 92H92Z', ref('ray'), `filter="${ref('soft')}"`) +
        `<rect x="-4" y="60" width="248" height="16" fill="${ref('mist')}" filter="${ref('soft')}"/>` +
        scrub(73, '#7f7a55', 1, 2, '#ffd690') + grove('a', 17, 70, 244, 75, 12, 2) + `<rect x="-4" y="68" width="248" height="11" fill="${ref('mist')}" filter="${ref('soft')}" opacity=".8"/>` +
        scrub(78, '#3f5a3c', 3, 2.6, '#f5c070') + grove('b', 8, 30, 112, 80.5, 16, 5) + grove('b', 7, 158, 244, 80.5, 17, 11) + f('M96 81C112 78.6 150 78.4 168 80.4S176 84.6 148 85.4S84 84.4 96 81Z', ref('pool')) + times(7, i => l(`M${n(112 + i * 8)} ${n(80.6 + 2.6 * rnd(i, 3))}h${n(4 + 6 * rnd(i, 4))}`, '#fffbe0', .3, .8)) +
        `<rect x="-4" y="76" width="248" height="10" fill="${ref('cool')}" filter="${ref('soft')}"/>` + scrub(85, '#1f3a2c', 6, 2.4, '#e0a860') + [[5, 88, 27, 0], [17, 90, 19, 1], [222, 90, 21, 2], [235, 88, 31, 0], [212, 89, 15, 1]].map(([x, y, h, s]) => tree('c', x, y, h, s)).join('') +
        knoll('M0 88C26 84.6 52 85.4 78 88.4S132 92 164 89.6S212 86.4 240 87.6', '#41233a', .3) + tent(96, 90.4, 11, 7, .55) + tent(110, 91.2, 11, 7, .5) + tent(82, 89.8, 10, 6.4, .6) + standard(103, 90.5, 15, 3.6) + guard(119, 91.6, 6.4, 1) + guard(124, 91.8, 6.4, -1) +
        `<rect x="-4" y="84" width="248" height="10" fill="${ref('cool')}" filter="${ref('soft')}" opacity=".7"/>` +
        camel(206, 93.4, 15, -1, '#8f1f35', '#ffd08a') + camel(187, 94.2, 15.6, -1, '#1f7d7a', '#ffd08a') + camel(167, 95, 16.2, -1, '#b9791d', '#ffd08a') + driver(153, 95.6, 10, -1, '#8f1f35') +
        knoll('M0 92.4C18 89.6 44 90 66 93.4S120 98.6 152 96.6S214 92.4 240 94.2', INKY, .36) +
        tent(21, 94, 27, 18) + tent(50, 95, 22, 14.5) + standard(37, 95, 34, 7.6) + standard(64.5, 96, 25, 5.8) + guard(71, 96.8, 12.6, 1) + guard(77.5, 97.4, 12.6, 1) + guard(84, 97.8, 12.6, 1) + f('M99 91C94 84 105 80 99 71C95 64 103 60 100 50C107 60 100 65 103 71C109 80 99 84 102 91Z', ref('smoke'), `filter="${ref('soft')}"`) + `<ellipse cx="100.5" cy="94" rx="17" ry="9" fill="${ref('fire')}"/>` + f('M97.4 97C96.4 94 98.6 93 98.4 90.4C99.8 91.4 99.8 92.6 100.2 93.2C100.8 91.6 101 90 100.4 88C102.8 89.8 102.2 92.4 103 93.4C103.6 94.6 103.6 96 103 97Z', '#ffb13d') + f('M98.9 97C98.6 95 99.8 94.6 99.9 93.2C101 94 100.8 95 101.3 95.2C102 96 101.7 96.6 101.6 97Z', '#fff0b4') + l('M96 97.4L104.4 96.2M96.4 96.2L104.6 97.5', '#2a1018', .9) + guard(91, 97.9, 11.4, -1, false) + guard(110.5, 97.9, 11, -1)+
        `<rect y="88" width="240" height="12" fill="${ref('foot')}"/></svg>`;
    };
  }

  // The houses' shields: [dark ground, division, small charge], and the emblem for each name.
  if (typeof HERALD !== 'undefined' && HERALD.H) Object.assign(HERALD.H, {
    Palmyrenes: ['#4a0a46', 'orle', 'star8'], Emesa: ['#6a4300', 'chief', 'roundel'], 'Aram-Damascus': ['#0d2a78', 'quarterly', ''], Mari: ['#04464a', 'wavy', ''],
    Nagar: ['#0c4020', 'chevron', 'lozenge'], Nabataeans: ['#6e2d06', 'pily', ''], Hamdanids: ['#6b1c44', 'bend', 'star8'], Seleucids: ['#5c0a0c', 'gyronny', ''],
  });
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Palmyrenes: 'column', Emesa: 'sun', 'Aram-Damascus': 'chariot', Mari: 'river', Nagar: 'mound', Nabataeans: 'camel', Hamdanids: 'sword', Seleucids: 'elephant',
    Odaenathus: 'lion', Hazael: 'chariot', 'Seleucus I': 'elephant', Zabdas: 'helmR', Zabbai: 'spear', 'Yahdun-Lim': 'fortress', Zenobia: 'crown', 'Iblul-Il': 'bow',
  });

  // ---------- where the sights stand, and the lines on the ground (cells). Written here by build/terrain.py from build/seats.json and build/lines.json ----------
  const pads = /*seats*/{"Palmyra":{"colonnade":[94,127.5,10.2,0.0],"bel":[111,127.5,5.8,0.0],"tombs":[92.5,116.8,3.5,0.0],"oasis":[104.5,139.5,5.4,0.0]},"Emesa":{"emesa":[49,128,5.2,0.0]},"Epiphania":{"hama":[47.5,96.5,4.4,0.0]},"Apamea":{"apamea":[38,85,4.9,0.0]},"Laodicea":{"laodicea":[18,88,4.3,0.0]},"Antarados":{"antarados":[20.5,110.5,4.0,0.0]},"Ebla":{"ebla":[58,74,4.6,0.0]},"Beroea":{"beroea":[64.5,60.5,4.8,0.0]},"Cyrrhus":{"cyrrhus":[63.5,43.5,4.0,0.0]},"Hierapolis":{"hierapolis":[98,43,4.6,0.0]},"Barbalissos":{"castle2":[90.5,74,3.0,0.0]},"Nicephorium":{"raqqa":[128,73.5,4.2,0.0]},"Balikh":{"beehives":[134,42,4.4,0.0]},"Sergiopolis":{"rusafa":[122,87,4.9,0.0]},"Zenobia":{"halabiye":[149,80.5,4.9,0.0]},"Circesium":{"circesium":[185,84,4.0,0.0]},"Dura-Europos":{"dura":[170,109.5,5.5,0.0]},"Mari":{"mari":[169.5,131,4.8,0.0]},"Resaina":{"springs":[153.5,29.5,4.2,0.0]},"Thannouris":{"farm":[171,60,3.0,0.0]},"Nagar":{"nagar":[204,33,4.8,0.0]},"Oresa":{"station":[131,114.5,4.4,0.0]},"Danaba":{"quarry":[83.5,110.5,4.0,0.0]},"Nazala":{"camp":[71,145,4.9,0.0]},"Damascus":{"damascus":[28.5,166,5.6,0.0]},"Thelsee":{"caravan":[55,169.5,3.9,0.0]},"Trachonitis":{"trachon":[38,187.5,4.5,0.0]},"Bostra":{"bostra":[35.5,205.5,5.2,0.0]},"Desert of Safa":{"safa":[86,181.5,5.6,0.0]},"Heliaramia":{"camp":[94,158.5,6.0,0.0],"siege":[85.0,147.6,4.2,0.0]},"Eastern Desert":{"tents":[131,148,4.2,0.0]}}/*end*/;
  const AROUND = /*around*/[["town",88,-6,3.4],["village",64,-24,2.6],["village",97,-38,2.6],["farm",108,-14,2.4],["village",128,6,2.6],["farm",150,4,2.4],["farm",50,2,2.3],["castle1",38,8,2.1],["village",30,-50,2.6],["town",-8,-54,3.2],["village",-50,-62,2.6],["village",-92,-66,2.6],["town",232,38,3.2],["village",246,26,2.5],["farm",216,28,2.4],["village",262,40,2.5],["village",192,150,2.6],["town",218,165,3.2],["village",241,191,2.6],["farm",205,171,2.4],["village",274,184,2.6],["town",300,204,3.2],["tents",196,118,2.9],["tents",226,128,2.9],["tents",150,168,2.9],["tents",176,192,2.9],["tents",126,206,2.9],["market",156,200,2.2],["caravan",246,161,3.4],["tents",262,120,2.9],["castle2",208,84,2.2],["tents",226,74,2.9],["village",29,220,2.6],["farm",40,212,2.3],["castle2",72,206,2.1],["village",46,276,2.6],["town",13,145,2.7],["village",1,158,2.3],["town",-1,196,3.0],["village",-7,224,2.5],["farm",29,138,2.0],["village",13,172,2.2],["village",30,182,2.3],["town",-70,88,3.0],["village",-98,104,2.5]]/*end*/; // the villages beyond the board: what, x, z, half its width
  const LINES = /*lines*/{"water":{"Euphrates":[[81,8],[84,22],[87.5,34],[89.5,46],[95,57],[104,63.5],[116,66.5],[128,65.6],[137,69.2],[143,75.6],[149,77.3],[154,77.9],[160,79.6],[168,83.4],[175,86.2],[181,86.5],[187.6,86.0],[191.2,89.6],[188.5,96.5],[181,101],[176,106.5],[175.4,113],[171.5,119],[166,125],[164.6,131],[167,138],[174,146]],"Khabur":[[157.5,30.6],[166,34.5],[174.5,38.5],[180,46],[181.2,58],[179.4,69],[180.6,79],[181.6,86.3]],"Orontes":[[43.6,128],[37.4,122],[36.4,112],[41.5,105],[48.5,103],[50.8,99.6],[43.4,95],[44.6,91],[42.6,88.1],[33.6,88],[30.2,83],[28.7,74],[28.4,66],[30,57],[28,48]],"Barada":[[8,157],[15,158],[20,163],[24,165.5],[33,166.4],[38,170],[43,171.5]]},"width":{"Euphrates":0.92,"Khabur":0.52,"Orontes":0.5,"Barada":0.27},"strip":{"Euphrates":4.4,"Khabur":2.7,"Orontes":2.5,"Barada":2.2},"roads":[[[84,128.6],[75,127],[65,124.2],[54.4,128.6]],[[75,127],[67,133.5],[62.5,140],[56.5,146.5],[47,154],[40,160.5],[34.4,165]],[[103,121.5],[109,113],[111.5,101],[115.5,92.8],[122,92.4],[128.6,88.5],[129.4,82],[128.4,77.6]],[[109,113],[119,110.5],[125,115.5],[131,116.6],[139,116],[149,111.2],[157,110.4],[164.4,110.2]],[[30,171.8],[31,180],[31.2,190],[34.5,196],[36.5,200.6]]],"siege":[[[76.4,146.2],[80.5,149.5],[86.6,153.6]],[[101,155],[108,147.6],[117,143.5],[124,137]]],"gardens":[[105,140.5,8.4,6.0],[116.5,133,4.6,5.2],[92,138,6.5,3.0],[28.5,166,8.6,8.0],[39,169,5,4]],"salt":[[126.5,139.5,6.2,3.4]],"cones":[[21,193.5,4.2,2.3],[31.5,193,2.6,1.3],[62,186,4.3,2.5],[72,189.5,3.2,1.8],[78,170.5,3.4,2.0],[90,171.5,2.9,1.5],[56,203.5,4.4,2.7],[48,205.5,2.8,1.5],[96,177,2.7,1.5]],"bays":[[16.0,88.3,3.2,4.0,9.5],[18.2,110.6,3.1,4.2,12.5]],"reaches":{"Dura-Europos":[[0.56,-0.62],[0.66,-0.74],[0.8,-0.76],[0.94,-0.7],[0.985,-0.44],[0.965,-0.14],[0.985,0.18],[0.95,0.48],[0.93,0.68],[0.8,0.75],[0.66,0.72],[0.58,0.62],[0.66,0.4],[0.66,0.15],[0.56,-0.1],[0.54,-0.38]],"Zenobia":[[-0.97,0.36],[-0.74,0.42],[-0.48,0.475],[-0.1,0.49],[0.3,0.5],[0.7,0.475],[0.9,0.34],[1.0,0.4],[0.98,0.62],[0.8,0.76],[0.4,0.8],[-0.1,0.775],[-0.6,0.8],[-0.9,0.7],[-1.0,0.52]],"Mari":[[-0.6,-0.66],[-0.54,-0.52],[-0.62,-0.3],[-0.655,-0.05],[-0.63,0.2],[-0.62,0.42],[-0.52,0.58],[-0.56,0.68],[-0.72,0.68],[-0.85,0.52],[-0.92,0.28],[-0.965,0.06],[-0.97,-0.16],[-0.93,-0.36],[-0.88,-0.52],[-0.78,-0.68]],"Circesium":[[-0.52,0.7],[-0.66,0.75],[-0.84,0.7],[-0.94,0.42],[-0.975,0.05],[-0.96,-0.32],[-0.84,-0.6],[-0.55,-0.735],[-0.1,-0.755],[0.38,-0.74],[0.8,-0.68],[0.98,-0.56],[0.975,-0.4],[0.8,-0.37],[0.4,-0.44],[0.0,-0.46],[-0.34,-0.43],[-0.48,-0.26],[-0.5,0.05],[-0.47,0.4]]}}/*end*/;
  const curve = (pts, n = 12) => { const p = [pts[0], ...pts, pts[pts.length - 1]], o = []; for (let i = 1; i < p.length - 2; i++) for (let k = 0; k < n; k++) { const t = k / n; o.push([0, 1].map(c => .5 * (2 * p[i][c] + (p[i + 1][c] - p[i - 1][c]) * t + (2 * p[i - 1][c] - 5 * p[i][c] + 4 * p[i + 1][c] - p[i + 2][c]) * t * t + (3 * p[i][c] - p[i - 1][c] - 3 * p[i + 1][c] + p[i + 2][c]) * t ** 3))); } o.push(pts[pts.length - 1]); return o; };
  const scenery = { field: null, plate: null, shelf: null, around: null, far: null }, hash = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
  const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), p = hash(i, j), q = hash(i + 1, j), r = hash(i, j + 1), s = hash(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; };
  const unroll = g => { const G = []; const c = atob(g); for (let i = 0; i < c.length; i += 2) for (let k = 0, v = c.charCodeAt(i), n = c.charCodeAt(i + 1); k < n; k++) G.push(v); return G; };

  // ---------- the painted ground and the raised land (land/, made by build/terrain.py) ----------
  const grab = async (folder, name) => { const r = await fetch(new URL('../land/' + name, folder).href); if (!r.ok) throw new Error(name + ' ' + r.status); return r; };
  async function landscape(folder) {
    try {
      const pic = async name => { const url = URL.createObjectURL(await (await grab(folder, name)).blob()), im = new Image(); try { im.src = url; await im.decode(); return im; } finally { URL.revokeObjectURL(url); } };
      const [plate, bytes, view, lie] = await Promise.all([pic('ground.webp'), grab(folder, 'relief.bin').then(r => r.arrayBuffer()), pic('around.webp').catch(() => null), grab(folder, 'around.bin').then(r => r.arrayBuffer()).catch(() => null)]), b = MAPS[ID]; if (bytes.byteLength !== (2 * b.W + 1) * (2 * b.H + 1)) throw new Error('relief does not fit the board');
      scenery.plate = plate; scenery.field = new Uint8Array(bytes); if (view && lie) scenery.around = { view, lie };
    } catch (e) { console.warn('Palmyra: plain ground instead', e); }
  }
  // each land is raised on its own, so a land that is picked up takes its hills with it; the edge of every land stays flat for the border
  const LOW = -.034;
  function heightAt(x, z) {
    const a = scenery.field; if (!a || x < 0 || z < 0 || x >= MAPD.W || z >= MAPD.H) return 0; const n = 2 * MAPD.W + 1, u = Math.floor(x * 2), w = Math.floor(z * 2), j = w * n + u, h = q => a[q] ? a[q] / 24 : LOW, p = 2 * x - u, r = 2 * z - w, l = h(j), b = h(j + 1), c = h(j + n), d = h(j + n + 1);
    return Math.max(0, p + r < 1 ? l + (b - l) * p + (c - l) * r : d + (b - d) * (1 - r) + (c - d) * (1 - p));
  }
  function raiseGround(v) {
    if (!scenery.field) return; const T = THREE, w = MAPD.W, n = 2 * w + 1, a = scenery.field, G = unroll(MAPS[ID].g), quads = v.tiles.map(() => []);
    G.forEach((id, t) => { const l = quads[id - 1]; if (!l) return; const q = 2 * ((t % w) + Math.floor(t / w) * n); for (const j of [q, q + 1, q + n, q + n + 1]) if (a[j] || a[j + 1] || a[j + n] || a[j + n + 1]) l.push(j); });
    quads.forEach((ls, i) => {
      if (!ls.length) return; const t = v.tiles[i], old = t.mesh.geometry, cap = old.groups[0], sides = old.groups[1]; if (!cap || !sides || old.index || old.userData.raised) return;
      const ids = new Map(), pts = [], uvs = [], extra = [], start = old.attributes.position.count, vert = j => { if (ids.has(j)) return ids.get(j); const x = (j % n) * .5, z = Math.floor(j / n) * .5, k = start + pts.length / 3; ids.set(j, k); pts.push(x, t.top + (a[j] ? a[j] / 24 : LOW), z); uvs.push(x, -z); return k; };
      for (const j of ls) extra.push(vert(j), vert(j + n), vert(j + 1), vert(j + 1), vert(j + n), vert(j + n + 1));
      const g = new T.BufferGeometry(), ix = [], join = (key, more, size) => { const b = old.attributes[key].array, f = new Float32Array(b.length + more.length); f.set(b); f.set(more, b.length); g.setAttribute(key, new T.BufferAttribute(f, size)); }; join('position', pts, 3); join('uv', uvs, 2);
      for (let k = 0; k < cap.count; k++) ix.push(k + cap.start); for (const k of extra) ix.push(k); const end = ix.length; for (let k = 0; k < sides.count; k++) ix.push(k + sides.start);
      g.setIndex(ix); g.addGroup(0, end, 0); g.addGroup(end, sides.count, 1); g.computeVertexNormals(); g.attributes.normal.array.set(old.attributes.normal.array); g.computeBoundingSphere(); g.userData.raised = true; t.mesh.geometry = g; old.dispose();
    });
  }

  // the rose sun and the violet sky grey every green, so leaves are given some of their colour back
  const leafy = m => { m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
    { vec3 c = diffuseColor.rgb; float k = smoothstep(.98, 1.25, c.g / max(c.r, .001)) * smoothstep(1.4, 1.95, c.g / max(c.b, .001)); diffuseColor.rgb = mix(c, max(vec3(0.), mix(vec3(dot(c, vec3(.3, .59, .11))), c, 1.42)) * vec3(.98, 1.12, .82), k); }`); }; return m; };

  // ---------- what grows and lies about: date palms, orchard trees, brush, stones. One mesh for each land, so that it lifts with the land ----------
  function plant(v) {
    const { sin, cos, hypot, floor, PI } = Math, tau = PI * 2, W = MAPD.W, H = MAPD.H, G = unroll(MAPD.g), cells = v.tiles.map(() => []); G.forEach((id, k) => cells[id - 1] && cells[id - 1].push(k));
    const water = Object.entries(LINES.water).map(([n, p]) => [LINES.width[n], LINES.strip[n], curve(p)]), ways = [...LINES.roads, ...LINES.siege].map(p => curve(p)), near = (l, x, z) => { let b = 1e9; for (const [u, w] of l) { const d = (u - x) ** 2 + (w - z) ** 2; if (d < b) b = d; } return Math.sqrt(b); };
    const wet = new Float32Array(W * H).fill(9), bank = new Uint8Array(W * H), way = new Float32Array(W * H).fill(9), stain = (A, l, f, r) => { for (const [x, z] of l) for (let b = floor(z - r); b <= z + r; b++) for (let a = floor(x - r); a <= x + r; a++) if (a >= 0 && b >= 0 && a < W && b < H) f(b * W + a, hypot(a + .5 - x, b + .5 - z)); };
    for (const [w, s, l] of water) stain(wet, l, (k, d) => { wet[k] = Math.min(wet[k], d - w); if (d < s * .86) bank[k] = 1; }, 6); for (const l of ways) stain(way, l, (k, d) => { way[k] = Math.min(way[k], d); }, 3);
    const garden = (x, z) => LINES.gardens.some(([a, b, r, s]) => hypot((x - a) / r, (z - b) / s) < .97);
    const dye = new Map(), C0 = (k, f) => { if (!dye.has(k)) dye.set(k, new THREE.Color(k).convertSRGBToLinear()); const c = dye.get(k); return [f * c.r, f * c.g, f * c.b]; };
    const mat = leafy(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, side: THREE.DoubleSide }));
    //            how many tries at: palm, tree, poplar, brush, stones, grass; stone colours; the most triangles
    const PLAN = { oasis: [170, 60, 0, 60, 14, 30, [0xa9764a, 0xc99a68], 8200], rose: [0, 0, 0, 16, 60, 46, [0x9c5636, 0xc4835a], 1500], gold: [0, 8, 0, 34, 90, 40, [0x9a6436, 0xc99a5e], 2300], barley: [0, 46, 14, 30, 22, 40, [0x94804f, 0xbfaa74], 2300], river: [70, 16, 10, 40, 40, 30, [0x92623f, 0xc49a6e], 2600], coast: [0, 150, 24, 60, 30, 20, [0x8f8763, 0xbdb48a], 4800], lava: [0, 14, 0, 16, 130, 30, [0x26242c, 0x57505c], 2300] };
    for (const [i, t] of v.tiles.entries()) {
      if (t.mesh.children.some(o => o.userData.green)) continue; const p = MAPD.p[i], kind = lands[p.n].slice(3), [nPalm, nTree, nPop, nBrush, nStone, nGrass, rock, most] = PLAN[kind], dam = p.n === 'Damascus', P = [], C = [], Q = [], taken = []; let heart = null, seed = 7907 * (i + 2); const R = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296), at = (x, z) => t.top + heightAt(x, z);
      const tri = (a, b, c) => { let n = null; if (!heart) { const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [c[0] - a[0], c[1] - a[1], c[2] - a[2]]; n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]; if (n[1] < 0) n = n.map(e => -e); } for (const d of [a, b, c]) { P.push(d[0], d[1], d[2]); C.push(...d[3]); let e = n || [d[0] - heart[0], (d[1] - heart[1]) * heart[3] + .0001, d[2] - heart[2]]; const l = hypot(...e) || 1; Q.push(e[0] / l, e[1] / l, e[2] / l); } }, sew = (a, b) => { for (let j = 0; j < a.length; j++) { const n = (j + 1) % a.length; tri(a[j], b[j], b[n]); tri(b[n], a[n], a[j]); } };
      const shut = Object.entries(pads[p.n] || {}).map(([k, [a, b, s]]) => [a, b, s * 1.02, { colonnade: .62, bel: .84 }[k] || 1]).concat(LINES.bays.flatMap(([a, b, r, s]) => [0, 3, 6].map(q => [a - q, b, Math.max(r, s) * 1.25]))); for (const o of t.inst || []) if (o.mesh && o.j < o.mesh.count) { const m = o.mesh.instanceMatrix.array, j = 16 * o.j; shut.push([m[j + 12], m[j + 14], hypot(m[j], m[j + 1], m[j + 2]) * (o.key.startsWith('tree-') ? .5 : 1)]); } for (const o of t.homes || []) shut.push([o.x, o.z, 1.2]);
      const lx = p.lx + .5, lz = p.ly + .5, free = (x, z, r, gap) => {
        const k = floor(z) * W + floor(x); if (wet[k] < .55 + r * .4 || way[k] < .7 + r * .5) return false; if (hypot(x - lx, z - lz) < 3.7 + r || (Math.abs(x - lx) < 5.4 + r && z > lz - 1 && z < lz + 4.6 + r)) return false;
        for (let b = floor(z - r - .9); b <= z + r + .9; b++) for (let a = floor(x - r - .9); a <= x + r + .9; a++) if (G[b * W + a] !== i + 1) return false; for (const [a, b, s, f = 1] of shut) if (hypot(x - a, (z - b) / f) < s + r) return false; for (const [a, b, s] of taken) if (hypot(x - a, z - b) < (s + r) * gap) return false; return true; };
      const steep = (x, z, r) => Math.max(...[[r, 0], [-r, 0], [0, r], [0, -r]].map(([a, b]) => Math.abs(at(x + a, z + b) - at(x, z)))) / r;
      const stem = (x, y, z, h, a, palm) => { const n = palm ? 5 : 4, rings = palm ? 5 : 2, bend = h * (palm ? .15 : .06); let low, u, w; for (let k = 0; k <= rings; k++) { const f = k / rings, e = bend * f * (1.5 - .5 * f), r = h * (palm ? .046 : .07) * (1 - .4 * f) * (palm && k % 2 ? 1.12 : .86); u = x + cos(a) * e; w = z + sin(a) * e; const hi = Array.from({ length: n }, (_, m) => { const b = m * tau / n + a; return [u + r * cos(b), y + h * (k ? f : -.14), w + r * sin(b), C0(k % 2 ? 0x9a6b3c : 0x69462c, .8 + .4 * R())]; }); if (low) sew(low, hi); low = hi; } return [u, y + h, w]; };
      const tuft = (x, y, z, r, h, c, n = 5) => { const a = R() * tau, top = [x + .1 * r, y + h, z, C0(c, 1.35)], lo = [], hi = []; heart = [x, y - h * .2, z, 1]; for (let m = 0; m < n; m++) { const b = m * tau / n + a, s = r * (.84 + R() * .31); lo.push([x + s * cos(b), y - h * (.2 + .3 * R()), z + .88 * s * sin(b), C0(c, .45 + .25 * R())]); hi.push([x + .76 * s * cos(b + .36), y + h * (.36 + .35 * R()), z + .75 * s * sin(b + .36), C0(c, .9 + .4 * R())]); } sew(lo, hi); for (let m = 0; m < n; m++) tri(hi[(m + 1) % n], hi[m], top); heart = null; };
      // a date palm: a leaning ringed trunk, two tiers of long fronds folded along the rib, two bunches of dates
      const palm = (x, y, z, h) => { const [u, b, w] = stem(x, y, z, h * .8, tau * R(), true), s0 = R() * tau; for (let m = 0; m < 14; m++) { const tier = m % 3, a = s0 + m * 2.4 + .2 * R(), L = (.56 - .07 * tier) * h * (.9 + .2 * R()), c = [0x5b8f3a, 0x78a844, 0xa4c056][tier], pt = (f, side) => { const wd = L * .145 * sin(Math.min(1, f * 1.05 + .08) * 3.05) * side; return [u + cos(a) * L * f - sin(a) * wd, b + L * (f * (.62 + .5 * tier) - 1.08 * f * f) - Math.abs(wd) * .55, w + sin(a) * L * f + cos(a) * wd, C0(c, side ? .62 + .3 * R() : 1.15 + .3 * f)]; }; for (const q of [-1, 1]) for (const [f, g] of [[0, .3], [.3, .55], [.55, .8], [.8, 1]]) { const A = pt(f, 0), B = pt(g, 0), D = pt(g, g === 1 ? 0 : q), E = pt(f, f ? q : 0); if (f) tri(A, B, E); if (g < 1) tri(E[0] === A[0] ? A : E, B, D); } }
        for (let j = 0; j < 2; j++) { const a = s0 + j * 2.6; tuft(u + .07 * h * cos(a), b - h * .1, w + .07 * h * sin(a), h * .042, h * .07, 0xc4722a, 4); } };
      const tree = (x, y, z, h, cs) => { const [u, b, w] = stem(x, y, z, h * .5, tau * R(), false), a = R() * tau; for (let j = 0; j < 3; j++) { const f = a + j * 2.09, r = h * (.24 + .08 * R()); tuft(u + .22 * h * cos(f), b + h * (.16 * R()), w + .22 * h * sin(f), r, .9 * r, cs[j % cs.length], 7); } tuft(u, b + .22 * h, w, h * .29, h * .24, cs[1 % cs.length], 7); };
      const poplar = (x, y, z, h) => { stem(x, y, z, h * .2, 0, false); for (const [q, r] of [[.3, .13], [.55, .12], [.8, .08]]) tuft(x, y + h * q, z, h * r, h * .2, [0x4f7a34, 0x6f9a40, 0x86ad4a][floor(R() * 3)], 5); };
      const grass = (x, y, z, h) => { const a = R() * tau; for (let j = 0; j < 5; j++) { const q = a + j * 2.4, r = (.35 + .6 * R()) * h, e = h * (.5 + .5 * R()), g = (d, s, f, k) => [x + cos(q) * d - sin(q) * s, y + f, z + sin(q) * d + cos(q) * s, C0(kind === 'coast' || kind === 'oasis' ? 0x86983e : 0xb8a45c, k)]; tri(g(0, -.06 * h, 0, .5), g(r, 0, e, 1.1), g(0, .06 * h, 0, .6)); } };
      const stone = (x, y, z, r) => { const n = 7, a = R() * tau, c = rock[R() < .5 ? 0 : 1], h = r * (.45 + .5 * R()), tx = (R() - .5) * .5, tz = (R() - .5) * .5, lo = [], mid = [], hi = []; heart = [x, y - h * .5, z, 1.15]; for (let j = 0; j < n; j++) { const q = a + tau * (j + .5 * (R() - .5)) / n, d = r * (.78 + .34 * R()), u = x + cos(q) * d, w = z + sin(q) * d * .8, e = .78 + .14 * R(), f = .38 + .2 * R(); lo.push([u, Math.min(at(u, w), y) - .1 * r, w, C0(c, .48)]); mid.push([x + (u - x) * e, y + h * (.5 + .2 * R()), z + (w - z) * e, C0(c, .8 + .2 * R())]); const s = x + (u - x) * f, t = z + (w - z) * f; hi.push([s, y + h * (.95 + .12 * R()) + (s - x) * tx + (t - z) * tz, t, C0(c, 1.05 + .2 * R())]); } sew(lo, mid); sew(mid, hi); const top = [x, y + h * 1.02, z, C0(c, 1.18)]; for (let j = 0; j < n; j++) tri(hi[(j + 1) % n], hi[j], top); heart = null; };
      const own = cells[i], spot = () => { const k = own[floor(R() * own.length)]; return [k % W + R(), floor(k / W) + R(), k]; }, room = () => P.length / 9 < most;
      const olive = [0x7c9a44, 0x9db653, 0x6a8a3a], oak = [0x4f8f2e, 0x76ab3a, 0x5f9c34], fruit = [0x5a9430, 0x8cb83e, 0x6fa436], put = (n, r, gap, ok, fn) => { for (let j = 0; j < n * 6 && n > 0 && room(); j++) { const [x, z, k] = spot(); if (!ok(x, z, k) || !free(x, z, r, gap)) continue; n--; taken.push([x, z, r]); fn(x, at(x, z), z); } };
      if (kind === 'oasis') { put(dam ? 14 : nPalm, .42, .8, (x, z) => garden(x, z), (x, y, z) => palm(x, y, z, 1.35 + .65 * R())); put(dam ? nTree * 2 : nTree * .5, .5, .9, (x, z) => garden(x, z), (x, y, z) => tree(x, y, z, 1.0 + .4 * R(), fruit)); if (dam) put(36, .24, 1, (x, z) => garden(x, z), (x, y, z) => poplar(x, y, z, 1.6 + .6 * R())); }
      put(kind === 'river' ? nPalm : 0, .42, .95, (x, z, k) => bank[k] && p.n !== 'Barbalissos', (x, y, z) => palm(x, y, z, 1.25 + .65 * R())); put(nPop, .24, 1.1, (x, z, k) => bank[k], (x, y, z) => poplar(x, y, z, 1.5 + .6 * R()));
      const wood = soft; put(nTree, .48, .95, (x, z, k) => kind === 'coast' ? wood(x * .2, z * .2) > .42 || bank[k] : kind === 'barley' ? wood(x * .16 + 7, z * .16) > .55 || bank[k] : bank[k] || wood(x * .2, z * .2) > .7, (x, y, z) => steep(x, z, .4) < 1.3 && tree(x, y, z, .9 + .5 * R(), kind === 'coast' && R() < .6 ? oak : olive));
      put(nBrush, .3, 1, () => true, (x, y, z) => { const r = .16 + .2 * R(); tuft(x, y + r * .3, z, r, r * .75, kind === 'lava' || kind === 'rose' ? 0x8a8450 : 0x77803e, 5); if (R() < .5) tuft(x + r * 1.2, y + r * .2, z + r * .5, r * .7, r * .5, 0x8f8a48, 4); });
      put(nStone, .34, .8, (x, z) => steep(x, z, .5) > .18 || R() < (kind === 'lava' ? .7 : .22), (x, y, z) => { const r = .14 + .34 * R() ** 2; stone(x, y, z, r); if (R() < .6) stone(x + r * 1.5, at(x + r * 1.5, z + r * .5), z + r * .5, r * .55); }); put(nGrass, .2, 1, () => true, (x, y, z) => grass(x, y, z, .26 + .2 * R()));
      // the siege lines: an earth bank thrown up behind the ditch, sharpened stakes leaning out of it, a watch of soldiers every so often
      for (const l of LINES.siege) { const path = curve(l, 40), [cx, cz] = [102, 130]; let gone = 0, last = null, n = 0, row = null; for (let j = 1; j < path.length; j++) { const [x0, z0] = path[j - 1], [x1, z1] = path[j], d = hypot(x1 - x0, z1 - z0); gone += d; if (gone < .22) continue; gone = 0; n++; let nx = -(z1 - z0) / d, nz = (x1 - x0) / d; if (nx * (cx - x1) + nz * (cz - z1) < 0) { nx = -nx; nz = -nz; } const x = x1 - nx * .42, z = z1 - nz * .42, own1 = G[floor(z) * W + floor(x)] === i + 1 && G[floor(z1) * W + floor(x1)] === i + 1; if (!own1 || shut.some(([a, b, s, f = 1]) => hypot(x - a, (z - b) / f) < s * .96)) { row = null; continue; }
        const e = .15 + .07 * R(), now = [[.34, -.05, .7], [.1 + .06 * R(), e, .95], [-.12 - .06 * R(), e * .9, 1.05], [-.62 - .1 * R(), -.05, .95]].map(([o, y, k]) => { const u = x + nx * o, w = z + nz * o; return [u, at(u, w) + y, w, C0(kind === 'rose' ? 0xb87a50 : 0xbd8c58, k * (.82 + .3 * R()))]; }); if (row) for (let q = 0; q < 3; q++) { tri(row[q], row[q + 1], now[q]); tri(now[q], row[q + 1], now[q + 1]); } row = now;
        const y = at(x, z) + e - .06, q = .045, tip = [x + nx * .3, y + .52 + .1 * R(), z + nz * .3, C0(0xe6c592, 1.2)], tx = -nz, tz = nx, foot = [[-q, 0], [0, q], [q, 0]].map(([a, b]) => [x + tx * a + nx * b, y, z + tz * a + nz * b, C0(0x8f6540, 1)]); for (let m = 0; m < 3; m++) tri(foot[m], foot[(m + 1) % 3], tip);
        if (n % 19 === 9) for (let m = 0; m < 3; m++) { const u = x - nx * (.72 + .12 * (m % 2)) + tx * (m - 1) * .34, w = z - nz * (.72 + .12 * (m % 2)) + tz * (m - 1) * .34, b = at(u, w); tuft(u, b + .09, w, .085, .26, 0xa3262c, 5); tuft(u, b + .36, w, .05, .09, 0xc9a45a, 5); const sx = u + tx * .11, sz = w + tz * .11; tri([sx - .012, b, sz, C0(0x6b4527, 1)], [sx + .012, b, sz, C0(0x6b4527, 1)], [sx, b + .74, sz, C0(0xd8d0c0, 1)]); const px = u + nx * .1, pz = w + nz * .1, sh = (a, c) => [px + tx * a, b + c, pz + tz * a, C0(0xb5352f, a ? 1 : 1.3)]; tri(sh(-.07, .08), sh(.07, .08), sh(.07, .29)); tri(sh(-.07, .08), sh(.07, .29), sh(-.07, .29)); } } }
      if (!P.length) continue; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(Q, 3)); const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; m.raycast = () => {}; m.userData.green = true; t.mesh.add(m);
    }
  }

  // ---------- once for each board: raise the land, clear the game's own scenery off the sights, seat what is left on the new ground, plant ----------
  let refreshPlate = () => {}, fillBeyond = () => {}, sightStuff = () => null; const done = new WeakSet();
  function settle() {
    if (typeof MAPD === 'undefined' || MAPD?.id !== ID) return; const v = window.__v3?.(); if (!v?.tiles?.length || done.has(v.tiles)) return; done.add(v.tiles); const tiles = v.tiles, cuts = Object.values(pads).flatMap(p => Object.values(p)); raiseGround(v);
    const river = Object.entries(LINES.water).map(([n, p]) => [LINES.width[n], curve(p)]), groups = new Map(), pose = new THREE.Matrix4();
    for (const [i, t] of tiles.entries()) {
      if (t.rbm && t.rb && !t.rb.geometry.index) { const g = t.rb.geometry, p = g.attributes.position.array, ix = []; for (let j = 0; j < p.length; j += 9) { const k = j / 3, up = (p[j + 5] - p[j + 2]) * (p[j + 6] - p[j]) - (p[j + 3] - p[j]) * (p[j + 8] - p[j + 2]); up >= 0 ? ix.push(k, k + 1, k + 2) : ix.push(k, k + 2, k + 1); } g.setIndex(ix); t.rbm.side = THREE.FrontSide; t.rbm.needsUpdate = true; }
      if (!t.inst?.length) continue; const left = { tree: 0, peak: scenery.field ? 0 : 5, home: 3, hamlet: 1 }, keep = new Set(), order = t.inst.slice().sort((a, b) => (a.z - b.z) - .45 * (a.k - b.k));
      for (const o of order) {
        const m = o.mesh, k = o.key; if (!m?.userData?.ps || !(k.startsWith('mt-') || k.startsWith('tree-') || k.startsWith(ID + '-m-'))) { keep.add(o); continue; } if (!groups.has(m)) groups.set(m, []);
        const b = k.startsWith('tree-') ? 'tree' : k.startsWith('mt-') ? 'peak' : k.includes('-house') ? 'home' : k.endsWith('-village') ? 'hamlet' : ''; if (b && left[b] <= 0) continue; m.getMatrixAt(o.j, pose); const x = pose.elements[12], z = pose.elements[14], r = pose.getMaxScaleOnAxis();
        if (cuts.some(([a, c, s]) => Math.hypot(x - a, z - c) < s * 1.03 + r)) continue; if (river.some(([w, l]) => l.some(([a, c]) => Math.hypot(x - a, z - c) < w + r * .9 + .2))) continue;
        if (b !== 'peak') { const h = heightAt(x, z); if ([[r, 0], [-r, 0], [0, r], [0, -r]].some(([a, c]) => Math.abs(h - heightAt(x + a * .72, z + c * .72)) > .14)) continue; pose.elements[13] = o.y = t.top + h - .01; m.instanceMatrix.array.set(pose.elements, o.j * 16); m.instanceMatrix.needsUpdate = true; }
        if (b) left[b]--; keep.add(o); groups.get(m).push(o);
      }
      t.inst = t.inst.filter(o => keep.has(o));
    }
    for (const [m, list] of groups) { if (list.length === m.count) continue; const { ps, footing } = m.userData; list.sort((a, b) => a.j - b.j).forEach((o, n) => { const old = o.j; if (old === n) return; m.instanceMatrix.array.copyWithin(n * 16, old * 16, old * 16 + 16); if (m.instanceColor) m.instanceColor.array.copyWithin(n * 3, old * 3, old * 3 + 3); if (footing) footing[n] = footing[old]; ps[n] = ps[old]; o.j = n; }); m.count = ps.length = list.length; if (footing) footing.length = list.length; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
    // the game strews sharp grey rocks; here they are sunk out of sight, and plant() lays this country's own stones instead
    const STONE = { rose: [.62, .30, .17], gold: [.62, .36, .17], barley: [.50, .38, .20], river: [.58, .36, .21], coast: [.50, .44, .28], oasis: [.55, .40, .22] };
    for (const [i, t] of tiles.entries()) { const tint = STONE[lands[MAPD.p[i].n].slice(3)] || [.5, .48, .52]; t.mesh.traverse(o => { const c = o.isMesh && !o.isInstancedMesh && !o.userData.green && o.geometry?.attributes?.color; if (!c || c.itemSize < 3) return; const a = c.array, k = a instanceof Float32Array ? 1 : a instanceof Uint8Array ? 255 : 65535, n = c.itemSize, P = o.geometry.attributes.position.array; let sunk = false; for (let j = 0; j < a.length; j += n) { const hi = Math.max(a[j], a[j + 1], a[j + 2]) / k, lo = Math.min(a[j], a[j + 1], a[j + 2]) / k; if (hi >= .62 && hi - lo < .3 * hi) { a[j] = .66 * k; a[j + 1] = .47 * k; a[j + 2] = .28 * k; continue; } if (hi < .08 || hi > .62 || hi - lo > .3 * hi) continue; const f = (hi + lo) * .95 * k; for (let q = 0; q < 3; q++) a[j + q] = Math.min(k, f * tint[q] * 1.5); const v = j / n * 3; P[v + 1] -= 9; sunk = true; } if (sunk) o.geometry.attributes.position.needsUpdate = true; c.needsUpdate = true; }); }
    queueMicrotask(() => { if (tiles !== window.__v3?.()?.tiles || MAPD.id !== ID) return; const tex = tiles[0]?.topM?.map || scenery.texture; if (scenery.plate && tex?.image && tex.image !== scenery.drawn) { refreshPlate(tex.image); tex.dispose(); tex.needsUpdate = true; } /* the picture grew: the card needs a new one, not an update */ plant(v); fillBeyond(); });
  }

  // ---------- the models (models/, made by build/models) ----------
  const TOWN = { castle: ['castle1', 1.5], 'castle~2': ['castle2', 1.5], house: ['house1', .88], 'house~2': ['house2', .86], town: ['town', 1.6], village: ['village', 1.45], farm: ['farm', 1.35], mine: ['mine', 1.35], stall: ['market', .85], shrine: ['market', .85] };   // shrine: the game's own small domed tomb is of a later faith, so a market stands there instead
  const AT = Object.fromEntries(Object.entries(pads).map(([n, o]) => [n, Object.keys(o)]));
  const META = Object.fromEntries([...new Set(Object.values(AT).flat())].map(k => [ID + ':' + k, { r: 1.1, h: 1 }]));
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need && typeof SIGHTS !== 'undefined' && typeof document !== 'undefined' && document.currentScript) {
    const M = MODELS3D, at = new URL('models/', document.currentScript.src).href, KEY = f => `${ID}-m-${f}`, wide = {};
    const TYPE = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, PARTS = { SCALAR: 1, VEC2: 2, VEC3: 3 };
    // the one kind of file build/models writes: a mesh of small whole numbers with its picture beside it
    const readModel = async buf => {
      const v = new DataView(buf), jl = v.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl, node = j.nodes.find(n => n.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], sc = node.scale || [1, 1, 1], mv = node.translation || [0, 0, 0];
      const read = i => { const a = j.accessors[i], b = j.bufferViews[a.bufferView], A = TYPE[a.componentType], n = PARTS[a.type], z = A.BYTES_PER_ELEMENT, w = (b.byteStride || n * z) / z, src = new A(buf.slice(bin + (b.byteOffset || 0) + (a.byteOffset || 0), bin + (b.byteOffset || 0) + (a.byteOffset || 0) + ((a.count - 1) * w + n) * z)), d = a.normalized ? { 1: A === Int8Array ? 127 : 255, 2: A === Int16Array ? 32767 : 65535 }[z] : 1, out = new Float32Array(a.count * n); for (let q = 0; q < a.count; q++) for (let c = 0; c < n; c++) out[q * n + c] = src[q * w + c] / d; return out; };
      const p = read(pr.attributes.POSITION), g = new THREE.BufferGeometry(), ix = j.accessors[pr.indices], ib = j.bufferViews[ix.bufferView], I = TYPE[ix.componentType], from = bin + (ib.byteOffset || 0) + (ix.byteOffset || 0); for (let i = 0; i < p.length; i++) p[i] = p[i] * sc[i % 3] + mv[i % 3];
      g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new THREE.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new THREE.BufferAttribute(new I(buf.slice(from, from + ix.count * I.BYTES_PER_ELEMENT)), 1)); g.computeBoundingBox(); g.computeBoundingSphere();
      const im = j.images[0], iv = j.bufferViews[im.bufferView], url = URL.createObjectURL(new Blob([buf.slice(bin + (iv.byteOffset || 0), bin + (iv.byteOffset || 0) + iv.byteLength)], { type: im.mimeType })), img = new Image(), t = new THREE.Texture(); img.src = url; await img.decode(); URL.revokeObjectURL(url);
      t.image = img; t.flipY = false; t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; t.needsUpdate = true; return { g, t };
    };
    const load = f => fetch(`${at}${f}.glbz`).then(r => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }).then(readModel).then(m => { const k = KEY(f), b = m.g.boundingBox; M.geo[k] = m.g; M.pic[k] = m.t; wide[k] = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); }).catch(() => M.failed.push(KEY(f)));

    const own = { need: M.need, versions: M.versions, get: M.get }, pieces = {}; let asked = null;
    for (const k in TOWN) { const p = k.split('~')[0]; (pieces[p] || (pieces[p] = [])).push(KEY(TOWN[k][0])); wide[KEY(TOWN[k][0]) + '*'] = TOWN[k][1]; }
    M.versions = (id, piece) => id === ID ? pieces[piece] || [] : own.versions(id, piece);
    M.get = (key, s) => key.startsWith(ID + '-m-') ? M.done[ID] && M.geo[key] ? { g: M.geo[key], k: wide[key + '*'] * s / wide[key] } : null : own.get(key, s);
    M.need = id => {
      if (id !== ID) return own.need(id); if (!window.THREE) return Promise.resolve();
      return asked || (asked = Promise.all([...new Set(Object.values(AT).flat().concat('boat', 'wheel', Object.values(TOWN).map(t => t[0])))].map(load).concat(landscape(at))).then(() => { M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
    };

    const quiet = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)'), stuff = {};
    const material = k => stuff[k] || (stuff[k] = leafy(new THREE.MeshStandardMaterial({ map: M.pic[k], roughness: .86, metalness: 0, color: new THREE.Color(.98, .96, .96), envMapIntensity: 1.15 })));
    sightStuff = material;
    // ---------- what moves on the sights. Places are in the model's own measure: [x, height, z] with z towards the player ----------
    const FIRES = { bel: [[-.43, .21, .32, .05], [-.25, .27, .31, .035], [.10, .27, .31, .035], [-.245, .67, -.055, .04]], tombs: [[.19, .17, .26, .06]], colonnade: [[.23, .06, -.33, .025]], camp: [[-.60, .08, .085, .05], [.60, .08, .085, .05], [0, .08, -.345, .05]], hierapolis: [[0, .17, .132, .05], [0, .12, -.259, .045]], nagar: [[-.205, .48, -.056, .05], [.205, .48, -.056, .05]], station: [[.68, .69, -.34, .09], [.021, .03, .68, .05]], tents: [[0, .03, .217, .07]], laodicea: [[-.725, .48, -.01, .05]] };
    const SMOKE = { raqqa: [[-.66, .24, .405], [-.455, .29, .39], [-.235, .235, .405]], emesa: [[.13, .45, -.01]], damascus: [[.055, .10, -.115]], station: [[.68, .74, -.34]], camp: [[0, .14, -.345], [-.60, .13, .085]], bel: [[-.43, .26, .32]], beehives: [[.503, .05, .139]], tents: [[0, .1, .217]], antarados: [[.635, .09, .52]] };
    const FLAGS = { camp: [[.625, .65, -.385, '#b3202c', .09]], dura: [[-.49, .82, .475, '#b3202c', .08], [.52, .60, -.285, '#b3202c', .07]], halabiye: [[-.48, .86, .16, '#8c2f86', .09]], raqqa: [[.278, .45, .265, '#1f8d86', .06], [.662, .45, .265, '#1f8d86', .06]], rusafa: [] };
    const WHEELS = [[-.005, .415, .405, .41], [-.575, .295, -.02, .29], [-.475, .195, .545, .19]];
    const clock = { value: 0 }, tick = o => { o.onBeforeRender = () => { clock.value = quiet && quiet.matches ? 3 : performance.now() * .001; }; return o; };
    const batch = (list, per, attr) => { const p = [], a = [], uv = [], ix = []; list.forEach((q, n) => { const b = p.length / 3; for (const [u, v] of per.pts) { p.push(q[0], q[1], q[2]); a.push(...attr(q, n)); uv.push(u, v); } for (const k of per.ix) ix.push(b + k); }); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('how', new THREE.Float32BufferAttribute(a, 4)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return g; };
    const CARD = { pts: [[0, 0], [1, 0], [0, 1], [1, 1]], ix: [0, 1, 3, 0, 3, 2] }, STRIP = { pts: Array.from({ length: 20 }, (_, i) => [i % 2, (i >> 1) / 9]), ix: Array.from({ length: 9 }, (_, i) => [0, 1, 3, 0, 3, 2].map(k => k + i * 2)).flat() }, CLOTH = { pts: Array.from({ length: 12 }, (_, i) => [(i >> 1) / 5, i % 2]), ix: Array.from({ length: 5 }, (_, i) => [0, 1, 3, 0, 3, 2].map(k => k + i * 2)).flat() };
    const flame = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { t: clock }, vertexShader: 'attribute vec4 how; varying vec2 q; varying float s; void main(){ q=uv; s=how.y; vec4 c=modelViewMatrix*vec4(position,1.); float k=length(modelMatrix[0].xyz)*how.x; c.xy+=vec2((uv.x-.5)*2.2,uv.y*3.2-.3)*k; gl_Position=projectionMatrix*c; }',
      fragmentShader: 'uniform float t; varying vec2 q; varying float s; void main(){ float y=q.y, w=sin(y*9.-t*9.+s*7.)*.09*y+sin(y*17.-t*14.+s*3.)*.04*y, x=abs(q.x-.5+w)*2., r=(.62-.5*y)*smoothstep(0.,.12,y)*(.9+.1*sin(t*11.+s*5.)); float a=smoothstep(r,r*.35,x)*smoothstep(1.,.72,y), g=exp(-4.*length((q-vec2(.5,.26))*vec2(1.7,1.3)))*.34; gl_FragColor=vec4(mix(vec3(1.,.30,.05),vec3(1.,.86,.42),smoothstep(r,0.,x)*(1.-y*.7))*a*1.3+vec3(1.,.42,.12)*g,1.); }' });
    const fume = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { t: clock }, vertexShader: 'uniform float t; attribute vec4 how; varying vec2 q; varying float s; void main(){ q=uv; s=how.y; float y=uv.y; vec3 p=position; p.y+=y*how.x; p.x-=y*y*how.x*.55+sin(y*6.-t*.9+s*4.)*.03*y; p.z+=sin(y*4.-t*.6+s)*.03*y; vec4 c=modelViewMatrix*vec4(p,1.); c.x+=(uv.x-.5)*length(modelMatrix[0].xyz)*(.035+.17*y); gl_Position=projectionMatrix*c; }',
      fragmentShader: 'uniform float t; varying vec2 q; varying float s; void main(){ float e=1.-pow(abs(q.x-.5)*2.,1.6), n=.62+.38*sin(q.y*13.-t*1.3+s*5.+q.x*3.)*sin(q.y*5.-t*.7+s); gl_FragColor=vec4(.95,.87,.84,.38*e*n*smoothstep(0.,.08,q.y)*pow(1.-q.y,1.2)); }' });
    const cloth = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { t: clock }, vertexShader: 'uniform float t; attribute vec4 how; varying vec3 c; varying float l; void main(){ float u=uv.x, w=sin(u*6.-t*5.+position.x*9.); vec3 p=position+vec3(-u*how.w*2.1,-uv.y*how.w*1.15-u*how.w*.12,w*u*how.w*.3); c=how.rgb; l=.82+.3*cos(u*6.-t*5.+position.x*9.); gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }', fragmentShader: 'varying vec3 c; varying float l; void main(){ gl_FragColor=vec4(c*l,1.);\n#include <encodings_fragment>\n}' });
    function details(group, kind) {
      const add = (g, m, order) => { const o = tick(new THREE.Mesh(g, m)); o.raycast = () => {}; o.frustumCulled = false; if (order) o.renderOrder = order; group.add(o); };
      if (FIRES[kind]) add(batch(FIRES[kind], CARD, (q, n) => [q[3], n * 1.7 + 1, 0, 0]), flame, 5); if (SMOKE[kind]) add(batch(SMOKE[kind], STRIP, (q, n) => [kind === 'raqqa' ? .95 : .7, n * 2.3, 0, 0]), fume, 4);
      if (FLAGS[kind]?.length) add(batch(FLAGS[kind], CLOTH, q => { const c = new THREE.Color(q[3]).convertSRGBToLinear(); return [c.r, c.g, c.b, q[4]]; }), cloth);
      if (kind === 'hama') WHEELS.forEach(([x, y, z, r], n) => { const id = KEY('wheel'); if (!M.geo[id]) return; const arm = new THREE.Group(), w = new THREE.Mesh(M.geo[id], material(id)); arm.position.set(x, y, z); arm.rotation.y = 52.3 * Math.PI / 180; arm.scale.setScalar(r); w.castShadow = false; w.receiveShadow = true; w.raycast = () => {}; w.onBeforeRender = () => { if (!(quiet && quiet.matches)) { w.rotation.x = -performance.now() * .00022 * (1 + n * .35); w.updateMatrixWorld(); } }; arm.add(w); group.add(arm); });
    }
    // the sculpted quarry and palms stand in for the game's own
    if (typeof prodFx === 'function') { const own = prodFx; prodFx = pr => { const a = own(pr); if (typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID) { if (/stone|glass|brick|basalt/i.test(pr)) a.delete('quarry'); if (/date/i.test(pr)) a.delete('palm'); } return a; }; }
    const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build };
    SIGHTS.at = (map, name, biome) => map === ID ? (AT[name] || []).map(k => ID + ':' + k) : base.at(map, name, biome); SIGHTS.meta = key => META[key] || base.meta(key);
    SIGHTS.build = (key, api, x, y, z, s, ry, R, seed) => {
      if (api.map !== ID || !META[key]) return base.build(key, api, x, y, z, s, ry, R, seed); if (!M.done[ID]) return; const kind = key.slice(4); queueMicrotask(settle);
      queueMicrotask(() => {
        if (MAPD.id !== ID) return; const v = window.__v3 && window.__v3(), i = MAPD.p.findIndex(p => p.n === api.name), tile = v && v.tiles[i], seat = pads[api.name]?.[kind], id = KEY(kind); if (!tile || !seat || !M.geo[id]) return; const [X, Z, size, turn] = seat, g = new THREE.Group();
        g.position.set(X, tile.top + .008 + heightAt(X, Z), Z); g.rotation.y = turn; g.scale.setScalar(size); g.userData.sight = kind; const m = new THREE.Mesh(M.geo[id], material(id)); m.castShadow = m.receiveShadow = true; m.raycast = () => {}; g.add(m); details(g, kind); tile.mesh.add(g);
      });
    };
  }

  // ---------- the painted ground goes onto the board, and the land runs on past the board's edge ----------
  if (typeof THREE !== 'undefined' && typeof document !== 'undefined') {
    const T = THREE, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID, Texture = T.CanvasTexture, clamp = v => Math.max(0, Math.min(1, v));
    const cloud = (x, y) => soft(x * .23, y * .23) * .5 + soft(x * .7 + 9, y * .7) * .32 + soft(x * 2.1, y * 2.1 + 5) * .18;
    const paint = cv => {
      const b = MAPS[ID]; if (!scenery.plate) return; if (cv.width === b.W * 10 && scenery.plate.naturalWidth >= b.W * 15) { cv.width = b.W * 15; cv.height = b.H * 15; }
      const g = cv.getContext('2d'); g.save(); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(scenery.plate, 0, 0, cv.width, cv.height); g.restore(); scenery.drawn = cv;
    };
    refreshPlate = paint;
    T.CanvasTexture = function (cv, ...rest) { const ground = here() && cv && cv.width > MAPD.W * 3 && cv.width / MAPD.W === cv.height / MAPD.H; if (ground) paint(cv); const t = new Texture(cv, ...rest); if (ground) scenery.texture = t; return t; };
    T.CanvasTexture.prototype = Texture.prototype;
    const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)), TONE = Object.fromEntries(Object.entries({ oasis: '#b3a064', rose: '#cf9069', gold: '#cf9a5f', barley: '#c4aa62', river: '#cb9d72', coast: '#8a9a55', lava: '#564e57' }).map(([k, v]) => [k, hex(v)]));
    // ---------- the country beyond the board (land/around.*, made by build/around.py): painted ground, hills, trees and villages, out to the skyline ----------
    const grain = m => { m.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vLie;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvLie = position.xz;'); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
      varying vec2 vLie; float gh(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); } float gn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(gh(i), gh(i + vec2(1, 0)), f.x), mix(gh(i + vec2(0, 1)), gh(i + vec2(1, 1)), f.x), f.y); }`).replace('#include <map_fragment>', `#include <map_fragment>
      { float w = fwidth(vLie.x) + fwidth(vLie.y), n = (gn(vLie * 3.1) - .5) * .16 * (1. - smoothstep(.1, .5, w)) + (gn(vLie * 8.7 + 3.) - .5) * .2 * (1. - smoothstep(.04, .2, w)); diffuseColor.rgb *= 1. + n; }`); }; return m; };
    const beyond = () => { const m = new T.Mesh(new T.BufferGeometry(), grain(new T.MeshStandardMaterial({ roughness: 1, transparent: true, alphaTest: .02 }))); m.receiveShadow = true; m.renderOrder = 1; m.raycast = () => {}; m.userData.p = -1; m.visible = false; scenery.far = m; fillBeyond(); return m; };
    fillBeyond = () => {
      const m = scenery.far, A = scenery.around; if (!m || !A) return; if (!m.visible) {
        const [nx, nz, count, ox, oz, high] = new Float32Array(A.lie, 0, 6), X = new Float32Array(A.lie, 24, nx), Z = new Float32Array(A.lie, 24 + 4 * nx, nz), Y = new Uint16Array(A.lie, 24 + 4 * (nx + nz), nx * nz), at = 24 + 4 * (nx + nz) + 2 * nx * nz, pos = new Float32Array(nx * nz * 3), uv = new Float32Array(nx * nz * 2), ix = [];
        for (let j = 0, k = 0; j < nz; j++) for (let i = 0; i < nx; i++, k++) { pos[3 * k] = X[i]; pos[3 * k + 1] = Y[k] / 65535 * high; pos[3 * k + 2] = Z[j]; uv[2 * k] = i / (nx - 1); uv[2 * k + 1] = 1 - j / (nz - 1); if (i && j) { const a = k - nx - 1, b = k - nx, c = k - 1; if ((i + j) % 2) ix.push(a, c, b, b, c, k); else ix.push(a, c, k, a, k, b); } }
        const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('uv', new T.BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); g.computeBoundingSphere(); m.geometry = g;
        const t = new Texture(A.view); t.encoding = T.sRGBEncoding; t.anisotropy = 8; t.needsUpdate = true; m.material.map = t; m.material.needsUpdate = true; m.visible = true;
        const find = (L, v) => { let a = 0, b = L.length - 1; while (b - a > 1) { const c = (a + b) >> 1; L[c] <= v ? a = c : b = c; } return [a, (v - L[a]) / (L[b] - L[a])]; };
        m.userData.high = (x, z) => { const [i, a] = find(X, x), [j, b] = find(Z, z), k = j * nx + i; return ((Y[k] * (1 - a) + Y[k + 1] * a) * (1 - b) + (Y[k + nx] * (1 - a) + Y[k + nx + 1] * a) * b) / 65535 * high; }; m.userData.trees = [new Uint16Array(A.lie.slice(at, at + count * 6)), ox - 1000, oz - 1000];
      }
      if (m.userData.dressed || !MODELS3D.done[ID]) return; m.userData.dressed = true; const high = m.userData.high, D = new T.Object3D(), still = (g, mat, list, set) => { if (!list.length) return; const o = new T.InstancedMesh(g, mat, list.length); list.forEach((e, i) => { set(D, e); D.updateMatrix(); o.setMatrixAt(i, D.matrix); }); o.frustumCulled = false; o.receiveShadow = true; o.raycast = () => {}; o.userData.p = -1; m.add(o); return o; };
      // three trees of a few faces each: a round one, a palm, a dark mountain pine
      const shape = parts => { const P = [], C = []; for (const [pts, c] of parts) { const k = new T.Color(c).convertSRGBToLinear(); for (const [q, f] of pts) { P.push(...q); C.push(k.r * f, k.g * f, k.b * f); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g; }, ring = (n, r, y, o = 0) => Array.from({ length: n }, (_, i) => [r * Math.cos(6.2832 * (i + o) / n), y, r * Math.sin(6.2832 * (i + o) / n)]);
      const skin = (rows, f) => { const o = []; for (let k = 0; k + 1 < rows.length; k++) { const a = rows[k], b = rows[k + 1], n = Math.max(a.length, b.length); for (let i = 0; i < n; i++) { const p = a[i % a.length], q = a[(i + 1) % a.length], r = b[i % b.length], s = b[(i + 1) % b.length]; if (a.length > 1) o.push([p, f[k]], [r, f[k + 1]], [q, f[k]]); if (b.length > 1) o.push([q, f[k]], [r, f[k + 1]], [s, f[k + 1]]); } } return o; };
      const round = shape([[skin([ring(3, .1, 0), ring(3, .07, .6)], [.6, .8]), '#6b4a30'], [skin([[[0, .35, 0]], ring(6, .62, .72), ring(6, .5, 1.25, .5), [[.06, 1.55, 0]]], [.5, .7, 1.1, 1.35]), '#5f8a34']]);
      const pine = shape([[skin([ring(3, .1, 0), ring(3, .07, .5)], [.5, .7]), '#5d4330'], [skin([ring(6, .62, .4), ring(6, .3, 1.05, .5)], [.55, 1]), '#3f6636'], [skin([ring(6, .46, .95), [[0, 2.05, 0]]], [.6, 1.35]), '#4a743c']]);
      const leaves = []; for (let i = 0; i < 8; i++) { const a = i * .785 + .2, c = Math.cos(a), s = Math.sin(a), e = .13, p = (r, y, w) => [c * r - s * w, y, s * r + c * w], lift = i % 2 ? .16 : 0; leaves.push([p(0, 1.9, 0), .8], [p(.42, 2.03 + lift, e), .8], [p(.42, 2.1 + lift, 0), 1.2], [p(0, 1.9, 0), .8], [p(.42, 2.1 + lift, 0), 1.2], [p(.42, 2.03 + lift, -e), .8], [p(.42, 2.03 + lift, e), .8], [p(.92, 1.62 + lift, 0), 1.3], [p(.42, 2.1 + lift, 0), 1.2], [p(.42, 2.1 + lift, 0), 1.2], [p(.92, 1.62 + lift, 0), 1.3], [p(.42, 2.03 + lift, -e), .8]); }
      const palm = shape([[skin([ring(4, .09, 0), ring(4, .055, 1.9)], [.6, 1]), '#8a6138'], [leaves, '#77a444']]), green = leafy(new T.MeshStandardMaterial({ vertexColors: true, roughness: .95, side: T.DoubleSide })), sets = [[], [], [], []], [B, bx, bz] = m.userData.trees; for (let i = 0; i < B.length; i += 3) sets[B[i + 2] >> 8].push([B[i] / 100 + bx, B[i + 1] / 100 + bz, (B[i + 2] & 255) / 300, i]);
      const rock = shape([[skin([ring(6, 1, -.2), ring(5, .82, .45, .4), ring(4, .4, .85, .2), [[.05, .9, 0]]], [.5, .8, 1.15, 1.3]), '#a8714a']]);
      [round, palm, pine, rock].forEach((g, q) => still(g, green, sets[q], (o, [x, z, s, i]) => { const k = s * [2.5, 2.3, 2.6, 1][q]; o.position.set(x, high(x, z) - .04, z); o.rotation.set(0, i * 1.7, 0); o.scale.set(k, k * (.85 + .3 * hash(i, 3)), q === 3 ? k * .7 : k); }));
      const by = {}; for (const e of AROUND) (by[e[0]] || (by[e[0]] = [])).push(e); for (const f in by) { const key = `${ID}-m-${f}`, g = MODELS3D.geo[key]; if (!g) continue; const b = g.boundingBox, w = Math.max(b.max.x - b.min.x, b.max.z - b.min.z) / 2, o = still(g, sightStuff(key), by[f], (o, [, x, z, r]) => { o.position.set(x, Math.max(0, high(x, z)) - .02, z); o.rotation.set(0, hash(x, z) * 6.283, 0); o.scale.setScalar(r / w); }); if (o) o.castShadow = true; }
    };
    // pale stone with the sun full on it ran to white: the brightest light is bent over softly, and keeps its colour
    const soften = () => { if (!T.ShaderChunk.tonemapping_fragment.includes('syrTop')) T.ShaderChunk.tonemapping_fragment = `{ float syrTop = max(gl_FragColor.r, max(gl_FragColor.g, gl_FragColor.b)); if (syrTop > .74) gl_FragColor.rgb = mix(gl_FragColor.rgb / syrTop, vec3(1.), .1 * smoothstep(.7, 1.6, syrTop)) * (.74 + .5 * (1. - exp((.74 - syrTop) / .5))); }
` + T.ShaderChunk.tonemapping_fragment; };
    const add = T.Object3D.prototype.add;
    T.Group.prototype.add = function (...o) {
      const m = o[0];
      if (o.length === 1 && m && here()) {
        if (m.isMesh && Array.isArray(m.material) && m.userData.p === -1 && m.material[0]?.map) return this; // the grey rim: beyond() carries the land on instead
        // a cloud that drifts between the camera and the land thins away, so the picture never goes white
        if (m.isMesh && m.material?.uniforms?.uLit && m.material.uniforms.uDim && !m.material.fragmentShader.includes('vFar')) { const c = m.material; c.vertexShader = 'varying float vFar;\n' + c.vertexShader.replace('gl_Position = projectionMatrix * v;', 'vFar = -v.z; gl_Position = projectionMatrix * v;'); c.fragmentShader = 'varying float vFar;\n' + c.fragmentShader.replace('d * 0.88 * uK', 'd * 0.8 * uK * smoothstep(50., 120., vFar)'); c.needsUpdate = true; }
        if (m.isMesh && m.material && m.material.uniforms && m.material.uniforms.uDist) try { soften(); const L = beyond(); L.position.y = .37; add.call(this, L); } catch (e) { console.warn('Palmyra: the land beyond', e); }
      }
      return add.apply(this, o);
    };
  }
})();

// Palmyra only, as on Yemen: restore the original mobile dock layout overridden by the ornate desktop skin.
(() => {
  if(typeof document==='undefined'||typeof document.createElement!=='function'||!document.head)return;
  const style=document.createElement('style');
  style.textContent=`
  @media (max-width:860px){
    html[data-campaign=syr] .turnctl{bottom:auto!important}
    html[data-campaign=syr] .inspector,html[data-campaign=syr] body.dock-lift .inspector{top:auto!important;bottom:62px;max-height:min(46vh,calc(100vh - var(--top) - 160px))}
    html[data-campaign=syr] .rail{padding:4px;overflow:visible;background:var(--w-wall) 0 0/64px 128px repeat}
    html[data-campaign=syr] .rail::after,html[data-campaign=syr] .turnctl::after{display:none}
    html[data-campaign=syr] #stabs{flex-direction:row;justify-content:center;gap:14px;padding:0}
    html[data-campaign=syr] #stabs button,html[data-campaign=syr] #stabs button:hover,html[data-campaign=syr] #stabs button[aria-selected=true]{flex:none;width:54px;min-height:52px;padding:6px 0 2px;background-size:54px 52px}
    html[data-campaign=syr] .mapctl{bottom:74px!important}
    html[data-campaign=syr] body.inspecting .mapctl,html[data-campaign=syr] body.drawer-open .mapctl{display:none}
    html[data-campaign=syr] .drawer{top:calc(var(--top) + 84px);bottom:62px}
  }
  @media (max-width:520px){
    html[data-campaign=syr] .topbar{gap:4px 6px;justify-content:space-between;align-content:center;padding:4px 6px}
    html[data-campaign=syr] .brand h1,html[data-campaign=syr] .brand #houseName,html[data-campaign=syr] .brandemb{display:none}
    html[data-campaign=syr] .brand{flex:0 0 auto}
    html[data-campaign=syr] .hud{order:5;flex-basis:100%;min-width:0;justify-content:center}
    html[data-campaign=syr] .hud .res{padding:1px 5px;column-gap:3px}
    html[data-campaign=syr] .status{margin-left:0;gap:4px;font-size:12px}
    html[data-campaign=syr] .turnctl{left:4px;right:4px;width:auto;top:calc(var(--top) + 17px);gap:3px;justify-content:center;padding:3px;min-height:0}
    html[data-campaign=syr] .turnctl .endturn,html[data-campaign=syr] .turnctl .endturn:disabled{min-width:118px;min-height:44px;padding:0 10px 0 20px!important;font-size:11.5px;letter-spacing:.02em;white-space:nowrap}
    html[data-campaign=syr] .turnctl .die{width:26px;height:26px;padding:4px}
    html[data-campaign=syr] .turnctl .hintbtn{font-size:13px;padding:3px 5px!important}
    html[data-campaign=syr] .mapctl{left:4px;right:4px;max-width:calc(100vw - 8px);width:auto;justify-content:center;gap:3px;transform:none}
    html[data-campaign=syr] .mapctl select{display:block;width:110px;max-width:30vw}
    html[data-campaign=syr] .mapctl button.icon{width:30px}
    html[data-campaign=syr] .drawer{padding-top:14px}
    html[data-campaign=syr] .inspector{max-height:46vh}
  }`;
  document.head.append(style);
})();
