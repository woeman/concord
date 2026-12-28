// How Hatti looks and plays in Vassalia. A plain script: runs after js/easy-rules.js, before js/easy.js (docs/MAPS.md).
// Grey-blue rock, bleached grass, snow in the gullies and storm light over the passes. Every table is checked before it is touched,
// so the bot tests can run this file without a page. All art is drawn here or built in build/models.
// To restyle: the ground is BIOMES and TONE below, the panels are the --c and --gold lines, the models are PALETTE in build/models/paint.py,
// and the light is the entry `hat` in ../light.js and ../alive.js.
(() => {
  const ID = 'hat';

  // ---------- the quick game ---------- (tuned with tests/iran/balance.mjs)
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = 0; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';

  // ---------- the land: pale steppe, blue-grey heights, dark northern woods, white tuff, a lake of salt and a green southern plain ----------
  if (typeof BIOMES !== 'undefined') Object.assign(BIOMES, {
    hatsteppe: { a: '#b9a878', b: '#d6c79c', trees: { poplar: 0.7, broad: 0.3 }, dens: 0.08, hills: 0.3 },
    hatfield:  { a: '#b0a474', b: '#d3c391', trees: { poplar: 0.8, broad: 0.2 }, dens: 0.12, hills: 0.15 },
    hathigh:   { a: '#858c84', b: '#b3b3a2', trees: { conifer: 0.7, broad: 0.3 }, dens: 0.2, hills: 0.8 },
    hatwood:   { a: '#4e6f52', b: '#7b8e5e', trees: { conifer: 0.75, broad: 0.25 }, dens: 0.62, hills: 0.7 },
    hatcoast:  { a: '#728a55', b: '#a3a86b', trees: { broad: 0.6, conifer: 0.4 }, dens: 0.4, hills: 0.4 },
    hatsouth:  { a: '#87945f', b: '#b5ab78', trees: { olive: 0.5, broad: 0.3, cypress: 0.2 }, dens: 0.28, hills: 0.2 },
    hattuff:   { a: '#d3bba4', b: '#ecdcc8', trees: { poplar: 0.8, broad: 0.2 }, dens: 0.08, hills: 0.4 },
    hatsalt:   { a: '#cfc6b0', b: '#ece8df', trees: { poplar: 1 }, dens: 0.03, hills: 0 },
  });
  if (typeof THEMES !== 'undefined') THEMES[ID] = {
    biome: { HAT: 'hatsteppe', NOR: 'hatwood', UPP: 'hathigh', LOW: 'hatsteppe', WES: 'hatsteppe', SOU: 'hatsouth' },
    build: 'hatmud', landmark: 'ziggurat', accent: '#8f3b25', accent2: '#d8a83e', sea: ['#10303f', '#2b6478', '#8fc3c4'],
  };
  if (typeof BUILD !== 'undefined') BUILD.hatmud = { wall: '#dcc6a0', roof: '#bfa681', roof2: '#a98f6b', tower: '#d2ba92', top: 'crenel', stone: '#8e98a3', flat: 1, walls: ['#dcc6a0', '#ebdcbd', '#c9a878'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    Hattusa: 'hathigh', Sapinuwa: 'hatsteppe', Tapikka: 'hatfield', Ankuwa: 'hatfield', Kanesh: 'hatsteppe', Nerik: 'hatwood', Zalpa: 'hatcoast', Sinope: 'hatcoast', Kastama: 'hatwood', Pala: 'hatwood', 'Kaska Coast': 'hatwood',
    Samuha: 'hathigh', Sarissa: 'hathigh', 'Upper Land': 'hathigh', Kummanni: 'hathigh', Melid: 'hatfield', Nenassa: 'hattuff', 'Salt Lake': 'hatsalt', Purushanda: 'hatsteppe', Ikkuwaniya: 'hatfield', Tuwanuwa: 'hathigh', Pitassa: 'hatsteppe',
    Ankara: 'hatsteppe', Gordion: 'hatsteppe', Dorylaion: 'hatsteppe', Hapalla: 'hathigh', 'Eflatunpınar': 'hathigh', Parha: 'hatsouth', Tarhuntassa: 'hathigh', Tarsa: 'hatsouth', Adaniya: 'hatsouth', Marqas: 'hatsouth', Carchemish: 'hatsteppe',
  };
  if (typeof PROD_FX !== 'undefined') PROD_FX.push(['orchard', /apricots|oranges|hazelnuts/i], ['fish', /river fish|fishing/i]);

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // storm blue near black, pale bronze, and an accent of the green stone of Hattusa
      '--en:#8f3b25;--en2:#4a1c12;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#0a0f15;--c1:#111922;--c2:#19232e;--c2b:#1f2b37;--c3:#2a3947;--c4:#3a4c5c;--c5:#5a7183;--k0:10,15,21;--k1:22,32,42',
      '--kg:214,170,104;--gold:#d6aa68;--gold2:#f4deb0;--gold-d:#8f6c3e;--acc:#6fbf9c;--mut:#aab6bf',
    ].join(';') + '}';
    document.head.append(tag);
  }

  // ---------- line ornaments: the sun disc of the royal graves, the twisted band, and the winged sun of the kings ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const disc = (x, y, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${C(0, 0, 8, 1.3) + P('M-7 -3.6H7 M-8 0H8 M-7 3.6H7 M-3.6 -7V7 M0 -8V8 M3.6 -7V7', 0.8)}${[-60, -30, 0, 30, 60].map(a => `<g transform="rotate(${a})">${P('M0 -8V-11.4', 1) + C(0, -12.4, 1.1, 1, true)}</g>`).join('')}</g>`;
    const winged = (x, y, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${C(0, 0, 3.4, 1.1) + C(0, 0, 1, 1, true) + P('M-4 -1.6 H-17 L-14.6 1 H-4 M-14 1 L-12 3.4 H-3.6 M4 -1.6 H17 L14.6 1 H4 M14 1 L12 3.4 H3.6 M-1.6 3.4 C-2 6 -5 6.4 -5.4 4.6 M1.6 3.4 C2 6 5 6.4 5.4 4.6', 1)}</g>`;
    MOTIFS[ID] = {
      band: [36, motifRules(36) + P('M0 8 C4.5 2.6 13.5 2.6 18 8 S31.5 13.4 36 8 M0 8 C4.5 13.4 13.5 13.4 18 8 S31.5 2.6 36 8', 1.1) + C(9, 8, 1.5, 1, true) + C(27, 8, 1.5, 1, true)],
      corner: P('M4 60 V4 H60 M8 60 V8 H60', 1, 0.8) + disc(29, 29, 1.05, 135) + P('M14 14 L20 20 M12 22 C12 16 16 12 22 12', 1) + C(46, 14, 1.5, 1, true) + C(14, 46, 1.5, 1, true) + P('M34 12 H42 M12 34 V42', 1, 0.7),
      pattern: [48, disc(12, 13, 0.62) + winged(36, 36, 0.6) + C(36, 12, 2, 0.8) + C(12, 36, 2, 0.8) + P('M0 24 L4 20 L8 24 L4 28 Z M20 24 L24 20 L28 24 L24 28 Z M40 24 L44 20 L48 24 L44 28 Z', 0.7, 0.5)],
      emblem: C(32, 32, 29, 0.8) + C(32, 32, 26, 0.45) + disc(32, 36, 1.2) + winged(32, 15.5, 0.98) + P('M14 52 C18 49 22 49 26 52 S34 55 38 52 S46 49 50 52', 1.1),
    };
    if (typeof SKY !== 'undefined') {
      const G = 48, r = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}Z`, mer = (x, y, w, n) => Array.from({ length: n }, (_, i) => { const a = w / n, q = x + i * a; return `M${q + 0.2} ${y}q${a * 0.12} -2.4 ${a / 2 - 0.2} -3.2q${a * 0.38} .8 ${a / 2 - 0.2} 3.2Z`; }).join('');
      const tower = (x, y, w) => r(x, y, w, G - y) + r(x - 0.7, y - 0.4, w + 1.4, 1.4) + mer(x - 0.7, y, w + 1.4, Math.max(2, Math.round(w / 3))), fir = (x, h) => `M${x} ${G - h}L${x + h * 0.13} ${G - h * 0.62}h${-h * 0.05}L${x + h * 0.2} ${G - h * 0.32}h${-h * 0.06}L${x + h * 0.25} ${G}H${x - h * 0.25}L${x - h * 0.14} ${G - h * 0.32}h${-h * 0.06}L${x - h * 0.08} ${G - h * 0.62}h${-h * 0.05}Z`;
      // the volcano and the snow ridges, firs, and Hattusa with its parabolic gate
      SKY[ID] = F(`M0 ${G}V34L18 26L30 30L52 12L58 13L78 29L96 21L112 30L138 24L158 33L184 20L204 31L240 28V${G}Z`, 0.26) + F('M52 12L58 13L68 21L62 20L58 24L53 19L47 22L42 21ZM184 20L194 26L187 25L182 28L176 25Z', 0.6)
        + F(fir(14, 20) + fir(24, 26) + fir(35, 17) + fir(212, 24) + fir(223, 18) + fir(232, 27), 0.75)
        + F(`${tower(78, 27, 11)}${r(89, 34, 14, 14)}${mer(89, 34, 14, 5)}${tower(103, 20, 13)}M116 ${G}V26h18V${G}h-4C129 37 127.4 31 125 30C122.6 31 121 37 120 ${G}Z${tower(134, 20, 13)}${r(147, 34, 14, 14)}${mer(147, 34, 14, 5)}${tower(161, 27, 11)}${r(172, 36, 18, 12)}${mer(172, 36, 18, 6)}`, 0.78);
    }
  }

  // ---------- arms: a shield waisted like a Hittite one, under the tall horned cap of the gods, a fir on each side ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const GOLD = 'url(#hgGold)', DARK = '#0d141b';
    HERALD.NATION[ID] = {
      shape: 'arch', band: 'hpFret', bandCol: '#7a2f1e', metal: GOLD, charge: '#f6e2b2',
      crown: () => `<path d="M36 26C38 15 45 9 50 3C55 9 62 15 64 26Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".6"/>${[[23, 13], [17.5, 10.4], [12.6, 7.2]].map(([y, w]) => `<path d="M${50 - w} ${y}q-3.4 -1.4 -3.6 -5q3.2 2.6 5.4 2.8M${50 + w} ${y}q3.4 -1.4 3.6 -5q-3.2 2.6 -5.4 2.8" fill="${GOLD}" stroke="${DARK}" stroke-width=".5"/>`).join('')}<path d="M36.6 23.4H63.4" stroke="#7a2f1e" stroke-width="2.2"/>${[41, 45.5, 50, 54.5, 59].map(x => `<circle cx="${x}" cy="23.4" r=".9" fill="url(#hgPearl)"/>`).join('')}`,
      sides: () => { const c = `<path d="M0 34V6" stroke="${DARK}" stroke-width="2"/>${[[30, 8.4], [22, 7], [14.6, 5.4], [8, 3.6]].map(([y, w]) => `<path d="M${-w} ${y}L0 ${y - 9.6}L${w} ${y}Q0 ${y - 2} ${-w} ${y}Z" fill="#33564a" stroke="${DARK}" stroke-width=".5"/>`).join('')}`;
        return `<g transform="translate(9 58)">${c}</g><g transform="translate(91 58)">${c}</g>`; },
      jewels: [[50, 98.5, 'hgTurq'], [21.5, 74, 'hgRuby'], [78.5, 74, 'hgRuby']],
    };
    Object.assign(HERALD.H, {
      Hittites: ['#7a2f1e', 'orle', 'star8'], Kaska: ['#1f4a2c', 'pily', ''], 'Assyrian Merchants': ['#17406e', 'fess', 'roundel'], Hurrians: ['#54205c', 'chief', 'star8'],
      Phrygians: ['#7a2016', 'quarterly', ''], Tuwaneans: ['#46581a', 'bend', 'roundel'], Carchemishites: ['#10504e', 'wavy', 'roundel'], Tarhuntassans: ['#7a2c42', 'chevron', 'lozenge'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Hittites: 'sun', Kaska: 'pine', 'Assyrian Merchants': 'scales', Hurrians: 'bolt', Phrygians: 'ox', Tuwaneans: 'wine', Carchemishites: 'river', Tarhuntassans: 'mountain',
    'Muwatalli II': 'chariot', 'Suppiluliuma I': 'crown', 'Mursili II': 'bolt', 'Mursili I': 'path', 'Hattusili I': 'lion', Pihhuniya: 'spear', Hannutti: 'shieldR', Piyassili: 'fortress',
    'Pushu-ken': 'scales', Lamassi: 'scroll', Himuili: 'bundle', 'Midas of Phrygia': 'hand', Gordias: 'ox',
    'Hattusili III': 'dove', Telipinu: 'book', Puduhepa: 'seal', 'Diogenes of Sinope': 'lantern', 'Strabo of Amaseia': 'map', 'Apollonius of Tyana': 'path',
  });

  // ---------- the game's own Anatolian tracks, until Hatti has music of its own ----------
  if (typeof MUSIC_SETS !== 'undefined') MUSIC_SETS[ID] = { peace: ['turk-1', 'tur-peace-02', 'tur-peace-03', 'irq-2'] };

  // ---------- the drawn scene: the Lion Gate as a storm comes over the mountains ----------
  if (typeof mapArt === 'function') {
    const others = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = ID + sx, n = v => +v.toFixed(1), rnd = k => { const v = Math.sin(k * 12.9898) * 43758.5453; return v - Math.floor(v); };
      const rain = Array.from({ length: 54 }, (_, i) => { const x = rnd(i + 1) * 130 - 10, y = rnd(i + 61) * 60; return `M${n(x)} ${n(y)}l-3 9`; }).join('');
      const mer = (x, y, w, k) => Array.from({ length: k }, (_, i) => { const a = w / k, q = x + i * a; return `M${n(q + 0.3)} ${y}q${n(a * 0.1)} -3 ${n(a / 2 - 0.3)} -4q${n(a * 0.4)} 1 ${n(a / 2 - 0.3)} 4z`; }).join('');
      const tower = (x, y, w, c) => `<path d="M${x} 82V${y}h${w}V82z" fill="${c}"/><path d="M${x} 82V66h${w}V82z" fill="#4b5a6a"/><path d="M${x} 71h${w}M${x} 76.4h${w}M${n(x + w * 0.3)} 66v5M${n(x + w * 0.66)} 71v5.4M${n(x + w * 0.2)} 76.4v6M${n(x + w * 0.8)} 66v5" stroke="#26313d" stroke-width=".6"/><path d="M${x} ${y + 7}h${w}" stroke="#8f3b25" stroke-width="1.6"/><path d="M${x - 1} ${y}h${w + 2}v2.4h${-w - 2}z${mer(x - 1, y, w + 2, Math.round(w / 4.4))}" fill="#e8d3a8"/>${[0.3, 0.66].map(t => `<path d="M${n(x + w * t)} ${y + 12}h2v4.4h-2z" fill="#ffcf7e"/>`).join('')}`;
      const fir = (x, y, h, c) => `<path d="M${x} ${y - h}l${n(h * 0.14)} ${n(h * 0.38)}h${n(-h * 0.05)}l${n(h * 0.12)} ${n(h * 0.3)}h${n(-h * 0.06)}l${n(h * 0.12)} ${n(h * 0.32)}h${n(-h * 0.54)}l${n(h * 0.12)} ${n(-h * 0.32)}h${n(-h * 0.06)}l${n(h * 0.12)} ${n(-h * 0.3)}h${n(-h * 0.05)}z" fill="${c}"/>`;
      const lion = (x, f) => `<g transform="translate(${x} 82) scale(${f} 1)"><path d="M-5 0V-9C-6-14-5-19 0-20C5-19 6-14 5-9V0H2V-6H-2V0z" fill="#aeb6b8"/><circle cx="0" cy="-16" r="6.4" fill="#8f999e"/><circle cx="0" cy="-15.4" r="4.4" fill="#c6cccb"/><path d="M-2.4-13.6h4.8l-1 2h-2.8z" fill="#5a2420"/><path d="M-1.9-16.6h.9M1-16.6h.9" stroke="#20262c" stroke-width="1"/></g>`;
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>
        <linearGradient id="${p}s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121b2a"/><stop offset=".45" stop-color="#3a4f66"/><stop offset=".75" stop-color="#a7a08e"/><stop offset="1" stop-color="#f0cf8a"/></linearGradient>
        <linearGradient id="${p}g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c906c"/><stop offset="1" stop-color="#3b3a34"/></linearGradient>
        <linearGradient id="${p}t" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a98f68"/><stop offset="1" stop-color="#dcc08c"/></linearGradient></defs>
        <rect width="240" height="100" fill="url(#${p}s)"/><path d="M0 0H170C160 8 142 6 132 12C118 9 106 18 92 14C78 22 60 15 44 21C28 17 12 24 0 20z" fill="#0e1520" opacity=".75"/><path d="M0 20c14 6 26 0 44 5s34-2 50 1 24-6 38-4c-10 8-26 6-38 10s-32 0-48 4-32-2-46 2z" fill="#263446" opacity=".6"/>
        <path d="M61 18l-7 13 5-1-8 16 4-1-5 11" stroke="#fdf3cf" stroke-width="1.3" fill="none"/><path d="M61 18l-7 13 5-1-8 16 4-1-5 11" stroke="#ffe9a8" stroke-width="4" fill="none" opacity=".22"/>
        <path d="M0 74V58l18-9 14 5 22-22 5 1 18 20 16-7 20 11 22-8 22 9 30-19 22 14 31-8v29z" fill="#53677c"/><path d="M54 32l5 1 9 10-5-1-4 5-5-6-7 4-4-2zM187 39l12 8-7-1-5 4-6-4-5 1z" fill="#eef3f7"/>
        <path d="M0 78v-10l40-5 46 6 60-5 94 3v14z" fill="#6f7a6a"/>${[[8, 76, 26], [20, 79, 32], [33, 77, 22], [222, 78, 34], [233, 80, 26], [208, 77, 20]].map(([x, y, h], i) => fir(x, y, h, i % 2 ? '#203a35' : '#2b4a42')).join('')}
        <path d="${rain}" stroke="#c8d6e2" stroke-opacity=".28" stroke-width=".5"/>
        <path d="M44 82V58h38v24zM158 82V58h38v24z" fill="#b39a70"/><path d="M44 82V68h38v14zM158 82V68h38v14z" fill="#4b5a6a"/><path d="M44 61h38M158 61h38" stroke="#8f3b25" stroke-width="1.4"/><path d="${mer(44, 58, 38, 9)}${mer(158, 58, 38, 9)}" fill="#e8d3a8"/>
        ${tower(76, 34, 28, 'url(#' + p + 't)')}${tower(136, 34, 28, 'url(#' + p + 't)')}<path d="M104 82V42h32v40z" fill="#b89c70"/><path d="${mer(104, 42, 32, 7)}" fill="#e8d3a8"/><path d="M104 82V56h32v26z" fill="#7d8894"/><path d="M110 82C111 66 115 59 120 58C125 59 129 66 130 82z" fill="#ffc870"/><path d="M113 82C114 69 117 63 120 62C123 63 126 69 127 82z" fill="#5a2a1a"/>
        ${lion(106, 1)}${lion(134, -1)}<path d="M0 81c60-3 180-3 240 0v19H0z" fill="url(#${p}g)"/><path d="M108 83h24l22 17H88z" fill="#c7c1ae" opacity=".8"/><path d="M104 87h33M98 92h45" stroke="#7f7a6a" stroke-width=".7"/>
        ${[[70, 91, '#8f3b25'], [80, 94, '#2f5a72'], [168, 92, '#e6d8b8']].map(([x, y, c]) => `<path d="M${x} ${y}l2-9h2.6l2 9z" fill="${c}"/><circle cx="${x + 3.3}" cy="${y - 10.4}" r="1.6" fill="#3a2a22"/>`).join('')}</svg>`;
    };
  }

  // ---------- the models: Hatti's own landmarks, houses and forts (models/, made by build/models) ----------
  // Sight models are drawn at the size they were made. Town pieces are sized by how wide a patch of ground they cover.
  const TOWN = { castle: ['castle1', 1.45], 'castle~2': ['castle2', 1.35], house: ['house1', 0.86], 'house~2': ['house2', 0.80], town: ['town', 1.6], village: ['village', 1.5], farm: ['farm', 1.3], mine: ['mine', 1.3], stall: ['stall', 0.6], sign: ['shrine', 0.6], mill: ['shrine', 0.7] };
  const AT = {
    Hattusa: ['hattusa', 'yazilikaya'], Sapinuwa: ['archive', 'alaca'], Tapikka: ['silos', 'ruin'], Ankuwa: ['ruin', 'liongate'], Kanesh: ['kanesh', 'erciyes'],
    Nerik: ['nerik', 'pinewood'], Zalpa: ['fishers', 'ruin'], Sinope: ['sinope', 'pinewood'], Kastama: ['pinewood', 'beehives'], Pala: ['loggers', 'pinewood'], 'Kaska Coast': ['kaska', 'hazel'],
    Samuha: ['samuha', 'weavers'], Sarissa: ['sarissa', 'beehives'], 'Upper Land': ['smelter', 'snowrange'], Kummanni: ['kummanni', 'snowrange'], Melid: ['melid', 'orchard'],
    Nenassa: ['chimneys', 'dovecotes'], 'Salt Lake': ['saltlake', 'caravan'], Purushanda: ['smelter', 'caravan'], Ikkuwaniya: ['catalhoyuk', 'silos'], Tuwanuwa: ['ivriz', 'silvermine'], Pitassa: ['sheepfold', 'ruin'],
    Ankara: ['ankara', 'goats'], Gordion: ['gordion', 'tumulus'], Dorylaion: ['midasstone', 'sheepfold'], Hapalla: ['rockcastle', 'goats'], 'Eflatunpınar': ['eflatun', 'pinewood'],
    Parha: ['perge', 'citrus'], Tarhuntassa: ['tarhuntassa', 'snowrange'], Tarsa: ['cilician', 'citrus'], Adaniya: ['karatepe', 'cottonfield'], Marqas: ['marqas', 'orchard'], Carchemish: ['carchemish', 'fishers'],
  };
  // r: the ground a sight needs, h: its height, k: drawn larger or smaller, back: moved north by so many cells
  const META = {
    hattusa: { r: 1.75, h: 1.0, k: 1.5, back: 2.3 }, yazilikaya: { r: 1.1, h: 0.7, k: 1.05 }, liongate: { r: 1.0, h: 0.8, k: 0.9 }, alaca: { r: 1.0, h: 0.6 }, archive: { r: 0.95, h: 0.5 }, silos: { r: 0.98, h: 0.3 }, kanesh: { r: 1.2, h: 0.6, k: 1.15 }, erciyes: { r: 1.35, h: 1.1, k: 1.35 }, caravan: { r: 0.95, h: 0.2, k: 0.7 },
    nerik: { r: 1.05, h: 0.6 }, pinewood: { r: 0.6, h: 0.8 }, fishers: { r: 0.6, h: 0.4, where: 'coast' }, sinope: { r: 1.05, h: 0.4, where: 'coast' }, beehives: { r: 0.72, h: 0.4, k: 0.85 }, loggers: { r: 1.0, h: 0.8 }, kaska: { r: 1.05, h: 0.7 }, hazel: { r: 0.85, h: 0.6, k: 0.9 },
    samuha: { r: 1.05, h: 0.5 }, weavers: { r: 0.9, h: 0.3, k: 0.9 }, sarissa: { r: 1.05, h: 0.6 }, smelter: { r: 0.95, h: 0.4, k: 0.9 }, snowrange: { r: 1.5, h: 1.0, k: 1.2 }, kummanni: { r: 1.05, h: 0.7 }, melid: { r: 1.05, h: 0.6 }, orchard: { r: 0.95, h: 0.4, k: 0.9 },
    chimneys: { r: 1.05, h: 1.3, k: 1.1 }, dovecotes: { r: 1.0, h: 0.8 }, saltlake: { r: 1.2, h: 0.2, k: 1.35 }, catalhoyuk: { r: 1.0, h: 0.4 }, ivriz: { r: 1.1, h: 1.2 }, silvermine: { r: 0.98, h: 0.8, k: 0.9 }, sheepfold: { r: 1.0, h: 0.3, k: 0.9 },
    ankara: { r: 1.0, h: 0.8 }, goats: { r: 0.8, h: 0.3, k: 0.8 }, gordion: { r: 1.05, h: 0.6 }, tumulus: { r: 1.1, h: 0.8 }, midasstone: { r: 1.0, h: 1.0 }, rockcastle: { r: 0.95, h: 1.2, k: 1.05 }, eflatun: { r: 1.1, h: 0.8, k: 1.25 },
    perge: { r: 0.95, h: 0.5 }, citrus: { r: 0.85, h: 0.3, k: 0.85 }, tarhuntassa: { r: 1.0, h: 0.8 }, cilician: { r: 1.2, h: 1.0, k: 1.1 }, karatepe: { r: 1.05, h: 0.6 }, cottonfield: { r: 0.85, h: 0.2, k: 0.8 }, marqas: { r: 1.05, h: 0.7 }, carchemish: { r: 1.15, h: 0.7, k: 1.1 }, ruin: { r: 0.62, h: 0.3 },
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
        g.position.set(x, y, z - (META[kind].back || 0)); g.rotation.y = ry; g.scale.setScalar(s * (META[kind].k || 1) * 1.2); g.userData.sight = kind; put([kind, 0, 0, 0, 1, 0]); tile.mesh.add(g);
      });
    };
  }


  // ---------- the living board: the Red River in its great bend, the salt lake, snow on the ranges, and the tin road ----------
  // Vassalia paints the country on one canvas and hands it to three.js as a texture. This adds to that canvas on the way.
  // Courses and ridges are in degrees, traced by eye from the open Natural Earth relief and well-known places (NOTES.md).
  const LL = ([lon, lat]) => [(lon - 29.7) * KX, (42.25 - lat) * KY], KX = 26.2157, KY = 33.6061;
  const RIVERS = [
    { w: 1.35, p: [[38.3, 39.8], [37.4, 39.8], [36.6, 39.55], [36.0, 39.1], [35.4, 38.86], [34.75, 38.74], [34.0, 39.05], [33.5, 39.5], [33.45, 40.0], [33.9, 40.45], [34.35, 40.75], [34.6, 41.05], [35.3, 41.15], [35.8, 41.35], [35.95, 41.72]] }, // the Marassantiya, the Red River
    { w: 0.95, p: [[30.6, 39.3], [31.4, 39.4], [32.0, 39.7], [31.7, 40.1], [30.8, 40.3], [30.4, 40.6], [30.4, 41.1]] }, // the Sangarius
    { w: 1.2, p: [[38.9, 38.75], [38.5, 38.45], [38.4, 37.9], [38.0, 37.3], [38.02, 36.8], [38.1, 36.0]] }, // the Euphrates
    { w: 0.7, p: [[37.9, 40.2], [37.0, 40.35], [36.2, 40.5], [36.4, 41.0], [36.7, 41.35]] }, { w: 0.6, p: [[36.6, 38.4], [36.2, 37.9], [35.9, 37.5], [35.55, 37.1], [35.4, 36.6]] }, { w: 0.6, p: [[37.2, 38.3], [36.9, 37.7], [36.4, 37.2], [35.9, 36.95], [35.6, 36.75], [35.5, 36.45]] },
    { w: 0.5, p: [[33.2, 37.0], [33.6, 36.6], [33.95, 36.35]] },
  ].map((r, j) => { const q = r.p.map(LL), o = []; let d = j * 7; for (let i = 0; i + 1 < q.length; i++) { const [a, b] = q[i], [c, e] = q[i + 1], l = Math.hypot(c - a, e - b), n = Math.max(1, Math.round(l / 1.1)); for (let k = i ? 1 : 0; k <= n; k++) { const t = k / n, w = Math.sin((d + l * t) * 0.55) * 0.62 + Math.sin((d + l * t) * 1.35 + j) * 0.36; o.push([a + (c - a) * t - (e - b) / l * w, b + (e - b) * t + (c - a) / l * w]); } d += l; } return { w: r.w * 0.82, p: o }; }); // rivers wander
  const RIDGES = [
    { r: 6.4, p: [[31.0, 37.45], [31.9, 37.05], [32.7, 36.75], [33.5, 36.9], [34.2, 37.25], [34.75, 37.5], [35.2, 37.85]] }, { r: 6.6, p: [[35.6, 37.8], [36.1, 38.25], [36.5, 38.65], [37.0, 38.6]] }, // Taurus, Anti-Taurus
    { r: 6, p: [[36.6, 40.75], [37.4, 40.45], [38.3, 40.4], [39.0, 40.35]] }, { r: 4.6, p: [[32.2, 41.35], [33.1, 41.65], [34.0, 41.55], [34.7, 41.4]] }, { r: 4.4, p: [[38.0, 39.4], [38.9, 39.5]] }, { r: 4.6, p: [[35.45, 38.53], [35.52, 38.5]] }, // Pontic, Ilgaz, the Upper Land, Erciyes
  ].map(r => ({ r: r.r, p: r.p.map(LL) }));
  const ROADS = [[[34.45, 40.0], [35.0, 39.45], [35.65, 38.8], [35.1, 38.2], [34.7, 37.7], [34.75, 37.2], [35.4, 37.05], [36.5, 37.2], [38.0, 36.85]], [[34.45, 40.0], [35.3, 40.35], [35.85, 40.0], [36.4, 39.65], [37.0, 39.15], [38.1, 38.4]], [[35.65, 38.8], [34.7, 38.55], [33.8, 38.2], [32.7, 37.9], [31.75, 37.8]], [[34.45, 40.0], [33.5, 40.0], [32.8, 39.9], [31.8, 39.65], [30.6, 39.7]]].map(p => p.map(LL));
  const LAKES = [{ at: [32.87, 39.02], rx: 5.8, ry: 8.4, salt: 1 }, { at: [31.42, 37.76], rx: 2.0, ry: 5.0 }, { at: [30.86, 38.05], rx: 1.7, ry: 4.4 }].map(l => ({ ...l, c: LL(l.at) }));
  if (typeof THREE !== 'undefined' && typeof document !== 'undefined') {
    const T = THREE, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID, Texture = T.CanvasTexture, hash = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
    const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), p = hash(i, j), q = hash(i + 1, j), r = hash(i, j + 1), s = hash(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; };
    const cloud = (x, y) => soft(x * 0.23, y * 0.23) * 0.5 + soft(x * 0.7 + 9, y * 0.7) * 0.32 + soft(x * 2.1, y * 2.1 + 5) * 0.18, clamp = v => Math.max(0, Math.min(1, v));
    const near = (line, x, y) => { let b = 1e9; for (let i = 0; i + 1 < line.length; i++) { const [ax, ay] = line[i], [bx, by] = line[i + 1], dx = bx - ax, dy = by - ay, t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)); b = Math.min(b, Math.hypot(x - ax - dx * t, y - ay - dy * t)); } return b; };
    const flow = r => (g, R) => r.p.forEach(([x, y], i) => { const n = r.p[i + 1]; if (!i) g.moveTo(x * R, y * R); else if (n) g.quadraticCurveTo(x * R, y * R, (x + n[0]) / 2 * R, (y + n[1]) / 2 * R); else g.lineTo(x * R, y * R); });
    const paint = cv => {
      const M = MAPS[ID], R = cv.width / M.W, g = cv.getContext('2d'), G = [], cells = atob(M.g); for (let i = 0; i < cells.length; i += 2) for (let k = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); k < n; k++) G.push(v);
      const S = 5, W = M.W * S, H = M.H * S, m = document.createElement('canvas'); m.width = W; m.height = H; const q = m.getContext('2d'), im = q.createImageData(W, H), D = im.data, land = M.p.map(p => PROV_LAND[ID][p.n]);
      const sea = new Float32Array(M.W * M.H).fill(99), line = []; for (let k = 0; k < G.length; k++) if (G[k] === 0) { sea[k] = 0; line.push(k); } for (let h = 0; h < line.length; h++) { const k = line[h]; if (sea[k] > 4) break; for (const o of [1, -1, M.W, -M.W]) if (sea[k + o] > sea[k] + 1) { sea[k + o] = sea[k] + 1; line.push(k + o); } }
      const put = (o, r, gg, b, a) => { const A = D[o + 3] / 255, t = a + A * (1 - a); if (t <= 0) return; D[o] = (r * a + D[o] * A * (1 - a)) / t; D[o + 1] = (gg * a + D[o + 1] * A * (1 - a)) / t; D[o + 2] = (b * a + D[o + 2] * A * (1 - a)) / t; D[o + 3] = t * 255; };
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = (x + 0.5) / S, Y = (y + 0.5) / S, k = (Y | 0) * M.W + (X | 0), v = G[k]; if (!v) continue; const o = (y * W + x) * 4; if (v === 255) { const c = steppe(X, Y), b = clamp((2.6 - sea[k]) / 2) * 0.7; put(o, c[0] + (214 - c[0]) * b, c[1] + (206 - c[1]) * b, c[2] + (180 - c[2]) * b, 1); continue; } const L = land[v - 1], p = M.p[v - 1], n = cloud(X, Y), town = clamp((Math.hypot(X - p.lx, Y - p.ly) - 1.3) / 1.6);
        if (sea[k] < 3) put(o, 216, 210, 188, clamp((2.6 - sea[k]) / 2) * 0.6 * (0.6 + 0.6 * n)); // shingle
        if (/hathigh|hatwood|hatsteppe/.test(L)) { // bare blue-grey rock: ledges that follow the slope, broken stone between
          const e = Y * 0.55 + (soft(X * 0.13, Y * 0.13) - 0.5) * 16 + (n - 0.5) * 3, t = Math.abs(((e * 0.8) % 1 + 1) % 1 - 0.5) * 2, K = L === 'hathigh' ? 1 : 0.4, patch = clamp((soft(X * 0.15 + 3, Y * 0.15) - (L === 'hathigh' ? 0.30 : 0.52)) * 4.5);
          put(o, 122, 134, 146, patch * K * 0.55 * (0.5 + n) * town); put(o, 62, 72, 86, clamp((t - 0.78) * 6) * 0.5 * patch * town); put(o, 214, 220, 222, clamp((0.16 - t) * 7) * 0.45 * patch * town);
          put(o, 176, 184, 188, clamp((soft(X * 0.9 + 31, Y * 0.9) * 0.6 + soft(X * 2.7, Y * 2.7 + 8) * 0.4 - 0.60) * 6) * 0.55 * K);
        }
        if (L === 'hatfield' || L === 'hatsouth') { // strips of barley, fallow and plough land
          const u = X * 0.94 + Y * 0.34, w = Y * 0.94 - X * 0.34, B = Math.floor(w / 5.6), i = Math.floor(u * 1.25 + hash(B, 3) * 9), P = L === 'hatfield' ? [[216, 196, 138], [178, 168, 116], [150, 122, 96], [228, 214, 168], [142, 146, 98], [196, 176, 126]] : [[116, 136, 78], [198, 182, 118], [94, 116, 72], [154, 158, 98], [140, 106, 80], [214, 208, 182]], c = P[Math.floor(hash(i, B) * 6)], f = Math.abs(((u * 1.25 + hash(B, 3) * 9) % 1 + 1) % 1 - 0.5) * 2, g2 = Math.abs(((w / 5.6) % 1 + 1) % 1 - 0.5) * 2;
          put(o, c[0], c[1], c[2], 0.60 * town * clamp((soft(X * 0.13, Y * 0.13 + 4) - 0.26) * 5)); if (f > 0.90 || g2 > 0.965) put(o, 104, 96, 62, 0.30 * town);
        }
        if (L === 'hattuff') { // white tuff cut by dry valleys, banded rose and ochre
          const e = soft(X * 0.16, Y * 0.16) * 6 + n * 1.4, t = Math.abs((e % 1) - 0.5) * 2, v2 = Math.abs(soft(X * 0.24 + 60, Y * 0.24) - 0.5); put(o, 250, 242, 230, 0.55 * n * town); put(o, 214, 160, 134, clamp((t - 0.66) * 4) * 0.45 * town); put(o, 150, 116, 100, clamp(1 - v2 * 20) * 0.5 * town);
        }
        if (/hatsteppe/.test(L)) put(o, 236, 226, 190, clamp((soft(X * 0.32 + 12, Y * 0.32) - 0.55) * 4) * 0.42 * town); // grass bleached by the sun
        for (const l of LAKES) { const a = Math.atan2((Y - l.c[1]) / l.ry, (X - l.c[0]) / l.rx), d = Math.hypot((X - l.c[0]) / l.rx, (Y - l.c[1]) / l.ry) * (1 + 0.16 * Math.sin(a * 3 + 1) + 0.10 * Math.sin(a * 5)) + (n - 0.5) * 0.12;
          if (l.salt) { if (d < 1.5) { put(o, 250, 247, 244, clamp((1.5 - d) * 4)); if (d < 1) put(o, 226, 168, 170, clamp((1 - d) * 9) * 0.8); if (d < 0.84) put(o, 98, 146, 164, clamp((0.84 - d) * 8) * 0.9); if (d < 0.5) put(o, 58, 112, 138, clamp((0.5 - d) * 4) * 0.7); const cr = Math.abs(soft(X * 0.8, Y * 0.8) - 0.5); if (d > 1) put(o, 196, 186, 184, clamp(1 - cr * 24) * 0.45 * clamp((1.4 - d) * 3)); } }
          else if (d < 1.14) { put(o, 222, 220, 196, clamp((1.14 - d) * 9) * 0.8); if (d < 1) put(o, 47, 122, 144, clamp((1 - d) * 14)); if (d < 0.7) put(o, 24, 84, 112, clamp((0.7 - d) * 4) * 0.7); } }
        if (/hathigh|hatwood|hatsouth|hatsteppe/.test(L)) for (const r of RIDGES) { const d = near(r.p, X, Y); if (d < r.r) { const a = clamp((n + 0.66 * (1 - d / r.r) - 0.84) * 6) * (0.35 + 0.65 * town); put(o, 236, 242, 250, a * 0.93); } }
      }
      q.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(m, 0, 0, cv.width, cv.height);
      g.save(); g.lineCap = g.lineJoin = 'round';
      // the donkey roads, worn pale
      for (const [w, c, d] of [[0.62, 'rgba(92,78,58,.34)', []], [0.40, 'rgba(238,224,190,.62)', []], [0.16, 'rgba(120,98,70,.55)', [0.5, 0.7]]]) for (const p of ROADS) { g.strokeStyle = c; g.lineWidth = w * R; g.setLineDash(d.map(v => v * R)); g.beginPath(); flow({ p })(g, R); g.stroke(); } g.setLineDash([]);

      for (const [w, c] of [[1.9, 'rgba(108,124,74,.5)'], [1.24, 'rgba(222,212,184,.78)'], [0.94, '#1f5a6e'], [0.62, '#3f8b9c'], [0.15, 'rgba(222,246,246,.5)']]) RIVERS.forEach((r, i) => { g.strokeStyle = !i && c === '#1f5a6e' ? '#6e4a3a' : !i && c === '#3f8b9c' ? '#a87058' : c; const n = r.p.length, cut = [0, 0.06, 0.12, 0.2, 1].map(t => Math.round(t * (n - 1))); [0.3, 0.55, 0.8, 1].forEach((k, j) => { g.beginPath(); flow({ p: r.p.slice(Math.max(0, cut[j] - 1), cut[j + 1] + 1) })(g, R); g.lineWidth = w * r.w * R * k; g.stroke(); }); }); // the Red River runs red with clay
      g.restore();
    };
    T.CanvasTexture = function (cv, ...rest) { if (here() && cv && cv.width > MAPD.W * 3 && cv.width / MAPD.W === cv.height / MAPD.H) paint(cv); return new Texture(cv, ...rest); };
    T.CanvasTexture.prototype = Texture.prototype;

    // the short crossings along each coast, as beads, and the names of the two seas
    const X0 = -20, X1 = 262, Z0 = -40, Z1 = 262;
    const roads = () => {
      const k = 7, cv = document.createElement('canvas'); cv.width = (X1 - X0) * k; cv.height = (Z1 - Z0) * k; const g = cv.getContext('2d'), at = (x, z) => [(x - X0) * k, (z - Z0) * k], P = MAPD.p, W = MAPD.W, H = MAPD.H;
      const G = [], cells = atob(MAPD.g || ''); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v); const wet = (x, z) => { const a = x | 0, b = z | 0; return a >= 0 && b >= 0 && a < W && b < H && G[b * W + a] === 0; };
      for (const [a, b] of MAPD.sea || []) { const p = P[a], q = P[b], A = [p.lx, p.ly], B = [q.lx, q.ly], south = (A[1] + B[1]) / 2 > H / 2, L = Math.hypot(B[0] - A[0], B[1] - A[1]), n = Math.round(L / 1.1), cx = (A[0] + B[0]) / 2, cz = south ? Math.max(A[1], B[1]) + L * 0.36 : Math.min(A[1], B[1]) - L * 0.36;
        for (let i = 0; i <= n; i++) { const t = i / n, x = (1 - t) ** 2 * A[0] + 2 * t * (1 - t) * cx + t * t * B[0], z = (1 - t) ** 2 * A[1] + 2 * t * (1 - t) * cz + t * t * B[1]; if (!wet(x, z)) continue; const [u, v] = at(x, z); g.globalAlpha = 0.9; g.fillStyle = '#0c1c26'; g.beginPath(); g.arc(u, v, 0.32 * k, 0, 7); g.fill(); g.fillStyle = '#f4deb0'; g.beginPath(); g.arc(u, v, 0.21 * k, 0, 7); g.fill(); } }
      for (const [x, z, name, note] of [[72, -11, 'THE BLACK SEA', 'the edge of the Kaska woods'], [96, 233, 'THE GREAT SEA', 'as the Hittites called the Mediterranean']]) { const [u, v] = at(x, z); g.save(); g.translate(u, v); g.textAlign = 'center'; g.globalAlpha = 0.9; g.lineJoin = 'round'; g.font = `600 ${6.4 * k}px Cinzel, "Times New Roman", serif`; if ('letterSpacing' in g) g.letterSpacing = k * 1.6 + 'px'; g.strokeStyle = 'rgba(6,16,24,.5)'; g.lineWidth = k * 0.9; g.strokeText(name, 0, 0); g.fillStyle = '#ecdcb6'; g.fillText(name, 0, 0);
        if ('letterSpacing' in g) g.letterSpacing = k * 0.12 + 'px'; g.font = `italic ${3 * k}px "Times New Roman", serif`; g.lineWidth = k * 0.5; g.strokeText(note, 0, 5 * k); g.fillStyle = '#dfe8ea'; g.fillText(note, 0, 5 * k); g.restore(); }
      const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 8; const w = X1 - X0, h = Z1 - Z0, m = new T.Mesh(new T.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.8, fog: true })); m.position.set(X0 + w / 2, 0, Z0 + h / 2); m.renderOrder = 2; m.raycast = () => {}; m.userData.p = -1; m.userData.alive = true; return m;
    };
    // The land goes on. The game trims every neighbour to a rim and lays water beyond it, which would put a sea where the Aegean hills,
    // Armenia and Syria are, so the high steppe is carried on past the edge of the board, in the same colours as the rim.
    const steppe = (X, Y) => { const n = cloud(X * 0.42, Y * 0.42), m = soft(X * 0.05 + 40, Y * 0.05), f = soft(X * 1.9, Y * 1.9 + 60), t = clamp((n - 0.3) * 1.9), u = clamp((m - 0.46) * 4), v = Math.abs(soft(X * 0.09 + 70, Y * 0.09 + 13) + (n - 0.5) * 0.35 - 0.5), wadi = clamp(1 - v * 14) * 0.24, rock = clamp((soft(X * 0.14 + 5, Y * 0.14 + 90) - 0.52) * 4) * clamp((f - 0.3) * 3) * 0.62; const cold = clamp((X - 150) / 60) * clamp((150 - Y) / 40) * (1 - clamp((46 - Y) / 26)) * 0.7, wood = clamp((46 - Y) / 26) * 0.9, warm = clamp((Y - 150) / 40) * 0.55; return [[164 + t * 36 - u * 30, 96, 132, 84, 142, 142], [158 + t * 34 - u * 16, 112, 142, 104, 148, 150], [128 + t * 34 - u * 12, 70, 154, 70, 92, 146]].map(([c, w, r, f1, s1, h1]) => { c += (f1 * (0.8 + t * 0.4) - c) * wood; c += (s1 * (0.85 + t * 0.3) - c) * warm; c += (h1 * (0.8 + t * 0.45) - c) * cold; c += (w - c) * wadi; c += (r - c) * rock; return c * (0.86 + 0.2 * f); }); }; // streams with a little scrub, and grey rock
    const beyond = (x0, x1, z0, z1) => {
      const W = MAPD.W, H = MAPD.H, k = 2.4, cv = document.createElement('canvas'), G = [], cells = atob(MAPS[ID].g); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v);
      const land = (x, z) => { const out = Math.max(-x, x - W, 0), dn = Math.max(z - H, 0), zz = z + out * (soft(x * 0.03 + 5, 2) - 0.5) * 0.9 + (z < H / 2 ? -out * 0.10 : 0), xx = x - dn * 0.24 + dn * (soft(z * 0.05, 9) - 0.5) * 0.5, a = Math.max(0, Math.min(W - 1, xx | 0)), b = Math.max(0, Math.min(H - 1, zz | 0)); return z < 0 && z < -out * 0.5 ? 0 : G[b * W + a] ? 1 : 0; };
      const w = cv.width = Math.round((x1 - x0) * k), h = cv.height = Math.round((z1 - z0) * k), g = cv.getContext('2d'), im = g.createImageData(w, h), D = im.data, is = new Float32Array(w * h);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, e = (soft(X * 0.5, Z * 0.5) - 0.5) * 1.6; is[y * w + x] = land(X + e, Z + e * 0.7); }
      // how deep inland, in steps, for a soft pale shore
      const wide = 5, sum = new Float32Array(w * h), tmp = new Float32Array(w * h); for (let y = 0; y < h; y++) { let a = 0; for (let x = -wide; x < w; x++) { a += (x + wide < w ? is[y * w + x + wide] : is[y * w + w - 1]) - (x - wide - 1 >= 0 ? is[y * w + x - wide - 1] : 0); if (x >= 0) tmp[y * w + x] = a / (wide * 2 + 1); } }
      for (let x = 0; x < w; x++) { let a = 0; for (let y = -wide; y < h; y++) { a += (y + wide < h ? tmp[(y + wide) * w + x] : tmp[(h - 1) * w + x]) - (y - wide - 1 >= 0 ? tmp[(y - wide - 1) * w + x] : 0); if (y >= 0) sum[y * w + x] = a / (wide * 2 + 1); } }
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = (y * w + x) * 4, q = sum[y * w + x], X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, c = steppe(X, Z), b = clamp((0.86 - q) * 3) * 0.8, out = Math.max(-X, X - W, -Z, Z - H, 0), sn = clamp((Math.pow(1 - Math.abs(soft(X * 0.045 + 7, Z * 0.045) - 0.5) * 2, 2) * clamp((out - 8) / 30) - 0.70 + (cloud(X, Z) - 0.5) * 0.3) * 6); [214, 206, 180].forEach((s, i) => { let v = c[i] + (s - c[i]) * b; D[o + i] = v + ([236, 242, 250][i] - v) * sn; }); D[o + 3] = clamp((q - 0.42) * 7) * 255; }
      g.putImageData(im, 0, 0); const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 4;
      const N = 110, geo = new T.PlaneGeometry(x1 - x0, z1 - z0, N, N).rotateX(-Math.PI / 2), q = geo.attributes.position; geo.translate((x0 + x1) / 2, 0, (z0 + z1) / 2);
      for (let i = 0; i < q.count; i++) { const X = q.getX(i), Z = q.getZ(i), out = Math.max(-X, X - W, -Z, Z - H, 0), r = Math.abs(soft(X * 0.045 + 7, Z * 0.045) - 0.5) * 2, px = Math.max(0, Math.min(w - 1, ((X - x0) * k) | 0)), py = Math.max(0, Math.min(h - 1, ((Z - z0) * k) | 0)); q.setY(i, sum[py * w + px] > 0.98 ? clamp((out - 8) / 40) * (1 - r) * (1 - r) * 17 : 0); }
      geo.computeVertexNormals();
      const m = new T.Mesh(geo, new T.MeshStandardMaterial({ map: tex, roughness: 1, transparent: true, alphaTest: 0.02 })); m.receiveShadow = true; m.renderOrder = 1; m.raycast = () => {}; m.userData.p = -1; return m;
    };
    const add = T.Object3D.prototype.add;
    T.Group.prototype.add = function (...o) {
      const m = o[0];
      if (o.length === 1 && m && here()) {
        if (m.isMesh && Array.isArray(m.material) && m.userData.p === -1) return this; // the grey rim: beyond() carries the land on instead
        if (m.isLine && m.material && m.material.isLineDashedMaterial) return this; // the game's own dashed arc over each crossing: the beads show the way instead
        if (m.isMesh && m.material && m.material.uniforms && m.material.uniforms.uDist) try { const L = beyond(-150, 400, -120, 340); L.position.y = 0.37; add.call(this, L); const r = roads(); r.position.y = m.position.y + 0.09; add.call(this, r); } catch (e) { console.warn('Hatti sea roads', e); }
      }
      return add.apply(this, o);
    };
  }


  // ---------- moments from history, for the full game ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'donkeys', n: 'Tin on Two Hundred Donkeys', y: 'c. 1880 BC', good: 1, art: 'tra', at: ['Kanesh', 'Purushanda', 'Carchemish'], t: 'A caravan from Assur has reached {p}, about six weeks on the road, with tin and fine cloth. The merchants will write home tonight, on clay, in clay envelopes.',
      o: [{ t: 'Take a fair tax', d: 'In return, the road is guarded.', fx: { G: 3 } }, { t: 'Buy the tin', d: 'One part tin to nine of copper makes bronze.', fx: { G: -2, M: 4 } }, { t: 'Learn to write', d: 'Mostly it is about money, and who has not sent it.', fx: { G: -1, rp: 4 } }] },
    { id: 'edict', n: 'How to Choose a King', y: 'c. 1525 BC', good: 1, art: 'har', at: ['Hattusa', 'Sapinuwa', 'Ankuwa'], t: 'For years the royal family has been murdering itself. King Telipinu wants a written rule for who comes next, read aloud at {p}.',
      o: [{ t: 'Put the rule in writing', d: 'And let the assembly judge a prince who kills.', fx: { G: -1, calm: 3 } }, { t: 'Trust the family', d: 'They have promised to stop.', fx: { G: 2, un: 1 } }, { t: 'Send copies everywhere', d: 'A rule works when everyone knows it.', fx: { G: -1, rp: 3 } }] },
    { id: 'burned', n: 'The Night Hattusa Burned', y: 'c. 1380 BC', art: 'ban', at: ['Hattusa', 'Tapikka', 'Sapinuwa'], t: 'Kaska raiders have come out of the northern woods and set fire to {p}. The court has fled with what it could carry.',
      o: [{ t: 'March back at once', d: 'Before they grow used to the beds.', fx: { a: -1, un: -1 } }, { t: 'Pay them to go home', d: 'Pigs, linen and a feast. It has worked before.', fx: { G: -3, calm: 1 } }, { t: 'Rebuild in stone', d: 'Fire is a poor argument against a boulder.', fx: { M: -3, a: 1 } }] },
    { id: 'thunder', n: 'A Stone from the Sky', y: 'c. 1318 BC', art: 'dis', at: ['Hapalla', 'Dorylaion', 'Gordion', 'Eflatunpınar'], t: 'As the army of Mursili II marches west past {p}, a thunderbolt crosses the sky and falls on the enemy’s land. Both sides saw it.',
      o: [{ t: 'Thank the storm god', d: 'Two bulls, and a very long prayer.', fx: { F: -1, calm: 2 } }, { t: 'March on while they stare', d: 'The enemy king is said to be ill with fright.', fx: { odds: [0.65, { a: 2 }, { a: -1 }] }, ok: 'His knees have given way.', bad: 'He got up again.' }, { t: 'Go and look at the stone', d: 'It is heavy, black and still warm.', fx: { rp: 3, M: 1 } }] },
    { id: 'plague', n: 'The King Asks Why', y: 'c. 1320 BC', art: 'dis', at: ['Hattusa', 'Ankuwa', 'Kanesh', 'Samuha'], t: 'A sickness brought home by prisoners from the wars in Syria has been killing people in {p} for twenty years. The king writes prayer after prayer, asking the gods what was done wrong.',
      o: [{ t: 'Close the roads', d: 'No caravans until spring.', fx: { G: -3, calm: 1 } }, { t: 'Feed the sick', d: 'Barley, honey and clean water.', fx: { F: -3, un: -1 } }, { t: 'Search the old tablets', d: 'There was a treaty that somebody forgot.', fx: { G: -1, rp: 2 } }] },
    { id: 'silver', n: 'Peace, Written on Silver', y: 'c. 1259 BC', good: 1, art: 'tra', at: ['Hattusa', 'Sapinuwa', 'Kummanni', 'Tarsa'], t: 'Sixteen years after the battle at Qadesh, Egypt and Hatti agree to stop fighting and to help each other. Envoys pass {p} with the treaty cut on a silver plate.',
      o: [{ t: 'Swear to it', d: 'By a thousand gods of Hatti and a thousand of Egypt.', fx: { G: -1, calm: 3 } }, { t: 'Send the queen’s seal too', d: 'Puduhepa writes to Ramesses as an equal.', fx: { rp: 2, un: -1 } }, { t: 'Keep the army ready', d: 'Silver is soft.', fx: { M: -2, a: 1 } }] },
    { id: 'iron', n: 'No Good Iron This Month', y: 'c. 1250 BC', good: 1, art: 'har', at: ['Upper Land', 'Tuwanuwa', 'Purushanda'], t: 'A foreign king has asked for good iron. The smiths of {p} say it is a bad time to make it, so for now he can have one dagger blade.',
      o: [{ t: 'Send the dagger', d: 'With a polite letter.', fx: { G: 2 } }, { t: 'Build more furnaces', d: 'Hotter, and with a longer pipe.', fx: { M: -2, rp: 2, a: 1 } }, { t: 'Say nothing about it', d: 'Iron is still worth more than gold.', fx: { M: 2 } }] },
    { id: 'empty', n: 'The City That Was Left', y: 'c. 1180 BC', art: 'dis', at: ['Hattusa', 'Sapinuwa', 'Ankuwa'], t: 'The rains have failed for years and the grain ships are late. People are packing up {p}, taking the gods and the good pots with them. No one yet knows all the reasons.',
      o: [{ t: 'Open the great silos', d: 'That is what they were dug for.', fx: { F: -3, un: -2 } }, { t: 'Send for grain by sea', d: 'Egypt once sent some, “to keep Hatti alive”.', fx: { G: -3, F: 3 } }, { t: 'Move the court south', d: 'It has been done before.', fx: { G: -2, calm: 1 } }] },
    { id: 'midas', n: 'A Table for the King', y: 'c. 740 BC', good: 1, art: 'har', at: ['Gordion', 'Ankara', 'Dorylaion'], t: 'A great man of Gordion is dead. At {p} a hundred guests share lamb and lentils, and a drink of wine, barley beer and honey, before the earth is piled over him.',
      o: [{ t: 'Build the mound higher', d: 'It will still be there in three thousand years.', fx: { M: -2, calm: 2 } }, { t: 'Invite the neighbours', d: 'Nobody signs a treaty hungry.', fx: { F: -2, mk: 1, G: 1 } }, { t: 'Keep the bronze bowls', d: 'All hundred and more of them.', fx: { M: 2, un: 1 } }] },
    { id: 'knot', n: 'The Knot', y: '333 BC', art: 'ban', at: ['Gordion', 'Ankara'], t: 'An old cart stands at {p}, its yoke tied with a knot no one can undo. Whoever loosens it, people say, will rule Asia. Alexander has asked to see it.',
      o: [{ t: 'Let him try', d: 'He cuts it with his sword, or pulls out the pin. Accounts differ.', fx: { G: 2, un: 1 } }, { t: 'Offer him lunch', d: 'Two stories, one visitor.', fx: { F: -1, calm: 2 } }, { t: 'Tie another one', d: 'Just in case.', fx: { rp: 2 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') VOICES[ID] = {
    ev: [{ n: 'Snowmelt', t: 'The Red River is high and brown, and the low fields drink.', fx: { G: 1 } }, { n: 'A letter from Assur', t: 'The merchants’ wives have sent more cloth, and one very sharp reply.', fx: { G: 2 } }, { n: 'Raiders in the woods', t: 'A Kaska band has taken some cattle and a patrol’s good boots.', fx: { a: -1 } },
      { n: 'An old tablet', t: 'A scribe has found the shelf where the last king put the maps.', fx: { rp: 1 } }, { n: 'The crocus festival', t: 'Spring again. The king has gone from town to town for more than a month, and eaten in all of them.', fx: { G: 1 } }],
    msg: { win: 'The storm god took a side. We would like to thank him, and the men with the spears.', loss: 'Our chariots were the finest in the land, until the land became marshy.', draw: 'Both armies have gone home to carve a victory. There may be a shortage of cliffs.' },
    tips: ['The Red River bends almost all the way round the Land of Hatti. Hold the bend and you hold the middle of the board.', 'The high country is hard to take and hard to feed. The Lower Land has the grain.', 'The Cilician Gates are the only easy road from the plateau to the warm south.'],
    treaty: ['Both kings swear by a thousand gods. If one god is busy, the oath still counts.', 'Any runaway shall be sent back unharmed, and with his shoes.', 'The words shall be cut in silver, copied in clay, and read aloud once a year whether anyone listens or not.'],
    adv: ['Build the wall on rock, Your Majesty. Mud brick forgives, but rock remembers.', 'We have a thousand gods. It is best not to plan anything on a festival day, so it is best not to plan anything.', 'Never count a chariot until it has come back.', 'A lion at the gate costs less than an army behind it.'],
    chron: { win: 'They went back over the passes in the snow, and our lions did not need to move.', loss: 'The banners came home by the postern tunnel. It was built for the opposite purpose.', quiet: 'It rained, the barley grew, and the scribes wrote down that it had rained and the barley had grown.' },
    dip: { offer: 'Your mountains keep off our north wind, and ours keep off your south. Let us leave them standing.', threat: 'We have cut your name into the cliff above our gate. There is room beneath it for one more line.', refuse: 'We read your tablet twice, and then used it to level the table.' },
    epi: [['the Lion-Carver', 'guarded every gate and was locked out of only one'], ['the Patient', 'besieged a town so long that he was invited to its weddings'], ['the Thunderer', 'marched only in storms, and was always damp'], ['the Tablet-Keeper', 'won nine battles and filed all of them']],
    tax: ['We send barley, two sheep and a jar of honey. One of the sheep is a goat.', 'The snow closed the road until spring, Your Majesty, and then the tax collector.', 'We counted the donkeys as you asked. They did not stand still.'],
    decree: ['Whoever steals a beehive shall give back two, and the stings are his to keep.', 'No one shall speak to the king before the king has washed, nor the queen before breakfast.', 'All tablets shall be baked before they are filed. The kitchen has asked for more notice.'],
    rumour: ['They say Midas has asked the barber to keep a secret. The barber has been seen talking to the reeds.', 'A philosopher in Sinope lives in a jar. The jar has asked for quieter neighbours.', 'The fairy chimneys were seen to move last night. The shepherd who saw it had been to a wedding.'],
    end: { win: 'From the northern woods to the warm sea the roads were open, and the lions at the gate had nothing to roar at. The treaty was cut in silver, and the words of it have outlasted the silver.', loss: 'One day the city was simply empty, the ovens cold and the doors tied shut. But the gods went on walking along the rock, and the spring went on running, and three thousand years later somebody found the letters.' },
  };
})();
