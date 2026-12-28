// Saudi Arabia for Vassalia, part two: how it looks, sounds and plays. A plain script for the game's own page. It runs after
// js/ui.js and js/easy-rules.js and before js/easy.js (docs/MAPS.md). Every table is checked first, so the bot games can run
// this file without a page. Nothing here changes a rule. Where each fact comes from: SOURCES.md.
(() => {
  const ID = 'sau', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  const art = n => `${HERE}art/${n}.webp`;

  // ---------- the quick game: rounds, and the player's head start (tests/saudi/balance.mjs) ----------
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = 5; }

  // ---------- the land: red sandstone in the west and north, deep gold sand inland, green only on the south-western heights ----------
  // landmark: a small mosque beside the three key towns. Vassalia draws the American Capitol for any name it does not know, 'none' included.
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { HEJ: 'arid', NAJ: 'desert', NOR: 'gobi', SOU: 'arid', EAS: 'desert' }, build: 'mud', landmark: 'dome', accent: '#8a3d20', accent2: '#e0a94f', sea: ['#0b3f55', '#127f8c', '#63cdbb'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = {
    Tabuk: 'redrock', 'Al Wajh': 'redrock', AlUla: 'redrock', Tayma: 'redrock', 'Al Qurayyat': 'desert', Sakaka: 'gobi', Arar: 'arid', Rafha: 'desert', Hail: 'loess', Buraydah: 'desert', 'Al Mahd': 'redrock', Taif: 'loess',
    'Al Bahah': 'olive', Abha: 'olive', Bisha: 'arid', Jazan: 'alluvial', Najran: 'redrock', 'Al Kharj': 'desert', 'Al Dawadimi': 'arid', 'Al Ahsa': 'alluvial', 'Rub al Khali': 'gobi', Sharurah: 'gobi', 'Wadi ad-Dawasir': 'arid',
  };
  // the board's own landscapes, recoloured while this map is on it
  if (typeof BIOMES !== 'undefined') {
    const HERE_IT_IS = {
      redrock: { a: '#a34e2c', b: '#bf7044', trees: { scrub: 0.5, palm: 0.25, olive: 0.25 }, dens: 0.09, hills: 0.5, mesa: 0 },   // Hegra, the Hisma and Tabuk: red sandstone
      gobi: { a: '#c97a3c', b: '#e09a55', trees: { scrub: 0.8, palm: 0.2 }, dens: 0.05, hills: 0.6, dunes: 0 },            // the Nafud and the Empty Quarter: red-gold dunes
      desert: { a: '#d39a50', b: '#e6b871', trees: { palm: 0.5, scrub: 0.5 }, dens: 0.05, hills: 0.4, dunes: 0 },           // the sands of Najd and the east: deep gold
      arid: { a: '#bf7f49', b: '#d9a164', trees: { palm: 0.4, olive: 0.35, scrub: 0.25 }, dens: 0.07, hills: 0.35 },
      steppe: { a: '#c79557', b: '#d8ad70', trees: { scrub: 1 }, dens: 0.06, hills: 0.3 },
      loess: { a: '#96664a', b: '#b48a66', trees: { olive: 0.7, conifer: 0.3 }, dens: 0.1, hills: 0.6 },                    // Hail's granite, Taif's escarpment
      olive: { a: '#857a42', b: '#a8924f', trees: { conifer: 0.65, olive: 0.35 }, dens: 0.42, hills: 0.45 },               // the Sarawat heights, under juniper
      alluvial: { a: '#a78a4c', b: '#c4a562', trees: { palm: 0.8, olive: 0.2 }, dens: 0.14, hills: 0.05 },                  // Al Ahsa's oasis, the Jazan plain
    };
    for (const [k, v] of Object.entries(HERE_IT_IS)) { const was = BIOMES[k]; if (was) Object.defineProperty(BIOMES, k, { get: () => typeof MAPD !== 'undefined' && MAPD.id === ID ? v : was, enumerable: true, configurable: true }); }
  }
  // the light: a lower, warmer sun; the neighbours' ground in the same sand; ships that are dhows
  if (typeof THREE !== 'undefined' && THREE.Scene) {
    const add = THREE.Object3D.prototype.add, tint = h => new THREE.Color(h).convertSRGBToLinear(); let SUN = null;
    THREE.Scene.prototype.add = function (o, ...more) {
      if (o && o.isGroup && typeof MAPD !== 'undefined') {
        const sun = this.children.find(c => c.isDirectionalLight && c.intensity > 1), sau = MAPD.id === ID;
        if (sun) { SUN = SUN || { c: sun.color.clone(), i: sun.intensity }; sun.color.copy(sau ? tint('#ffd59a') : SUN.c); sun.intensity = sau ? 2.55 : SUN.i; }
        if (sau) o.add = function (m, ...rest) {
          if (m && m.isMesh && Array.isArray(m.material) && m.userData.p === -1 && m.material[0].map) { m.material[0].color.setRGB(1.04, 0.66, 0.36); m.material[1].color.copy(tint('#7a4a30')); }
          else if (m && m.isMesh && !m.isInstancedMesh && m.geometry.attributes.wave && m.userData.p === undefined && MODELS3D.geo['sau-dhow']) {
            m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox, k = (b.max.x - b.min.x) * 1.15; m.geometry.dispose(); m.geometry = MODELS3D.geo['sau-dhow'].clone().scale(k, k, k).translate(0, -0.05 * k, 0);
            m.material = new THREE.MeshStandardMaterial({ map: MODELS3D.pic['sau-dhow'], roughness: 0.82, envMapIntensity: 1.25 });
          }
          return add.call(this, m, ...rest);
        };
      }
      return add.call(this, o, ...more);
    };
  }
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
    // the eight houses, and fourteen leaders, each shown by the things they are remembered for rather than an invented face. Made by build/models/scenes.py and leaders.py
    const made = 'Modelled for Concord, 2026';
    const homes = [['nabataeans', 'A camel and a goat walk past a tomb cut into a single rock at Hegra.'], ['kinda', 'The caravan city of Qaryat al-Faw at first light: mud houses, palms, and camels coming in to the well.'], ['gerrhaeans', 'Dhows on the Gulf off a sandy shore, with camels and palms.'], ['rashid', 'A mud-brick fort above Hail, below granite mountains.'],
      ['qedar', 'Black tents and a fire under the stars, with camels at rest.'], ['najranites', 'A tall mud tower house among palms at Najran.'], ['taymanites', 'Palms and wooden wheels around the great well at Tayma.'], ['asir', 'Stone tower houses above green terraces in the Asir highlands.']];
    homes.forEach(([n, alt], i) => { ART_REGISTRY[`house:${ID}${i}`] = { status: 'final', credit: made, alt, slots: { scene: slot('house-' + n) }, variants: {} }; });
    const who = { 'nabonidus': 'a king’s stone with the moon, sun and star', 'ghaliyya-al-baqmiyya': 'a curved sword and shield before a town gate', 'samsi': 'a crown on a cushion beside a golden camel', 'imru-al-qays-ibn-amr': 'a crown on a black inscribed stone', 'mavia': 'four spears behind a red shield, and a crown',
      'antarah-ibn-shaddad': 'a sword, a spear and a poem on a scroll', 'hujr-akil-al-murar': 'a bow and one tied sheaf of arrows', 'aelius-gallus': 'a Roman helmet and an empty water skin', 'al-muqaddasi': 'a map of roads and towns', 'zubaydah': 'a stone pool and a silver jug', 'al-hamdani': 'scales weighing gold against silver',
      'hatim-al-tai': 'a cooking pot on the fire and bowls for guests', 'zuhayr-ibn-abi-sulma': 'an olive branch across two swords', 'al-asma-i': 'an open word list, a pen and a small camel' };
    for (const [k, t] of Object.entries(who)) ART_REGISTRY['character:' + k] ??= { status: 'final', credit: made, alt: 'Not a portrait: ' + t + '.', focus: '50% 55%', slots: { avatar: slot('who-' + k) }, variants: {} };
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

  // ---------- the models on the board: sculpted for this map in Blender (build/models), each a small painted glTF file ----------
  // They join the board's own list of copies, so they are drawn, lit, clicked and lifted exactly as the game's models are.
  const MINE = 'palm acacia shrub juniper jebel0 jebel1 jebel2 hill0 hill1 stone camel camel2 camel3 goat oryx person farid elephant harrat dunes rajajil castle house house2 house3 town village farm goldmine derrick beacon ruin tent dhow almaa najran balad turaif faw market terraces haddaj pool salt grove roses'.split(' ');
  const onMap = () => typeof MAPD !== 'undefined' && MAPD.id === ID;
  let here = '', list = null, sm = 1; // the territory being dressed, the board's list of copies, and the size of its scenery
  const drop = (o, afloat) => { if (list) Array.prototype.push.call(list, afloat ? o : adopt(o)); };
  if (typeof MODELS3D !== 'undefined' && MODELS3D.versions && MODELS3D.need && typeof THREE !== 'undefined' && HERE) {
    const M = MODELS3D, versions = M.versions, need = M.need, get = M.get;
    // stand-ins for the board's shapes come in the board's sizes: a tree about this tall, a hill of radius one and height one
    const TALL = { palm: 0.82, acacia: 0.5, shrub: 0.17, juniper: 0.66 }, UNIT = /^(jebel|hill|stone)/;
    const read = async n => {
      const r = await fetch(`${HERE}models/sau-${n}.glb`); if (!r.ok) throw new Error(r.status);
      const buf = await r.arrayBuffer(), dv = new DataView(buf), jl = dv.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), base = 28 + jl, at = i => base + j.bufferViews[i].byteOffset;
      const nv = j.accessors[0].count, sc = j.nodes[0].scale, p16 = new Int16Array(buf, at(0), nv * 4), n8 = new Int8Array(buf, at(1), nv * 4), P = new Float32Array(nv * 3), N = new Float32Array(nv * 3), h = sc[1], u = UNIT.test(n), k = TALL[n] ? TALL[n] / h : u ? 2 : 1, ky = u ? 1 / h : k;
      for (let i = 0; i < nv; i++) for (let c = 0; c < 3; c++) { P[i * 3 + c] = p16[i * 4 + c] / 32767 * sc[c] * (c === 1 ? ky : k); N[i * 3 + c] = n8[i * 4 + c] / 127; }
      const g = new THREE.BufferGeometry(), set = (a, b) => g.setAttribute(a, b); set('position', new THREE.BufferAttribute(P, 3)); set('normal', new THREE.BufferAttribute(N, 3));
      set('uv', new THREE.BufferAttribute(new Uint16Array(buf, at(2), nv * 2), 2, true)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf, at(3), j.accessors[3].count), 1));
      const wave = new Float32Array(nv); if (n === 'palm' || n === 'acacia') for (let i = 0; i < nv; i++) wave[i] = -Math.max(0, P[i * 3 + 1] - 0.12); set('wave', new THREE.BufferAttribute(wave, 1)); // leaves lean in the wind
      g.computeBoundingBox(); g.computeBoundingSphere();
      const t = new THREE.Texture(); t.flipY = false; t.encoding = THREE.sRGBEncoding; t.anisotropy = 4; t.image = await createImageBitmap(new Blob([new Uint8Array(buf, at(4), j.bufferViews[4].byteLength)], { type: 'image/webp' })); t.needsUpdate = true;
      M.geo['sau-' + n] = g; M.size['sau-' + n] = g.boundingBox.max.y; M.pic['sau-' + n] = t;
    };
    let asked = null;
    M.need = id => id !== ID ? need(id) : asked || (asked = Promise.all(MINE.map(n => read(n).catch(() => M.failed.push('sau-' + n)))).then(() => { M.done[ID] = M.ready = true; if (M.onReady) M.onReady(ID); }));
    const south = () => /^(Al Bahah|Abha|Najran|Jazan)$/.test(here), oil = /oil|petro|gas/i;
    const SIZE = { castle: 1.15, house: 0.62, house2: 0.6, house3: 0.5, town: 1.2, village: 1.0, farm: 1.0, goldmine: 0.95, derrick: 0.62, market: 0.62, pool: 0.95, tent: 0.8, beacon: 0.3, camel3: 0.26 };
    const PIECE = { castle: ['castle'], house: () => south() ? ['house3', 'house2'] : ['house', 'house2'], town: ['town'], village: ['village'], farm: ['farm'], stall: ['market'], shrine: ['pool', 'market', 'tent'], sign: ['beacon'], mill: ['beacon'], tractor: ['camel3'],
      mine: () => { const p = P.find(q => q.n === here); return p && oil.test(p.pr) ? ['derrick'] : ['goldmine']; } };
    M.versions = (id, piece) => { if (id !== ID) return versions(id, piece); if (!M.done[ID]) return []; const v = PIECE[piece]; return v ? (typeof v === 'function' ? v() : v).map(n => 'sau-' + n).filter(k => M.geo[k]) : []; };
    M.get = (key, s) => { const n = key.startsWith('sau-') && key.slice(4); return n ? M.geo[key] ? { g: M.geo[key], k: 1.3 * (SIZE[n] || 1) * s } : null : get(key, s); };
    if (onMap()) M.need(ID);
  }

  // ---------- plants and mountains: every tree and peak the board asks for becomes one that belongs here ----------
  const SWAP = { 'tree-palm': 'palm', 'tree-poplar': 'palm', 'tree-olive': 'acacia', 'tree-broad': 'acacia', 'tree-oak': 'acacia', 'tree-conifer': 'juniper', 'tree-cypress': 'juniper', 'tree-scrub': 'shrub' };
  // the same rock in each part of the country: red in the Hejaz, tawny in Najd, grey-brown granite at Hail and Taif, dark in the southern heights
  const ROCKS = { redrock: [1.0, 0.8, 0.72], gobi: [1.08, 0.98, 0.82], desert: [1.18, 1.24, 1.18], arid: [1.12, 1.12, 1.0], loess: [0.96, 1.12, 1.24], steppe: [1.2, 1.36, 1.42], olive: [0.78, 0.94, 0.94], alluvial: [1.15, 1.25, 1.2] };
  const DUNES = { gobi: 1, desert: 0.6, arid: 0.35, redrock: 0.2 }; // how much of the low ground is dune and how much is rock
  const SANDS = { redrock: [0.92, 0.7, 0.62], gobi: [1.04, 0.9, 0.74], desert: [1.12, 1.12, 1.0] };
  const landOf = p => { const q = P[p], own = q && PROV_LAND[ID][q.n]; return own || (q && THEMES[ID].biome[q.r]) || 'desert'; };
  // Nothing hangs over a border. Each piece, or each sight with all its parts, is measured as it really stands: moved in from the edge of its own land, and made smaller only if moving is not enough.
  // The ground is cut back from the border line and rounded at the rim, so EDGE keeps that far inside the line. tests/saudi/footing.mjs checks the result on the board itself.
  const EDGE = 0.72, REACH = {}, RING = Array.from({ length: 8 }, (_, i) => [Math.cos(i * Math.PI / 4) * EDGE, Math.sin(i * Math.PI / 4) * EDGE]);
  const reach = key => { // the outermost points of a model, seen from above
    if (REACH[key]) return REACH[key]; const g = MODELS3D.geo[key]; if (!g) return [];
    const v = g.attributes.position.array, far = Array.from({ length: 24 }, (_, i) => [Math.cos(i * Math.PI / 12), Math.sin(i * Math.PI / 12), -1e9, 0, 0]);
    for (let q = 0; q < v.length; q += 3) for (const f of far) { const d = v[q] * f[0] + v[q + 2] * f[1]; if (d > f[2]) { f[2] = d; f[3] = v[q]; f[4] = v[q + 2]; } }
    return REACH[key] = far.map(f => [f[3], f[4]]);
  };
  const stands = o => { const c = Math.cos(o.ry || 0), n = Math.sin(o.ry || 0), kz = o.sz || o.k; return reach(o.key).map(([x, z]) => [x * o.k * c + z * kz * n, -x * o.k * n + z * kz * c]); };
  const settle = (o, pts) => { // moves o, and says how much smaller it must be
    const off = (x, y) => { const c = Math.floor(x), d = Math.floor(y); return c < 0 || d < 0 || c >= W || d >= H || G[d * W + c] !== o.p + 1; }; let f = 1;
    if (off(o.x, o.z)) { // right outside its land, with no edge near enough to feel: step to the nearest ground of its own first
      let best = 99, bx = o.x, bz = o.z; for (let y = -6; y <= 6; y++) for (let x = -6; x <= 6; x++) { const d = Math.hypot(x, y); if (d < best && !off(o.x + x, o.z + y)) { best = d; bx = o.x + x; bz = o.z + y; } }
      o.x = bx; o.z = bz;
    }
    const x0 = o.x, z0 = o.z;
    for (let t = 0; t < 130; t++) {
      let dx = 0, dz = 0, bad = 0; for (const [a, b] of pts) { const x = o.x + a * f, z = o.z + b * f; for (const [c, d] of RING) if (off(x + c, z + d)) { dx -= c; dz -= d; bad++; } }
      if (!bad) break; const l = Math.hypot(dx, dz);
      if (l > 0.3 && t < 90 && t % 15 < 12) { o.x += dx / l * 0.15; o.z += dz / l * 0.15; } else { f *= 0.88; if (t % 15 === 14 && Math.hypot(o.x - x0, o.z - z0) > 3) { o.x = x0; o.z = z0; } }
    }
    return f;
  };
  const shrink = (o, f) => { if (f < 1) { if (o.sy) o.sy *= f; if (o.sz) o.sz *= f; o.k *= f; } return o; };
  const adopt = o => {
    const g = MODELS3D.geo, k = SWAP[o.key], m = /^mt-(\w+)-(\d)$/.exec(o.key);
    if (k && g['sau-' + k]) { o.key = 'sau-' + k; delete o.tint; }
    else if (m && g['sau-jebel0']) { o.key = m[1] === 'hill' ? Math.abs(Math.sin(o.x * 12.99 + o.z * 78.2)) < (DUNES[landOf(o.p)] || 0) ? 'sau-hill1' : 'sau-hill0' : 'sau-jebel' + m[2]; o.tint = ROCKS[landOf(o.p)] || ROCKS.desert; if (m[1] === 'hill') { o.sy *= 1.25; o.ry = o.key === 'sau-hill1' ? 0.5 + (o.ry % 1) * 0.5 : o.ry; if (o.key === 'sau-hill1') o.tint = SANDS[landOf(o.p)] || [1, 1, 1]; else o.tint = o.tint.map(v => v * 0.82); } }
    const tree = /palm|acacia|juniper|shrub/.test(o.key); // a tree goes by its trunk, and the palms round the two holy cities stay where they are
    if (!o.set && o.key.startsWith('sau-') && !(tree && HOLY.some(h => Math.hypot(o.x - h.x - 0.5, o.z - h.y - 0.5) < 4))) { o.set = 1; const f = settle(o, tree ? [[0, 0]] : stands(o)); if (!tree) shrink(o, f); }
    return o;
  };
  // the board keeps its list of copies to itself; asking it for one tree shows us the list, and from then on each new copy passes through adopt()
  function meetList(api, x, y, z) {
    const own = Array.prototype.push; let seen = null; if (list) delete list.push;
    Array.prototype.push = function (o) { if (o && o.key && o.k && !seen) { seen = [this, o.p]; return this.length; } return own.apply(this, arguments); };
    try { api.tree('palm', x, y, z, 1, 1); } finally { Array.prototype.push = own; }
    if (!seen) return -1;
    if (seen[0] !== list) { list = seen[0]; list.forEach(adopt); }
    list.push = o => own.call(list, adopt(o));
    return seen[1];
  }

  // ---------- small life: the board builds its herds, camps and towers from blocks, so ours step in as each one starts ----------
  let curTile = -1;
  function steadyHand(gb, geo) {
    const B = Object.getPrototypeOf(gb); if (B.sau) return; B.sau = true;
    const add = B.add; let hole = null; // where a model of ours now stands: the rest of that block figure is left out
    B.add = function (g, x, y, z, sx, sy, sz, col, ry = 0, ...rest) {
      if (!onMap() || curTile < 0 || !list) return add.call(this, g, x, y, z, sx, sy, sz, col, ry, ...rest);
      if (hole && hole.gb === this && Math.hypot(x - hole.x, z - hole.z) < hole.r) return;
      hole = null;
      // n: our model, s: the scenery size this figure was drawn at, k: how big ours stands, r: how far the figure reaches, back: how far this first piece sits behind its middle
      const stand = (n, s, k, r, back = 0, a = ry, down = 0) => { const cx = x + Math.cos(ry) * back * s, cz = z - Math.sin(ry) * back * s; drop({ p: curTile, key: 'sau-' + n, x: cx, y: y - down, z: cz, k: k * s, ry: a }, n === 'dhow'); hole = { gb: this, x: cx, z: cz, r: r * s }; }, like = q => Math.abs(sx / sy - q) < 0.02;
      if (g === geo.box && (col === '#c2a070' || col === '#b08c5c')) return stand(col === '#c2a070' ? 'camel' : 'camel2', sz / 0.06, 0.36, 0.2, 0.06);
      if (g === geo.box && (col === '#c79a62' || col === '#b88a55')) return stand('oryx', sz / 0.03, 0.22, 0.12, 0.024);
      if (g === geo.box && (col === '#efe8d6' || col === '#4a3d32') && (like(1.625) || like(1.6))) return stand('goat', sx / 0.13, 0.17, 0.085);
      if (g === geo.ico && col === '#efe8d6' && like(0.08 / 0.055)) return stand('goat', sx / 0.08, 0.17, 0.085, 0, ry, sx * 0.75);
      if (g === geo.box && like(2) && ['#6b4a32', '#2f2a26', '#efe9dc'].includes(col)) return stand('camel3', sx / 0.18, 0.3, 0.16, 0, ry, sx * 0.22);
      if (g === geo.wedge && col === '#3a332d') return stand('tent', sx / 0.34, 0.5, 0.24);
      if (g === geo.box && col === '#d8cfbd') return stand('ruin', sx / 0.7, 0.85, 0.48);
      if (g === geo.taper && Math.abs(sy / sx - 5.4545) < 0.01) return stand('beacon', sx / 0.11, 0.3, 0.16);
      if (g === geo.cone && col === '#4b4a48') return stand('derrick', sx / 0.16, 0.6, 0.85, 0, 0.3);
      if (g === geo.box && col === '#5d4330') return stand('dhow', sx / 0.34, 0.5, 0.22, 0, ry, 0.03);
      if (g === geo.ico && rest[3] === 0.1 && Math.abs(sz / sx - 0.9) < 1e-6) return drop({ p: curTile, key: 'sau-stone', x, y: y - sx * 0.45, z, k: sx * 1.15, sy: sy * 1.6, ry, tint: (ROCKS[landOf(curTile)] || ROCKS.desert).map(v => v * 0.8) }); // boulders
      if (g === geo.ico && (col === '#9a9182' || col === '#b0a796')) return drop({ p: curTile, key: 'sau-stone', x, y: y - 0.05, z, k: Math.max(sx, sz) * 1.3, sy: sy * 1.6, ry, tint: [1, 1.12, 1.2] }); // quarry stone
      if (g === geo.box && col === '#c2a274') { const s = sx / 0.62; hole = { gb: this, x: x + 0.31 * s * Math.sin(ry), z: z + 0.31 * s * Math.cos(ry), r: 0.55 * s }; return drop({ p: curTile, key: 'sau-castle', x: hole.x, y, z: hole.z, k: 0.8 * s, ry }); } // a caravan inn
      return add.call(this, g, x, y, z, sx, sy, sz, col, ry, ...rest);
    };
  }

  // ---------- the sights ----------
  if (typeof SIGHTS !== 'undefined') {
    const AT = {
      Tabuk: ['sau-fort', 'sau-elephant'], 'Al Wajh': ['sau-dhows'], Tayma: ['sau-haddaj', 'sau-grove'], Sakaka: ['sau-rajajil', 'sau-grove'], 'Al Qurayyat': ['sau-salt'], Arar: ['sau-tents'], Rafha: ['sau-pool'],
      Hail: ['sau-fort', 'sau-tents'], Buraydah: ['sau-grove', 'sau-market'], AlUla: ['sau-farid', 'sau-elephant'], Yanbu: ['sau-balad', 'sau-dhows'], 'Al Mahd': ['sau-harrat'], Jeddah: ['sau-balad', 'sau-dhows'], Taif: ['sau-roses'],
      'Al Qunfudhah': ['sau-dhows'], 'Al Bahah': ['sau-almaa'], Abha: ['sau-almaa', 'sau-terraces'], Bisha: ['sau-grove', 'sau-tents'], Jazan: ['sau-terraces', 'sau-dhows'], Najran: ['sau-najran'], Sharurah: ['sau-dunes'],
      Riyadh: ['sau-fort', 'sau-turaif'], 'Al Kharj': ['sau-haddaj'], 'Al Dawadimi': ['sau-string'], 'Wadi ad-Dawasir': ['sau-faw', 'sau-grove'], Dammam: ['sau-derrick'], Jubail: ['sau-dhows'], 'Al Ahsa': ['sau-grove', 'sau-market'],
      'Hafar al-Batin': ['sau-tents'], 'Rub al Khali': ['sau-dunes', 'sau-string'],
    };
    // each sight: how wide a berth it needs, how tall it stands, and its parts as [model, across, deep, size, turn]
    const T = Math.PI * 2, row = (n, x0, z0, dx, dz, ry, ...m) => Array.from({ length: n }, (_, i) => [m[i % m.length], x0 + dx * i, z0 + dz * i, 0.34, ry]);
    const SHOW = {
      'sau-farid': [0.8, 1.2, [['farid', 0, -0.1, 1.75, 0], ['camel', -0.75, 0.86, 0.34, 0.2], ['camel2', -0.38, 0.92, 0.34, 0.1], ['person', -0.98, 0.84, 0.075, 0.4]]],
      'sau-elephant': [0.9, 0.8, [['elephant', 0, 0, 1.35, 0.1]]],
      'sau-haddaj': [0.95, 0.6, [['haddaj', 0, 0, 1.7, 0], ['camel3', 0.98, 0.72, 0.32, 2.6], ['person', 0.72, 0.84, 0.075, 0]]],
      'sau-almaa': [0.95, 1.1, [['almaa', 0, 0, 1.75, 0]]],
      'sau-terraces': [0.95, 0.9, [['terraces', 0, 0, 1.75, 0]]],
      'sau-najran': [0.95, 1.0, [['najran', 0, 0, 1.75, 0]]],
      'sau-dhows': [0.85, 0.8, [['dhow', -0.38, 0.05, 0.88, 0.35], ['dhow', 0.48, 0.42, 0.7, -0.3]], 'sea'],
      'sau-balad': [0.95, 1.0, [['balad', 0, 0, 1.75, 0]]],
      'sau-pool': [1.0, 0.5, [['pool', 0, -0.1, 1.7, 0], ...row(4, -0.7, 0.86, 0.36, 0.02, 0.05, 'camel', 'camel2'), ['person', 0.82, 0.8, 0.075, 0]]],
      'sau-tents': [1.0, 0.45, [['tent', -0.25, -0.35, 1.2, 0.12], ['tent', 0.4, 0.38, 0.95, -0.2], ['camel3', -0.72, 0.42, 0.34, 0.5], ['camel', -0.32, 0.66, 0.34, 2.6], ['camel3', -0.75, 0.84, 0.32, 1.1], ['goat', 0.1, 0.9, 0.16, 0.4], ['goat', 0.26, 0.98, 0.16, 2], ['goat', 0.44, 0.92, 0.16, 5], ['person', -0.1, 0.24, 0.075, 0.3]]],
      'sau-rajajil': [0.8, 0.6, [['rajajil', 0, 0, 1.45, 0]]],
      'sau-salt': [0.95, 0.3, [['salt', 0, 0, 1.6, 0.04], ['camel', 0.7, 0.85, 0.32, 2.9], ['camel2', 0.32, 0.9, 0.32, 3.0]]],
      'sau-harrat': [1.1, 0.6, [['harrat', 0, 0, 2.15, 0]]],
      'sau-turaif': [0.95, 0.9, [['turaif', 0, 0, 1.75, 0]]],
      'sau-fort': [0.8, 0.8, [['castle', 0, 0, 1.4, 0.25]]],
      'sau-faw': [0.95, 0.4, [['faw', 0, 0, 1.25, 0.06], ['camel3', -0.72, 0.5, 0.3, 0.4], ['tent', 0.62, 0.62, 0.6, 0.1]]],
      'sau-dunes': [1.35, 0.5, [['dunes', 0, 0, 2.6, 0.1], ...row(5, -0.8, 1.02, 0.36, 0.04, -0.1, 'camel', 'camel2')]],
      'sau-string': [0.9, 0.4, [...row(7, -0.85, 0.1, 0.28, -0.03, 0.1, 'camel', 'camel2').map(q => [q[0], q[1], q[2], 0.27, q[4]]), ['person', 1.12, -0.12, 0.062, 1.6]]],
      'sau-market': [0.75, 0.4, [['market', 0, 0, 1.2, 0], ['camel3', -0.72, 0.52, 0.3, 0.3], ['person', 0.5, 0.62, 0.07, 0], ['person', 0.62, 0.56, 0.07, 1]]],
      'sau-grove': [0.95, 0.5, [['grove', -0.42, -0.3, 0.8, 0.1], ['grove', 0.44, -0.22, 0.76, 1.7], ['grove', 0.02, 0.42, 0.78, 3.2], ...[[-0.86, 0.2], [-0.72, 0.52], [-0.5, 0.3], [-0.9, -0.2], [0.55, 0.36], [0.82, 0.24], [0.7, 0.62], [0.9, -0.1], [0.05, -0.66], [0.3, -0.72], [-0.2, 0.84], [0.42, 0.86]].map(([a, b], i) => ['palm', a, b, 0.5 + (i % 3) * 0.05, i])]],
      'sau-roses': [0.9, 0.35, [['roses', 0, 0, 1.55, 0]]],
      'sau-derrick': [0.75, 1.2, [['derrick', -0.12, 0, 0.95, 0.2], ['derrick', 0.62, -0.3, 0.7, -0.3]]],
    };
    const at = SIGHTS.at, meta = SIGHTS.meta, build = SIGHTS.build;
    SIGHTS.at = (map, name, biome) => { if (map !== ID) return at(map, name, biome); here = name; const i = P.findIndex(q => q.n === name); if (i === 0) list = null; curTile = list ? i : -1; return AT[name] || null; };
    SIGHTS.meta = k => SHOW[k] ? { r: SHOW[k][0], h: SHOW[k][1], where: SHOW[k][3] } : meta(k);
    const BESIDE = { Yanbu: 'Madinah', Jeddah: 'Makkah' }; // the neighbour whose scenery carries the paving
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => {
      if (api.map !== ID || !SHOW[kind]) return build(kind, api, x, y, z, s, ry, R, seed);
      if (!MODELS3D.done[ID]) return; // the board builds itself again once the models are in
      const was = list; curTile = meetList(api, x, y, z); if (!list || curTile < 0) return; if (was !== list) { const each = list[Symbol.iterator]; list[Symbol.iterator] = function () { curTile = -1; return each.call(this); }; } // read out once, when every tile is dressed
      steadyHand(api.gb, api.geo);
      const h = kind === AT[api.name][0] && HOLY.find(q => q.n === BESIDE[api.name]); const ground = y;
      if (h) { const { gb, geo } = api; [[3.75, 0.02, '#b08a5e'], [3.0, 0.05, '#8a6a48'], [2.8, 0.06, '#cdb288']].forEach(([r, up, col]) => { for (const q of [0, Math.PI / 8]) gb.add(geo.cyl, h.x + 0.5, 0.1, h.y + 0.5, r, ground - 0.1 + up, r, col, q, 0, 0, 0, 0.02, seed); });
        for (let k = 0; k < 18; k++) { const a = k / 18 * T; api.tree('palm', h.x + 0.5 + Math.cos(a) * 3.35, ground, h.y + 0.5 + Math.sin(a) * 3.35, 1.5, seed + k); } }
      const c = Math.cos(ry), n = Math.sin(ry), sea = SHOW[kind][3] === 'sea';
      const parts = s => SHOW[kind][2].map(([m, dx, dz, k, turn]) => ({ p: curTile, key: 'sau-' + m, x: (dx * c + dz * n) * s, y: y - 0.015 * s, z: (-dx * n + dz * c) * s, k: k * s, ry: ry + turn, ...(m === 'dunes' && { tint: [1.0, 0.84, 0.66] }) }));
      if (!sea) { const o = { p: curTile, x, z }; // a building is fitted by itself, so it stays grand, and its visitors then find their own footing
        s *= settle(o, parts(s).slice(0, /grove|tents|string|derrick/.test(kind) ? 99 : 1).flatMap(q => stands(q).map(([a, b]) => [q.x + a, q.z + b]))); x = o.x; z = o.z; }
      for (const q of parts(s)) { q.x += x; q.z += z; drop(q, sea); }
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
