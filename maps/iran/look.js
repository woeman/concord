// How Iran looks and plays in Vassalia. A plain script: runs after js/easy-rules.js, before js/easy.js (docs/MAPS.md).
// Every table is checked before it is touched, so the bot tests can run this file without a page. All art is drawn here.
(() => {
  const ID = 'irn';

  // ---------- the quick game ---------- (tuned with tests/iran/balance.mjs: following the hints wins about 6 in 10)
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = 3; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Persian name';

  // ---------- the land ----------
  if (typeof THEMES !== 'undefined') THEMES[ID] = {
    biome: { AZE: 'highland', CAS: 'lush', ALB: 'arid', ZAG: 'highland', KHO: 'steppe', PLA: 'desert', GUL: 'arid' },
    build: 'mud', landmark: 'dome', accent: '#12616b', accent2: '#c9a65b', sea: ['#0f4157', '#1f7f8a', '#5cb9b0'],
  };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    'West Azerbaijan': 'highland', 'East Azerbaijan': 'steppe', 'Ardabil': 'grassland', 'Zanjan': 'steppe',
    'Gilan': 'paddy', 'Mazandaran': 'forest', 'Golestan': 'lush',
    'North Khorasan': 'highland', 'Razavi Khorasan': 'steppe', 'South Khorasan': 'desert',
    'Semnan': 'desert', 'Tehran': 'steppe', 'Alborz': 'highland', 'Qazvin': 'steppe', 'Qom': 'arid', 'Markazi': 'steppe',
    'Kurdistan': 'highland', 'Kermanshah': 'steppe', 'Hamadan': 'steppe', 'Ilam': 'arid', 'Lorestan': 'highland',
    'Chaharmahal and Bakhtiari': 'alpine', 'Kohgiluyeh and Boyer-Ahmad': 'highland',
    'Khuzestan': 'alluvial', 'Bushehr': 'arid', 'Hormozgan': 'arid',
    'Isfahan': 'arid', 'Yazd': 'desert', 'Fars': 'olive', 'Kerman': 'desert', 'Sistan and Baluchestan': 'gobi',
  };
  if (typeof PROD_FX !== 'undefined') PROD_FX.push(['flowers', /saffron/i], ['orchard', /barberr/i], ['fish', /trout/i], ['quarry', /alumini|bauxite|zinc/i]);

  // ---------- the frames, tiles and buttons (ui/, made by build/ui.mjs) and the colours of the panels ----------
  // Whole addresses, because this page's own address is the game's, not this folder's.
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // midnight peacock, saffron gold, and an accent of turquoise glaze
      '--en:#137f9a;--en2:#0a4459;--disp:"El Messiri","Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#03121a;--c1:#061f2a;--c2:#092b39;--c2b:#0b3444;--c3:#104457;--c4:#16576d;--c5:#22788f;--k0:3,18,26;--k1:7,33,44',
      '--kg:220,174,88;--gold:#dcae58;--gold2:#f7dc9a;--gold-d:#96702f;--acc:#3cc6bf;--mut:#adbdc0',
    ].join(';') + '}';
    document.head.append(tag);
  }

  // ---------- line ornaments: the lotus frieze of Persepolis, the boteh, and star-and-cross tiles ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const lotus = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})">${P('M0 4 C-1.8 1 -1.8 -2.6 0 -5 C1.8 -2.6 1.8 1 0 4 M0 4 C-4 2.6 -5.4 -0.8 -4.8 -3.8 C-2.6 -2.8 -1.4 -0.8 0 4 M0 4 C4 2.6 5.4 -0.8 4.8 -3.8 C2.6 -2.8 1.4 -0.8 0 4', 1)}</g>`;
    const boteh = (x, y, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${P('M0 12 C-9 10 -10 -1 -3 -7 C1 -10.5 7 -10 7 -6 C7 -3.4 3.6 -3.6 3.8 -5.6 C9 0 9 11 0 12 Z', 1.1)}${P('M0 8.4 C-5 7 -5.4 0.6 -1.4 -3 C3.6 0 4.6 7 0 8.4 Z', 0.8, 0.7)}${C(-0.4, 3.4, 1.3, 1, true)}</g>`;
    MOTIFS[ID] = {
      band: [32, motifRules(32) + P('M0 10.6 C3 13 5 13 8 10.6 S13 8.2 16 10.6 S21 13 24 10.6 S29 8.2 32 10.6', 0.9, 0.8) + lotus(8, 6.2, 0.78) + `<g transform="translate(24 5.4)">${P('M0 4.6 C-2.2 2 -1.8 -0.8 0 -2.6 C1.8 -0.8 2.2 2 0 4.6Z', 1)}</g>`],
      corner: P('M4 60 V4 H60 M8 60 V8 H60', 1, 0.8) + boteh(28, 28, 1.25, 135) + rosette(16, 16, 4.5, 8) + C(46, 14, 1.5, 1, true) + C(14, 46, 1.5, 1, true) + P('M34 12 H42 M12 34 V42', 1, 0.7),
      pattern: [44, P(motifStar(22, 22, 14, 10.7, 8, -90 + 22.5), 0.9) + P('M22 0 V6 M22 38 V44 M0 22 H6 M38 22 H44', 0.8, 0.7) + P(motifStar(22, 22, 6, 4.6, 8), 0.7, 0.8) + [[0, 0], [44, 0], [0, 44], [44, 44]].map(([x, y]) => C(x, y, 5, 0.8)).join('')],
      emblem: C(32, 32, 29, 0.8) + C(32, 32, 25.5, 0.45) + motifRot(32, 32, 12, () => P('M32 32 C28.6 25 28.6 15.6 32 10.4 C35.4 15.6 35.4 25 32 32 Z', 1.2)) + motifRot(32, 32, 12, () => C(32, 8, 0.9, 1, true)) + C(32, 32, 5.4, 1) + C(32, 32, 2.6, 1, true),
    };
    if (typeof SKY !== 'undefined') {
      const G = 48, r = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}Z`, dome = (x, y, q) => `M${x - q} ${y}C${x - q * 1.15} ${y - q * 0.9} ${x - q * 0.3} ${y - q * 1.3} ${x} ${y - q * 1.75}C${x + q * 0.3} ${y - q * 1.3} ${x + q * 1.15} ${y - q * 0.9} ${x + q} ${y}Z`;
      const cypress = (x, h) => `M${x} ${G}C${x - 2.8} ${G - h * 0.5} ${x - 1} ${G - h * 0.9} ${x} ${G - h}C${x + 1} ${G - h * 0.9} ${x + 2.8} ${G - h * 0.5} ${x} ${G}Z`;
      const column = (x, h) => r(x - 0.9, G - 4 - h, 1.8, h) + r(x - 1.8, G - 5.4, 3.6, 1.6) + `M${x - 3} ${G - 4 - h}q0 -3 1.6 -3.4l1.4 1 1.4 -1q1.6 .4 1.6 3.4Z`;
      const wind = (x, h) => r(x, G - h, 6, h) + `M${x - 0.6} ${G - h}h7.2v-1.4h-7.2Z`;
      // Damavand under snow, the columns of Persepolis, a tiled dome and its twin minarets, and Yazd's windcatchers
      SKY[ID] = F(`M0 ${G}L0 40L26 34L58 12Q62 9 66 12L104 36L150 40L200 35L240 40V${G}Z`, 0.28) + F('M50 17.6L58 12Q62 9 66 12L74 17L68 15.6L65 19L61 15.4L56 18.6Z', 0.6)
        + F(r(78, G - 4, 46, 4) + [82, 89, 96, 103, 110, 117].map((x, i) => column(x, [22, 24, 15, 24, 22, 10][i])).join(''), 0.8)
        + F(r(146, 34, 30, 14) + dome(161, 34, 9) + r(142, 14, 2.6, 34) + r(177.4, 14, 2.6, 34) + r(141, 20, 4.6, 1.2) + r(176.4, 20, 4.6, 1.2), 0.75)
        + F(r(196, 39, 42, 9) + wind(200, 20) + wind(214, 25) + wind(228, 17) + cypress(134, 20) + cypress(188, 17) + cypress(40, 14) + cypress(34, 10), 0.6);
    }
  }

  // ---------- arms: a pointed tile shield under a Sasanian crown, between two boteh ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const GOLD = 'url(#hgGold)', DARK = '#1d1206';
    HERALD.NATION[ID] = {
      shape: 'kalkan', band: 'hpInlay', bandCol: '#0f5f74', metal: GOLD, charge: '#f7df8f',
      crown: () => `<path d="M33 25V17H38V13H43V17H47V11H53V17H57V13H62V17H67V25Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".6"/><path d="M33.6 22.6H66.4" stroke="#0f5f74" stroke-width="2"/>${[38, 44, 50, 56, 62].map(x => `<circle cx="${x}" cy="22.6" r=".85" fill="url(#hgPearl)"/>`).join('')}
        <path d="M44.6 10A6 6 0 0 0 55.4 10A7.4 7.4 0 0 1 44.6 10Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".4"/><circle cx="50" cy="6.4" r="4" fill="url(#hgTurq)" stroke="${DARK}" stroke-width=".5"/><path d="M33 20C25 17 21 21 15 17C18 23 14 25 11 25C18 29 27 27 33 24M67 20C75 17 79 21 85 17C82 23 86 25 89 25C82 29 73 27 67 24" fill="#a3242e" stroke="${DARK}" stroke-width=".5"/>`,
      sides: () => { const boteh = `<path d="M0 34C-9 32 -11 12 -5 3C-1 -4 7 -5 8 0C8.6 3 4.6 3.6 4.4 1C10 12 10 33 0 34Z" fill="#0f5f74" stroke="${DARK}" stroke-width=".7"/><path d="M0 31C-6.4 29 -7.6 14 -3 6C3 12 6 29 0 31Z" fill="none" stroke="${GOLD}" stroke-width="1"/><path d="M-.6 27V13" stroke="${GOLD}" stroke-width=".7"/>${[[-3, 24], [2.4, 24], [-3.2, 19], [2, 18.6]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1" fill="#a3242e"/>`).join('')}<circle cx="-.6" cy="12" r="1.5" fill="${GOLD}"/>`;
        return `<g transform="translate(11 56)">${boteh}</g><g transform="translate(89 56) scale(-1 1)">${boteh}</g>`; },
      jewels: [[50, 98.5, 'hgTurq'], [21.5, 72, 'hgRuby'], [78.5, 72, 'hgRuby']],
    };
    Object.assign(HERALD.H, {
      Achaemenids: ['#7a1f2a', 'orle', 'star8'], Safavids: ['#123f7a', 'chief', 'star8'], Elamites: ['#5a2a14', 'quarterly', 'lozenge'], Medes: ['#2f2a4a', 'pily', ''],
      Parthians: ['#1f4a3a', 'bend', 'roundel'], Ilkhanids: ['#d9cfae', 'fess', 'cloud'], Afsharids: ['#2a2018', 'chevron', ''], Saffarids: ['#5a2f14', 'wavy', 'lozenge'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Achaemenids: 'column', Safavids: 'dome', Elamites: 'ziggurat', Medes: 'wall', Parthians: 'bow', Ilkhanids: 'yurt', Afsharids: 'sword', Saffarids: 'cauldron',
    'Cyrus the Great': 'lion', 'Khosrow I': 'wall', 'Kaveh the Blacksmith': 'flag', 'Shah Abbas I': 'cannon', Surena: 'bow', 'Nader Shah': 'chevrons', Ariobarzanes: 'mountain',
    'Darius the Great': 'coin', 'Rashid al-Din': 'book', 'Amir Kabir': 'quill', 'Al-Karaji': 'waves', 'Omar Khayyam': 'astrolabe', 'Nizam al-Mulk': 'scroll', Ferdowsi: 'pens', Zoroaster: 'flame', Saadi: 'garden', Avicenna: 'staff',
  });

  // ---------- the game's own Anatolian and Mesopotamian tracks, until Iran has music of its own ----------
  if (typeof MUSIC_SETS !== 'undefined') MUSIC_SETS[ID] = { peace: ['tur-peace-02', 'irq-2', 'turk-1', 'irq-4', 'tur-peace-03'] };

  // ---------- the drawn scene: Persepolis by lamplight, under Damavand, on a floor of tiles ----------
  if (typeof mapArt === 'function') {
    const others = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = ID + sx, n = v => +v.toFixed(1), rnd = k => { const v = Math.sin(k * 12.9898) * 43758.5453; return v - Math.floor(v); };
      const stars = Array.from({ length: 34 }, (_, i) => `<circle cx="${n(rnd(i + 1) * 240)}" cy="${n(rnd(i + 91) * 40)}" r="${i % 6 ? 0.4 : 0.75}" fill="#fff" opacity="${i % 3 ? 0.45 : 0.85}"/>`).join('');
      const column = (x, h) => `<path d="M${x - 2.6} 74h5.2v-1.6h-5.2zM${x - 1.3} 72.4V${74 - h}h2.6v${h - 1.6}z"/><path d="M${x - 1.6} ${74 - h}v-2.6h3.2v2.6zM${x - 5} ${71.4 - h}c-.4-3.4.6-5 2.6-5.2l.4 1.6h4l.4-1.6c2 .2 3 1.8 2.6 5.2z"/><path d="M${x - 0.5} ${73.8 - h}V72" stroke="#ffd79a" stroke-opacity=".35" stroke-width=".4"/>`;
      const lamp = (x, y) => `<circle cx="${x}" cy="${y}" r="7" fill="url(#${p}l)"/><path d="M${x} ${y - 2.6}c1.2 1.4 1.2 2.6 0 3.4c-1.2-.8-1.2-2 0-3.4z" fill="#ffe6a8"/>`;
      const person = (x, y, c) => `<path d="M${x} ${y}c-1.2 0-1.5 1-1.6 3.6h3.2c-.1-2.6-.4-3.6-1.6-3.6z" fill="${c}"/><circle cx="${x}" cy="${y - 1}" r=".9" fill="#d9a878"/>`;
      const tile = i => { const x = i * 16 + 8; return `<g transform="translate(${x} 93.4)"><path d="M0-5L1.5-1.5 5 0 1.5 1.5 0 5-1.5 1.5-5 0-1.5-1.5z" fill="#e9d9a8"/><circle r="1.3" fill="#b3412e"/><path d="M8-4.6v9.2M4.6 0h6.8" stroke="#6fd0cb" stroke-width="1"/></g>`; };
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>
        <linearGradient id="${p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06131f"/><stop offset=".45" stop-color="#173a4a"/><stop offset=".72" stop-color="#8a5a3c"/><stop offset="1" stop-color="#e0a35a"/></linearGradient>
        <linearGradient id="${p}c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2c22"/><stop offset="1" stop-color="#9a6a3c"/></linearGradient>
        <linearGradient id="${p}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a5236"/><stop offset="1" stop-color="#0c2a33"/></linearGradient>
        <radialGradient id="${p}l"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".75"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient></defs>
        <rect width="240" height="100" fill="url(#${p}s)"/>${stars}
        <path d="M196 13a7.6 7.6 0 1 0 5 13.4a6.4 6.4 0 1 1-5-13.4z" fill="#f4efe2"/>
        <path d="M0 74V60l24-7 20 4 34-31q5-4 10 0l36 29 28-5 34 8 54-6v22z" fill="#28343c"/><path d="M66 37l12-11q5-4 10 0l12 9.6-7-1.4-4 4.4-6-5-6 5-3-3.6z" fill="#e7e2d8" opacity=".85"/>
        <path d="M0 74V66l40-5 50 5 60-4 50 5 40-4v11z" fill="#1c2226"/>
        <g fill="url(#${p}c)">${[[44, 36], [57, 38], [70, 22], [83, 38], [96, 37], [109, 38], [122, 14], [135, 36], [148, 38], [161, 30]].map(([x, h]) => column(x, h)).join('')}<path d="M174 74V46h7v-4h16v4h7v28h-9V58q-6-6-12 0v16z"/><path d="M174 46h30v-2.4h-30z" fill="#c08a50"/></g>
        <g fill="#6a4a30"><path d="M22 74h200v6H22z"/><path d="M8 80h224v3H8z" fill="#7d5a3a"/></g><path d="M22 74h200M8 80h224" stroke="#e9b877" stroke-opacity=".6" stroke-width=".5"/>
        ${[30, 50.5, 90, 129, 168, 210].map(x => lamp(x, 71)).join('')}
        ${[34, 39, 44, 62, 67, 101, 106, 111, 142, 153, 214].map((x, i) => person(x, 76, ['#a3303a', '#e9dcc0', '#1f6f78', '#c9973a'][i % 4])).join('')}
        <rect y="83" width="240" height="5" fill="url(#${p}w)"/><path d="M20 85h34M70 86.4h52M140 85h30M184 86.4h40" stroke="#ffd79a" stroke-opacity=".5" stroke-width=".6"/>
        <rect y="87.6" width="240" height="12.4" fill="#0e4f63"/><path d="M0 87.6h240M0 99.4h240" stroke="#d9b86c" stroke-width=".8"/>${Array.from({ length: 15 }, (_, i) => tile(i)).join('')}</svg>`;
    };
  }

  // ---------- sights: one or two real places in every province ----------
  if (typeof SIGHTS !== 'undefined') {
    const AT = {
      'West Azerbaijan': ['takht'], 'East Azerbaijan': ['fairychimneys', 'bricks'], 'Ardabil': ['bluetomb'], 'Zanjan': ['soltaniyeh'],
      'Gilan': ['ricefields', 'hillvillage'], 'Mazandaran': ['damavand'], 'Golestan': ['qabus'],
      'North Khorasan': ['mudfort'], 'Razavi Khorasan': ['saffron', 'asbad'], 'South Khorasan': ['barberry', 'mudfort'],
      'Semnan': ['saltdesert', 'khan'], 'Tehran': ['azadi'], 'Alborz': ['dam'], 'Qazvin': ['alamut'], 'Qom': ['rugs'], 'Markazi': ['karez'],
      'Kurdistan': ['howraman'], 'Kermanshah': ['bisotun'], 'Hamadan': ['ecbatana'], 'Ilam': ['oldbridge'], 'Lorestan': ['falak'],
      'Chaharmahal and Bakhtiari': ['blacktents'], 'Kohgiluyeh and Boyer-Ahmad': ['blacktents'],
      'Khuzestan': ['ziggurat', 'oilfire'], 'Bushehr': ['dates'], 'Hormozgan': ['lenj', 'dates'],
      'Isfahan': ['isfahan'], 'Yazd': ['yazd'], 'Fars': ['persepolis'], 'Kerman': ['bam', 'karez'], 'Sistan and Baluchestan': ['asbad', 'mound'],
    };
    const META = {
      persepolis: { r: 1.25, h: 1.0 }, isfahan: { r: 1.3, h: 1.2 }, yazd: { r: 1.1, h: 1.2 }, soltaniyeh: { r: 1.0, h: 1.4 }, qabus: { r: 0.8, h: 1.8 }, azadi: { r: 0.9, h: 1.3 }, damavand: { r: 1.4, h: 1.9 },
      takht: { r: 1.2, h: 0.6 }, bisotun: { r: 1.2, h: 1.4 }, howraman: { r: 1.1, h: 1.0 }, falak: { r: 1.0, h: 0.8 }, ecbatana: { r: 1.1, h: 1.0 }, alamut: { r: 1.1, h: 1.5 }, bam: { r: 1.2, h: 1.0 }, saffron: { r: 1.0, h: 0.4 }, barberry: { r: 1.0, h: 0.5 },
      saltdesert: { r: 1.3, h: 0.3 }, rugs: { r: 1.0, h: 0.4 }, blacktents: { r: 1.0, h: 0.5 }, lenj: { r: 0.8, h: 0.9, where: 'sea' }, asbad: { r: 1.0, h: 0.8 }, bricks: { r: 1.0, h: 0.6 },
    };
    const SAND = '#cdb083', SAND2 = '#b8976a', STONE = '#c9bda4', STONE2 = '#a99c84', TURQ = '#2fa3a0', LAPIS = '#2a5a9a', GOLD = '#d4b15a', DARK = '#3b332a', CREAM = '#eadfc6', BRICK = '#c09468', SNOW = '#f3f3ef', WATER = '#3f8f9a';
    // k: helpers bound to one sight. p places a primitive in scenery units, turned with the sight
    const DRAW = {
      persepolis: k => { // the terrace, the double stair, the standing columns of the Apadana and the Gate of All Nations
        k.box(0, 0, 0, 2.0, 0.16, 1.3, STONE2); k.box(0, 0.16, 0, 1.94, 0.02, 1.24, STONE); for (const q of [-1, 1]) for (let i = 0; i < 6; i++) k.box(q * (0.12 + i * 0.09), 0, 0.72, 0.1, 0.16 - i * 0.026, 0.12, STONE);
        for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { const h = (i * 7 + j * 3) % 5 === 0 ? 0.16 : 0.62, x = -0.72 + i * 0.2, z = -0.4 + j * 0.2; k.p('cyl', x, 0.18, z, 0.035, 0.05, 0.035, STONE2); k.p('cyl', x, 0.2, z, 0.022, h, 0.022, CREAM); if (h > 0.3) { k.box(x, 0.2 + h, z, 0.11, 0.05, 0.035, STONE); } }
        for (const q of [-1, 1]) { k.box(0.62 + q * 0.12, 0.18, 0.3, 0.07, 0.42, 0.24, STONE); k.p('ball', 0.62 + q * 0.12, 0.42, 0.45, 0.045, 0.06, 0.05, STONE2); } k.box(0.62, 0.6, 0.3, 0.32, 0.05, 0.24, STONE2);
        for (let i = 0; i < 3; i++) { const z = -0.45 + i * 0.22; k.box(0.45, 0.18, z, 0.04, 0.3, 0.06, STONE2); k.box(0.62, 0.18, z, 0.04, 0.3, 0.06, STONE2); k.box(0.535, 0.48, z, 0.23, 0.05, 0.08, STONE2); }
        for (let i = 0; i < 6; i++) k.tree('cypress', -0.9 + i * 0.36, 0.95, 0.65);
      },
      isfahan: k => { // the bridge of thirty-three arches over the Zayandeh Rud, and the Shah's tiled dome
        k.water(0, 0.42, 2.5, 0.62, 0, WATER); for (let i = 0; i < 11; i++) { const x = -1.0 + i * 0.2; k.box(x, 0, 0.42, 0.06, 0.16, 0.2, BRICK); k.arch(x + 0.1, 0.12, 0.42, 0.075, 0.03, 0.18, BRICK, 5); } k.box(0, 0.2, 0.42, 2.2, 0.035, 0.22, SAND);
        for (let i = 0; i < 16; i++) for (const q of [-1, 1]) k.box(-1.0 + i * 0.133, 0.235, 0.42 + q * 0.095, 0.05, 0.07, 0.02, BRICK);
        k.box(0, 0, -0.45, 0.9, 0.2, 0.5, SAND); k.box(0, 0, -0.18, 0.3, 0.36, 0.08, LAPIS); k.box(0, 0.04, -0.135, 0.17, 0.24, 0.01, '#123a5a'); k.p('cyl', 0, 0.2, -0.5, 0.2, 0.16, 0.2, TURQ); k.p('cyl', 0, 0.3, -0.5, 0.205, 0.03, 0.205, CREAM); k.p('ball', 0, 0.48, -0.5, 0.225, 0.2, 0.225, TURQ); k.p('cone', 0, 0.62, -0.5, 0.09, 0.17, 0.09, TURQ); k.p('cone', 0, 0.76, -0.5, 0.015, 0.12, 0.015, GOLD);
        for (const q of [-1, 1]) k.minaret(q * 0.17, -0.18, 0.72); for (let i = 0; i < 5; i++) for (const q of [-1, 1]) k.tree('poplar', q * (0.65 + i * 0.1), -0.7 + i * 0.14, 0.7);
      },
      yazd: k => { // tall windcatchers over mud-brick roofs, a domed cistern, and the slim twin minarets of the Jameh Mosque
        for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const x = -0.66 + i * 0.42 + (j % 2) * 0.08, z = -0.35 + j * 0.42, h = 0.16 + k.R() * 0.1; k.box(x, 0, z, 0.34, h, 0.32, j % 2 ? SAND : '#d8c199'); k.p('dome', x - 0.06, h, z, 0.09, 0.07, 0.09, SAND2); if ((i + j) % 2 === 0) k.wind(x + 0.09, h, z - 0.05, 0.3 + k.R() * 0.18); }
        k.p('dome', 0.95, 0, 0.45, 0.24, 0.26, 0.24, SAND2); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) k.wind(0.95 + a * 0.25, 0, 0.45 + b * 0.25, 0.5);
        k.box(0.1, 0, -0.8, 0.26, 0.52, 0.12, TURQ); k.box(0.1, 0.02, -0.735, 0.14, 0.36, 0.01, '#184a5a'); for (const q of [-1, 1]) k.minaret(0.1 + q * 0.1, -0.8, 1.1);
      },
      soltaniyeh: k => { // Oljaytu's tomb: eight sides, eight small towers and a great turquoise dome
        k.p('cyl', 0, 0, 0, 0.52, 0.5, 0.52, BRICK); k.p('cyl', 0, 0.36, 0, 0.535, 0.05, 0.535, TURQ); k.p('cyl', 0, 0.5, 0, 0.55, 0.05, 0.55, SAND); for (let i = 0; i < 8; i++) { const a = (i + 0.5) * Math.PI / 4, x = Math.cos(a), z = Math.sin(a); k.p('cyl', x * 0.47, 0.5, z * 0.47, 0.045, 0.3, 0.045, TURQ); k.p('cone', x * 0.47, 0.8, z * 0.47, 0.05, 0.09, 0.05, BRICK); const b = i * Math.PI / 4; k.box(Math.cos(b) * 0.5, 0.05, Math.sin(b) * 0.5, 0.02, 0.26, 0.2, DARK, -b); }
        k.p('cyl', 0, 0.55, 0, 0.4, 0.1, 0.4, SAND); k.p('dome', 0, 0.64, 0, 0.41, 0.46, 0.41, TURQ); k.p('cone', 0, 1.06, 0, 0.07, 0.14, 0.07, TURQ); for (let i = 0; i < 9; i++) k.hut(Math.cos(i * 0.7) * 0.95, Math.sin(i * 0.7) * 0.85, 0.18, i);
      },
      qabus: k => { // the brick tower of Qabus: ten flanges, straight up, and a cone
        k.p('dome', 0, -0.02, 0, 0.75, 0.16, 0.75, '#7f9a4c'); k.p('taper', 0, 0.12, 0, 0.19, 1.05, 0.19, BRICK); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; k.box(Math.cos(a) * 0.165, 0.12, Math.sin(a) * 0.165, 0.1, 1.05, 0.05, '#b08458', -a); } k.p('cyl', 0, 1.16, 0, 0.2, 0.04, 0.2, SAND2); k.p('cone8', 0, 1.2, 0, 0.21, 0.44, 0.21, '#a98a6a');
        for (let i = 0; i < 10; i++) k.tree('broad', Math.cos(i * 0.63) * 0.85, Math.sin(i * 0.63) * 0.8, 0.6);
      },
      azadi: k => { // the Azadi Tower in its oval garden, with the city behind
        k.p('cyl', 0, 0, 0, 0.8, 0.02, 0.6, '#7d9a55'); k.p('cyl', 0, 0.01, 0, 0.5, 0.02, 0.36, '#d9d2c2'); for (const q of [-1, 1]) for (const z of [-0.07, 0.07]) { k.p('box', q * 0.37, 0, z * 1.5, 0.1, 0.3, 0.13, CREAM, 0, 0, q * 0.62); k.p('box', q * 0.2, 0.22, z * 1.2, 0.1, 0.26, 0.12, CREAM, 0, 0, q * 0.36); k.p('box', q * 0.115, 0.44, z, 0.09, 0.24, 0.11, CREAM, 0, 0, q * 0.12); } k.box(0, 0.58, 0, 0.29, 0.36, 0.22, CREAM); k.arch(0, 0.44, 0, 0.1, 0.05, 0.23, TURQ, 7); for (const q of [-1, 1]) k.box(q * 0.06, 0.66, 0.112, 0.025, 0.2, 0.005, TURQ); k.box(0, 0.94, 0, 0.28, 0.05, 0.18, STONE);
        for (const [x, z, h] of [[-0.75, -0.7, 0.5], [-0.5, -0.8, 0.75], [-0.2, -0.75, 0.55], [0.1, -0.85, 0.9], [0.4, -0.75, 0.6], [0.7, -0.7, 0.45]]) k.box(x, 0, z, 0.17, h, 0.15, k.R() < 0.5 ? '#c9c2b4' : '#b3b0a6'); for (let i = 0; i < 8; i++) k.tree('poplar', Math.cos(i * 0.785) * 0.7, Math.sin(i * 0.785) * 0.5, 0.55);
      },
      damavand: k => { // Iran's highest mountain, a sleeping volcano, over the Caspian forest
        k.p('cone8', 0, -0.05, 0, 1.2, 1.7, 1.1, '#6d6459'); k.p('cone8', 0.1, -0.05, 0.1, 1.3, 0.75, 1.2, '#5e7a44'); k.p('cone8', 0, 0.86, 0, 0.56, 0.8, 0.52, SNOW); for (let i = 0; i < 6; i++) k.p('cone', Math.cos(i * 1.05) * 0.36, 0.72, Math.sin(i * 1.05) * 0.33, 0.13, 0.42, 0.12, SNOW); k.p('ball', 0.05, 1.72, 0, 0.12, 0.05, 0.1, '#dcdad4');
        for (let i = 0; i < 16; i++) k.tree(i % 3 ? 'broad' : 'conifer', Math.cos(i * 0.4) * 1.15, Math.sin(i * 0.4) * 1.05, 0.7);
      },
      takht: k => { // Takht-e Soleyman: a ring of walls round a deep blue lake
        k.p('taper', 0, -0.02, 0, 1.05, 0.24, 0.85, '#9a9468'); k.p('cyl', 0.1, 0.215, 0.1, 0.3, 0.02, 0.26, '#1f7fa0'); k.p('cyl', 0.1, 0.21, 0.1, 0.33, 0.015, 0.29, CREAM); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283, x = Math.cos(a) * 0.7, z = Math.sin(a) * 0.56; k.box(x, 0.2, z, 0.24, 0.13, 0.06, STONE, -a + Math.PI / 2); if (i % 3 === 0) k.p('cyl', x, 0.18, z, 0.055, 0.22, 0.055, STONE2); }
        for (const [x, z, h] of [[0, -0.28, 0.3], [-0.24, -0.26, 0.2], [0.24, -0.27, 0.24], [-0.38, 0.02, 0.16]]) k.box(x, 0.2, z, 0.16, h, 0.12, BRICK);
      },
      bisotun: k => { // Darius's words, cut high in the cliff above the road
        k.p('cone8', 0, -0.05, -0.35, 1.1, 1.4, 0.6, '#8d8272'); k.p('cone8', -0.55, -0.05, -0.25, 0.7, 0.95, 0.5, '#9a8f7e'); k.p('cone8', 0.6, -0.05, -0.3, 0.65, 0.8, 0.5, '#80776a'); k.box(0, 0, 0.0, 0.8, 0.66, 0.16, '#a0947f'); k.box(0, 0.34, 0.082, 0.46, 0.2, 0.01, CREAM); for (let i = 0; i < 7; i++) k.box(-0.18 + i * 0.06, 0.37, 0.09, 0.025, 0.11, 0.012, STONE2); for (let i = 0; i < 4; i++) k.box(0, 0.12 + i * 0.045, 0.083, 0.44, 0.018, 0.006, STONE2);
        k.water(0, 0.5, 0.8, 0.32, 0, WATER); for (let i = 0; i < 6; i++) k.tree('poplar', -0.75 + i * 0.3, 0.8, 0.8);
      },
      ecbatana: k => { // the Medes' capital as Herodotus told it: seven walls, each a different colour, the last two silver and gold
        const cols = ['#eee9dc', '#34302c', '#a8323a', '#2f5f9a', '#d0773a', '#c3c7cc', '#d9b24a']; k.p('dome', 0, -0.05, 0, 1.05, 0.5, 0.9, SAND2);
        cols.forEach((c, i) => { const r = 0.98 - i * 0.125, y = 0.03 + i * 0.068, n = 20 - i * 2; for (let j = 0; j < n; j++) { const a = j / n * 6.283; k.box(Math.cos(a) * r, y, Math.sin(a) * r * 0.86, 6.4 * r / n, 0.13, 0.045, j % 2 ? SAND : '#d8c199', -a + Math.PI / 2); k.box(Math.cos(a) * r, y + 0.13, Math.sin(a) * r * 0.86, 3.6 * r / n, 0.045, 0.05, c, -a + Math.PI / 2); } }); k.box(0, 0.46, 0, 0.2, 0.2, 0.17, CREAM); k.p('pyr', 0, 0.66, 0, 0.13, 0.08, 0.12, GOLD);
      },
      howraman: k => { // stone houses stepped up a mountainside, where one family's roof is the next family's yard
        k.p('cone8', 0, -0.05, -0.55, 1.05, 1.15, 0.6, '#7c7a5c'); k.p('cone8', -0.5, -0.05, -0.5, 0.7, 0.8, 0.5, '#8a8468'); for (let i = 0; i < 6; i++) for (let j = 0; j < 8 - i; j++) { const x = -0.7 + j * 0.2 + i * 0.1, y = i * 0.105, z = 0.42 - i * 0.13; k.box(x, 0, z, 0.19, y + 0.13, 0.14, ['#b7a88c', '#a99a7e', '#c4b69a'][(i * 3 + j) % 3]); k.box(x, y + 0.13, z, 0.2, 0.014, 0.15, '#8a6f4e'); k.box(x, y + 0.03, z + 0.072, 0.05, 0.07, 0.005, (i + j) % 3 ? '#2f5f8a' : DARK); } for (let i = 0; i < 9; i++) k.tree('poplar', -0.85 + i * 0.21, 0.72, 0.55); k.people(0, 0.6, 5, 0.5);
      },
      falak: k => { // Falak-ol-Aflak, the old brick fortress on its hill above Khorramabad
        k.p('ball', 0, -0.25, 0, 0.85, 0.72, 0.65, '#8d8468'); k.box(0, 0.36, 0, 0.78, 0.26, 0.52, BRICK); k.box(0, 0.5, 0, 0.5, 0.2, 0.3, SAND); for (const [x, z] of [[-0.4, -0.26], [0, -0.28], [0.4, -0.26], [-0.4, 0.26], [0.4, 0.26], [0, 0.28], [-0.42, 0], [0.42, 0]]) { k.p('taper', x, 0.26, z, 0.1, 0.44, 0.1, BRICK); for (let i = 0; i < 6; i++) k.box(x + Math.cos(i * 1.047) * 0.065, 0.7, z + Math.sin(i * 1.047) * 0.065, 0.03, 0.04, 0.03, SAND); } for (let i = 0; i < 7; i++) k.hut(-0.8 + i * 0.27, 0.78, 0.17); for (let i = 0; i < 6; i++) k.tree('broad', -0.9 + i * 0.36, -0.7, 0.6);
      },
      alamut: k => { // a castle on a spine of rock, with one way up
        k.p('taper', 0, -0.05, 0, 0.75, 0.85, 0.42, '#8f7d68'); k.p('cone8', -0.5, -0.05, 0.1, 0.5, 0.7, 0.4, '#9a8872'); k.p('cone8', 0.55, -0.05, -0.05, 0.5, 0.6, 0.4, '#857460'); k.box(0, 0.78, 0, 0.84, 0.16, 0.4, SAND2); k.box(-0.18, 0.92, 0, 0.3, 0.2, 0.26, SAND); for (const [x, z] of [[-0.42, -0.18], [0.42, -0.18], [-0.42, 0.18], [0.42, 0.18]]) { k.p('cyl', x, 0.7, z, 0.075, 0.36, 0.075, SAND); k.p('cyl', x, 1.06, z, 0.085, 0.03, 0.085, SAND2); } for (let i = 0; i < 6; i++) k.box(0.62 - i * 0.05, 0.05 + i * 0.12, 0.36 - i * 0.02, 0.14, 0.03, 0.05, SAND);
        for (let i = 0; i < 8; i++) k.tree('broad', -0.8 + i * 0.22, 0.75, 0.6);
      },
      bam: k => { // the citadel of Bam: a mud-brick town climbing to its keep, and date groves
        k.p('ball', -0.1, -0.2, -0.3, 0.75, 0.7, 0.5, SAND2); for (let i = 0; i < 12; i++) { const t = i / 12 * 6.283, x = Math.cos(t) * 0.92, z = Math.sin(t) * 0.74; k.box(x, 0, z, 0.5, 0.2, 0.08, SAND, -t + Math.PI / 2); k.p('taper', x, 0, z, 0.09, 0.3, 0.09, '#d3b88c'); } for (let i = 0; i < 14; i++) k.box(-0.6 + (i % 5) * 0.28, 0, 0.0 + Math.floor(i / 5) * 0.2, 0.2, 0.1 + k.R() * 0.1, 0.15, i % 2 ? SAND : '#d8c199'); k.box(-0.1, 0.4, -0.3, 0.5, 0.2, 0.34, SAND); k.box(-0.05, 0.58, -0.34, 0.2, 0.28, 0.18, '#d8c199'); for (const q of [-1, 1]) k.p('taper', -0.1 + q * 0.26, 0.3, -0.12, 0.09, 0.36, 0.09, '#d3b88c'); for (let i = 0; i < 9; i++) k.tree('palm', -1.05 + i * 0.26, 1.0, 0.75);
      },
      saffron: k => { // purple crocus rows at dawn, and the people who pick them before the sun is high
        for (let i = 0; i < 6; i++) { k.box(-0.75 + i * 0.3, 0, 0, 0.24, 0.015, 1.3, '#8a7a4c'); for (let j = 0; j < 15; j++) k.p('cone', -0.75 + i * 0.3 + (j % 2 - 0.5) * 0.1, 0.015, -0.6 + j * 0.086, 0.045, 0.06, 0.045, j % 4 ? '#8a5fb8' : '#a985d0'); } k.people(0, 0.1, 7, 0.8); for (let i = 0; i < 3; i++) k.hut(0.98, -0.4 + i * 0.35, 0.22);
      },
      barberry: k => { // hedges of barberry, red with fruit in autumn
        for (let i = 0; i < 5; i++) { k.box(-0.7 + i * 0.35, 0, 0, 0.2, 0.012, 1.4, '#a08a58'); for (let j = 0; j < 13; j++) { const x = -0.7 + i * 0.35 + (k.R() - 0.5) * 0.06, z = -0.62 + j * 0.103, q = 0.05 + k.R() * 0.03; k.p('ico', x, 0.045 + q * 0.4, z, q, q * 1.15, q, ['#8c3b34', '#a8323a', '#6f7a3e', '#b8423c'][Math.floor(k.R() * 4)]); } }
        for (let i = 0; i < 3; i++) k.hut(1.02, -0.4 + i * 0.36, 0.24); k.people(0, 0.85, 5, 0.5);
      },
      saltdesert: k => { // the great salt desert: white plates with raised edges, and a camel train crossing
        for (let i = 0; i < 26; i++) { const x = (k.R() - 0.5) * 2.3, z = (k.R() - 0.5) * 1.7, r = 0.13 + k.R() * 0.09; k.p('cyl6', x, -0.004, z, r, 0.012, r, '#f2eee4', i); k.p('cyl6', x, -0.002, z, r * 0.86, 0.012, r * 0.86, '#d9d0bd', i); } for (let i = 0; i < 6; i++) k.camel(-0.75 + i * 0.28, Math.sin(i * 0.8) * 0.12);
      },
      rugs: k => { // carpets washed and spread in the sun
        const c = ['#a3242e', '#1f4f7a', '#c9973a', '#1f6f68', '#7a2f4a']; k.water(0, -0.75, 2.2, 0.26, 0, WATER); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const x = -0.8 + i * 0.4, z = -0.38 + j * 0.42, a = c[(i + j * 2) % 5], b = c[(i + j * 2 + 2) % 5]; k.box(x, 0, z, 0.34, 0.012, 0.36, a); k.box(x, 0.008, z, 0.27, 0.012, 0.29, CREAM); k.box(x, 0.016, z, 0.23, 0.012, 0.25, b); k.p('cyl6', x, 0.026, z, 0.06, 0.008, 0.08, GOLD); } k.people(0, 0.1, 6, 0.8);
      },
      blacktents: k => { // the summer camp of the Bakhtiari and Qashqai herders: black goat-hair tents and their flocks
        for (let i = 0; i < 4; i++) { const x = -0.6 + i * 0.42, z = (i % 2) * 0.35 - 0.2; k.p('wedge', x, 0.05, z, 0.3, 0.2, 0.32, '#2b2622', i * 0.3); k.box(x, 0, z, 0.3, 0.06, 0.28, '#3a332d', i * 0.3); k.box(x, 0, z + 0.25, 0.2, 0.012, 0.14, ['#a3242e', '#c9973a', '#1f4f7a'][i % 3], i * 0.3); } k.p('cone8', -0.6, -0.05, -0.85, 0.5, 0.8, 0.4, '#8a8274'); k.p('cone8', -0.6, 0.45, -0.85, 0.2, 0.31, 0.16, SNOW); k.p('cone8', 0.3, -0.05, -0.95, 0.6, 1.0, 0.4, '#7f786b'); k.p('cone8', 0.3, 0.58, -0.95, 0.22, 0.38, 0.15, SNOW);
        for (let i = 0; i < 18; i++) k.p('ball', (k.R() - 0.5) * 1.7, 0.045, 0.45 + k.R() * 0.45, 0.045, 0.032, 0.03, i % 4 ? '#efe9dc' : '#4a3a2e'); k.p('cone', 0.05, 0, 0.35, 0.03, 0.07, 0.03, '#ff9a3a'); k.people(0, 0.35, 5, 0.6);
      },
      lenj: k => { // wooden lenj sailing boats, still built by hand on the Gulf shore
        const lenj = (x, z, l, r) => { k.box(x, 0.02, z, l, 0.1, l * 0.3, '#6a4a30', r); k.p('wedge', x + Math.cos(r) * l * 0.55, 0.04, z - Math.sin(r) * l * 0.55, l * 0.26, 0.2, l * 0.22, '#5a3d27', r); k.box(x - Math.cos(r) * l * 0.36, 0.1, z + Math.sin(r) * l * 0.36, l * 0.22, 0.13, l * 0.24, '#8a6a46', r); k.p('cyl6', x, 0.1, z, 0.012, l * 1.05, 0.012, '#5a3d27'); k.p('pyr', x + 0.02, 0.18, z + 0.02, l * 0.36, l * 0.85, 0.02, '#f1e6cc', r); }; lenj(-0.45, 0.1, 0.6, 0.2); lenj(0.35, 0.35, 0.7, -0.15); lenj(0.4, -0.4, 0.5, 0.4);
      },
      asbad: k => { // the oldest windmills known, turning flat on their shafts inside mud-brick walls
        for (let i = 0; i < 6; i++) { const x = -0.75 + i * 0.3; k.box(x, 0, 0, 0.05, 0.62, 0.34, SAND2); if (i < 5) { k.box(x + 0.15, 0, 0, 0.26, 0.2, 0.32, SAND); k.p('cyl6', x + 0.15, 0.2, 0, 0.014, 0.42, 0.014, '#5a3d27'); for (let j = 0; j < 4; j++) { const a = j * 0.785 + i * 0.4; k.box(x + 0.15, 0.24, 0, 0.21, 0.32, 0.012, '#9a7a52', a); } } } k.box(0, 0.6, 0, 1.56, 0.04, 0.06, '#7a5a3a'); for (let i = 0; i < 5; i++) k.hut(-0.7 + i * 0.36, 0.58, 0.2); k.people(0, 0.35, 4, 0.6);
      },
      bricks: k => { // the brick domes of the bazaar of Tabriz
        for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) { const x = -0.75 + i * 0.3, z = -0.45 + j * 0.3; k.box(x, 0, z, 0.3, 0.14, 0.3, BRICK); k.p('dome', x, 0.14, z, 0.13, 0.1, 0.13, (i + j) % 2 ? '#b08458' : BRICK); k.p('cyl6', x, 0.23, z, 0.025, 0.03, 0.025, DARK); } k.box(0, 0, 0.62, 0.3, 0.34, 0.08, BRICK); k.box(0, 0, 0.665, 0.16, 0.24, 0.01, DARK); k.arch(0, 0.22, 0.66, 0.09, 0.03, 0.03, TURQ, 5); k.people(0, 0.85, 6, 0.3);
      },
    };
    const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build };
    SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : base.at(map, name, biome);
    SIGHTS.meta = kind => META[kind] || base.meta(kind);
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
      if (!DRAW[kind]) return base.build(kind, api, x, y, z, s, ry, R, seed);
      const { gb, geo } = api, c = Math.cos(ry), sn = Math.sin(ry), at = (dx, dz) => [x + (dx * c + dz * sn) * s, z + (-dx * sn + dz * c) * s];
      const p = (g, dx, dy, dz, w, h, d, col, r = 0, rx = 0, rz = 0) => { const [px, pz] = at(dx, dz); gb.add(geo[g], px, y + dy * s, pz, w * s, h * s, d * s, col, ry + r, 0, rx, rz, 0.05, seed); };
      const box = (dx, dy, dz, w, h, d, col, r) => p('box', dx, dy, dz, w, h, d, col, r);
      DRAW[kind]({ p, box, R,
        water: (dx, dz, w, d, r, col) => box(dx, 0.004, dz, w, 0.018, d, col, r),
        tree: (k, dx, dz, sc) => { const [px, pz] = at(dx, dz); api.tree(k, px, y, pz, s * sc, seed); },
        arch: (dx, dy, dz, rad, th, dep, col, n) => { const da = Math.PI / n, L = 2 * rad * Math.sin(da / 2) * 1.12; for (let i = 0; i < n; i++) { const a = (i + 0.5) * da; p('box', dx + Math.cos(a) * rad, dy + Math.sin(a) * rad, dz, L, th, dep, col, 0, 0, a - Math.PI / 2); } },
        minaret: (dx, dz, h) => { p('cyl', dx, 0, dz, 0.032, h, 0.032, BRICK); p('cyl', dx, h * 0.45, dz, 0.035, h * 0.3, 0.035, TURQ); p('cyl', dx, h * 0.86, dz, 0.05, 0.03, 0.05, CREAM); p('dome', dx, h, dz, 0.034, 0.05, 0.034, TURQ); },
        wind: (dx, dy, dz, h) => { box(dx, dy, dz, 0.1, h, 0.1, SAND); for (const q of [-1, 0, 1]) { box(dx + q * 0.03, dy + h * 0.55, dz + 0.051, 0.014, h * 0.36, 0.006, DARK); box(dx + q * 0.03, dy + h * 0.55, dz - 0.051, 0.014, h * 0.36, 0.006, DARK); } box(dx, dy + h, dz, 0.12, 0.025, 0.12, CREAM); },
        hut: (dx, dz, w, r = 0) => { box(dx, 0, dz, w, w * 0.62, w * 0.9, R() < 0.5 ? SAND : '#d8c199', r); p('dome', dx, w * 0.62, dz, w * 0.4, w * 0.3, w * 0.36, SAND2); box(dx + Math.sin(r) * w * 0.455, 0, dz + Math.cos(r) * w * 0.455, w * 0.22, w * 0.4, 0.006, DARK, r); },
        people: (dx, dz, n, rad) => { for (let i = 0; i < n; i++) { const a = R() * 6.28, q = R() * rad, px = dx + Math.cos(a) * q, pz = dz + Math.sin(a) * q; p('taper', px, 0, pz, 0.018, 0.07, 0.018, ['#a3242e', '#1f6f78', '#e9dcc0', '#7a5a3a'][i % 4]); p('ico', px, 0.085, pz, 0.016, 0.018, 0.016, '#c99a72'); } },
        camel: (dx, dz) => { for (const [a, b] of [[-0.04, -0.018], [0.04, -0.018], [-0.04, 0.018], [0.04, 0.018]]) p('cyl6', dx + a, 0, dz + b, 0.008, 0.08, 0.008, '#a07a4a'); p('ball', dx, 0.1, dz, 0.075, 0.045, 0.035, '#b8925a'); p('ico', dx, 0.145, dz, 0.035, 0.035, 0.03, '#a3242e'); p('box', dx + 0.08, 0.1, dz, 0.018, 0.09, 0.018, '#b8925a', 0, 0, -0.35); p('ico', dx + 0.115, 0.19, dz, 0.03, 0.018, 0.016, '#b8925a'); },
      });
    };
  }

  // ---------- 3D towns: Iraq's mud brick and Pakistan's brick, which suit the plateau. Each file loads once ----------
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need) {
    const need = MODELS3D.need, versions = MODELS3D.versions, MIX = { house: ['irq', 'pak'], castle: ['irq'], town: ['irq'], village: ['irq'], farm: ['irq'], mine: ['irq'], stall: ['irq'] };
    let asked = null;
    MODELS3D.versions = (id, piece) => id === ID ? [...new Set((MIX[piece] || []).flatMap(c => versions(c, piece)))] : versions(id, piece);
    MODELS3D.need = id => id !== ID ? need(id) : asked || (asked = Promise.all([need('irq'), need('pak')]).then(() => { MODELS3D.done[ID] = true; if (MODELS3D.onReady) MODELS3D.onReady(ID); }));
  }

  // ---------- moments from history, for the full game ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'royalroad', n: 'The Royal Road', y: 'c. 500 BC', good: 1, art: 'tra', at: ['Khuzestan', 'Kermanshah', 'Hamadan', 'Ilam'], t: 'Darius the Great wants riders to carry a message from Susa to the Aegean in about a week. {p} must stable the fresh horses.',
      o: [{ t: 'Build the post stations', d: 'A stable, an inn and a market a day’s ride apart.', fx: { M: -2, mk: 1 } }, { t: 'Breed the horses', d: 'The best go to your own riders.', fx: { F: -1, a: 1 } }, { t: 'Charge the merchants', d: 'The king’s road is safe, and safety has a price.', fx: { G: 2 } }] },
    { id: 'qanat', n: 'Water Under the Desert', y: 'c. 1000', good: 1, art: 'har', at: ['Yazd', 'Kerman', 'Markazi', 'South Khorasan'], t: 'Diggers in {p} have found water at the foot of the hills. A sloping tunnel, a qanat, could carry it to the dry fields with no pump at all.',
      o: [{ t: 'Dig the whole tunnel', d: 'Slow, dangerous work that waters the land for centuries.', fx: { M: -2, F: 4 } }, { t: 'Write down the method', d: 'Others will learn to find hidden water.', fx: { G: -1, rp: 4 } }, { t: 'Share an old channel', d: 'Each family takes its hour of water.', fx: { F: 1 } }] },
    { id: 'shahnameh', n: 'The Book of Kings', y: '1010', good: 1, art: 'tra', at: ['Razavi Khorasan', 'North Khorasan', 'Semnan'], t: 'After more than thirty years, the poet Ferdowsi has finished the Shahnameh, some fifty thousand couplets of kings and heroes. He asks {p} for a patron.',
      o: [{ t: 'Pay him what he is worth', d: 'His words will outlast every palace.', fx: { G: -2, calm: 1, rp: 3 } }, { t: 'Send storytellers to the camps', d: 'Soldiers fight better with Rostam in their ears.', fx: { G: -1, a: 1 } }, { t: 'Praise him, and pay later', d: 'It costs nothing today.', fx: { rp: 1 } }] },
    { id: 'calendar', n: 'The Length of a Year', y: '1079', good: 1, art: 'har', at: ['Isfahan', 'Razavi Khorasan', 'Qazvin'], t: 'Omar Khayyam and his fellow astronomers have measured the year to within seconds. {p} can have a calendar that keeps spring where it belongs.',
      o: [{ t: 'Build an observatory', d: 'Fine instruments, and scholars to use them.', fx: { G: -2, rp: 5 } }, { t: 'Give it to the farmers', d: 'Everyone sows on the right day.', fx: { F: 2 } }, { t: 'Set the tax day by it', d: 'After the harvest, not before.', fx: { G: 1, calm: 1 } }] },
    { id: 'mongols', n: 'Riders from the East', y: '1220', art: 'ban', at: ['Razavi Khorasan', 'North Khorasan', 'Semnan'], t: 'A Mongol army is coming down the Silk Road towards {p}. The cities that shut their gates have not been heard from since.',
      o: [{ t: 'Hold the walls', d: 'Buy time for the towns behind you.', fx: { a: -2 } }, { t: 'Open the gates and pay', d: 'Silver, grain and silence.', fx: { G: -2, F: -2 } }, { t: 'Hide in the hills', d: 'People live. Fields and wells do not.', fx: { un: 2, wreck: 1 } }] },
    { id: 'halfworld', n: 'Half the World', y: '1598', good: 1, art: 'tra', at: ['Isfahan', 'Yazd', 'Fars'], t: 'Shah Abbas moves his capital to Isfahan and plans a square so grand that people will say Isfahan is half the world. {p} is to send its best tile makers.',
      o: [{ t: 'Send them all', d: 'The bazaar around the square fills with trade.', fx: { M: -2, mk: 1, G: 1 } }, { t: 'Open a school of tile work', d: 'Blue and gold, worked out with compass and rule.', fx: { G: -1, rp: 4 } }, { t: 'Sell him the tiles', d: 'Seven colours, at seven prices.', fx: { G: 2 } }] },
    { id: 'hormuz', n: 'The Island of Hormuz', y: '1622', art: 'ban', at: ['Hormozgan', 'Bushehr', 'Fars'], t: 'For a century a Portuguese fort has taxed every ship that enters the Gulf. English captains off {p} offer to help the shah take it back.',
      o: [{ t: 'Hire their ships', d: 'Persian soldiers, English guns.', fx: { G: -2, odds: [0.65, { G: 5, a: 1 }, { a: -1 }] }, ok: 'The fort falls, and a new port opens on the shore.', bad: 'The fort holds out another season.' }, { t: 'Build your own port', d: 'Let the trade come to the mainland.', fx: { M: -2, mk: 1 } }, { t: 'Keep paying', d: 'The merchants grumble.', fx: { G: -1, un: 1 } }] },
    { id: 'silk', n: 'A Bad Year for Silkworms', y: '1600s', art: 'har', at: ['Gilan', 'Mazandaran', 'Golestan'], t: 'A cold spring on the Caspian coast has killed the mulberry leaves, and the silkworms of {p} are starving. Buyers from Isfahan are waiting.',
      o: [{ t: 'Bring leaves from the hills', d: 'Carts day and night to save the crop.', fx: { F: -1, M: -1, G: 1 } }, { t: 'Plant rice instead', d: 'Less money, more dinner.', fx: { G: -2, F: 3 } }, { t: 'Let the buyers go', d: 'They may not come back.', fx: { un: 1, sp: 1 } }] },
    { id: 'delhi', n: 'Nader Shah Comes Home', y: '1739', good: 1, art: 'tra', at: ['Razavi Khorasan', 'Sistan and Baluchestan', 'Kerman'], t: 'Nader Shah returns from Delhi with so much treasure that he cancels taxes for three years. His column winds past {p} for days.',
      o: [{ t: 'Cheer the tax holiday', d: 'The whole country breathes out.', fx: { G: -1, calm: 1, F: 2 } }, { t: 'Sell supplies to the army', d: 'Soldiers with gold are poor bargainers.', fx: { F: -1, G: 4 } }, { t: 'Recruit his veterans', d: 'They have seen enough marching to know how.', fx: { G: -2, a: 2 } }] },
    { id: 'tabriz1780', n: 'The Tabriz Earthquake', y: '1780', art: 'dis', at: ['East Azerbaijan', 'West Azerbaijan', 'Ardabil', 'Zanjan'], t: 'In the middle of winter the ground tears open north of the city. Almost nothing in {p} is left standing.',
      o: [{ t: 'Rebuild in timber and brick', d: 'Walls that bend a little before they break.', fx: { M: -3 } }, { t: 'Shelter the people first', d: 'Tents, bread and firewood until spring.', fx: { F: -2, G: -1 } }, { t: 'Wait for the thaw', d: 'It is a long winter.', fx: { wreck: 1, un: 1, sp: 1 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') VOICES[ID] = {
    ev: [{ n: 'Nowruz', t: 'Spring begins and the new year with it. Every house is swept, and the markets stay open late.', fx: { G: 1 } }, { n: 'Water in the qanat', t: 'Snowmelt fills the tunnels under the desert, and the fields drink all summer.', fx: { G: 2 } }, { n: 'A hundred and twenty day wind', t: 'The summer wind of Sistan blows for weeks and scatters a patrol.', fx: { a: -1 } },
      { n: 'A new star table', t: 'The astronomers finish a year of measuring and ask for one more year.', fx: { rp: 1 } }, { n: 'Saffron harvest', t: 'The crocus fields bloom for a few short weeks, and every hand is needed before sunrise.', fx: { G: 1 } }],
    msg: { win: 'They held the pass. We held the well behind it. By noon they were asking very politely about water.', loss: 'Our cavalry charged beautifully. A poet has already improved the ending, but the ending has not improved for us.', draw: 'Both armies stopped for tea. Neither has found a good reason to start again.' },
    tips: ['Two mountain chains hold up the country: the Alborz along the Caspian Sea and the Zagros down the west. Between them lies a high, dry plateau.', 'Hold the caravan towns on the edge of the desert. Nobody crosses it without them.', 'The Caspian Coast is green and wet, and the Central Plateau is almost dry. Feed one from the other.'],
    treaty: ['The disputed garden shall belong to whichever envoy can recite the most Saadi before the tea goes cold.', 'All water from the shared qanat shall be measured with a copper bowl, a witness and no arguments after dark.', 'The loser shall deliver one carpet, with a single deliberate mistake in it, since only heaven is perfect.'],
    adv: ['The mountains keep our enemies out, Your Majesty. They are equally good at keeping our taxes in.', 'A road is cheaper than a war, and it can be used in both directions.', 'Persia has been conquered before. Within a generation the conquerors were writing Persian poetry.', 'Look after the water, and the water will look after the crown.'],
    chron: { win: 'The enemy withdrew across the salt desert, which charged them its usual toll.', loss: 'The banners came home by the back gate, and the poets were asked to write about gardens this year.', quiet: 'The qanats ran, the caravans came, and the pomegranates were excellent. The chronicler has little to add.' },
    dip: { offer: 'Your roads and ours meet at the same well. Let us agree that both may drink, and save our arrows for those who foul it.', threat: 'We have counted your towers. We mention it only so that you may count them too, while they are all there.', refuse: 'Your letter was read aloud in the garden. The nightingale made a better case.' },
    epi: [['the Gardener', 'planted four thousand trees and lost only three provinces while watering them'], ['the Well Digger', 'solved every problem of state by digging, and was right more often than not'], ['the Nearly Great', 'was one city short of an empire, and mentioned it at dinner'], ['the Patient', 'waited out two sieges, a drought and a very long poem']],
  };
  if (typeof VOICES !== 'undefined') Object.assign(VOICES[ID], {
    tax: ['The barley was ready for the collector, but the wind of Sistan reached it first and has not left a receipt.', 'Our finest carpet was set aside for the treasury. It is nearly finished. It has been nearly finished since my grandfather’s time.', 'We sent the pistachios by camel. The camel arrived in excellent health.'],
    decree: ['By order of the court, no one may cut down a cypress without first apologising to it in verse.', 'Every windcatcher in Yazd shall be saluted on hot afternoons, in recognition of long service.', 'Tea shall be poured before any complaint is heard, and the complaint shall wait until the glass is empty.'],
    rumour: ['A camel driver swears there is a city under the salt. He also swears his camel told him.', 'They say the shah walks the bazaar in disguise. The carpet sellers all know, and charge him extra.', 'A coppersmith in Sistan is telling everyone he will be king one day. It has happened before.'],
    end: { win: 'From the Caspian to the Gulf the roads were open again, and couriers rode them with good news for once. The gardens were watered, the poets were paid, and the mountains did not look surprised.', loss: 'The columns stood, as they do, and the court that walked among them went elsewhere. Someone kept the qanat clear, and in the spring the garden came back without being told to.' },
  });
})();
