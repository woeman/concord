// The southern marshes for Vassalia, part two: how the map looks, sounds and plays. A plain script for the game's own page. It runs after
// js/ui.js and js/easy-rules.js and before js/easy.js (docs/MAPS.md). Every table is checked first, so the bot games can run
// this file without a page. Nothing here changes a rule. Where each fact comes from: SOURCES.md.
(() => {
  const ID = 'ahw', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  const art = n => `${HERE}art/${n}.webp`;

  // ---------- the quick game: rounds, and the player's head start (tests/iran/balance.mjs) ----------
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 10; EASY_RULES.HEAD[ID] = 2; }

  // ---------- the land: reed green, silver water, pale salt by the Gulf (board.js draws these grounds) ----------
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { GHA: 'ahw-field', EUP: 'ahw-bank', TIG: 'ahw-field', HOR: 'ahw-reed', QUR: 'ahw-grove', GUL: 'ahw-salt' }, build: 'mud', landmark: 'ziggurat', accent: '#4f7a4a', accent2: '#c9c79b', sea: ['#4f716c', '#6d918b', '#8fb3ac'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = { 'Abu al-Khasib': 'ahw-grove', Basra: 'ahw-grove', 'Suq al-Shuyukh': 'ahw-grove', Majnoon: 'ahw-reed', 'Al-Tayyib': 'ahw-salt', 'Ali al-Gharbi': 'ahw-bank' };
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Arabic name';
  if (typeof MUSIC_SETS !== 'undefined' && MUSIC_SETS.irq) MUSIC_SETS[ID] = { peace: ['irq-4', 'irq-2', 'irq-5', 'irq-3', 'irq-1'] };

  // ---------- line ornament: the woven screen of a reed hall, and running water ----------
  if (typeof MOTIFS !== 'undefined') {
    const cane = (x, y, h, l) => `M${x} ${y} Q${x + l * 0.2} ${y - h * 0.6} ${x + l} ${y - h}`, head = (x, y, a = 0) => motifFill(`M${x} ${y} q${1.7 + a} -3.4 ${a} -7 q${-1.9 + a} 3.4 ${-a} 7 Z`, 0.9);
    MOTIFS[ID] = {
      band: [28, motifRules(28) + motifPath('M0 12 L7 3 L14 12 L21 3 L28 12 M0 3 L7 12 L14 3 L21 12 L28 3', 0.9, 0.85) + [7, 21].map(x => motifCircle(x, 7.5, 1.1, 1, true)).join('')],
      corner: motifPath('M4 60 V4 H60', 1.1, 0.8) + motifPath('M10 60 V26 Q10 10 26 10 H60', 1.1) + [[14, 58, 34, 2], [19, 58, 40, 6], [24, 58, 30, 9]].map(([x, y, h, l]) => motifPath(cane(x, y, h, l), 1) + head(x + l, y - h + 1)).join('') + motifPath('M30 20 q4 -3 8 0 t8 0 t8 0 M34 26 q4 -3 8 0 t8 0', 0.9, 0.8),
      pattern: [40, motifPath('M0 0 L40 40 M40 0 L0 40 M20 0 L40 20 M0 20 L20 40 M20 0 L0 20 M40 20 L20 40', 0.7, 0.7) + motifCircle(20, 20, 1.4, 0.9, true) + motifCircle(0, 0, 1.4, 0.9, true) + motifCircle(40, 40, 1.4, 0.9, true) + motifCircle(40, 0, 1.4, 0.9, true) + motifCircle(0, 40, 1.4, 0.9, true)],
      emblem: motifCircle(32, 32, 29, 0.8) + motifCircle(32, 32, 23.5, 0.6) + motifRot(32, 32, 32, () => motifFill('M32 3.8 l1.4 4 h-2.8 Z', 0.85))
        // a reed hall on its island, over the water
        + motifPath('M18 43 V34 C18 22 46 22 46 34 V43', 1.7) + [16.5, 25.5, 38.5, 47.5].map((x, i) => motifPath(`M${x} 43 V${i % 3 ? 19 : 25}`, 1.7)).join('') + motifPath('M26 29 L38 41 M38 29 L26 41 M29.5 27.5 L38 36 M34.5 27.5 L26 36', 0.7, 0.85) + motifPath('M29.5 43 V38 Q32 34 34.5 38 V43', 1.1)
        + motifPath('M13 43.6 H51 M16 47.5 q4 -2.6 8 0 t8 0 t8 0 t8 0 M22 51 q3.4 -2.2 6.6 0 t6.6 0 t6.6 0', 1.1),
    };
  }
  if (typeof SKY !== 'undefined') {
    const f = (d, o) => motifFill(d, o), n = v => +v.toFixed(1);
    const palm = (x, h) => `M${x} 48 Q${x + 2} ${48 - h / 2} ${x + 1} ${48 - h} l.8 0 Q${x + 3} ${48 - h / 2} ${x + 1.6} 48 Z` + [[-9, 3], [-6, -2], [0, -4], [6, -2], [9, 3]].map(([a, b]) => `M${x + 1} ${48 - h} Q${n(x + 1 + a * 0.6)} ${48 - h + b - 3} ${x + 1 + a} ${48 - h + b + 2} Q${n(x + 1 + a * 0.5)} ${48 - h + b - 1} ${x + 1} ${n(48.6 - h)} Z`).join('');
    const reed = (x, h, l) => `M${x} 48 Q${n(x + l * 0.2)} ${n(48 - h * 0.6)} ${n(x + l)} ${n(48 - h)} l.5 .2 Q${n(x + l * 0.2 + 0.7)} ${n(48 - h * 0.6)} ${n(x + 0.8)} 48 Z M${n(x + l)} ${n(48 - h + 1)} q1.6 -3 .4 -7 q-2.4 3.4 -.4 7 Z M${n(x + 0.4)} ${n(48 - h * 0.4)} q4 -3 6 1 q-3 -1.6 -6 0 Z`;
    const bed = (x0, k, s) => Array.from({ length: k }, (_, i) => { const q = Math.sin((i + s) * 12.9898) * 43758.5453, r = q - Math.floor(q); return reed(n(x0 + i * 3.1 + r * 2), n(17 + r * 14), n(r * 5 - 1)); }).join('');
    const hall = (x, w, h) => `M${x} 48 V${48 - h * 0.62} Q${x + w * 0.05} ${48 - h} ${x + w * 0.5} ${48 - h} T${x + w} ${48 - h * 0.62} V48 H${x + w * 0.6} V42 Q${x + w * 0.5} 36 ${x + w * 0.4} 42 V48 Z` + [0.02, 0.27, 0.73, 0.98].map((t, i) => `M${n(x + w * t - 0.9)} 48 L${n(x + w * t - 0.6)} ${n(48 - h * (i % 3 ? 1.36 : 1.08))} h1.2 L${n(x + w * t + 0.9)} 48 Z`).join('');
    const canoe = x => `M${x} 42 Q${x + 3} 47.4 ${x + 14} 47.6 Q${x + 27} 47.4 ${x + 33} 38.6 Q${x + 27} 44.8 ${x + 15} 45 Q${x + 5} 45 ${x} 42 Z M${x + 7} 45 v-8 q.4 -2.6 2 -2.6 q1.8 .2 1.8 2.6 v8 Z M${x + 12} 27 l.8 0 l-2 20 h-.8 Z`;
    SKY[ID] = f('M0 48 V42 Q30 38 62 42 T130 41 T196 42 T240 40 V48 Z', 0.3) + f(palm(64, 22) + palm(72, 17) + palm(196, 20) + palm(205, 25), 0.45) + f(hall(92, 44, 25), 0.75) + f(bed(2, 17, 3) + bed(214, 9, 40), 0.65) + f(canoe(150), 1);
  }

  // ---------- arms ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const D = '#12180c', irq = HERALD.NATION.irq, REED = '#d8c68a', SILVER = '#d9dccb';
    // a round shield between two beds of reed, and over it the woven front of a reed hall
    HERALD.NATION[ID] = { ...irq, bandCol: '#2c5a34',
      crown: () => { const post = (x, y) => `<path d="M${x - 2} 27 L${x - 1.4} ${y} Q${x} ${y - 2.4} ${x + 1.4} ${y} L${x + 2} 27 Z" fill="${REED}" stroke="${D}" stroke-width=".5"/>${[0.25, 0.5, 0.75].map(t => `<path d="M${x - 1.8} ${27 - (27 - y) * t} h3.6" stroke="#7b6a35" stroke-width=".8"/>`).join('')}`;
        return `<path d="M31 27 V17 C31 5 69 5 69 17 V27 Z" fill="#8d7a45" stroke="${D}" stroke-width=".6"/><path d="M35 13 L49 27 M41 10 L58 27 M50 9 L67 26 M59 10 L69 20 M31 18 L40 27 M65 13 L51 27 M59 10 L42 27 M50 9 L33 26 M41 10 L31 20 M69 18 L60 27" stroke="${REED}" stroke-width="1"/><path d="M45.5 27 V20 Q50 14 54.5 20 V27 Z" fill="${D}"/>` + post(30, 9) + post(41, 2.5) + post(59, 2.5) + post(70, 9) + `<path d="M26 27.4H74" stroke="${SILVER}" stroke-width="2.2"/>`; },
      sides: () => { const bed = fl => `<g transform="${fl ? 'translate(100 0) scale(-1 1)' : ''}">${[[18, 104, 62, -9], [14, 104, 50, -12], [21, 105, 44, -13], [10, 104, 38, -9], [23, 106, 30, -14]].map(([x, y, h, l], i) => `<path d="M${x} ${y} Q${x + l * 0.2} ${y - h * 0.6} ${x + l} ${y - h}" fill="none" stroke="${i % 2 ? '#5f8a3f' : '#47733a'}" stroke-width="1.5"/><path d="M${x + l * 0.35} ${y - h * 0.62} q-9 -7 -13 3 q7 -4 13 -3 Z M${x + l * 0.2} ${y - h * 0.4} q9 -8 11 3 q-6 -4 -11 -3 Z" fill="${i % 2 ? '#6e9a48' : '#4f7f3e'}" stroke="${D}" stroke-width=".3"/><path d="M${x + l} ${y - h + 2} q3 -5 -.6 -13 q-5.4 7 .6 13 Z" fill="${REED}" stroke="${D}" stroke-width=".35"/>`).join('')}</g>`; return bed(false) + bed(true); },
      jewels: [[50, 99.5, 'hgPearl'], [13.5, 63, 'hgPearl'], [86.5, 63, 'hgPearl']] };
    Object.assign(HERALD.H, {
      Sealand: ['#0f4e47', 'wavy', ''], Lagash: ['#7a1d15', 'fess', 'roundel'], 'Banu Shahin': ['#2d5713', 'pily', ''], 'Zanj of al-Mukhtara': ['#3a1c08', 'bend', ''], 'Bani Lam': ['#43226a', 'pale', 'lozenge'], Muntafiq: ['#6a1a44', 'orle', 'star8'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    'Sumerians of Ur': 'ziggurat', Sealand: 'waves', Lagash: 'cuneiform', Characene: 'ship', 'Banu Shahin': 'island', 'Zanj of al-Mukhtara': 'chain', 'Bani Lam': 'horse', Muntafiq: 'swords2',
    'Imran ibn Shahin': 'island', Hyspaosines: 'wall', Eannatum: 'pike', 'Al-Muwaffaq': 'flag', 'Shulgi of Ur': 'path', 'Ali ibn Muhammad': 'torch', 'Ilum-ma-ili': 'waves',
    'Gudea of Lagash': 'column', Urukagina: 'scales', 'Ea-nasir': 'ingot', 'Al-Jahiz': 'book', 'Ur-Nammu': 'cuneiform', 'Rabia of Basra': 'heart', 'Al-Khalil ibn Ahmad': 'pens',
  });

  // ---------- pictures: the board's own models on a small stage, brushed (build/pictures.mjs). Easy to swap for paintings ----------
  if (typeof COVERS !== 'undefined' && HERE) COVERS[ID] = art('cover');
  if (typeof COVER_ALT !== 'undefined') COVER_ALT[ID] = 'A canoe glides past a great hall of woven reeds, on still water in the morning mist.';
  if (typeof ART_REGISTRY !== 'undefined' && HERE) {
    const slot = n => ({ src: art(n) }), credit = 'Modelled and painted in code for Concord, 2026';
    ART_REGISTRY['campaign:' + ID] = { status: 'final', credit, alt: 'A canoe glides past a great hall of woven reeds, on still water in the morning mist.', focus: '50% 60%',
      perSlot: { victory: { alt: 'Sunrise over open water. Canoes and sailing boats set out between two reed halls.' }, defeat: { alt: 'A canoe lies stranded on cracked, dry mud where the marsh used to be.' } },
      slots: { title: slot('title'), victory: slot('victory'), defeat: slot('defeat') }, variants: {} };
    const ev = { dis: ['flood', 'Brown floodwater stands up to the rooftops of a village, and people leave by canoe.'], ban: ['raiders', 'Canoes slip out of the reeds at dusk.'], har: ['buffalo', 'Water buffalo swim past a family’s reed island.'], tra: ['waterfront', 'Boats from the Gulf tie up under the carved wooden balconies of Basra.'],
      ziusudra: ['flood', 'Brown floodwater stands up to the rooftops of a village.'], dam: ['raiders', 'Canoes slip away into the reeds at dusk.'], wall: ['bridge', 'A bridge of boats crosses the river between palm groves.'], trajan: ['waterfront', 'Trading boats at a stone quay.'], zanj: ['raiders', 'Canoes slip out of the reeds at dusk.'],
      imran: ['title', 'A great reed hall stands on its island in the mist.'], rafts: ['tree', 'A river point at Al-Qurnah, with an old tree inside a low wall.'], tigris: ['tree', 'A river point at Al-Qurnah, with boats close in.'], water: ['buffalo', 'Water buffalo swim past a family’s reed island.'] };
    for (const [k, [n, alt]] of Object.entries(ev)) ART_REGISTRY[`event:${ID}-${k}`] = { status: 'final', credit, alt, slots: { image: slot(n) }, variants: {} };
  }
  if (typeof EVART !== 'undefined' && HERE) EVART[ID] = ['waterfront', 'flood', 'ziggurat', 'buffalo', 'oil'].map(art);
  // if a picture is missing, the game asks for its own small drawing
  if (typeof mapArt === 'function') {
    const was = mapArt;
    mapArt = (id, sx = '') => id !== ID ? was(id, sx) : `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="${ID + sx}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c6668"/><stop offset=".7" stop-color="#c3c4aa"/><stop offset="1" stop-color="#8fb0a8"/></linearGradient></defs><rect width="240" height="100" fill="url(#${ID + sx}s)"/><path d="M0 66Q60 62 120 66T240 64V100H0Z" fill="#87a8a0"/><path d="M88 70V50C88 34 142 34 142 50V70Z" fill="#8d7a45"/><path d="M87 70V44M103 70V32M127 70V32M143 70V44" stroke="#5d4f28" stroke-width="3"/><path d="M109 70V58Q115 50 121 58V70Z" fill="#241d10"/><path d="M30 80Q44 90 66 89Q86 88 96 74Q84 83 66 84Q44 85 30 80Z" fill="#1d1710"/><path d="M8 100Q10 60 14 40M18 100Q18 66 26 48M222 100Q222 60 216 38M232 100Q230 66 234 46" stroke="#47733a" stroke-width="2.4" fill="none"/></svg>`;
  }

  // ---------- the frame of every panel: reed green and silver, made by build/ on the art-styles branch (look/qurna) ----------
  if (typeof document !== 'undefined' && document.head && HERE) {
    const u = n => `url(${HERE}ui/${n}.webp)`, V = { frame: 'u-frame', panel: 'u-panel', band: 'u-band', bandv: 'u-bandv', 'rule-l': 'u-rl', 'rule-r': 'u-rr', medal: 'u-medal', ring: 'u-ring', cloth: 'u-cloth', canopy: 'u-canopy', crest: 'u-crest', apron: 'u-apron', 'pillar-top': 'u-pt', 'pillar-mid': 'u-pm', 'pillar-foot': 'u-pf', pendant: 'u-lamp', swag: 'u-swag', fringe: 'u-fringe', plaque: 'u-plaque',
      'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr', 'w-tab': 'w-tab', 'w-tab-on': 'w-tabon', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'w-btn': 'u-gold', 'w-rim': 'u-rim' };
    document.head.append(Object.assign(document.createElement('style'), { textContent: `html[data-campaign=${ID}] { --en: #3f7a48; --en2: #1f4226; --disp: "El Messiri", "Cinzel", "Times New Roman", serif; --ts: 1;
      --c0: #070d08; --c1: #0e180f; --c2: #162417; --c2b: #1b2c1c; --c3: #243a26; --c4: #324f34; --c5: #4d724d; --k0: 7, 13, 8; --k1: 14, 24, 15;
      --kg: 196, 197, 178; --gold: #c4c5b2; --gold2: #f0f1e2; --gold-d: #7e8070; --acc: #8fc3cb; --mut: #b0bba9;
      ${Object.entries(V).map(([f, v]) => `--${v}: ${u(f)}`).join('; ')} }` }));
  }

  // ---------- words: here the high ground is a marsh, and the sea crossings are bridges of boats ----------
  if (typeof renderCard === 'function') {
    const was = renderCard;
    renderCard = function () { const r = was.apply(this, arguments); if (MAPD.id === ID) document.querySelectorAll('#card .tags span').forEach(e => { if (/^Mountains:/.test(e.textContent)) e.textContent = 'Marsh: +1 defence'; }); return r; };
  }
  if (typeof finish === 'function') { const was = finish; finish = function () { const r = was.apply(this, arguments); if (S && S.map === ID) document.querySelectorAll('#over h1, #over h2').forEach(e => { e.textContent = e.textContent.replace('The Marshes is yours', 'The marshes are yours').replace('rule The Marshes', 'rule the marshes'); }); return r; }; }
  if (typeof document !== 'undefined' && typeof MutationObserver !== 'undefined' && document.documentElement) new MutationObserver(l => { if (typeof MAPD === 'undefined' || MAPD.id !== ID) return;
    for (const m of l) for (const e of m.addedNodes) if (e.nodeType === 1) for (const li of e.matches('li') ? [e] : e.querySelectorAll('li')) for (const t of li.childNodes) if (t.nodeType === 3 && t.data.includes('Dotted lines across the sea')) t.data = t.data.replace('Dotted lines across the sea count as borders', 'Bridges of boats count as borders'); }).observe(document.documentElement, { childList: true, subtree: true });

  // ---------- the pieces on the board: Iraq's houses, farms and forts, without its domed shrine and spiral minaret ----------
  if (typeof MODELS3D !== 'undefined' && MODELS3D.versions && MODELS3D.need) {
    const v = MODELS3D.versions, need = MODELS3D.need;
    MODELS3D.versions = (id, piece) => id === ID ? (piece === 'shrine' || piece === 'sign' ? [] : v('irq', piece)) : v(id, piece);
    // The game draws plain boxes for a house whose model has not come yet, and a slow start could leave them there. Our own houses take the
    // place of these four, so an empty shape holds each spot until then; and if a fort came after the board was laid, the board is laid again.
    const hold = () => { for (const k of ['irq-house', 'irq-house~2', 'irq-village', 'irq-farm', 'irq-town']) if (!MODELS3D.geo[k]) { const g = new THREE.BufferGeometry(); for (const [a, n] of [['position', 3], ['normal', 3], ['uv', 2], ['color', 3]]) g.setAttribute(a, new THREE.Float32BufferAttribute(new Float32Array(3 * n), n)); g.computeBoundingBox(); g.computeBoundingSphere(); MODELS3D.geo[k] = g; MODELS3D.size[k] = 0.3; } };
    let come = false, early = false;
    MODELS3D.need = id => { if (id !== ID) return need(id); if (typeof THREE !== 'undefined') hold(); if (!come) early = true;
      return Promise.resolve(need('irq')).then(() => { come = true; if (early && typeof V3 !== 'undefined' && V3.built === ID) V3.sculpted = 0; early = false; if (MODELS3D.onReady) MODELS3D.onReady(ID); }); };
  }
  // models.js sculpts the marsh's own things and board.js sets them in place. Written into the page so they load in order, before the game starts
  if (HERE && typeof THREE !== 'undefined') document.write(`<script src="${HERE}models.js"><\/script><script src="${HERE}beyond.js"><\/script><script src="${HERE}board.js"><\/script>`);

  // ---------- story cards ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'ziusudra', n: 'The Reed Wall Speaks', y: 'An old story', art: 'ziusudra', at: ['Al-Rifai', 'Qalat Sukkar', 'Al-Shatra', 'Al-Dawaya'], t: 'The oldest flood story we have was written in Sumerian, not far from {p}. A god whispers through a reed wall to a king named Ziusudra: the water is coming, so build a boat.',
      o: [{ t: 'Build the boat', d: 'Every plank you have. The animals come too.', fx: { M: -2, F: 1, rp: 2 } },
        { t: 'Raise the banks', d: 'Mud and reeds, day and night.', fx: { F: -1, odds: [0.6, { F: 3 }, { wreck: 1 }] }, ok: 'The bank holds, and the silt feeds next year’s barley.', bad: 'The river goes over the top in the dark.' },
        { t: 'Write the story down', d: 'Clay lasts longer than boats.', fx: { rp: 4, un: 1 } }] },
    { id: 'dam', n: 'A Dam Across the Tigris', y: 'c. 1700 BC', art: 'dam', at: ['Central Marshes', 'Chibayish', 'Hammar Marsh', 'Al-Qurnah'], t: 'The king of Babylon is damming the Tigris to trap Ilum-ma-ili, king of the Sealand, in the marshes by {p}. The water is falling, and the canoes are starting to ground.',
      o: [{ t: 'Slip away by night', d: 'One channel is still open, and only your guides know it.', fx: { odds: [0.7, { rp: 2, G: 1 }, { a: -1 }] }, ok: 'By morning the trap is shut on nobody.', bad: 'Most get through. The last boats don’t.' },
        { t: 'Dig a way through', d: 'Hard work, but the water comes back.', fx: { M: -2, F: 3 } },
        { t: 'Stand and fight', d: 'They are deep in your country now.', fx: { a: -1, G: 3 } }] },
    { id: 'wall', n: 'A Wall Against the River', y: 'c. 140 BC', good: 1, art: 'wall', at: ['Al-Qurnah', 'Al-Dair', 'Shatt al-Arab', 'Al-Madina'], t: 'Floods keep wrecking the port near {p}. Hyspaosines, its governor, has a plan: an earth bank more than four kilometres long, with a city behind it that will carry his name.',
      o: [{ t: 'Build the bank', d: 'It will take everyone. It will last.', fx: { M: -3, mk: 1, G: 2 } },
        { t: 'Send boats and baskets', d: 'A little help, and a share of the harbour dues.', fx: { M: -1, G: 2 } },
        { t: 'Move to higher ground', d: 'Let the river have it.', fx: { G: -1, F: 2 } }] },
    { id: 'trajan', n: 'The Emperor and the Sea', y: 'AD 116', good: 1, art: 'trajan', at: ['Al-Dair', 'Basra', 'Al-Faw', 'Umm Qasr'], t: 'Trajan has come further east than any Roman emperor. On the shore beyond {p} he watches a ship leave for India, and says he would go too if he were young.',
      o: [{ t: 'Sell him pepper', d: 'He is in a buying mood.', fx: { G: 3 } },
        { t: 'Load the next ship', d: 'Dates out, pearls and pepper back.', fx: { F: -2, mk: 1 } },
        { t: 'Ask about Rome', d: 'Roads, bridges, baths. His engineers like to talk.', fx: { rp: 3 } }] },
    { id: 'zanj', n: 'The Salt Flats Rise', y: '869', art: 'zanj', at: ['Abu al-Khasib', 'Basra', 'Zubair', 'Shatt al-Arab'], t: 'Thousands of enslaved East Africans scrape salt off the fields near {p} so that others can farm them. Tonight they have put down their spades, and they are not going back.',
      o: [{ t: 'Stand with them', d: 'They know every canal, and they have nothing to lose.', fx: { G: -2, a: 2 } },
        { t: 'Pay fair wages', d: 'It costs you. The fields are quiet, and people remember.', fx: { G: -2, F: 4 } },
        { t: 'Shut the gates', d: 'Wait behind the walls and hope it passes.', fx: { un: 2, G: 1 } }] },
    { id: 'imran', n: 'The Lord of the Swamp', y: '971', art: 'imran', at: ['Al-Maimouna', 'Al-Majar al-Kabir', 'Central Marshes', 'Qalat Saleh'], t: 'Imran ibn Shahin started as a fisherman and an outlaw. Now he rules the great swamp near {p}. Baghdad has sent an army to dam the rivers and dry him out.',
      o: [{ t: 'Break the dams', d: 'One night, a few canoes, a lot of digging.', fx: { odds: [0.65, { a: 1, G: 2 }, { a: -1 }] }, ok: 'The water comes back with a roar. The army goes home.', bad: 'The guards were awake.' },
        { t: 'Offer him terms', d: 'He keeps the swamp. You get safe channels.', fx: { G: -1, mk: 1 } },
        { t: 'Sell fish to both sides', d: 'Armies are hungry.', fx: { F: -1, G: 3 } }] },
    { id: 'rafts', n: 'Lost Below Al-Qurnah', y: '1855', art: 'rafts', at: ['Al-Qurnah', 'Shatt al-Arab', 'Majnoon'], t: 'Rafts loaded with carved stone from Khorsabad and Nineveh are drifting down to Basra. Near {p}, raiders board them. More than two hundred cases go into the river. Most have never been found.',
      o: [{ t: 'Dive for them', d: 'Brown water, a strong current, and stone kings in the mud.', fx: { F: -1, odds: [0.35, { G: 5, rp: 2 }, {}] }, ok: 'A rope goes tight. Something very heavy has a face.', bad: 'The river keeps them.' },
        { t: 'Guard the next raft', d: 'Late, but useful.', fx: { G: -1, a: 1 } },
        { t: 'Copy the drawings', d: 'The stones are gone. The sketches aren’t.', fx: { rp: 3 } }] },
    { id: 'tigris', n: 'A Ship Made of Reeds', y: '1977', good: 1, art: 'tigris', at: ['Al-Qurnah', 'Chibayish', 'Al-Madina'], t: 'Thor Heyerdahl wants to know if Sumerians could have sailed the ocean in reed ships. He is building one beside {p}, and he needs people who know when reeds should be cut.',
      o: [{ t: 'Cut the reeds in August', d: 'Your elders say August. They are right: the ship floats for months.', fx: { F: -1, rp: 4 } },
        { t: 'Feed the crew', d: 'Eleven people from many countries, all hungry.', fx: { F: -2, G: 3 } },
        { t: 'Teach the children', d: 'They watch, then they build their own.', fx: { M: -1, rp: 2, G: 1 } }] },
    { id: 'water', n: 'The Water Comes Back', y: '2003', good: 1, art: 'water', at: ['Abu Zirig', 'Hammar Marsh', 'Central Marshes', 'Hawizeh Marsh', 'Chibayish'], t: 'In the 1990s the government drained the marshes and drove their people out. About nine-tenths turned to dust. Now people near {p} are breaking the banks with shovels, and the water is running in.',
      o: [{ t: 'Pick up a shovel', d: 'By spring there are green shoots, then birds.', fx: { M: -1, F: 4 } },
        { t: 'Bring back the buffalo', d: 'They walk straight in as if they never left.', fx: { G: -2, F: 3, mk: 1 } },
        { t: 'Count what returns', d: 'Fish, warblers, families. Somebody should keep the record.', fx: { rp: 4 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') VOICES[ID] = {
    adv: ['An army can cross a desert. It can’t cross a marsh that doesn’t want it.', 'Every channel here has two ends. Hold both, or you hold neither.', 'The river brings you everything. In spring it also takes things back.', 'Two rivers meet here, and everyone upstream has an opinion about it.'],
    chron: { win: 'They came through the reeds at dawn, and the herons went up all at once. By noon it was ours.', loss: 'We went in by one channel and came out by several.', quiet: 'The reeds grew, the buffalo swam, and the fish were good. Nobody wrote anything down.' },
    dip: { offer: 'Your boats use our channels, and ours use your quay. Let’s stop charging each other for it.', threat: 'We know where your bridge is. It is made of boats. Boats can be untied.', refuse: 'You may sit in our reed hall and drink our coffee. The answer will still be no.' },
    epi: [['the Channel-Finder', 'was never lost, though those behind often were'], ['the Dyke-Builder', 'held back the river for nine springs, and was very surprised by the tenth'], ['the Buffalo-Counter', 'knew every animal by name and most of the neighbours by sight'], ['the Patient', 'waited for the water to come back, and it did']],
    ev: [{ n: 'Sails from the Gulf', t: 'A line of dhows comes up on the tide, heavy with pepper, teak and pearls.', fx: { G: 2 } },
      { n: 'The banks give way', t: 'The river finds a weak place in the night. A guard post goes with it.', fx: { a: -1 } },
      { n: 'A tablet in the mud', t: 'A digger at an old city mound brings up a clay tablet. Everyone wants it read.', fx: { rp: 1 } },
      { n: 'Buffalo milk', t: 'The herds are fat and the cream is thick. It sells by the canoe-load.', fx: { G: 1 } },
      { n: 'A flame over the reeds', t: 'A new well comes in at the edge of the marsh, and the night sky turns orange.', fx: { G: 2 } }],
    msg: { win: 'They followed the main channel. We didn’t.', loss: 'The reeds hid us well. They hid them better.', draw: 'Mist came down before anyone could win. We heard them leave, or they heard us.' },
    tips: ['Marshes defend better. They are slow to take and hard to lose.', 'Bridges of boats count as borders. Look for them before you call a place safe.', 'Everything meets at Al-Qurnah. Hold it and you can reach the Tigris, the Euphrates and the sea.'],
    treaty: ['The disputed island shall belong to whichever house can stand on it without getting wet.', 'The losing house shall supply the reeds for the winner’s hall, and shall be invited to dinner in it.', 'The border shall follow the main channel. When the channel moves, so shall the argument.'],
  };
  // the game has already merged its later voices into VOICES by now, so these go straight in
  if (typeof VOICES !== 'undefined') Object.assign(VOICES[ID], {
    tax: ['The tax boat arrived. The taxpayers had moved their island.', 'A buffalo ate the receipts. We can offer you the buffalo.', 'We paid in fish. You should have come sooner.'],
    decree: ['Whoever cuts a reed shall leave two standing.', 'The oldest heron in each marsh shall be known as the Harbour Master.', 'No canoe shall overtake a canoe carrying cake.'],
    rumour: ['They say there’s an island out there that nobody can find twice. A man at the market has been once.', 'The old women say the rivers are planning something. The rivers have said nothing.', 'Someone saw a stone king under the water below Al-Qurnah. Someone always has.'],
    end: { win: 'So the two rivers ran to the sea under one hand. The banks were kept, the channels were clear, and in the evening you could hear singing across the water.', loss: 'The canoes went back into the reeds, one by one. The river did not seem to notice who was in charge.' },
  });
})();
