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

  // ---------- the models: Iran's own landmarks, houses, forts and farms (models/, made by build/models) ----------
  // Sight models are drawn at the size they were made. Town pieces are sized by how wide a patch of ground they cover.
  const TOWN = { 'castle': ['castle1', 1.5], 'castle~2': ['castle2', 1.35], 'house': ['house1', 0.86], 'house~2': ['house2', 0.86], 'town': ['town', 1.7], 'village': ['village', 1.45], 'farm': ['farm', 1.35], 'mine': ['mine', 1.35], 'stall': ['stall', 0.62], 'sign': ['pigeons', 1.25], 'mill': ['pigeons', 1.25], 'tractor': ['camel', 0.34] };
  const AT = {
    'West Azerbaijan': ['takht'], 'East Azerbaijan': ['kandovan', 'bazaar'], 'Ardabil': ['sabalan'], 'Zanjan': ['soltaniyeh'],
    'Gilan': ['rice', 'masuleh'], 'Mazandaran': ['damavand'], 'Golestan': ['qabus', 'leopard'],
    'North Khorasan': ['mudfort', 'riders'], 'Razavi Khorasan': ['saffron', 'khan'], 'South Khorasan': ['barberry', 'mudfort'],
    'Semnan': ['salt', 'khan'], 'Tehran': ['azadi'], 'Alborz': ['dam'], 'Qazvin': ['alamut'], 'Qom': ['rugs'], 'Markazi': ['garden'],
    'Kurdistan': ['howraman'], 'Kermanshah': ['bisotun'], 'Hamadan': ['ecbatana'], 'Ilam': ['oldbridge'], 'Lorestan': ['falak'],
    'Chaharmahal and Bakhtiari': ['camp'], 'Kohgiluyeh and Boyer-Ahmad': ['camp', 'derrick'],
    'Khuzestan': ['ziggurat', 'susa', 'derrick'], 'Bushehr': ['dates'], 'Hormozgan': ['lenj', 'dates'],
    'Isfahan': ['isfahan', 'siosepol'], 'Yazd': ['yazd'], 'Fars': ['persepolis'], 'Kerman': ['bam', 'garden'], 'Sistan and Baluchestan': ['asbad', 'camp'],
  };
  // r: the ground a sight needs, h: its height, k: drawn larger or smaller, y: raised or sunk, turn: how far it may be swung round
  const META = {
    isfahan: { r: 1.15, h: 1.3, k: 1.15 }, persepolis: { r: 1.2, h: 1.0, k: 1.1 }, azadi: { r: 0.9, h: 1.3, k: 1.1 }, soltaniyeh: { r: 0.8, h: 1.4 }, qabus: { r: 0.8, h: 1.9 }, yazd: { r: 1.15, h: 1.2 }, bam: { r: 1.15, h: 1.0 }, ziggurat: { r: 1.0, h: 1.0 },
    riders: { r: 1.0, h: 0.7 }, leopard: { r: 0.7, h: 0.8 }, susa: { r: 1.2, h: 0.9 }, falak: { r: 0.95, h: 0.9 }, alamut: { r: 0.9, h: 1.3 }, takht: { r: 1.05, h: 0.7 }, bisotun: { r: 1.1, h: 1.4 }, ecbatana: { r: 1.0, h: 0.9 }, howraman: { r: 1.0, h: 1.0 }, masuleh: { r: 1.0, h: 1.0 }, asbad: { r: 1.0, h: 0.8 }, khan: { r: 1.0, h: 0.6 },
    damavand: { r: 1.2, h: 1.6 }, sabalan: { r: 1.05, h: 1.0 }, siosepol: { r: 1.15, h: 0.5 }, oldbridge: { r: 1.0, h: 0.7 }, dam: { r: 1.0, h: 0.9, k: 0.85 }, bazaar: { r: 1.0, h: 0.5 }, kandovan: { r: 1.0, h: 1.0 }, derrick: { r: 0.9, h: 1.1 }, garden: { r: 1.1, h: 0.7 },
    saffron: { r: 1.0, h: 0.3 }, barberry: { r: 0.95, h: 0.4 }, rice: { r: 1.0, h: 0.6 }, salt: { r: 1.2, h: 0.3 }, rugs: { r: 0.85, h: 0.4, k: 0.58 }, camp: { r: 1.05, h: 0.4 }, lenj: { r: 0.6, h: 1.1, where: 'sea' }, dates: { r: 0.95, h: 0.9 }, mudfort: { r: 1.05, h: 0.9 },
  };
  // animals and figures from Meshy's free community models (CC0, credited in NOTES.md): which one, x, height, z, size, turn
  const line = (n, f) => Array.from({ length: n }, (_, i) => f(i)), GUESTS = {
    persepolis: [...[-1, 1].flatMap(q => [['lamassu', -0.62 + q * 0.115, 0.2, 0.47, 0.2, 0], ['lamassu', -0.62 + q * 0.115, 0.2, 0.07, 0.2, Math.PI]])],
    salt: line(6, i => ['camel', -0.85 + i * 0.32, 0.012, 0.1 - 0.16 * Math.sin(i * 0.75), 0.155, Math.PI / 2 - 0.25 * Math.cos(i * 0.75)]),
    khan: line(4, i => ['camel', -0.75 + i * 0.27, 0, 0.98 + 0.04 * (i % 2), 0.125, Math.PI / 2 + 0.1 * (i % 3)]),
    camp: [...line(6, i => ['goat', 0.42 + 0.13 * (i % 3), 0.004, 0.26 + 0.14 * (i >> 1), 0.05 + 0.006 * (i % 2), i * 1.9]), ['camel', 0.95, 0, 0.42, 0.125, -0.7]],
    derrick: [['camel', -0.75, 0.012, 0.45, 0.14, 2.2]],
    howraman: line(4, i => ['goat', -0.6 + 0.17 * i, 0, 0.98, 0.06, 1.2 + i * 0.8]),
    riders: [[0, 0], [-0.3, 0.26], [0.32, 0.22], [-0.58, 0.54], [0.02, 0.56], [0.6, 0.5]].map(([x, z], i) => ['horseman', x, 0, 0.3 - z, 0.25, 0.12 * ((i % 3) - 1)]),
    leopard: [['leopard', 0, 0.3, 0.02, 0.42, 0.25]],
  }, TINT = { lamassu: [1.75, 1.6, 1.32], horseman: [2.3, 2.0, 1.7] };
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

    // the country's own colours of earth. The names keep their behaviour (dunes, salt, woods); only the paint changes, and only while Iran is on the table
    const EARTH = {
      lush: { a: '#5d8a3e', b: '#86a94c' }, forest: { a: '#35643a', b: '#578045', dens: 0.95 }, paddy: { a: '#6ea548', b: '#9cc25a' }, olive: { a: '#a8834e', b: '#c9a45e' }, grassland: { a: '#8f9c50', b: '#b5b264' },
      steppe: { a: '#b88a46', b: '#d2ab5e' }, highland: { a: '#9c7460', b: '#bd8f66' }, alpine: { a: '#8d7a70', b: '#a99a78' }, arid: { a: '#c0814e', b: '#d8a266' }, desert: { a: '#cf9763', b: '#e2b882' }, gobi: { a: '#c27f50', b: '#d9a468' }, alluvial: { a: '#8f9a56', b: '#b7aa6a' },
    };
    let worn = null; // the colours put aside while Iran's are in use
    const paint = on => {
      if (typeof BIOMES === 'undefined' || !on === !worn) return;
      if (on) { worn = { tone: { ...LAND_TONE } }; for (const k in EARTH) if (BIOMES[k]) { worn[k] = { ...BIOMES[k] }; Object.assign(BIOMES[k], EARTH[k]); } Object.assign(LAND_TONE, { sat: 1.0, dim: 0.86 }); }
      else { for (const k in EARTH) if (worn[k]) Object.assign(BIOMES[k], worn[k]); Object.assign(LAND_TONE, worn.tone); worn = null; }
    };

    const own = { need: M.need, versions: M.versions, get: M.get }, pieces = {}; let asked = null;
    for (const k in TOWN) { const p = k.split('~')[0]; (pieces[p] || (pieces[p] = [])).push(KEY(TOWN[k][0])); wide[KEY(TOWN[k][0]) + '*'] = TOWN[k][1]; }
    M.versions = (id, piece) => id === ID ? pieces[piece] || [] : own.versions(id, piece);
    M.get = (key, s) => key.startsWith(ID + '-m-') ? M.geo[key] ? { g: M.geo[key], k: wide[key + '*'] * s / wide[key] } : null : own.get(key, s);
    M.need = id => {
      paint(id === ID); if (id !== ID) return own.need(id); if (!window.THREE) return Promise.resolve();
      return asked || (asked = Promise.all([...new Set(Object.values(AT).flat().filter(k => k !== 'riders').concat('crags', Object.values(GUESTS).flat().map(g => g[0]), Object.values(TOWN).map(t => t[0])))].map(load)).then(() => { M.geo[`${ID}-sign`] = M.geo[KEY('pigeons')]; M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
    };

    // the game's own oil field, dam, quarry and salt works are plain blocks; our sights stand in for them, and the sculpted mine stays
    if (typeof prodFx === 'function') { const all = prodFx; prodFx = pr => { const s = all(pr); if (typeof MAPD !== 'undefined' && MAPD.id === ID && /oil|gas|refin|salt|hydropower|marble|stone|cement|brick/i.test(pr)) s.delete('quarry'); return s; }; }

    // ---------- sights: one or two real places in every province ----------
    const base = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build }, stuff = {};
    SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : base.at(map, name, biome);
    SIGHTS.meta = kind => META[kind] || base.meta(kind);
    const material = k => stuff[k] || (stuff[k] = new THREE.MeshStandardMaterial({ map: M.pic[k], roughness: 0.8, metalness: 0, color: new THREE.Color(...(TINT[k.split('-m-')[1]] || [1.04, 1.03, 1.0])), envMapIntensity: 1.25 }));
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
      if (api.map !== ID) return base.build(kind, api, x, y, z, s, ry, R, seed);
      if (!M.done[ID]) return; // still loading: the board is laid again when the models arrive
      // the board hangs its scenery on each province, so a sight joins its province once the board is up, and rises with it
      queueMicrotask(() => {
        const v = window.__v3 && window.__v3(), i = MAPD.p.findIndex(p => p.n === api.name), tile = v && v.tiles[i]; if (!tile) return;
        const g = new THREE.Group(), put = ([f, px, py, pz, k, turn]) => { const key = KEY(f); if (!M.geo[key]) return; const m = new THREE.Mesh(M.geo[key], material(key)); m.position.set(px, py, pz); m.rotation.y = turn; m.scale.setScalar(k); m.castShadow = m.receiveShadow = true; m.userData.p = i; g.add(m); };
        g.position.set(x, y, z); g.rotation.y = ry; g.scale.setScalar(s * (META[kind].k || 1) * 1.2); g.userData.sight = kind; if (kind !== 'riders') put([kind === 'leopard' ? 'crags' : kind, 0, 0, 0, 1, 0]); (GUESTS[kind] || []).forEach(put); tile.mesh.add(g);
      });
    };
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
