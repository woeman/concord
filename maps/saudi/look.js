// Saudi Arabia for Vassalia, part two: how it looks, sounds and plays. A plain script for the game's own page. It runs after
// js/ui.js and js/easy-rules.js and before js/easy.js (docs/MAPS.md). Every table is checked first, so the bot games can run
// this file without a page. Nothing here changes a rule. Where each fact comes from: SOURCES.md.
(() => {
  const ID = 'sau', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  const art = n => `${HERE}art/${n}.webp`;

  // ---------- the quick game: rounds, and the player's head start (tests/saudi/balance.mjs) ----------
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = 5; }

  // ---------- the land ----------
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { HEJ: 'arid', NAJ: 'desert', NOR: 'desert', SOU: 'arid', EAS: 'desert' }, build: 'mud', landmark: 'ziggurat', accent: '#8a4a2a', accent2: '#d3a95f', sea: ['#0f4257', '#1f8290', '#6cc4b4'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    Tabuk: 'redrock', AlUla: 'redrock', Tayma: 'arid', Sakaka: 'arid', Arar: 'steppe', Hail: 'highland', Buraydah: 'arid', 'Al Mahd': 'arid', Taif: 'highland',
    'Al Bahah': 'olive', Abha: 'olive', Bisha: 'arid', Jazan: 'alluvial', Najran: 'highland', 'Al Kharj': 'arid', 'Al Dawadimi': 'arid', 'Al Ahsa': 'alluvial',
  };
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Arabic name';
  if (typeof MUSIC_SETS !== 'undefined' && MUSIC_SETS.irq) MUSIC_SETS[ID] = { peace: ['irq-3', 'irq-5', 'irq-1', 'irq-4', 'irq-2'] };

  // ---------- line ornament: the crow-step that crowns the tombs at Hegra, and the triangles painted on walls in Najd and Asir ----------
  if (typeof MOTIFS !== 'undefined') {
    const step = 'M0 12 H4 V9 H8 V6 H11 V3 H17 V6 H20 V9 H24 V12 H28', tri = (x, y, s) => `M${x} ${y} l${s} ${-s * 1.5} l${s} ${s * 1.5} Z`;
    MOTIFS[ID] = {
      band: [28, motifRules(28) + motifPath(step, 1.1) + motifFill(tri(11.6, 11, 2.4), 0.9)],
      corner: motifPath('M4 60 V4 H60', 1.1, 0.8) + motifPath('M10 60 V44 H16 V36 H22 V28 H28 V22 H36 V16 H44 V10 H60', 1.1) + [10, 18, 26].map(k => motifFill(tri(9 + k * 0.2, 12 + k * 0.9, 2.6), 0.85)).join('') + motifCircle(34, 34, 5.5, 0.7) + motifFill(motifStar(34, 34, 4, 1.7, 8), 0.9),
      pattern: [40, motifPath('M4 30 H9 V25 H14 V20 H17 V15 H23 V20 H26 V25 H31 V30 H36', 0.8, 0.8) + motifFill(tri(17, 29, 3), 0.8) + motifPath('M0 0.5 H40 M0 39.5 H40', 0.7, 0.6)],
      emblem: motifCircle(32, 32, 29, 0.8) + motifRot(32, 32, 24, () => motifFill('M32 4.4 l1.7 3.2 h-3.4 Z', 0.9)) + motifCircle(32, 32, 23, 0.6)
        // a palm over a well
        + motifPath('M32 46 C33 38 32 31 31 25', 1.8) + ['M31 25 C25 19 18 20 15 26', 'M31 25 C27 17 21 14 16 16', 'M31 25 C31 17 28 12 24 10', 'M31 25 C37 19 44 20 47 26', 'M31 25 C35 17 41 14 46 16', 'M31 25 C31 17 34 12 38 10'].map(d => motifPath(d, 1.4)).join('')
        + motifPath('M20 46 H44 M22 50 H42', 1.3) + motifCircle(29, 27.5, 1.3, 1, true) + motifCircle(33, 28, 1.3, 1, true),
    };
  }
  if (typeof SKY !== 'undefined') {
    const f = (d, o) => motifFill(d, o), palm = (x, h) => `M${x} 48 Q${x + 2} ${48 - h / 2} ${x + 1} ${48 - h} l.8 0 Q${x + 3} ${48 - h / 2} ${x + 1.6} 48 Z` + [[-9, 3], [-6, -2], [0, -4], [6, -2], [9, 3]].map(([a, b]) => `M${x + 1} ${48 - h} Q${x + 1 + a * 0.6} ${48 - h + b - 3} ${x + 1 + a} ${48 - h + b + 2} Q${x + 1 + a * 0.5} ${48 - h + b - 1} ${x + 1} ${48.6 - h} Z`).join('');
    const tower = (x, w, h) => `M${x} 48 L${x + w * 0.12} ${48 - h} H${x + w * 0.88} L${x + w} 48 Z`;
    const camel = x => `M${x} 48 V41 Q${x + 1} 38.5 ${x + 3} 39 Q${x + 5} 35.4 ${x + 7} 39 Q${x + 9} 39.4 ${x + 10} 40.6 Q${x + 12} 40 ${x + 12.4} 36.4 L${x + 15} 36 L${x + 14.8} 37.4 L${x + 13.4} 37.8 Q${x + 12.8} 42 ${x + 10} 43 V48 H${x + 9.2} V43.4 H${x + 1} V48 Z`;
    SKY[ID] = f('M0 48 V40 Q30 30 62 40 T130 38 T196 40 T240 36 V48 Z', 0.3)
      + f('M22 48 C20 38 23 28 29 24 C35 19 46 19 51 25 C57 30 58 40 56 48 Z', 0.38) + f('M31 48 V29 H33 V27 H35 V29 H37.5 V27 H40.5 V29 H43 V27 H45 V29 H47 V48 Z', 0.55) + f('M36.6 48 V38 L39 35.6 L41.4 38 V48 Z', 1)
      + f([92, 110, 128, 146].map(camel).join(''), 0.75) + f(palm(72, 22) + palm(80, 16) + palm(168, 18), 0.6) + f(tower(186, 12, 26) + tower(202, 10, 19) + tower(216, 13, 30), 0.7);
  }

  // ---------- arms ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const G = 'url(#hgGold)', D = '#1d1206', irq = HERALD.NATION.irq;
    // a round shield of hide and metal, a palm frond each side, and above it the crow-step of Hegra
    HERALD.NATION[ID] = { ...irq, bandCol: '#7d3b1d',
      crown: () => { const half = 'M50 26 H28 V21.5 H32.5 V17 H37 V12.5 H41.5 V8 H46 V3.5 H50 Z'; return `<path d="${half}" fill="#a5562c" stroke="${D}" stroke-width=".5"/><path transform="translate(100 0) scale(-1 1)" d="${half}" fill="#a5562c" stroke="${D}" stroke-width=".5"/><path d="M28 26V21.5H32.5V17H37V12.5H41.5V8H46V3.5H54V8H58.5V12.5H63V17H67.5V21.5H72V26" fill="none" stroke="${G}" stroke-width="1.7"/><path d="M26 26.6H74" stroke="${G}" stroke-width="2.2"/><circle cx="50" cy="16" r="4.4" fill="${G}" stroke="${D}" stroke-width=".5"/><circle cx="50" cy="16" r="2.6" fill="url(#hgTurq)"/>`; },
      sides: () => { const fr = fl => `<g transform="${fl ? 'translate(100 0) scale(-1 1)' : ''}"><path d="M20 103C8 88 6 66 14 46" fill="none" stroke="#6b4a1c" stroke-width="1.5"/>${Array.from({ length: 11 }, (_, i) => { const t = i / 10, x = 18 - 26 * t * (1 - t) * 1.7 - 4 * t, y = 100 - 52 * t; return `<path d="M${x.toFixed(1)} ${y.toFixed(1)}q-9 ${(-2 - 5 * t).toFixed(1)} -12 ${(-9 - 3 * t).toFixed(1)}q9 1 12 9z" fill="${i % 2 ? '#4d7d3a' : '#3b6a30'}" stroke="${D}" stroke-width=".3"/><path d="M${x.toFixed(1)} ${y.toFixed(1)}q3 -7 8 -9q-1 7 -8 9z" fill="#5b8c42" stroke="${D}" stroke-width=".3"/>`; }).join('')}</g>`; return fr(false) + fr(true); },
      jewels: [[50, 99.5, 'hgTurq'], [13.5, 63, 'hgRuby'], [86.5, 63, 'hgRuby']] };
    Object.assign(HERALD.H, {
      Nabataeans: ['#7a3a1c', 'chief', 'lozenge'], Kinda: ['#c08a2a', 'base', ''], Gerrhaeans: ['#154a5e', 'wavy', ''], 'Al Rashid': ['#5c1f12', 'pale', ''],
      Qedar: ['#cfa24a', 'chevron', 'star8'], Najranites: ['#4a1f5e', 'quarterly', ''], Taymanites: ['#1b5f73', 'orle', 'roundel'], 'Emirs of Asir': ['#7a2a1a', 'paly', ''],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Nabataeans: 'column', Kinda: 'camel', Gerrhaeans: 'ship', 'Al Rashid': 'fortress', Qedar: 'crown', Najranites: 'wall', Taymanites: 'sundisk', 'Emirs of Asir': 'mountain',
    Nabonidus: 'crescent', 'Ghaliyya al-Baqmiyya': 'fortress', Samsi: 'crown', 'Imru’ al-Qays ibn Amr': 'horse', Mavia: 'pincer', 'Antarah ibn Shaddad': 'spear', 'Hujr Akil al-Murar': 'bow', 'Aelius Gallus': 'helmR',
    'Al-Muqaddasi': 'map', Zubaydah: 'waves', 'Al-Hamdani': 'ingot', 'Hatim al-Tai': 'flame', 'Zuhayr ibn Abi Sulma': 'dove', 'Al-Asma’i': 'quill',
  });

  // ---------- pictures: drawn for Concord by build/art.mjs, and easy to swap for paintings ----------
  if (typeof COVERS !== 'undefined' && HERE) COVERS[ID] = art('cover');
  if (typeof COVER_ALT !== 'undefined') COVER_ALT[ID] = 'A caravan of camels crosses the sand below a tomb cut into a single great rock, as at Hegra near AlUla.';
  if (typeof ART_REGISTRY !== 'undefined' && HERE) {
    const slot = n => ({ src: art(n) }), credit = 'Drawn in code for Concord, 2026';
    ART_REGISTRY['campaign:' + ID] = { status: 'final', credit, alt: 'Evening at an oasis: a caravan passes a tomb cut into a single great rock, with palms and cliffs behind.', focus: '50% 60%',
      perSlot: { victory: { alt: 'A caravan arrives at the wells under a clear golden sky.' }, defeat: { alt: 'The same valley in a sandstorm. The road is empty.' } },
      slots: { title: slot('title'), victory: slot('victory'), defeat: slot('defeat') }, variants: {} };
    const ev = { dis: ['flood', 'A flash flood pours down a dry valley between cliffs.'], ban: ['raiders', 'Riders wait on a dune at dusk above a caravan road.'], har: ['dates', 'A palm grove heavy with dates beside a stone well.'], tra: ['caravan', 'A long line of camels crosses the dunes.'],
      nabonidus: ['well', 'Date palms around the great stone well at Tayma.'], zubaydah: ['stars', 'A stone pool on the desert road, under the stars.'], coffee: ['harbour', 'Dhows at anchor off a town of tall white houses.'], pearls: ['pearls', 'A pearling boat on a calm sea at dawn.'], lava: ['lava', 'A line of fire cones glows across a plain at night.'], gold: ['title', 'A caravan road below sandstone cliffs.'] };
    for (const [k, [n, alt]] of Object.entries(ev)) ART_REGISTRY[`event:${ID}-${k}`] = { status: 'final', credit, alt, slots: { image: slot(n) }, variants: {} };
  }
  if (typeof EVART !== 'undefined' && HERE) EVART[ID] = ['caravan', 'flood', 'stars', 'dates', 'harbour'].map(art);
  // if a picture is missing, the game asks for its own small drawing
  if (typeof mapArt === 'function') {
    const was = mapArt;
    mapArt = (id, sx = '') => id !== ID ? was(id, sx) : `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="${ID + sx}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2a44"/><stop offset=".55" stop-color="#a5583a"/><stop offset="1" stop-color="#f0b46a"/></linearGradient></defs><rect width="240" height="100" fill="url(#${ID + sx}s)"/><circle cx="176" cy="58" r="11" fill="#ffe0a0"/><path d="M0 74Q60 56 120 72T240 66V100H0Z" fill="#8a4a2c"/><path d="M40 84C36 58 42 38 56 32C72 26 88 36 90 54C92 66 90 78 88 84Z" fill="#5c2c1a"/><path d="M53 84V50H56V46H60V42H72V46H76V50H79V84Z" fill="#8c4c2e"/><path d="M62 84V68L66 64L70 68V84Z" fill="#24100a"/><path d="M0 88Q70 74 140 86T240 80V100H0Z" fill="#3a1b10"/></svg>`;
  }

  // ---------- the frame of every panel: Iraq's gilded set, its blue glaze recut as sandstone (build/frames.py) ----------
  if (typeof document !== 'undefined' && document.head && HERE) {
    const u = n => `url(${HERE}ui/${n}.webp)`, V = { frame: 'u-frame', panel: 'u-panel', band: 'u-band', bandv: 'u-bandv', 'rule-l': 'u-rl', 'rule-r': 'u-rr', medal: 'u-medal', ring: 'u-ring', cloth: 'u-cloth', canopy: 'u-canopy', crest: 'u-crest', apron: 'u-apron', 'pillar-top': 'u-pt', 'pillar-mid': 'u-pm', 'pillar-foot': 'u-pf', pendant: 'u-lamp', swag: 'u-swag', fringe: 'u-fringe', plaque: 'u-plaque',
      'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr', 'w-tab': 'w-tab', 'w-tab-on': 'w-tabon', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'w-btn': 'u-gold', 'w-rim': 'u-rim' };
    document.head.append(Object.assign(document.createElement('style'), { textContent: `html[data-campaign=${ID}] { --en: #a8522a; --en2: #5a2812; --disp: "El Messiri", "Cinzel", "Times New Roman", serif; --ts: 1;
      --c0: #110905; --c1: #1c100a; --c2: #291810; --c2b: #331e14; --c3: #44291b; --c4: #5c3824; --c5: #7d4e33; --k0: 17, 9, 5; --k1: 30, 17, 11;
      --kg: 221, 180, 108; --gold: #ddb46c; --gold2: #f6dba0; --gold-d: #96713a; --acc: #58c4b6; --mut: #c9b49c;
      ${Object.entries(V).map(([f, v]) => `--${v}: ${u(f)}`).join('; ')} }
    .sau-holy { position: absolute; left: 0; top: 0; pointer-events: none; font: 600 12px/1 "El Messiri", "Cinzel", serif; letter-spacing: .04em; color: #4a2c18; text-shadow: 0 0 3px #fff6e2, 0 0 3px #fff6e2, 0 0 6px #fff6e2; white-space: nowrap; }` }));
  }

  // ---------- the models on the board: Iraq's towns, farms, mines and forts, without its domed shrine and spiral minaret ----------
  if (typeof MODELS3D !== 'undefined' && MODELS3D.versions && MODELS3D.need) {
    const v = MODELS3D.versions, need = MODELS3D.need;
    MODELS3D.versions = (id, piece) => id === ID ? (piece === 'shrine' || piece === 'sign' ? [] : v('irq', piece)) : v(id, piece);
    MODELS3D.need = id => id !== ID ? need(id) : Promise.resolve(need('irq')).then(() => { if (MODELS3D.onReady) MODELS3D.onReady(ID); });
  }

  // ---------- the mountains: dry brown rock, never snow ----------
  if (typeof LOOK3D !== 'undefined' && LOOK3D && LOOK3D.get) {
    const get = LOOK3D.get;
    LOOK3D.get = key => get(typeof MAPD !== 'undefined' && MAPD.id === ID ? key.replace(/^mt-(alp|rock)-/, 'mt-dry-') : key);
  }

  // ---------- Makkah and Madinah: outside the game, so nobody can hold or attack them. Pale paving and a quiet name, no more ----------
  const HOLY = (typeof MAPS !== 'undefined' && MAPS[ID] && MAPS[ID].sanctuaries) || [];
  if (typeof THREE !== 'undefined' && THREE.OrbitControls && typeof LBL !== 'undefined' && HOLY.length) {
    const place = LBL.place, C = THREE.OrbitControls.prototype, send = C.dispatchEvent; let cam = null; // the board's camera, met when its controls say it moved
    C.dispatchEvent = function (e) { if (this.object && this.object.isCamera) cam = this.object; return send.call(this, e); };
    LBL.place = (proj, zf) => {
      place(proj, zf);
      const layer = document.getElementById('labels'); if (!layer) return; let els = [...layer.querySelectorAll('.sau-holy')];
      if (MAPD.id !== ID || V3.on && !cam) { els.forEach(e => e.remove()); return; }
      if (!els.length) els = HOLY.map(h => { const e = document.createElement('div'); e.className = 'sau-holy'; e.textContent = h.n; e.title = 'Holy city, outside the game'; layer.appendChild(e); return e; });
      // on the living board through the camera; on the flat atlas by scale, measured between the two territories furthest apart
      let at; if (V3.on) at = h => { const v = new THREE.Vector3(h.x + 0.5, 1, h.y + 0.5).project(cam); return v.z < 1 && [(v.x + 1) / 2 * layer.clientWidth, (1 - v.y) / 2 * layer.clientHeight]; };
      else { const by = P.map((p, i) => i).sort((m, n) => P[m].lx + P[m].ly - P[n].lx - P[n].ly), m = by[0], n = by[by.length - 1], A = proj(m), B = proj(n), k = A && B && (B[0] - A[0]) / (P[n].lx - P[m].lx); at = h => k && [A[0] + (h.x - P[m].lx) * k, A[1] + (h.y - P[m].ly) * k + 14]; }
      HOLY.forEach((h, i) => { const q = at(h), on = q && q[0] > 40 && q[0] < layer.clientWidth - 40 && q[1] > 60 && q[1] < layer.clientHeight - 20; els[i].style.opacity = on ? 1 : 0; if (q) els[i].style.transform = `translate(${q[0].toFixed(1)}px,${q[1].toFixed(1)}px) translate(-50%,-50%)`; });
    };
  }

  // ---------- the sights ----------
  if (typeof SIGHTS !== 'undefined') {
    const AT = {
      Tabuk: ['mudfort', 'roses'], 'Al Wajh': ['sau-dhows'], Tayma: ['sau-haddaj', 'dates'], Sakaka: ['sau-rajajil', 'orchard'], 'Al Qurayyat': ['sau-salt'], Arar: ['khan'], Rafha: ['sau-pool', 'caravan'],
      Hail: ['mudfort', 'sau-tents'], Buraydah: ['dates', 'sau-market'], AlUla: ['sau-farid', 'archesut'], Yanbu: ['shanasheel'], 'Al Mahd': ['sau-harrat'], Jeddah: ['sau-balad', 'sau-dhows'], Taif: ['roses'],
      'Al Qunfudhah': ['sau-dhows'], 'Al Bahah': ['sau-almaa'], Abha: ['sau-almaa', 'sau-terraces'], Bisha: ['dates'], Jazan: ['sau-terraces', 'sau-dhows'], Najran: ['sau-najran'], Sharurah: ['dunes'],
      Riyadh: ['skyline', 'sau-turaif'], 'Al Kharj': ['karez'], 'Al Dawadimi': ['caravan'], 'Wadi ad-Dawasir': ['sau-faw', 'dates'], Dammam: ['oilfield'], Jubail: ['port'], 'Al Ahsa': ['dates', 'karez'],
      'Hafar al-Batin': ['sau-tents'], 'Rub al Khali': ['sau-dunes', 'oilfield'],
    };
    const META = { 'sau-farid': { r: 0.95, h: 1.5 }, 'sau-haddaj': { r: 1.0, h: 0.6 }, 'sau-almaa': { r: 1.0, h: 1.2 }, 'sau-terraces': { r: 1.1, h: 0.8 }, 'sau-najran': { r: 1.0, h: 0.9 }, 'sau-dhows': { r: 0.9, h: 0.8, where: 'coast' },
      'sau-balad': { r: 1.0, h: 0.8 }, 'sau-pool': { r: 0.9, h: 0.3 }, 'sau-tents': { r: 0.9, h: 0.4 }, 'sau-rajajil': { r: 0.8, h: 0.6 }, 'sau-salt': { r: 1.0, h: 0.3 }, 'sau-harrat': { r: 1.2, h: 0.7 }, 'sau-turaif': { r: 1.0, h: 0.7 },
      'sau-faw': { r: 1.0, h: 0.4 }, 'sau-dunes': { r: 1.5, h: 0.6 }, 'sau-market': { r: 0.8, h: 0.4 } };
    const at = SIGHTS.at, meta = SIGHTS.meta, build = SIGHTS.build;
    SIGHTS.at = (map, name, biome) => map === ID ? AT[name] || null : at(map, name, biome);
    SIGHTS.meta = k => META[k] || meta(k);
    const BESIDE = { Yanbu: 'Madinah', Jeddah: 'Makkah' }; // the neighbour whose scenery carries the paving
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
      const h = api.map === ID && AT[api.name] && kind === AT[api.name][0] && HOLY.find(q => q.n === BESIDE[api.name]);
      if (h) { const { gb, geo } = api; [[3.75, 0.02, '#a08a68'], [3.0, 0.05, '#7d6a4e'], [2.8, 0.06, '#b5a27f']].forEach(([r, up, col]) => { for (const q of [0, Math.PI / 8]) gb.add(geo.cyl, h.x + 0.5, 0.1, h.y + 0.5, r, y - 0.1 + up, r, col, q, 0, 0, 0, 0.02, seed); });
        for (let k = 0; k < 18; k++) { const a = k / 18 * Math.PI * 2; api.tree('palm', h.x + 0.5 + Math.cos(a) * 3.35, y, h.y + 0.5 + Math.sin(a) * 3.35, 1.5, seed + k); } }
      if (!META[kind]) return build(kind, api, x, y, z, s, ry, R, seed);
      const { gb, geo } = api, c = Math.cos(ry), sn = Math.sin(ry), T = Math.PI * 2;
      const W = (a, b) => [x + (a * c + b * sn) * s, z + (-a * sn + b * c) * s];
      // a primitive at a local offset, sized in scenery units and turned with the sight
      const p = (g, dx, dy, dz, w, h, d, col, r = 0, rx = 0, rz = 0) => { const [px, pz] = W(dx, dz); gb.add(geo[g], px, y + dy * s, pz, w * s, h * s, d * s, col, ry + r, 0, rx, rz, 0.05, seed); };
      const box = (dx, dy, dz, w, h, d, col, r = 0) => p('box', dx, dy, dz, w, h, d, col, r);
      const tree = (k, dx, dz, q = 1) => { const [px, pz] = W(dx, dz); api.tree(k, px, y, pz, s * q, seed); };
      const camel = (dx, dz, r = 0, load = '#8c3a2a') => { const u = Math.cos(r), w = Math.sin(r), P = (a, b) => [dx + a * u, dz - a * w + b]; const [hx, hz] = P(0.085, 0), [nx, nz] = P(0.12, 0);
        box(dx, 0.085, dz, 0.15, 0.065, 0.06, '#b48a54', r); p('dome', dx, 0.14, dz, 0.045, 0.05, 0.035, '#a87e4a', r); box(hx, 0.12, hz, 0.022, 0.1, 0.022, '#b48a54', r); box(nx, 0.21, nz, 0.06, 0.026, 0.026, '#a87e4a', r);
        for (const q of [-0.055, 0.055]) for (const e of [-0.02, 0.02]) { const [lx, lz] = P(q, e); p('cyl6', lx, 0, lz, 0.008, 0.09, 0.008, '#9a7040'); } if (load) for (const e of [-0.042, 0.042]) box(dx, 0.1, dz + e, 0.09, 0.055, 0.03, load, r); };
      const person = (dx, dz, col = '#efe8da') => { p('taper', dx, 0, dz, 0.018, 0.08, 0.018, col); p('ico', dx, 0.092, dz, 0.014, 0.016, 0.014, '#9a6a48'); };
      const crowstep = (dx, dy, dz, w, d, col, r = 0) => { for (let k = 0; k < 3; k++) box(dx, dy + k * w * 0.12, dz, w * (1 - k * 0.3), w * 0.12, d, col, r); };
      switch (kind) {
        case 'sau-farid': { // Hegra: one tomb, unfinished at the foot, cut into a rock that stands alone
          const ROCK = '#b9794f', ROCK2 = '#a4643d', CUT = '#d9a273', CUT2 = '#c98d5e';
          p('ball', 0, 0.5, -0.12, 0.5, 0.78, 0.42, ROCK); p('ball', -0.2, 0.3, -0.2, 0.45, 0.5, 0.4, ROCK2, 0.4); p('ball', 0.24, 0.32, -0.16, 0.42, 0.56, 0.4, ROCK, 1.1); p('ball', 0.05, 1.0, -0.14, 0.3, 0.32, 0.28, ROCK2, 0.7);
          box(0, 0.04, 0.2, 0.62, 0.92, 0.12, CUT); for (const q of [-0.27, -0.1, 0.1, 0.27]) { box(q, 0.12, 0.27, 0.06, 0.52, 0.03, CUT2); box(q, 0.63, 0.275, 0.085, 0.04, 0.04, CUT); }
          box(0, 0.67, 0.265, 0.66, 0.045, 0.05, CUT2); box(0, 0.8, 0.265, 0.66, 0.035, 0.06, CUT2);
          for (const q of [-1, 1]) for (let k = 0; k < 4; k++) box(q * (0.27 - k * 0.06), 0.835 + k * 0.045, 0.21, 0.09, 0.045, 0.1, CUT);
          box(0, 0.12, 0.27, 0.11, 0.24, 0.02, '#2a1710'); p('wedge', 0, 0.36, 0.275, 0.04, 0.05, 0.16, CUT, Math.PI / 2);
          for (let k = 0; k < 7; k++) p('ico', -0.75 + k * 0.25, 0.03, 0.45 + (k % 3) * 0.12, 0.07 + R() * 0.05, 0.06, 0.07, k % 2 ? ROCK : ROCK2, R() * 6); camel(-0.45, 0.62, 0.2); camel(-0.2, 0.68, 0.1, '#2f6a6e'); person(-0.62, 0.66);
          break; }
        case 'sau-haddaj': { // the great well at Tayma: stone-lined, 18 metres across, ringed with wooden wheels that camels turned
          p('cyl', 0, 0, 0, 0.56, 0.05, 0.56, '#cdb38a'); p('cyl', 0, 0.045, 0, 0.44, 0.02, 0.44, '#7a6648'); p('cyl', 0, 0.056, 0, 0.36, 0.014, 0.36, '#1f5a66');
          for (let k = 0; k < 14; k++) { const a = k / 14 * T, u = Math.cos(a), w = Math.sin(a); for (const e of [-0.07, 0.07]) p('cyl6', u * 0.5 - w * e, 0, w * 0.5 + u * e, 0.012, 0.28, 0.012, '#6e4d2e'); p('cyl6', u * 0.47, 0.225, w * 0.47, 0.055, 0.022, 0.055, '#94683c', -a, 0, Math.PI / 2); box(u * 0.5, 0.27, w * 0.5, 0.02, 0.018, 0.18, '#7d5a36', -a); }
          for (let k = 0; k < 5; k++) { const a = k / 5 * T + 0.5; camel(Math.cos(a) * 0.86, Math.sin(a) * 0.8, -a, null); }
          for (let k = 0; k < 7; k++) { const a = k / 7 * T; tree('palm', Math.cos(a) * 1.02, Math.sin(a) * 0.98, 0.9 + R() * 0.3); }
          break; }
        case 'sau-almaa': { // tower houses of the Asir highlands: slate courses, white quartz bands, bright shutters
          for (const [dx, dz, w, h] of [[-0.5, -0.1, 0.26, 0.62], [-0.18, -0.28, 0.3, 0.86], [0.18, -0.12, 0.27, 0.7], [0.5, -0.3, 0.25, 0.56], [-0.32, 0.26, 0.24, 0.44], [0.12, 0.3, 0.26, 0.5], [0.5, 0.2, 0.22, 0.38]]) {
            const st = R() < 0.5 ? '#7d6a55' : '#6d5d4c', n = Math.round(h / 0.14); for (let k = 0; k < n; k++) { const q = w * (1 - k * 0.025), yy = k * h / n; box(dx, yy, dz, q, h / n - 0.018, q, st); box(dx, yy + h / n - 0.018, dz, q * 1.03, 0.018, q * 1.03, '#e9e2d2'); }
            for (let k = 1; k < n; k++) for (const e of [-0.06, 0.06]) box(dx + e, k * h / n + 0.02, dz + w * 0.5 * (1 - k * 0.025), 0.04, 0.05, 0.012, ['#2f7fa0', '#c8452f', '#3f8a55', '#e0ab35'][(k + (e > 0 ? 1 : 0)) % 4]);
            for (const a of [-1, 1]) for (const b of [-1, 1]) box(dx + a * w * 0.42, h, dz + b * w * 0.42, 0.045, 0.06, 0.045, '#f1ece0'); }
          for (let k = 0; k < 9; k++) { const a = R() * T; tree('conifer', Math.cos(a) * 0.92, Math.sin(a) * 0.88, 0.7 + R() * 0.3); }
          break; }
        case 'sau-terraces': { // stone terraces of the south-west, with coffee under shade trees
          for (let k = 0; k < 6; k++) { const w = 1.8 - k * 0.2, z0 = 0.5 - k * 0.2; box(0, 0, z0 - 0.1, w, 0.07 + k * 0.085, 0.24, '#9a8a6c'); box(0, 0.07 + k * 0.085, z0 - 0.1, w * 0.98, 0.014, 0.22, k % 2 ? '#7f9a4c' : '#6d8a42'); for (let j = 0; j < 9 - k; j++) p('ball', -w * 0.44 + j * w * 0.11, 0.1 + k * 0.085, z0 - 0.08 + (j % 2) * 0.04, 0.04, 0.045, 0.04, j % 3 ? '#3f6a34' : '#4f7c3c'); }
          box(0.2, 0.5, -0.62, 0.2, 0.3, 0.18, '#8a7862'); box(0.2, 0.8, -0.62, 0.21, 0.02, 0.19, '#e9e2d2'); break; }
        case 'sau-najran': { // mud tower houses of Najran, raised course by course and edged in white
          for (const [dx, dz, w, h] of [[-0.45, -0.1, 0.32, 0.72], [0, -0.3, 0.34, 0.86], [0.44, -0.05, 0.3, 0.62], [-0.15, 0.3, 0.28, 0.46], [0.3, 0.38, 0.24, 0.4]]) {
            const n = Math.round(h / 0.11), col = R() < 0.5 ? '#c39a66' : '#b88d5a'; for (let k = 0; k < n; k++) { const q = w * (1 - k * 0.028); box(dx, k * h / n, dz, q, h / n + 0.002, q, col); box(dx, (k + 1) * h / n - 0.012, dz, q * 1.02, 0.012, q * 1.02, '#a37a4a'); }
            const q = w * (1 - n * 0.028); box(dx, h, dz, q * 1.03, 0.03, q * 1.03, '#f0e8d6'); for (const a of [-1, 1]) for (const b of [-1, 1]) p('pyr', dx + a * q * 0.45, h + 0.03, dz + b * q * 0.45, 0.035, 0.06, 0.035, '#f0e8d6');
            for (let k = 2; k < n; k += 2) for (const e of [-0.07, 0.07]) { box(dx + e, k * h / n - 0.02, dz + w * 0.5 * (1 - k * 0.028), 0.035, 0.05, 0.012, '#2c1c12'); box(dx + e, k * h / n + 0.032, dz + w * 0.5 * (1 - k * 0.028), 0.05, 0.012, 0.014, '#f0e8d6'); } }
          for (let k = 0; k < 9; k++) { const a = R() * T; tree('palm', Math.cos(a) * 0.95, Math.sin(a) * 0.9, 0.9 + R() * 0.2); } break; }
        case 'sau-balad': { // old Jeddah: tall coral-stone houses with carved wooden bays
          const cols = ['#efe6d2', '#e6d8bd', '#f4eee0'], bay = ['#5f7f6a', '#7a5232', '#8a6238', '#4f7280'];
          for (let i = 0; i < 9; i++) { const dx = -0.62 + (i % 3) * 0.6 + (R() - 0.5) * 0.08, dz = -0.5 + Math.floor(i / 3) * 0.48, h = 0.42 + R() * 0.32, w = 0.34 + R() * 0.06; box(dx, 0, dz, w, h, 0.32, cols[i % 3]); box(dx, h, dz, w * 1.03, 0.04, 0.33, '#d9cbb0'); const b = bay[i % 4]; for (const e of [-0.08, 0.08]) { const n = Math.floor(h / 0.17); for (let k = 1; k < n; k++) { box(dx + e, k * 0.16, dz + 0.18, 0.1, 0.13, 0.06, b); box(dx + e, k * 0.16 + 0.13, dz + 0.18, 0.12, 0.012, 0.075, '#3f2a1a'); } } box(dx, 0, dz + 0.163, 0.09, 0.12, 0.01, '#4a3020'); }
          for (let k = 0; k < 6; k++) person(-0.6 + R() * 1.2, 0.78 + R() * 0.12, ['#efe8da', '#2f4a6a', '#8c3a2a'][k % 3]); break; }
        case 'sau-dhows': { // lateen-rigged boats of the Red Sea and the Gulf
          for (const [dx, dz, L, r] of [[-0.35, 0.35, 0.62, 0.25], [0.45, 0.62, 0.5, -0.3], [0.1, 0.05, 0.44, 0.1]]) { const u = Math.cos(r), w = Math.sin(r), P = a => [dx + a * u, dz - a * w];
            p('box', dx, 0, dz, L * 0.72, 0.07, L * 0.26, '#5e3f28', r); let [a, b] = P(L * 0.42); p('box', a, 0.035, b, L * 0.3, 0.06, L * 0.15, '#6a4830', r, 0, 0.42); [a, b] = P(-L * 0.36); box(a, 0.05, b, L * 0.2, 0.11, L * 0.25, '#6a4830', r); box(dx, 0.07, dz, L * 0.7, 0.012, L * 0.23, '#a07c50', r);
            p('cyl6', dx, 0.06, dz, 0.012, L * 1.0, 0.012, '#4a3220', 0, 0, -0.08); p('cyl6', ...[P(-L * 0.32)].flatMap(q => [q[0], 0.2, q[1]]), 0.009, L * 1.25, 0.009, '#4a3220', r, 0, -0.95);
            for (let k = 0; k < 6; k++) { const t = k / 6, [sx, sz] = P(-L * 0.28 + t * L * 0.72); p('box', sx, 0.15 + t * 0.08, sz, L * 0.13, L * (0.12 + t * 0.62), 0.008, '#f3ead6', r + 0.05); } }
          break; }
        case 'sau-pool': { // a pool on the road from Kufa, one of those Zubaydah paid for, stepped down to the water
          for (let k = 0; k < 4; k++) p('cyl', 0, 0.09 - k * 0.018, 0, 0.62 - k * 0.07, 0.02, 0.62 - k * 0.07, k % 2 ? '#a89472' : '#bda983'); p('cyl', 0, 0, 0, 0.64, 0.085, 0.64, '#b29d78'); p('cyl', 0, 0.095, 0, 0.4, 0.02, 0.4, '#2a7a84');
          box(0.9, 0, -0.2, 0.4, 0.2, 0.34, '#bda983'); box(0.9, 0.2, -0.2, 0.42, 0.03, 0.36, '#a89472'); box(-0.72, 0, 0, 0.3, 0.05, 0.1, '#a89472'); for (let k = 0; k < 4; k++) camel(-0.5 + k * 0.3, 0.84, (R() - 0.5) * 0.6, k % 2 ? '#2f6a6e' : '#8c3a2a'); person(0.75, 0.6); person(0.86, 0.54, '#2f4a6a'); break; }
        case 'sau-tents': { // black goat-hair tents, long and low, with the herd close by
          for (const [dx, dz, w, r] of [[-0.35, -0.2, 0.74, 0.15], [0.45, 0.15, 0.6, -0.25]]) { p('wedge', dx, 0.1, dz, 0.42, 0.13, w, '#241d1a', r + Math.PI / 2); box(dx, 0, dz - 0.17, w * 0.96, 0.1, 0.02, '#2f2622', r); for (let k = 0; k < 4; k++) box(dx - w * 0.36 + k * w * 0.24, 0.0, dz + 0.19, 0.012, 0.12, 0.012, '#6e4d2e'); box(dx, 0.012, dz + 0.04, w * 0.8, 0.01, 0.22, '#9a3a2c', r); }
          p('cone', 0.02, 0, 0.55, 0.03, 0.07, 0.03, '#ff9a3a'); for (let k = 0; k < 4; k++) camel(-0.75 + k * 0.42, 0.78 - (k % 2) * 0.12, R() * 6, null); for (let k = 0; k < 9; k++) { const a = R() * T, q = 0.5 + R() * 0.4; p('ball', Math.cos(a) * q, 0.045, -0.4 + Math.sin(a) * q * 0.4, 0.045, 0.035, 0.03, k % 3 ? '#efe9dc' : '#3a302a', a); } person(-0.1, 0.42); person(0.12, 0.44, '#2f4a6a'); break; }
        case 'sau-rajajil': { // Rajajil, near Sakaka: leaning sandstone pillars, about 6,000 years old
          for (let g = 0; g < 9; g++) { const a = g / 9 * T, dx = Math.cos(a) * (0.25 + (g % 3) * 0.2), dz = Math.sin(a) * (0.22 + (g % 3) * 0.18); for (let k = 0; k < 3; k++) p('box', dx + k * 0.06, 0, dz + (R() - 0.5) * 0.05, 0.045, 0.22 + R() * 0.28, 0.035, k % 2 ? '#a8794f' : '#956844', R() * 0.6, (R() - 0.5) * 0.3, (R() - 0.5) * 0.35); }
          for (let k = 0; k < 8; k++) p('box', (R() - 0.5) * 1.4, 0.01, (R() - 0.5) * 1.2, 0.2, 0.03, 0.05, '#956844', R() * 6); break; }
        case 'sau-salt': { // salt pans at Kaf
          for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { box(-0.66 + i * 0.44, 0, -0.4 + j * 0.4, 0.4, 0.02, 0.36, '#b8a07a'); box(-0.66 + i * 0.44, 0.012, -0.4 + j * 0.4, 0.34, 0.014, 0.3, ['#e9eef0', '#b7d3d3', '#f3efe6'][(i + j) % 3]); } for (let k = 0; k < 6; k++) p('cone8', -0.7 + k * 0.28, 0, 0.8, 0.09, 0.11, 0.09, '#f6f4ee'); camel(0.95, 0.5, 1.2, '#efe9dc'); break; }
        case 'sau-harrat': { // the lava fields: dark cones on dark ground
          for (const [dx, dz, r, h] of [[-0.45, -0.1, 0.5, 0.5], [0.4, -0.25, 0.42, 0.42], [0.1, 0.4, 0.32, 0.28]]) { p('cone8', dx, -0.03, dz, r, h, r, '#3f3530'); p('cyl', dx, h * 0.76, dz, r * 0.22, 0.03, r * 0.22, '#6e3524'); } for (let k = 0; k < 26; k++) { const a = R() * T, q = Math.sqrt(R()) * 1.1; p('ico', Math.cos(a) * q, 0.01, Math.sin(a) * q, 0.07 + R() * 0.07, 0.035, 0.07, k % 2 ? '#3a322e' : '#4a403a', R() * 6); } break; }
        case 'sau-turaif': { // At-Turaif at Diriyah: mud-brick palaces with stepped tops and small triangular openings
          const M = '#c49a68', M2 = '#b1875a'; for (const [dx, dz, w, h, d] of [[-0.4, -0.2, 0.5, 0.36, 0.4], [0.2, -0.28, 0.42, 0.48, 0.36], [0.55, 0.12, 0.34, 0.3, 0.4], [-0.1, 0.22, 0.46, 0.24, 0.3]]) { box(dx, 0, dz, w, h, d, M); for (let k = 0; k < Math.round(w / 0.09); k++) crowstep(dx - w / 2 + 0.045 + k * 0.09, h, dz + d / 2 - 0.02, 0.075, 0.03, M2); for (let r = 1; r < 3; r++) for (let k = 0; k < 5; k++) p('pyr', dx - w * 0.36 + k * w * 0.18, h * 0.28 * r + 0.03, dz + d / 2, 0.016, 0.035, 0.01, '#2c1c12'); }
          for (const [dx, dz] of [[-0.75, 0.2], [0.82, -0.3], [0.1, 0.5]]) { p('taper', dx, 0, dz, 0.11, 0.46, 0.11, M2); crowstep(dx, 0.46, dz, 0.12, 0.12, M); } for (let k = 0; k < 8; k++) tree('palm', -0.9 + k * 0.26, 0.82 + (k % 2) * 0.08, 0.85 + R() * 0.2); break; }
        case 'sau-faw': { // Qaryat al-Faw: the bare plan of a caravan city on the sand
          for (let i = 0; i < 5; i++) for (let j = 0; j < 4; j++) { if (R() < 0.2) continue; const dx = -0.6 + i * 0.3, dz = -0.45 + j * 0.3, h = 0.05 + R() * 0.12; for (const [a, b, w, d] of [[0, -0.11, 0.24, 0.03], [0, 0.11, 0.24, 0.03], [-0.11, 0, 0.03, 0.22], [0.11, 0, 0.03, 0.22]]) if (R() < 0.85) box(dx + a, 0, dz + b, w, h * (0.6 + R() * 0.5), d, R() < 0.5 ? '#c9a878' : '#b8946a'); }
          for (let k = 0; k < 4; k++) p('cone8', -0.8 + k * 0.5, 0, -0.85, 0.1 + R() * 0.06, 0.12, 0.1, '#b8946a'); p('cyl', 0.85, 0, 0.3, 0.09, 0.05, 0.09, '#a88a62'); p('cyl', 0.85, 0.045, 0.3, 0.06, 0.01, 0.06, '#16343a'); camel(0.95, 0.55, 1.8, null); camel(-0.4, 0.72, 0.1); camel(-0.15, 0.76, 0.1, '#2f6a6e'); break; }
        case 'sau-dunes': { // the Empty Quarter: long crescents of red sand, and one small caravan for scale
          for (let k = 0; k < 7; k++) { const a = -1.1 + k * 0.36, b = ((k * 7) % 5 - 2) * 0.3, L = 0.6 + R() * 0.35, h = 0.2 + R() * 0.2; for (let j = 0; j < 7; j++) { const t = (j / 6 - 0.5) * 2; p('ball', a + t * L, -0.06, b - t * t * 0.3, 0.22, h * (1 - t * t * 0.7), 0.17, j % 2 ? '#d98f56' : '#cf8349', 0.2 + t * 0.4); } }
          for (let k = 0; k < 6; k++) camel(-0.55 + k * 0.2, 1.05 + Math.sin(k) * 0.03, 0.05, k % 2 ? '#8c3a2a' : '#2f6a6e'); break; }
        case 'sau-market': { // the date market: awnings, baskets and buyers
          for (let i = 0; i < 6; i++) { const dx = -0.5 + (i % 3) * 0.5, dz = i < 3 ? -0.25 : 0.25; for (const a of [-1, 1]) for (const b of [-1, 1]) p('cyl6', dx + a * 0.16, 0, dz + b * 0.11, 0.009, 0.2, 0.009, '#6e4d2e'); p('box', dx, 0.2, dz, 0.4, 0.012, 0.3, ['#b8452f', '#e9dfc8', '#2f6a6e'][i % 3], 0, 0.12); for (let k = 0; k < 4; k++) { p('cyl6', dx - 0.12 + k * 0.08, 0, dz, 0.035, 0.045, 0.035, '#b08a50'); p('dome', dx - 0.12 + k * 0.08, 0.045, dz, 0.032, 0.025, 0.032, '#5a2a18'); } } for (let k = 0; k < 10; k++) person((R() - 0.5) * 1.3, (R() - 0.5) * 0.24, ['#efe8da', '#2f4a6a', '#8c3a2a', '#efe8da'][k % 4]); camel(0.85, 0.35, 1.2); break; }
      }
    };
  }

  // ---------- moments from history, for the full game: all before 1900 ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'nabonidus', n: 'A King Comes to Stay', y: 'c. 552 BC', art: 'har', at: ['Tayma', 'AlUla', 'Tabuk'], t: 'Nabonidus, king of Babylon, has left his capital to his son and crossed the desert to {p}. He brings an army, and he plans to build.',
      o: [{ t: 'Open the gates', d: 'His builders pay in silver, and a market grows around the palace.', fx: { F: -2, mk: 1, G: 1 } },
        { t: 'Study with his scribes', d: 'They know the stars, and how to write everything down.', fx: { F: -1, rp: 4 } },
        { t: 'Hold the wells', d: 'Keep him out. It will cost you soldiers.', fx: { a: -1, G: 1 } }] },
    { id: 'incense', n: 'Sixty-five Halts', y: '1st century', good: 1, art: 'tra', at: ['Najran', 'AlUla', 'Bisha', 'Tayma'], t: 'Frankincense goes north by camel, sixty-five halts from Timna in Yemen to Gaza. The Roman writer Pliny says every halt has its hand out. {p} is one of them.',
      o: [{ t: 'Charge for water', d: 'A little from every camel.', fx: { G: 3 } },
        { t: 'Build a rest house', d: 'Stone walls, shade and a trough. The caravans will choose your road.', fx: { M: -2, mk: 1, G: 1 } },
        { t: 'Ride as guards', d: 'Feed the riders, and they stay in your service.', fx: { F: -1, a: 1 } }] },
    { id: 'queen', n: 'The Queen Comes Home', y: 'c. 675 BC', good: 1, art: 'tra', at: ['Sakaka', 'Al Qurayyat', 'Arar'], t: 'Tabua was carried off to Nineveh as a child and raised at the Assyrian court. Now a new king sends her back to rule the desert Arabs from an oasis near {p}.',
      o: [{ t: 'Send camels in thanks', d: 'Assyria is pleased, and its merchants follow.', fx: { F: -2, G: 4 } },
        { t: 'Ask what she learned', d: 'She knows how an empire keeps its accounts.', fx: { rp: 3 } },
        { t: 'Raise her banner', d: 'The tribes ride in.', fx: { G: -1, a: 2 } }] },
    { id: 'gallus', n: 'The Legions Lose Their Way', y: 'c. 25 BC', art: 'ban', at: ['Najran', 'Bisha', 'Sharurah'], t: 'Ten thousand Roman soldiers are marching south for the incense lands. Their guide has led them the long way, and they reach {p} sick and thirsty.',
      o: [{ t: 'Fight at the walls', d: 'They are weak, but they are still a legion.', fx: { odds: [0.6, { G: 3 }, { a: -2 }] }, ok: 'They break camp in the night and leave their baggage behind.', bad: 'Even a tired legion can take a gate.' },
        { t: 'Fill in the wells', d: 'Let the desert do it. Your own fields will suffer.', fx: { F: -3 } },
        { t: 'Sell them water', d: 'Gold now, and grumbling later.', fx: { G: 2, un: 2 } }] },
    { id: 'zubaydah', n: 'Zubaydah’s Road', y: 'c. 800', good: 1, art: 'tra', at: ['Rafha', 'Hail', 'Buraydah', 'Al Mahd'], t: 'Zubaydah has seen travellers die of thirst between Kufa and Makkah. She is paying for pools, wells and way stations along the whole road, and it runs past {p}.',
      o: [{ t: 'Dig beside her engineers', d: 'Stone and hard work, and your people learn how it is done.', fx: { M: -2, rp: 3, F: 1 } },
        { t: 'Open a market at the pool', d: 'A thousand thirsty camels stop here every year.', fx: { M: -2, mk: 1 } },
        { t: 'Feed the workers', d: 'The caliph’s household pays promptly.', fx: { F: -2, G: 3 } }] },
    { id: 'gold', n: 'The Old Gold Pits', y: 'c. 750', good: 1, art: 'har', at: ['Al Mahd', 'Al Dawadimi', 'Taif'], t: 'Near {p} the hills are full of pits that miners left more than a thousand years ago. New mints need gold, and people are coming back to dig.',
      o: [{ t: 'Reopen the pits', d: 'Timber and tools first, then gold.', fx: { M: -2, G: 4 } },
        { t: 'Wash the old spoil heaps', d: 'Slow, but it costs nothing.', fx: { G: 2 } },
        { t: 'Lease it to a tribe', d: 'They dig, you share, and they owe you riders.', fx: { G: 1, a: 1 } }] },
    { id: 'lava', n: 'The Plain Catches Fire', y: '1256', art: 'dis', at: ['Al Mahd', 'Yanbu', 'AlUla'], t: 'The ground splits near {p}. Fire stands in a line across the lava fields, and for weeks people can travel at night by its light.',
      o: [{ t: 'Move the flocks', d: 'Leave the pasture to the lava.', fx: { F: -2 } },
        { t: 'Watch, and write it down', d: 'Someone should measure this. The neighbours are frightened.', fx: { rp: 3, un: 1, sp: 1 } },
        { t: 'Cut a ditch', d: 'It might turn the flow.', fx: { M: -1, odds: [0.5, {}, { wreck: 1 }] }, ok: 'The flow slows, cools and stops short of the houses.', bad: 'It fills the ditch and keeps coming.' }] },
    { id: 'coffee', n: 'The Coffee Fleet', y: 'c. 1700', good: 1, art: 'tra', at: ['Jeddah', 'Jazan', 'Al Qunfudhah', 'Yanbu'], t: 'Cairo and Istanbul can’t get enough coffee. Small boats bring it up the Red Sea from Yemen, and it changes ships at {p}.',
      o: [{ t: 'Tax every sack', d: 'The customs house has never been busier.', fx: { G: 3 } },
        { t: 'Build warehouses', d: 'Coral stone and carved wood along the waterfront.', fx: { M: -2, mk: 1, G: 1 } },
        { t: 'Plant your own', d: 'It grows well on the terraces in the hills.', fx: { G: -1, F: 3 } }] },
    { id: 'pearls', n: 'The Pearl Season', y: '1800s', good: 1, art: 'har', at: ['Dammam', 'Jubail', 'Al Ahsa'], t: 'Summer, and the pearling boats are leaving {p} for months at sea. The divers go down on a rope and a held breath.',
      o: [{ t: 'Fit out the boats', d: 'You pay before they sail. The sea decides what you get back.', fx: { G: -1, odds: [0.65, { G: 5 }, {}] }, ok: 'One oyster in thousands, and it was enough.', bad: 'A thin year. The boats come home light.' },
        { t: 'Feed the crews', d: 'Dates and rice, for a small sure share.', fx: { F: -2, G: 3 } },
        { t: 'Keep the men ashore', d: 'The date harvest needs hands.', fx: { F: 2 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') VOICES[ID] = {
    adv: ['Whoever holds the wells need not hold the sand between them.', 'A caravan remembers who gave it water. It also remembers who charged for it.', 'The desert is a wall that nobody has to guard.', 'Everyone wants the road. Few people want to look after it.'],
    chron: { win: 'The wells changed hands before breakfast. The camels drank as if nothing had happened.', loss: 'The army came home by the short road, which turned out to be the long one.', quiet: 'The dates ripened, the caravans paid, and nobody argued over a well. It was an unusual year.' },
    dip: { offer: 'Your road ends where ours begins. Let one guard ride both, and let the caravans pay us once each.', threat: 'We have counted your wells. Your scouts have counted ours. One of us should stop counting.', refuse: 'You are welcome to our coffee. Our friendship takes longer to brew.' },
    epi: [['the Well-Digger', 'found water in four places and an argument in all of them'], ['the Generous', 'fed so many guests that the treasurer began to hide the camels'], ['the Star Reader', 'crossed the sands by night and arrived at exactly the right wrong oasis'], ['the Patient', 'waited for rain, and was right in the ninth year']],
    ev: [{ n: 'A caravan from the south', t: 'Two hundred camels and a smell of frankincense. They pay for water and shade.', fx: { G: 2 } },
      { n: 'A flash flood', t: 'Rain falls far away in the mountains, and the dry valley fills in an hour. A patrol is cut off.', fx: { a: -1 } },
      { n: 'The star tables', t: 'A pilot has written down which stars rise over which wells. Copies are made at once.', fx: { rp: 1 } },
      { n: 'The date harvest', t: 'The bunches are cut and lowered on ropes, and the best go to market.', fx: { G: 1 } },
      { n: 'Sails off the reef', t: 'A fleet of dhows picks its way in through the coral, low in the water.', fx: { G: 2 } }],
    msg: { win: 'We reached the well first. They reached it thirsty. There was not much more to it.', loss: 'They knew the ground. We knew the map.', draw: 'A sandstorm took the field from both sides. We are still looking for the field.' },
    tips: ['Hold a whole region for bonus points. The East is the smallest front, and the richest in oil today.', 'High ground defends better. The western mountains and Jabal Shammar are the hardest places to take.', 'The Empty Quarter is large on the map and counts as one territory. Take it if it’s cheap.'],
    treaty: ['The disputed well shall go to the house whose camel drinks longest without looking up.', 'The losing house shall send the first basket of dates each year, and may not send a poem about it.', 'The border shall run where the shadow of the tallest palm falls at noon, and the palm may not be moved.'],
  };
  // the game has already merged its later voices into VOICES by now, so these go straight in
  if (typeof VOICES !== 'undefined') Object.assign(VOICES[ID], {
    tax: ['The camels ate the tax record, and then the bag it was in.', 'We buried the coins for safety. The dune has since moved.', 'A guest arrived, and then his cousins. There is nothing left but the coffee pot.'],
    decree: ['Every traveller shall be given water before being asked a question.', 'The tallest palm in each oasis shall be known as the Governor, and shall be consulted.', 'No camel shall be called slow within its own hearing.'],
    rumour: ['A guide says there is a city under the sand, east of the last well. He also says he can take you there on Thursday.', 'They say a man at the market has a map of every well in the desert. He sold it twice this morning.', 'The old women say it will rain this year. They have said it before, and one year they were right.'],
    end: { win: 'So the roads came under one hand, from the sea to the sands. The wells were cleaned, the tolls were fair, and for a while the caravans sang about it.', loss: 'The banners went back into their chests and the wind smoothed the road. By spring the caravans were paying someone else.' },
  });
})();
