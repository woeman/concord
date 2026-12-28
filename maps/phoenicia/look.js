// How Phoenicia looks and plays in Vassalia. A plain script: runs after js/easy-rules.js, before js/easy.js (docs/MAPS.md).
// Tyrian purple, cedar green, white limestone and snow over an indigo sea. Every table is checked before it is touched, so the
// bot tests can run this file without a page. All art is drawn here or built in build/models.
(() => {
  const ID = 'phe';

  // ---------- the quick game ---------- (tuned with tests/iran/balance.mjs)
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = -1; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';

  // ---------- the land: white rock and red earth on the coast, dark woods, bare snow country, a gold valley ----------
  if (typeof BIOMES !== 'undefined') Object.assign(BIOMES, {
    phecoast: { a: '#8fa155', b: '#c0b271', trees: { olive: 0.45, broad: 0.25, cypress: 0.2, palm: 0.1 }, dens: 0.34, hills: 0.35 },
    pheolive: { a: '#a5764a', b: '#b7a368', trees: { olive: 0.8, cypress: 0.2 }, dens: 0.4, hills: 0.5 },
    phewood:  { a: '#4f7a4c', b: '#7c9458', trees: { conifer: 0.6, broad: 0.3, cypress: 0.1 }, dens: 0.6, hills: 0.7 },
    phesnow:  { a: '#8f9a78', b: '#c3bfa6', trees: { conifer: 0.9, broad: 0.1 }, dens: 0.26, hills: 0.8 },
    phefield: { a: '#a9a24c', b: '#d2b45e', trees: { poplar: 0.7, broad: 0.3 }, dens: 0.12, hills: 0.2 },
    phedry:   { a: '#b08a5a', b: '#cdb27c', trees: { poplar: 0.5, olive: 0.5 }, dens: 0.1, hills: 0.4 },
    pheisle:  { a: '#b3ab72', b: '#d8caa0', trees: { palm: 0.6, olive: 0.4 }, dens: 0.12, hills: 0 },
  });
  if (typeof THEMES !== 'undefined') THEMES[ID] = {
    biome: { ISL: 'pheisle', NOR: 'phecoast', MID: 'phecoast', SOU: 'pheolive', MTN: 'phewood', VAL: 'phefield' },
    build: 'phestone', landmark: 'ziggurat', accent: '#6a2a86', accent2: '#d8b15a', sea: ['#0d2458', '#1c5f9e', '#63c4cf'],
  };
  if (typeof BUILD !== 'undefined') BUILD.phestone = { wall: '#efe7d6', roof: '#cdb894', roof2: '#b9a27c', tower: '#dfd0ae', top: 'crenel', stone: '#d8c8a4', flat: 1, walls: ['#efe7d6', '#e0b982', '#d9a08a'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    Arwad: 'pheisle', Tyre: 'pheisle', Kition: 'phedry', Salamis: 'phefield', Amrit: 'phecoast', Simyra: 'phecoast', Irqata: 'phefield', Tripoli: 'phecoast', Batroun: 'pheolive',
    Byblos: 'phecoast', 'Dog River': 'phewood', Berytus: 'phecoast', Sidon: 'phecoast', Sarepta: 'pheolive', Ushu: 'phecoast', Hammon: 'pheolive', Tibnin: 'pheolive',
    'The Cedars': 'phesnow', Afqa: 'phesnow', Barouk: 'phewood', Jezzine: 'phewood', Beaufort: 'pheolive', Hermon: 'phesnow',
    Qadesh: 'phefield', Hermel: 'phedry', Lebo: 'phedry', Baalbek: 'phefield', Gerrha: 'phefield', Kumidi: 'phefield',
  };
  if (typeof PROD_FX !== 'undefined') PROD_FX.push(['orchard', /apples|oranges|apricots/i], ['fish', /trout|fishing/i], ['flowers', /tobacco/i]);

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // murex purple near black, pale gold, and an accent of sea glass
      '--en:#7a3596;--en2:#3b1450;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#0f0616;--c1:#190b24;--c2:#241132;--c2b:#2c163c;--c3:#3b1f4e;--c4:#4f2c67;--c5:#754794;--k0:15,6,22;--k1:32,14,44',
      '--kg:222,184,104;--gold:#deb868;--gold2:#fae6ae;--gold-d:#94743a;--acc:#63cbd0;--mut:#bdb0c4',
    ].join(';') + '}';
    document.head.append(tag);
  }

  // ---------- line ornaments: the murex shell, the curling palmette of Phoenician ivories, and the cedar ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const palmette = (x, y, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${P('M0 6 C-2 3 -2 -1 0 -5 C2 -1 2 3 0 6 M0 6 C-4 4 -6 0 -5 -4 C-3 -3 -1 1 0 6 M0 6 C4 4 6 0 5 -4 C3 -3 1 1 0 6 M-1 6 C-5 8 -9 6 -9 3 C-9 1 -6 1 -6 3 M1 6 C5 8 9 6 9 3 C9 1 6 1 6 3', 1)}</g>`;
    const murex = (x, y, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${P('M0 13 C-1 8 -7 6 -7.4 0 C-7.8 -5 -3.6 -8 0 -12 C3.6 -8 7.8 -5 7.4 0 C7 6 1 8 0 13 Z M-6.4 -3.4 C-2 -1.6 2 -1.6 6.4 -3.4 M-4 -7 C-1.4 -6 1.4 -6 4 -7 M-7 1.6 L-10.6 0.4 M7 1.6 L10.6 0.4 M-6.6 -3.4 L-10 -6 M6.6 -3.4 L10 -6 M0 9 C-2.6 6 -2.4 2.4 0 1 C2.4 2.4 2.6 6 0 9 Z', 1)}</g>`;
    const cedar = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${P('M0 13 V-11 M-11 7 C-7 4 -3 4 0 6 C3 4 7 4 11 7 M-9 1.6 C-6 -1 -2.6 -1 0 1 C2.6 -1 6 -1 9 1.6 M-6.6 -3.6 C-4.4 -5.8 -2 -5.6 0 -4 C2 -5.6 4.4 -5.8 6.6 -3.6 M-3.6 -8.4 C-2.4 -9.8 -1 -9.6 0 -8.6 C1 -9.6 2.4 -9.8 3.6 -8.4 M-3 13 H3', 1.2)}</g>`;
    MOTIFS[ID] = {
      band: [36, motifRules(36) + P('M0 11.4 C3 8.6 6 8.6 9 11.4 S15 14 18 11.4 S24 8.6 27 11.4 S33 14 36 11.4', 0.9, 0.8) + palmette(9, 5.4, 0.62) + murex(27, 5.8, 0.42)],
      corner: P('M4 60 V4 H60 M8 60 V8 H60', 1, 0.8) + murex(29, 29, 1.15, 135) + palmette(15, 15, 0.7, 135) + C(46, 14, 1.5, 1, true) + C(14, 46, 1.5, 1, true) + P('M34 12 H42 M12 34 V42', 1, 0.7),
      pattern: [48, murex(12, 12, 0.62) + palmette(36, 36, 0.9) + C(36, 12, 2, 0.8) + C(12, 36, 2, 0.8) + P('M0 24 H6 M18 24 H30 M42 24 H48 M24 0 V6 M24 18 V30 M24 42 V48', 0.7, 0.5)],
      emblem: C(32, 32, 29, 0.8) + C(32, 32, 26, 0.45) + cedar(32, 30, 1.45) + P('M12 49 C15 46.6 18 46.6 21 49 S27 51.4 30 49 S36 46.6 39 49 S45 51.4 48 49', 1.1),
    };
    if (typeof SKY !== 'undefined') {
      const G = 48, r = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}Z`;
      const tower = (x, y, w) => r(x, y, w, G - y) + [0, 1, 2].map(i => r(x + i * w / 3 + 0.5, y - 1.8, w / 3 - 1, 1.9) + r(x + i * w / 3 + w / 6 - 0.6, y - 3, 1.2, 1.4)).join('');
      const tree = (x, h) => r(x - 0.7, G - h, 1.4, h) + [[0.3, 8], [0.5, 7], [0.7, 5.4], [0.88, 3.6]].map(([t, w]) => `M${x - w} ${G - h * t}q${w * 0.5} -2.6 ${w} -2.2q${w * 0.5} -.4 ${w} 2.2q-${w} 1.4 -${2 * w} 0Z`).join('');
      const ship = (x, y) => `M${x} ${y}c4 4.4 22 4.4 27 0c1-2 .4-4 2.4-5.2l1.6.6c-.6 3.8-2.4 9-6 10H${x + 4}c-3.4-.8-5.6-4-6-8q1.2-.6 2 2.6ZM${x + 13} ${y}v-20h1.2v20ZM${x + 14.6} ${y - 19}h9q3 7 0 14h-9q3-7 0-14Z`;
      // the white mountain, a cedar, the island city behind its wall, and a ship with a horse's head
      SKY[ID] = F(`M0 ${G}V36L22 27L44 14L56 17L74 7L92 19L108 14L134 28L170 33L240 38V${G}Z`, 0.26) + F('M34 20L44 14L56 17L74 7L92 19L108 14L120 21L108 19L100 23L92 21L84 24L74 14L66 21L56 20L48 23L44 19Z', 0.6)
        + F(tree(22, 25) + tree(40, 19), 0.75) + F(tower(92, 34, 7) + tower(102, 24, 10) + tower(116, 29, 9) + tower(128, 18, 12) + tower(144, 27, 9) + tower(156, 34, 7) + r(88, 40, 80, 8), 0.72)
        + F(ship(194, 42) + `M180 ${G}q6-3 12 0t12 0t12 0t12 0t12 0Z`, 0.8);
    }
  }

  // ---------- arms: a round shield under a walled crown, a cedar on each side ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const GOLD = 'url(#hgGold)', DARK = '#160a1c';
    HERALD.NATION[ID] = {
      shape: 'round', band: 'hpInlay', bandCol: '#5c1f6e', metal: GOLD, charge: '#fbe9b4',
      crown: () => `<path d="M31 26V14H35V10H39V14H43V9H46.4V5H53.6V9H57V14H61V10H65V14H69V26Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".6"/><path d="M31.4 22.8H68.6" stroke="#5c1f6e" stroke-width="2.4"/>${[37, 43.5, 50, 56.5, 63].map(x => `<circle cx="${x}" cy="22.8" r=".9" fill="url(#hgPearl)"/>`).join('')}<path d="M48 19V15q2-2 4 0v4Z" fill="${DARK}"/>`,
      sides: () => { const c = `<path d="M0 34V4" stroke="${DARK}" stroke-width="2.4"/>${[[27, 9], [20, 8], [13.6, 6.4], [8, 4.4], [3.4, 2.4]].map(([y, w]) => `<path d="M${-w} ${y}q${w / 2} -4 ${w} -2.6q${w / 2} -1.4 ${w} 2.6q-${w} 2.6 -${2 * w} 0Z" fill="#2f6a4c" stroke="${DARK}" stroke-width=".5"/>`).join('')}`;
        return `<g transform="translate(9 58)">${c}</g><g transform="translate(91 58)">${c}</g>`; },
      jewels: [[50, 98.5, 'hgTurq'], [21.5, 74, 'hgRuby'], [78.5, 74, 'hgRuby']],
    };
    Object.assign(HERALD.H, {
      Tyrians: ['#5c1f6e', 'orle', 'star8'], Giblites: ['#1d4a30', 'chief', 'lozenge'], Sidonians: ['#14406a', 'wavy', 'roundel'], Arwadites: ['#6a4a10', 'quarterly', ''],
      Kitians: ['#7a3512', 'bend', 'roundel'], Amurru: ['#5e141e', 'pily', ''], Ituraeans: ['#444c14', 'chevron', 'star8'], 'Ma’nids': ['#d8c8c0', 'fess', 'lozenge'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Tyrians: 'ship', Giblites: 'pine', Sidonians: 'waves', Arwadites: 'island', Kitians: 'ingot', Amurru: 'spear', Ituraeans: 'bow', 'Ma’nids': 'fortress',
    Tetramnestos: 'ship', Azemilcus: 'wall', 'Fakhr al-Din II': 'fortress', 'Abdi-Ashirta': 'spear', 'Philocles of Sidon': 'anchor', 'Alexander the Great': 'path', 'Ramesses II': 'chariot', 'Nebuchadnezzar II': 'lion',
    'Hiram I': 'pine', 'Elissa of Tyre': 'ox', 'Zakar-Baal': 'scales', Abdalonymus: 'garden', 'Mago of Carthage': 'sprout',
    'Zeno of Kition': 'column', 'Ulpian of Tyre': 'dove', 'Dorotheus of Berytus': 'book', 'Philo of Byblos': 'scroll', 'Porphyry of Tyre': 'ox', 'Marinus of Tyre': 'map',
  });

  // ---------- the game's own Anatolian and Mesopotamian tracks, until Phoenicia has music of its own ----------
  if (typeof MUSIC_SETS !== 'undefined') MUSIC_SETS[ID] = { peace: ['tur-peace-03', 'irq-4', 'turk-1', 'tur-peace-02', 'irq-2'] };

  // ---------- the drawn scene: Tyre at dusk from the sea ----------
  if (typeof mapArt === 'function') {
    const others = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = ID + sx, n = v => +v.toFixed(1), rnd = k => { const v = Math.sin(k * 12.9898) * 43758.5453; return v - Math.floor(v); };
      const stars = Array.from({ length: 30 }, (_, i) => `<circle cx="${n(rnd(i + 1) * 240)}" cy="${n(rnd(i + 91) * 34)}" r="${i % 6 ? 0.35 : 0.7}" fill="#fff" opacity="${i % 3 ? 0.4 : 0.8}"/>`).join('');
      const house = (x, w, h, c) => `<path d="M${x} 72V${72 - h}h${w}V72Z" fill="${c}"/><path d="M${x - 0.6} ${72 - h}h${w + 1.2}" stroke="#f0d9b8" stroke-width=".7" stroke-opacity=".6"/>${Array.from({ length: Math.floor(h / 6) }, (_, r) => [0.28, 0.68].map((t, i) => `<path d="M${n(x + w * t - 0.7)} ${n(72 - h + 2.6 + r * 5.4)}h1.5v2.3h-1.5z" fill="${rnd(x * 3 + r * 7 + i) > 0.42 ? '#ffd68a' : '#2b1736'}"/>`).join('')).join('')}`;
      const wall = Array.from({ length: 22 }, (_, i) => `M${66 + i * 5.4} 71.6v-4h1v-1.4h1v-1.2h1v1.2h1v1.4h1v4z`).join('');
      const ship = (x, y, k, c) => `<g transform="translate(${x} ${y}) scale(${k})"><path d="M0 0c4 5 26 5 32 0c1.4-3 .4-6 3-8l3.6 1.4-3.2 1c-.6 5-2.6 11-7 12.6H6C2 6-.6 2-1.4-4q1.2-1.6 1.4 4z" fill="#3a1a24"/><path d="M1 1.4c6 3.4 24 3.4 31 0" stroke="#e2b552" stroke-width=".8" fill="none"/><path d="M15.4 0V-27" stroke="#3a1a24" stroke-width="1"/><path d="M8-25h16q4 9 0 19H8q4-10 0-19z" fill="${c}"/><path d="M12.6-25q4 9 0 19M18-25q4 9 0 19" stroke="#f0e4cc" stroke-width="1.5" fill="none"/></g>`;
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>
        <linearGradient id="${p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#170b32"/><stop offset=".4" stop-color="#4a2466"/><stop offset=".64" stop-color="#b0506c"/><stop offset=".78" stop-color="#f3a862"/></linearGradient>
        <linearGradient id="${p}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6607c"/><stop offset=".25" stop-color="#4a3a7c"/><stop offset="1" stop-color="#0c1840"/></linearGradient>
        <linearGradient id="${p}h" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7b4a68"/><stop offset="1" stop-color="#4a2c54"/></linearGradient></defs>
        <rect width="240" height="100" fill="url(#${p}s)"/>${stars}<circle cx="34" cy="66" r="8" fill="#ffdc9a"/><circle cx="34" cy="66" r="19" fill="#ffc57a" opacity=".22"/>
        <path d="M0 72V60l30-6 26-10 24-6 22-14 16 5 22-17 20 14 18-8 24 17 22 4 16-2v35z" fill="#5e4a80"/><path d="M88 32l14-8 16 5 22-17 20 14 18-8 14 10-10-2-8 5-12-4-9 7-13-11-11 9-13-4-9 6z" fill="#f0e4ee" opacity=".9"/>
        <path d="M0 72v-6l40-3 40 3 160-4v10z" fill="#372a56"/>
        ${[[70, 9, 15], [80, 8, 22], [89, 10, 18], [100, 8, 27], [146, 9, 25], [156, 8, 19], [165, 10, 23], [176, 7, 14]].map(([x, w, h], i) => house(x, w, h, i % 2 ? '#6e4464' : 'url(#' + p + 'h)')).join('')}
        <path d="M110 72V44h34v28z" fill="#84506a"/><path d="M109 44v-3h2v-2h2v2h3v-2h2v2h3v-2h2v2h3v-2h2v2h3v-2h2v2h3v-2h2v2h3v-2h2v2h2v3z" fill="#a5687a"/><path d="M118 41V31h18v10z" fill="#94596f"/><path d="M110 50h34" stroke="#e2b552" stroke-width="1.3"/><path d="M123 72V57h8v15z" fill="#ffcf7e"/>
        <path d="M116 72V49h3v23z" fill="#f2c455"/><path d="M135 72V49h3v23z" fill="#49c48c"/><circle cx="117.5" cy="47.4" r="2.6" fill="#f2c455"/><circle cx="136.5" cy="47.4" r="2.6" fill="#49c48c"/>
        <path d="M62 78V71h126v7z" fill="#5a3858"/><path d="${wall}" fill="#6d466a"/><rect y="77" width="240" height="23" fill="url(#${p}w)"/><path d="M14 80h40M20 83h26M26 87h16M30 92h9" stroke="#ffd9a0" stroke-opacity=".7" stroke-width=".9"/><path d="M80 81h60M150 84h50M70 88h34M168 93h40" stroke="#e8b8c8" stroke-opacity=".28" stroke-width=".7"/>
        ${ship(192, 86, 0.86, '#7d2f92')}${ship(52, 81, 0.42, '#8e1f3a')}</svg>`;
    };
  }

  // ---------- the models: Phoenicia's own landmarks, houses, forts and ships (models/, made by build/models) ----------
  // Sight models are drawn at the size they were made. Town pieces are sized by how wide a patch of ground they cover.
  const TOWN = { castle: ['castle1', 1.45], 'castle~2': ['castle2', 1.35], house: ['house1', 0.82], 'house~2': ['house2', 0.82], town: ['town', 1.6], village: ['village', 1.5], farm: ['farm', 1.3], mine: ['quarry', 1.3], stall: ['stall', 0.6], sign: ['shrine', 0.85], mill: ['shrine', 0.95] };
  const AT = {
    Arwad: ['arwad'], Tyre: ['tyre'], Kition: ['kition', 'trader'], Salamis: ['salamis', 'threshing'], Amrit: ['amrit', 'fishers'], Simyra: ['shrine', 'fishers'], Irqata: ['threshing', 'ruin'], Tripoli: ['terraces', 'fishers'],
    Batroun: ['shipyard'], Byblos: ['byblos', 'trader'], 'Dog River': ['dogriver'], Berytus: ['berytus', 'rouche'], Sidon: ['sidon', 'galley'], Sarepta: ['kilns'], Ushu: ['ushu', 'dyeworks'], Hammon: ['hammon'], Tibnin: ['press'],
    'The Cedars': ['cedars', 'snowrange'], Afqa: ['afqa', 'snowcarriers'], Barouk: ['barouk', 'cedarwood'], Jezzine: ['terraces', 'loggers'], Beaufort: ['beaufort', 'press'], Hermon: ['hermon'],
    Qadesh: ['qadesh'], Hermel: ['hermeltower', 'cedarwood'], Lebo: ['ruin', 'threshing'], Baalbek: ['baalbek'], Gerrha: ['anjar', 'terraces'], Kumidi: ['threshing', 'shrine'],
  };
  // r: the ground a sight needs, h: its height, k: drawn larger or smaller
  const META = {
    tyre: { r: 1.2, h: 0.8, k: 1.36 }, arwad: { r: 1.05, h: 0.8, k: 1.3 }, kition: { r: 1.0, h: 0.6 }, salamis: { r: 1.0, h: 0.5 }, amrit: { r: 1.05, h: 0.6 }, byblos: { r: 1.1, h: 0.9 }, dogriver: { r: 1.05, h: 1.0 }, berytus: { r: 1.05, h: 0.7 }, rouche: { r: 0.9, h: 1.0, where: 'sea', k: 0.8 },
    sidon: { r: 1.05, h: 0.6, where: 'sea' }, kilns: { r: 0.95, h: 0.4, k: 0.9 }, ushu: { r: 1.05, h: 0.6 }, dyeworks: { r: 1.05, h: 0.5, k: 0.95 }, hammon: { r: 1.0, h: 0.8 }, press: { r: 0.9, h: 0.5 }, shipyard: { r: 1.0, h: 0.7 }, fishers: { r: 0.6, h: 0.5, where: 'coast' }, shrine: { r: 0.45, h: 0.6 }, ruin: { r: 0.55, h: 0.6 },
    cedars: { r: 1.1, h: 1.1, k: 1.1 }, snowrange: { r: 1.4, h: 1.3, k: 1.15 }, afqa: { r: 1.05, h: 1.2 }, snowcarriers: { r: 0.9, h: 0.6 }, barouk: { r: 1.0, h: 0.9 }, cedarwood: { r: 0.6, h: 0.8 }, terraces: { r: 0.95, h: 0.7, k: 0.85 }, loggers: { r: 0.95, h: 0.6 }, beaufort: { r: 1.0, h: 1.4 }, hermon: { r: 1.4, h: 1.1, k: 1.2 },
    qadesh: { r: 1.05, h: 0.6 }, hermeltower: { r: 0.8, h: 1.5 }, threshing: { r: 0.9, h: 0.3 }, baalbek: { r: 1.1, h: 1.2, k: 1.15 }, anjar: { r: 1.0, h: 0.7 }, trader: { r: 0.65, h: 1.2, where: 'sea' }, galley: { r: 0.8, h: 0.9, where: 'sea' },
  };
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need && typeof SIGHTS !== 'undefined' && document.currentScript) {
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
    M.get = (key, s) => key.startsWith(ID + '-m-') ? M.geo[key] ? { g: M.geo[key], k: wide[key + '*'] * s / wide[key] } : null : own.get(key, s);
    M.need = id => {
      if (id !== ID) return own.need(id); if (!window.THREE) return Promise.resolve();
      return asked || (asked = Promise.all([...new Set(Object.values(AT).flat().concat(Object.values(TOWN).map(t => t[0])))].map(load)).then(() => { M.geo[`${ID}-sign`] = M.geo[KEY('shrine')]; M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
    };

    // the game's own oil field, dam, quarry and salt works are plain blocks; our sights stand in for them, and the sculpted mine stays
    if (typeof prodFx === 'function') { const all = prodFx; prodFx = pr => { const s = all(pr); if (typeof MAPD !== 'undefined' && MAPD.id === ID && /oil|gas|refin|salt|hydropower|marble|stone|cement|brick/i.test(pr)) s.delete('quarry'); return s; }; }

    // ---------- sights: one or two real places in every province ----------
    const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build }, stuff = {};
    SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : base.at(map, name, biome);
    SIGHTS.meta = kind => META[kind] || base.meta(kind);
    const material = k => stuff[k] || (stuff[k] = new THREE.MeshStandardMaterial({ map: M.pic[k], roughness: 0.8, metalness: 0, color: new THREE.Color(1.1, 1.08, 1.06), envMapIntensity: 1.25 }));
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
      if (api.map !== ID) return base.build(kind, api, x, y, z, s, ry, R, seed);
      if (!M.done[ID]) return; // still loading: the board is laid again when the models arrive
      // the board hangs its scenery on each province, so a sight joins its province once the board is up, and rises with it
      queueMicrotask(() => {
        const v = window.__v3 && window.__v3(), i = MAPD.p.findIndex(p => p.n === api.name), tile = v && v.tiles[i]; if (!tile) return;
        const g = new THREE.Group(), put = ([f, px, py, pz, k, turn]) => { const key = KEY(f); if (!M.geo[key]) return; const m = new THREE.Mesh(M.geo[key], material(key)); m.position.set(px, py, pz); m.rotation.y = turn; m.scale.setScalar(k); m.castShadow = m.receiveShadow = true; m.userData.p = i; g.add(m); };
        g.position.set(x, y, z); g.rotation.y = ry + (kind === 'sidon' ? Math.PI : 0); g.scale.setScalar(s * (META[kind].k || 1) * 1.2); g.userData.sight = kind; put([kind, 0, 0, 0, 1, 0]); tile.mesh.add(g);
      });
    };
  }


  // ---------- the living board: rivers, terraces, snow on the white mountain, and the sea roads west ----------
  // Vassalia paints the country on one canvas and hands it to three.js as a texture. This adds to that canvas on the way.
  // Courses and ridges are in degrees, traced by eye from the open Natural Earth relief and well-known places (NOTES.md).
  const LL = ([lon, lat]) => { const kx = 111.32 * Math.cos(33.99 * Math.PI / 180) / 1.04, ky = 110.9 / 1.04; return [(lon - 34.1) * kx, (35.06 - lat) * ky]; };
  const RIVERS = [
    { w: 0.95, p: [[36.15, 33.97], [36.05, 33.87], [35.93, 33.76], [35.82, 33.65], [35.71, 33.56], [35.66, 33.46], [35.60, 33.37], [35.53, 33.315], [35.45, 33.33], [35.34, 33.335], [35.22, 33.34]] }, // the Litani
    { w: 0.95, p: [[36.33, 34.19], [36.36, 34.27], [36.37, 34.38], [36.43, 34.46], [36.50, 34.53], [36.50, 34.62], [36.56, 34.72], [36.66, 34.80]] }, // the Orontes
    { w: 0.55, p: [[35.90, 34.07], [35.82, 34.10], [35.73, 34.08], [35.63, 34.06]] }, { w: 0.5, p: [[35.82, 33.97], [35.72, 33.95], [35.58, 33.955]] }, // the Adonis, the Dog River
    { w: 0.6, p: [[35.70, 33.70], [35.60, 33.63], [35.48, 33.60], [35.37, 33.59]] }, { w: 0.6, p: [[36.46, 34.64], [36.28, 34.66], [36.12, 34.65], [35.95, 34.63]] }, { w: 0.5, p: [[36.03, 34.25], [35.94, 34.31], [35.87, 34.38], [35.83, 34.46]] },
  ].map((r, j) => { const q = r.p.map(LL), o = []; let d = j * 7; for (let i = 0; i + 1 < q.length; i++) { const [a, b] = q[i], [c, e] = q[i + 1], l = Math.hypot(c - a, e - b), n = Math.max(1, Math.round(l / 1.1)); for (let k = i ? 1 : 0; k <= n; k++) { const t = k / n, w = Math.sin((d + l * t) * 0.62) * 0.55 + Math.sin((d + l * t) * 1.45 + j) * 0.34; o.push([a + (c - a) * t - (e - b) / l * w, b + (e - b) * t + (c - a) / l * w]); } d += l; } return { w: r.w * 0.82, p: o }; }); // rivers wander
  const RIDGES = [{ r: 7.4, p: [[36.15, 34.36], [36.09, 34.27], [36.03, 34.17], [35.95, 34.07], [35.87, 33.96], [35.80, 33.86], [35.73, 33.76], [35.70, 33.67]] }, { r: 5, p: [[35.80, 33.36], [35.87, 33.43], [35.93, 33.52], [36.0, 33.6]] }].map(r => ({ r: r.r, p: r.p.map(LL) }));
  if (typeof THREE !== 'undefined' && typeof document !== 'undefined') {
    const T = THREE, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID, Texture = T.CanvasTexture, hash = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
    const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), p = hash(i, j), q = hash(i + 1, j), r = hash(i, j + 1), s = hash(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; };
    const cloud = (x, y) => soft(x * 0.23, y * 0.23) * 0.5 + soft(x * 0.7 + 9, y * 0.7) * 0.32 + soft(x * 2.1, y * 2.1 + 5) * 0.18, clamp = v => Math.max(0, Math.min(1, v));
    const near = (line, x, y) => { let b = 1e9; for (let i = 0; i + 1 < line.length; i++) { const [ax, ay] = line[i], [bx, by] = line[i + 1], dx = bx - ax, dy = by - ay, t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)); b = Math.min(b, Math.hypot(x - ax - dx * t, y - ay - dy * t)); } return b; };
    const paint = cv => {
      const M = MAPS[ID], R = cv.width / M.W, g = cv.getContext('2d'), G = [], cells = atob(M.g); for (let i = 0; i < cells.length; i += 2) for (let k = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); k < n; k++) G.push(v);
      const S = 5, W = M.W * S, H = M.H * S, m = document.createElement('canvas'); m.width = W; m.height = H; const q = m.getContext('2d'), im = q.createImageData(W, H), D = im.data, land = M.p.map(p => PROV_LAND[ID][p.n]);
      // how far each cell is from the coast, for the pale shore
      const sea = new Float32Array(M.W * M.H).fill(99), line = []; for (let k = 0; k < G.length; k++) if (G[k] === 0) { sea[k] = 0; line.push(k); } for (let h = 0; h < line.length; h++) { const k = line[h]; if (sea[k] > 4) break; for (const o of [1, -1, M.W, -M.W]) if (sea[k + o] > sea[k] + 1) { sea[k + o] = sea[k] + 1; line.push(k + o); } }
      const put = (o, r, gg, b, a) => { const A = D[o + 3] / 255, t = a + A * (1 - a); if (t <= 0) return; D[o] = (r * a + D[o] * A * (1 - a)) / t; D[o + 1] = (gg * a + D[o + 1] * A * (1 - a)) / t; D[o + 2] = (b * a + D[o + 2] * A * (1 - a)) / t; D[o + 3] = t * 255; };
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = (x + 0.5) / S, Y = (y + 0.5) / S, k = (Y | 0) * M.W + (X | 0), v = G[k]; if (!v) continue; const o = (y * W + x) * 4; if (v === 255) { const c = steppe(X, Y), b = clamp((2.6 - sea[k]) / 2) * 0.8; put(o, c[0] + (232 - c[0]) * b, c[1] + (214 - c[1]) * b, c[2] + (174 - c[2]) * b, 1); continue; } const L = land[v - 1], p = M.p[v - 1], n = cloud(X, Y), town = clamp((Math.hypot(X - p.lx, Y - p.ly) - 1.3) / 1.6);
        if (sea[k] < 3) put(o, 238, 222, 184, clamp((2.6 - sea[k]) / 2) * 0.62 * (0.6 + 0.6 * n)); // a pale beach
        if (/phewood|pheolive|phesnow/.test(L)) { // stone terraces, following the slope; white rock breaking through
          const e = near(RIDGES[0].p, X, Y) + (soft(X * 0.35, Y * 0.35) - 0.5) * 5, t = Math.abs(((e * 1.15) % 1 + 1) % 1 - 0.5) * 2, patch = clamp((soft(X * 0.16 + 3, Y * 0.16) - 0.36) * 5); put(o, 74, 66, 40, clamp((t - 0.80) * 6) * 0.42 * patch * town); put(o, 236, 224, 192, clamp((0.17 - t) * 7) * 0.30 * patch * town);
          put(o, 226, 218, 198, clamp((soft(X * 0.9 + 31, Y * 0.9) * 0.6 + soft(X * 2.7, Y * 2.7 + 8) * 0.4 - 0.62) * 6) * 0.55);
        }
        if (L === 'phefield') { // long strips of wheat, vine and red plough land, square to the valley
          const u = (X + Y) * 0.7071, w = (X - Y) * 0.7071, B = Math.floor(w / 5.2), i = Math.floor(u * 1.5 + hash(B, 3) * 9), c = [[214, 178, 88], [150, 148, 66], [172, 98, 62], [226, 198, 118], [112, 132, 58], [196, 152, 80]][Math.floor(hash(i, B) * 6)], f = Math.abs(((u * 1.5 + hash(B, 3) * 9) % 1 + 1) % 1 - 0.5) * 2, g2 = Math.abs(((w / 5.2) % 1 + 1) % 1 - 0.5) * 2;
          put(o, c[0], c[1], c[2], 0.60 * town * clamp((soft(X * 0.13, Y * 0.13 + 4) - 0.24) * 5)); if (f > 0.90 || g2 > 0.965) put(o, 92, 84, 44, 0.32 * town);
        }
        if (/phesnow|phewood|pheolive/.test(L)) for (const r of RIDGES) { const d = near(r.p, X, Y); if (d < r.r) { const a = clamp((n + 0.62 * (1 - d / r.r) - 0.60) * 6) * (0.4 + 0.6 * town); put(o, 232, 238, 247, a * 0.93); } }
      }
      q.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(m, 0, 0, cv.width, cv.height);
      g.save(); g.lineCap = g.lineJoin = 'round';
      for (const [w, c] of [[1.9, 'rgba(84,112,58,.5)'], [1.2, 'rgba(226,214,176,.75)'], [0.92, '#1b5570'], [0.6, '#2f7d96'], [0.14, 'rgba(206,240,240,.4)']]) for (const r of RIVERS) { g.strokeStyle = c; g.beginPath(); r.p.forEach(([x, y], i) => { const n = r.p[i + 1]; if (!i) g.moveTo(x * R, y * R); else if (n) g.quadraticCurveTo(x * R, y * R, (x + n[0]) / 2 * R, (y + n[1]) / 2 * R); else g.lineTo(x * R, y * R); }); g.lineWidth = w * r.w * R; g.stroke(); }
      g.restore();
    };
    T.CanvasTexture = function (cv, ...rest) { if (here() && cv && cv.width > MAPD.W * 3 && cv.width / MAPD.W === cv.height / MAPD.H) paint(cv); return new Texture(cv, ...rest); };
    T.CanvasTexture.prototype = Texture.prototype;

    // the sea roads: gold beads between the ports that ships join, and three long roads that leave the board for the far west
    const X0 = -46, X1 = 236, Z0 = -4, Z1 = 232;
    const roads = () => {
      const k = 8, cv = document.createElement('canvas'); cv.width = (X1 - X0) * k; cv.height = (Z1 - Z0) * k; const g = cv.getContext('2d'), at = (x, z) => [(x - X0) * k, (z - Z0) * k], P = MAPD.p, W = MAPD.W, H = MAPD.H, port = n => P[P.findIndex(p => p.n === n)];
      const G = [], cells = atob(MAPD.g || ''); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v); const wet = (x, z) => { const a = x | 0, b = z | 0; return a < 0 || b < 0 || a >= W || b >= H ? a < 0 : G[b * W + a] === 0; };
      const bead = (x, z, r, a) => { const [u, v] = at(x, z); g.globalAlpha = a; g.fillStyle = '#1a0a30'; g.beginPath(); g.arc(u, v, r * k * 1.5, 0, 7); g.fill(); g.fillStyle = '#ffe2a0'; g.beginPath(); g.arc(u, v, r * k, 0, 7); g.fill(); };
      const road = (a, b, bend, gap, r, al) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(2, Math.round(L / gap)), cx = (a[0] + b[0]) / 2 - (b[1] - a[1]) * bend, cz = (a[1] + b[1]) / 2 + (b[0] - a[0]) * bend, pt = t => [(1 - t) ** 2 * a[0] + 2 * t * (1 - t) * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * cz + t * t * b[1]]; for (let i = 0; i <= n; i++) { const [x, z] = pt(i / n); if (wet(x, z) && wet(x + 0.7, z) && wet(x - 0.7, z)) bead(x, z, r, al * (x < -30 ? Math.max(0, 1 - (-30 - x) / 14) : 1)); } return pt; };
      for (const [a, b] of MAPD.sea || []) { const p = typeof a === 'number' ? P[a] : port(a), q = typeof b === 'number' ? P[b] : port(b); if (p && q) road([p.lx + 0.5, p.ly + 0.5], [q.lx + 0.5, q.ly + 0.5], 0.08, 1.7, 0.2, 0.9); }
      const t = port('Tyre'), from = [t.lx - 4.5, t.ly + 0.5];
      const far = [[[-46, 150], -0.03, 'CARTHAGE', 'to the west, 2,300 km'], [[-46, 186], 0.03, 'GADIR', 'past the end of the sea, 4,000 km']];
      for (const [to, bend, name, note] of far) { const pt = road(from, to, bend, 2.1, 0.26, 0.95), a = pt(0.36), b = pt(0.40), r = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI, [u, v] = at(...a);
        g.save(); g.translate(u, v); g.rotate(r); g.textAlign = 'center'; g.globalAlpha = 0.95; g.lineJoin = 'round'; g.font = `600 ${5.4 * k}px Cinzel, "Times New Roman", serif`; if ('letterSpacing' in g) g.letterSpacing = k * 1.1 + 'px'; g.strokeStyle = 'rgba(14,8,40,.55)'; g.lineWidth = k * 0.9; g.strokeText(name, 0, -1.7 * k); g.fillStyle = '#f7dfa6'; g.fillText(name, 0, -1.7 * k);
        if ('letterSpacing' in g) g.letterSpacing = k * 0.12 + 'px'; g.font = `italic ${2.5 * k}px "Times New Roman", serif`; g.lineWidth = k * 0.5; g.strokeText(note, 0, 3.4 * k); g.fillStyle = '#e8dcf0'; g.fillText(note, 0, 3.4 * k); g.restore(); }
      const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 8; const w = X1 - X0, h = Z1 - Z0, m = new T.Mesh(new T.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.82, fog: true })); m.position.set(X0 + w / 2, 0, Z0 + h / 2); m.renderOrder = 2; m.raycast = () => {}; m.userData.p = -1; m.userData.alive = true; return m;
    };
    // The land goes on. The game trims every neighbour to a rim and lays water beyond it, which would put a sea where Damascus is,
    // so the coast, the dry steppe and the far hills are carried on past the edge of the board, in the same colours as the rim.
    const steppe = (X, Y) => { const n = cloud(X * 0.42, Y * 0.42), m = soft(X * 0.07 + 40, Y * 0.07), f = soft(X * 1.9, Y * 1.9 + 60), t = clamp((n - 0.3) * 1.9), u = clamp((m - 0.5) * 4), v = Math.abs(soft(X * 0.11 + 70, Y * 0.11 + 13) + (n - 0.5) * 0.35 - 0.5), wadi = clamp(1 - v * 14) * 0.26, rock = clamp((soft(X * 0.19 + 5, Y * 0.19 + 90) - 0.62) * 5) * clamp((f - 0.35) * 3) * 0.5; return [[176 + t * 42 - u * 40, 104, 150], [142 + t * 38 - u * 16, 100, 128], [98 + t * 26 - u * 22, 58, 104]].map(([c, w, r]) => { c += (w - c) * wadi; c += (r - c) * rock; return c * (0.88 + 0.2 * f); }); }; // dry stream beds with a little scrub, and bare stone
    const beyond = (x0, x1, z0, z1) => {
      const W = MAPD.W, H = MAPD.H, k = 2.6, cv = document.createElement('canvas'), G = [], cells = atob(MAPS[ID].g); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v);
      const land = (x, z) => { if (z >= H) x += (z - H) * 0.32; if (z < 0) x += z * 0.10; if (x < 0 && z > H * 0.4) return 0; const a = Math.max(0, Math.min(W - 1, x | 0)), b = Math.max(0, Math.min(H - 1, z | 0)); return x < 0 ? (x > -70 && z > 0 && G[b * W] ? 1 : 0) : G[b * W + a] ? 1 : 0; };
      const w = cv.width = Math.round((x1 - x0) * k), h = cv.height = Math.round((z1 - z0) * k), g = cv.getContext('2d'), im = g.createImageData(w, h), D = im.data, is = new Float32Array(w * h);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, e = (soft(X * 0.5, Z * 0.5) - 0.5) * 1.6; is[y * w + x] = land(X + e, Z + e * 0.7); }
      // how deep inland, in steps, for a soft pale shore
      const wide = 5, sum = new Float32Array(w * h), tmp = new Float32Array(w * h); for (let y = 0; y < h; y++) { let a = 0; for (let x = -wide; x < w; x++) { a += (x + wide < w ? is[y * w + x + wide] : is[y * w + w - 1]) - (x - wide - 1 >= 0 ? is[y * w + x - wide - 1] : 0); if (x >= 0) tmp[y * w + x] = a / (wide * 2 + 1); } }
      for (let x = 0; x < w; x++) { let a = 0; for (let y = -wide; y < h; y++) { a += (y + wide < h ? tmp[(y + wide) * w + x] : tmp[(h - 1) * w + x]) - (y - wide - 1 >= 0 ? tmp[(y - wide - 1) * w + x] : 0); if (y >= 0) sum[y * w + x] = a / (wide * 2 + 1); } }
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = (y * w + x) * 4, q = sum[y * w + x], X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, c = steppe(X, Z), b = clamp((0.86 - q) * 3); D[o] = c[0] + (232 - c[0]) * b; D[o + 1] = c[1] + (214 - c[1]) * b; D[o + 2] = c[2] + (174 - c[2]) * b; D[o + 3] = clamp((q - 0.42) * 7) * 255; }
      g.putImageData(im, 0, 0); const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 4;
      const N = 110, geo = new T.PlaneGeometry(x1 - x0, z1 - z0, N, N).rotateX(-Math.PI / 2), q = geo.attributes.position; geo.translate((x0 + x1) / 2, 0, (z0 + z1) / 2);
      for (let i = 0; i < q.count; i++) { const X = q.getX(i), Z = q.getZ(i), out = Math.max(-X, X - W, -Z, Z - H, 0), r = Math.abs(soft(X * 0.045 + 7, Z * 0.045) - 0.5) * 2, px = Math.max(0, Math.min(w - 1, ((X - x0) * k) | 0)), py = Math.max(0, Math.min(h - 1, ((Z - z0) * k) | 0)); q.setY(i, sum[py * w + px] > 0.98 ? clamp((out - 8) / 40) * (1 - r) * (1 - r) * 15 : 0); }
      geo.computeVertexNormals();
      const m = new T.Mesh(geo, new T.MeshStandardMaterial({ map: tex, roughness: 1, transparent: true, alphaTest: 0.02 })); m.receiveShadow = true; m.renderOrder = 1; m.raycast = () => {}; m.userData.p = -1; return m;
    };
    const add = T.Object3D.prototype.add;
    T.Group.prototype.add = function (...o) {
      const m = o[0];
      if (o.length === 1 && m && here()) {
        if (m.isMesh && Array.isArray(m.material) && m.userData.p === -1) return this; // the grey rim: beyond() carries the land on instead
        if (m.isLine && m.material && m.material.isLineDashedMaterial) return this; // the game's own dashed arc over each crossing: the beads show the way instead
        if (m.isMesh && m.material && m.material.uniforms && m.material.uniforms.uDist) try { const L = beyond(-110, 420, -150, 360); L.position.y = 0.37; add.call(this, L); const r = roads(); r.position.y = m.position.y + 0.09; add.call(this, r); } catch (e) { console.warn('Phoenicia sea roads', e); }
      }
      return add.apply(this, o);
    };
  }

  // ---------- moments from history, for the full game ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'wenamun', n: 'No Payment, No Cedar', y: 'c. 1075 BC', good: 1, art: 'tra', at: ['Byblos', 'The Cedars', 'Afqa'], t: 'An Egyptian priest named Wenamun has come to {p} for cedar, robbed on the way and with nothing to pay. The story of his journey survives on papyrus.',
      o: [{ t: 'Make him send for silver', d: 'Gold, linen, ox hides and five hundred rolls of papyrus.', fx: { G: 3, M: -2 } }, { t: 'Give him the trees', d: 'Egypt remembers its friends, now and then.', fx: { M: -2, calm: 1, rp: 2 } }, { t: 'Send him home', d: 'The harbour master has asked him to leave for twenty-nine days.', fx: { M: 1 } }] },
    { id: 'letters', n: 'Twenty-Two Letters', y: 'c. 1000 BC', good: 1, art: 'har', at: ['Byblos', 'Tyre', 'Sidon'], t: 'A scribe in {p} writes everything with only twenty-two signs, one for each sound. A child could learn them in a season.',
      o: [{ t: 'Teach every sailor', d: 'Greek merchants will borrow the letters too.', fx: { G: -1, rp: 5 } }, { t: 'Keep the accounts with them', d: 'No one can argue with a written list.', fx: { G: 2 } }, { t: 'Leave it to the scribes', d: 'They were happy with hundreds of signs.', fx: { calm: 1 } }] },
    { id: 'murex', n: 'A Smell of Purple', y: 'c. 800 BC', good: 1, art: 'tra', at: ['Tyre', 'Sidon', 'Ushu', 'Sarepta'], t: 'It takes thousands of sea snails to dye the hem of one robe, and the vats of {p} can be smelled from far out at sea. Kings will pay almost anything for the cloth.',
      o: [{ t: 'Build more vats', d: 'Downwind, if possible.', fx: { M: -1, G: 4 } }, { t: 'Let the snails recover', d: 'There will be purple next year as well.', fx: { G: 1, calm: 1 } }, { t: 'Wear it yourself', d: 'Nobody will mistake who rules here.', fx: { G: -1, a: 1 } }] },
    { id: 'carthage', n: 'A New City in the West', y: '814 BC', good: 1, art: 'tra', at: ['Tyre', 'Kition', 'Ushu'], t: 'Families from {p} want to sail west and build a new city, Qart Hadasht, on the coast of Africa. The Greeks will call it Carthage.',
      o: [{ t: 'Give them ships', d: 'One day it will send gifts home to Melqart.', fx: { M: -2, mk: 1, G: 1 } }, { t: 'Trade with them', d: 'Purple out, silver and ivory back.', fx: { G: 2 } }, { t: 'Ask them to stay', d: 'A few do.', fx: { F: 1, un: 1 } }] },
    { id: 'qadesh', n: 'The Chariots at Qadesh', y: 'c. 1274 BC', art: 'ban', at: ['Qadesh', 'Hermel', 'Lebo', 'Irqata'], t: 'Ramesses II of Egypt and the king of the Hittites are about to meet near {p} with thousands of chariots. Both will claim to have won.',
      o: [{ t: 'Block the fords', d: 'Neither army crosses without your leave.', fx: { a: -1, G: 1 } }, { t: 'Sell grain to both', d: 'Quietly, and at different gates.', fx: { F: -2, G: 3 } }, { t: 'Carry their treaty', d: 'Years later they swear a peace, one of the oldest we can still read.', fx: { G: -1, calm: 2 } }] },
    { id: 'mole', n: 'A Road into the Sea', y: '332 BC', art: 'ban', at: ['Tyre', 'Ushu', 'Hammon'], t: 'Alexander has no fleet to reach the island, so his men are pulling down the old town on the shore and tipping it into the sea. A causeway is creeping towards {p}.',
      o: [{ t: 'Send in fire ships', d: 'Burn the towers at the end of the road.', fx: { M: -2, odds: [0.6, { a: 2 }, { a: -1 }] }, ok: 'The towers burn, and he starts again, wider.', bad: 'The wind turns.' }, { t: 'Build the wall higher', d: 'Stone set in mortar, tower by tower.', fx: { M: -3, a: 1 } }, { t: 'Open the harbour', d: 'He only asked to visit the temple.', fx: { G: -2, un: 1 } }] },
    { id: 'glass', n: 'Breath into Glass', y: 'c. 50 BC', good: 1, art: 'har', at: ['Sidon', 'Sarepta', 'Berytus'], t: 'A craftsman near {p} has blown down a hollow pipe into molten glass and made a cup as thin as a leaf, in less time than it takes to say so.',
      o: [{ t: 'Set up furnaces', d: 'Soon even poor houses will drink from glass.', fx: { M: -2, G: 2, mk: 1 } }, { t: 'Study how it works', d: 'Sand, ash and a steady breath.', fx: { rp: 4 } }, { t: 'Keep the secret', d: 'Rome learns it anyway.', fx: { G: 2 } }] },
    { id: 'shipwreck', n: 'The Merchant Who Lost Everything', y: 'c. 312 BC', good: 1, art: 'tra', at: ['Kition', 'Salamis', 'Tyre'], t: 'Zeno, a merchant from {p}, has lost a cargo of purple in a shipwreck. In a bookshop in Athens he hears about Socrates, and asks where he can meet men like that.',
      o: [{ t: 'Pay for his lessons', d: 'He says later that it was his best voyage.', fx: { G: -1, rp: 5 } }, { t: 'Insure the next cargo', d: 'Every merchant puts in a little.', fx: { G: 1 } }, { t: 'Build stronger hulls', d: 'Cedar planks, pegged edge to edge.', fx: { M: -1, a: 1 } }] },
    { id: 'quake551', n: 'The Day the Sea Went Out', y: '551', art: 'dis', at: ['Berytus', 'Tripoli', 'Byblos', 'Sidon'], t: 'The earth shakes, the sea draws back from {p}, and then it returns. The famous law school at Berytus is in ruins.',
      o: [{ t: 'Rebuild the school', d: 'It moves to Sidon while the walls go up.', fx: { M: -3, rp: 2 } }, { t: 'Feed the survivors first', d: 'Bread, water and somewhere dry.', fx: { F: -2, G: -1 } }, { t: 'Sell the fallen marble', d: 'It is a sad sort of quarry.', fx: { M: 2, un: 2, sp: 1 } }] },
    { id: 'silk', n: 'The Emir’s Mulberry Trees', y: 'c. 1610', good: 1, art: 'har', at: ['Barouk', 'Jezzine', 'Sidon', 'Berytus'], t: 'Fakhr al-Din II wants mulberry trees on every terrace around {p}, for silkworms. Ships from Florence are already asking the price.',
      o: [{ t: 'Plant the terraces', d: 'Silk pays for castles, bridges and gardens.', fx: { F: -1, G: 3 } }, { t: 'Build an inn for the merchants', d: 'They will need somewhere to argue.', fx: { M: -2, mk: 1 } }, { t: 'Keep the olives', d: 'You cannot eat silk.', fx: { F: 2 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') VOICES[ID] = {
    ev: [{ n: 'Snowmelt', t: 'The springs of the white mountain run full, and every terrace drinks.', fx: { G: 1 } }, { n: 'A sail from Gadir', t: 'A ship is home from the far end of the sea with silver in its ballast.', fx: { G: 2 } }, { n: 'An autumn storm', t: 'The first gale of the season keeps the fleet in harbour and carries a patrol boat off.', fx: { a: -1 } },
      { n: 'A better chart', t: 'A captain has marked every headland between here and Cyprus.', fx: { rp: 1 } }, { n: 'The olive harvest', t: 'Every family is in the trees with a stick and a blanket, and the presses run by lamplight.', fx: { G: 1 } }],
    msg: { win: 'They came to argue about a harbour. We now have two harbours, and nothing left to argue about.', loss: 'Our fleet was the finest on the sea. It is now the finest under it.', draw: 'Both sides withdrew to count their ships, and both found the number smaller than they would like.' },
    tips: ['The mountain runs the whole length of the coast. The few rivers that cut through it are the only easy ways inland.', 'Whoever holds the islands can land almost anywhere on the shore.', 'The Valley behind the mountain is rich in grain. The coast is rich in everything else.'],
    treaty: ['Both cities may fish the channel, but neither may describe the size of the fish.', 'The price of cedar shall be fixed in silver, weighed twice, and never again discussed at weddings.', 'Any captain who finds a new coast must tell his allies within one year, or at least draw them a misleading map.'],
    adv: ['A wall keeps a city for a year, Your Majesty. A harbour keeps it for a thousand.', 'Our letters have twenty-two signs. Our invoices use all of them.', 'Plant a cedar today. Your grandchild’s grandchild will complain about the shade.', 'The sea is not a border. It is the widest road we have.'],
    chron: { win: 'The enemy sailed home lighter than they came, and the gulls saw them out.', loss: 'The banners came back by the small harbour, at night. The dyers were asked to work in plain blue for a while.', quiet: 'The ships went out, the ships came back, and the price of purple rose. The chronicler has little to add.' },
    dip: { offer: 'Your harbour is sheltered from the north wind and ours from the south. Between us, there need never be bad weather.', threat: 'We have sixty hulls on the slip and a mountain of cedar behind them. Do write back.', refuse: 'We used all twenty-two letters to consider your offer. Two of them were enough to answer it.' },
    epi: [['the Navigator', 'could find Cyprus in fog but never once found the treasury keys'], ['the Dyer', 'gave the whole army purple cloaks and was seen coming from a very long way off'], ['the Shipwright', 'launched ninety ships and lost only the ones that floated'], ['the Patient', 'waited behind the island wall until the besiegers grew old']],
    tax: ['The tax from the terraces is on its way down the mountain. So is most of the terrace, after the rain.', 'We send three jars of oil and a cedar plank. Please return the plank.', 'The snails were poor this year, Your Majesty, and they were not rich to begin with.'],
    decree: ['By order of the harbour, all dye vats shall stand downwind of the palace, whichever way the wind blows.', 'No cedar may be cut until the woodcutter has said aloud how old it is.', 'Every ship’s horse-headed prow shall be painted with its eyes open, so that it can see where it is going.'],
    rumour: ['A sailor swears there is a sea beyond Gadir with no other side. He was given a bed and some soup.', 'They say the emerald pillar in Melqart’s temple shines at night. The night watch says it is a lamp.', 'A gardener in Sidon was made king last week. He has asked for his spade back.'],
    end: { win: 'From Arwad to the southern headland the harbours were open and full, and the sails went out in the morning like birds. The letters went with them, and people far away are still using them.', loss: 'The ships were gone from the harbour before the city noticed. But the cedars stood on the mountain, and the letters were already loose in the world, and nobody has ever been able to take them back.' },
  };
})();
