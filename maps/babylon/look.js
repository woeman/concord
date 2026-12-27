// Babylon for Vassalia, part two: how it looks, sounds and plays. A plain script for the game's own page. It runs after
// js/ui.js and js/easy-rules.js and before js/easy.js (docs/MAPS.md). Every table is checked first, so the bot games can run
// this file without a page. Nothing here changes a rule. Where each fact comes from: SOURCES.md. How it is built: NOTES.md.
(() => {
  const ID = 'bab', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  const art = n => `${HERE}art/${n}.webp`;

  // ---------- the quick game: rounds, and the player's head start (tests/iran/balance.mjs) ----------
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 8; EASY_RULES.HEAD[ID] = -2; }

  // ---------- the land: river silt, green where the canals reach it and pale where they stop ----------
  if (typeof BIOMES !== 'undefined') Object.assign(BIOMES, {
    'bab-silt': { a: '#9a8a58', b: '#b7a068', trees: { palm: 0.8, broad: 0.2 }, dens: 0.05, hills: 0 },
    'bab-palms': { a: '#7f8a4c', b: '#a1995c', trees: { palm: 0.95, broad: 0.05 }, dens: 0.2, hills: 0 },
    'bab-dry': { a: '#b89a68', b: '#ccb482', trees: { palm: 0.5, tamarisk: 0.5 }, dens: 0.03, hills: 0 },
  });
  if (typeof PROD_FX !== 'undefined') PROD_FX.push(['fields', /vegetable|sesame|grain/i], ['urban', /covered market|vehicles|power station|clay tablets/i]);
  // there is no stone in this plain, only clay: bricks and copper are worked in town, at a kiln, never cut from a quarry
  if (typeof prodFx === 'function') { const was = prodFx; prodFx = pr => { const s = was(pr); if (/brick|^copper$/i.test(pr) && typeof MAPD !== 'undefined' && MAPD.id === ID) { s.delete('quarry'); s.add('urban'); } return s; }; }
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { CAN: 'bab-silt', INN: 'bab-silt', BRA: 'bab-palms', OLD: 'bab-dry', TIG: 'bab-silt' }, build: 'mud', landmark: 'ziggurat', accent: '#1c55bd', accent2: '#deb45c', sea: ['#0a2a72', '#154f9e', '#2b7fb8'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = { Marad: 'bab-dry', Zubaydiyah: 'bab-silt', Numaniyah: 'bab-silt', Diwaniyah: 'bab-silt', Suwaira: 'bab-palms', 'Dayr Qunna': 'bab-palms' };
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';
  if (typeof MUSIC_SETS !== 'undefined' && MUSIC_SETS.irq) MUSIC_SETS[ID] = { peace: ['irq-2', 'irq-4', 'irq-1', 'irq-5', 'irq-3'] };

  // ---------- line ornament: the palmettes and white daisies of the throne room wall, and the stepped edge of the gate ----------
  if (typeof MOTIFS !== 'undefined') {
    const daisy = (x, y, r, n = 8) => motifRot(x, y, n, () => motifFill(`M${x} ${y - r * 0.32} q${r * 0.3} ${-r * 0.4} 0 ${-r * 0.68} q${-r * 0.3} ${r * 0.28} 0 ${r * 0.68} Z`, 0.9)) + motifCircle(x, y, r * 0.24, 1, true);
    const stepped = 'M0 11 H4 V8 H8 V5 H11 V2.5 H17 V5 H20 V8 H24 V11 H28';
    MOTIFS[ID] = {
      band: [28, motifRules(28) + motifPath(stepped, 1.1) + daisy(14, 8.4, 3) + motifCircle(0, 6, 1.1, 0.8, true) + motifCircle(28, 6, 1.1, 0.8, true)],
      corner: motifPath('M4 60 V4 H60', 1.1, 0.8) + motifPath('M9 60 V46 H15 V38 H21 V30 H27 V24 H34 V18 H42 V12 H60', 1.1) + daisy(18, 18, 9, 12) + daisy(36, 36, 5.4) + daisy(48, 24, 3.6) + daisy(24, 48, 3.6),
      pattern: [40, daisy(20, 20, 7.5, 10) + motifCircle(20, 20, 10.5, 0.7, false, 0.6) + daisy(0, 0, 4) + daisy(40, 0, 4) + daisy(0, 40, 4) + daisy(40, 40, 4)],
      emblem: motifCircle(32, 32, 29, 0.8) + motifRot(32, 32, 24, () => motifFill('M32 4.4 l1.7 3.2 h-3.4 Z', 0.9)) + motifCircle(32, 32, 23, 0.6)
        // the gate: two stepped towers and an arch
        + motifPath('M14 47 V24 H17 V21 H20 V24 H22 V21 H25 V24 H26 V29 H38 V24 H39 V21 H42 V24 H44 V21 H47 V24 H50 V47 Z', 1.5) + motifPath('M27 47 V38 a5 5 0 0 1 10 0 V47', 1.5) + motifPath('M12 47 H52', 1.6)
        + daisy(20, 29.5, 2.8) + daisy(44, 29.5, 2.8) + daisy(20, 38, 2.8) + daisy(44, 38, 2.8) + daisy(32, 15.5, 5, 8),
    };
  }
  if (typeof SKY !== 'undefined') {
    const f = (d, o) => motifFill(d, o), palm = (x, h) => `M${x} 48 Q${x + 2} ${48 - h / 2} ${x + 1} ${48 - h} l.8 0 Q${x + 3} ${48 - h / 2} ${x + 1.6} 48 Z` + [[-9, 3], [-6, -2], [0, -4], [6, -2], [9, 3]].map(([a, b]) => `M${x + 1} ${48 - h} Q${x + 1 + a * 0.6} ${48 - h + b - 3} ${x + 1 + a} ${48 - h + b + 2} Q${x + 1 + a * 0.5} ${48 - h + b - 1} ${x + 1} ${48.6 - h} Z`).join('');
    const teeth = (x0, x1, y, w = 4) => { let d = ''; for (let x = x0; x + w * 0.7 <= x1 + 0.1; x += w) d += `M${x} ${y} v-1.6 h${w * 0.18} v-1.4 h${w * 0.34} v1.4 h${w * 0.18} v1.6 Z`; return d; };
    const zig = (x, w, n, h) => Array.from({ length: n }, (_, i) => `M${x + i * w * 0.5 / (n + 1)} 48 V${48 - h * (i + 1) / n} H${x + w - i * w * 0.5 / (n + 1)} V48 Z`).join('');
    SKY[ID] = f('M0 48 V43 H240 V48 Z', 0.3) + f(zig(28, 56, 6, 36), 0.4) + f('M52 48 V11 H60 V48 Z', 0.2)
      + f('M104 48 V20 H118 V26 H136 V20 H150 V48 H134 V38 a7 7 0 0 0 -14 0 V48 Z' + teeth(104, 118, 20) + teeth(119, 135, 26) + teeth(136, 150, 20), 0.85) + f('M84 48 V32 H104 V48 Z M150 48 V32 H176 V48 Z' + teeth(84, 104, 32) + teeth(150, 176, 32), 0.6)
      + f([12, 22, 184, 196, 206, 226].map((x, i) => palm(x, 15 + (i * 7) % 9)).join(''), 0.65) + f('M176 48 V45 Q208 42.6 240 45 V48 Z', 0.5);
  }

  // ---------- arms ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION) {
    const G = 'url(#hgGold)', D = '#0a1230', irq = HERALD.NATION.irq;
    // the crown of the gate: stepped battlements in blue glaze, with a white daisy between two gold bands
    HERALD.NATION[ID] = { ...irq, bandCol: '#1c55bd',
      crown: () => { const t = x => `M${x} 14 V9 H${x + 3} V4.5 H${x + 9} V9 H${x + 12} V14 Z`; let petals = ''; for (let k = 0; k < 10; k++) petals += `<ellipse cx="50" cy="17.4" rx="1.1" ry="2.3" fill="#fbf7e4" transform="rotate(${k * 36} 50 20.4)"/>`;
        return `<path d="M27 26.6V14H73V26.6Z" fill="#1c55bd" stroke="${D}" stroke-width=".5"/><path d="${t(27) + t(44) + t(61)}" fill="#1c55bd" stroke="${G}" stroke-width="1.1"/><path d="M27 14H73" stroke="${G}" stroke-width="1.5"/>${petals}<circle cx="50" cy="20.4" r="1.7" fill="${G}"/><path d="M25 26.8H75" stroke="${G}" stroke-width="2.4"/>`; },
      jewels: [[50, 99.5, 'hgLapis'], [13.5, 63, 'hgTurq'], [86.5, 63, 'hgTurq']] };
    const H = { Seleucids: ['#5a2f8a', 'gyronny', 'star8'], Sasanians: ['#8e1420', 'pale', 'roundel'], Isinites: ['#c08a1a', 'chevron', ''], Mazyadids: ['#1d6a3a', 'fess', 'lozenge'], Chaldeans: ['#a4501a', 'wavy', ''], 'Banu Junayd': ['#1a6a70', 'quarterly', ''], Larsans: ['#8a2a58', 'orle', 'roundel'] };
    for (const k in H) if (!HERALD.H[k]) HERALD.H[k] = H[k];
  }
  if (typeof EMBLEM !== 'undefined') {
    const E = { Seleucids: 'elephant', Sasanians: 'gateArch', Isinites: 'crown', Mazyadids: 'bridge', Chaldeans: 'river', 'Banu Junayd': 'lamp', Larsans: 'ship',
      'Nebuchadnezzar II': 'gate', Nabopolassar: 'wall', 'Merodach-Baladan': 'river', Zopyrus: 'key', 'Al-Muwaffaq': 'waves', 'Ishbi-Erra': 'fortress', 'Mursili I': 'chariot',
      'House of Egibi': 'slate', 'House of Murashu': 'river', Kubaba: 'cup', 'Enlil-bani': 'garden', Berossus: 'scroll', 'Diogenes of Babylon': 'column', 'Seleucus of Seleucia': 'crescent' };
    for (const k in E) if (!EMBLEM[k]) EMBLEM[k] = E[k];
  }

  // ---------- pictures: scenes built and lit from this map's own models (build/scenes.py) ----------
  if (typeof COVERS !== 'undefined' && HERE) COVERS[ID] = art('cover');
  if (typeof COVER_ALT !== 'undefined') COVER_ALT[ID] = 'The blue glazed gate of Babylon at evening, with its great stepped tower behind and palms along the canal.';
  if (typeof ART_REGISTRY !== 'undefined' && HERE) {
    const slot = n => ({ src: art(n) }), credit = 'Modelled and rendered for Concord, 2026';
    ART_REGISTRY['campaign:' + ID] = { status: 'final', credit, alt: 'The blue gate of Babylon and its stepped tower at dusk, across the water.', focus: '50% 55%',
      perSlot: { victory: { alt: 'The gate stands open in clear morning light, with people walking through.' }, defeat: { alt: 'The city under a brown sky. The canal has shrunk to a few pools.' } },
      slots: { title: slot('title'), victory: slot('victory'), defeat: slot('defeat') }, variants: {} };
    const ev = { dis: ['flood', 'Brown floodwater stands around mud-brick houses and palms.'], ban: ['raiders', 'A walled mud-brick fort at nightfall, with a single fire outside it.'], har: ['harvest', 'Gold and green fields beside a canal lined with date palms.'], tra: ['boats', 'Round reed boats and a sailing boat unload at a brick quay.'],
      wall: ['wall', 'The blue glazed towers of the gate, close up, with lions and bulls in rows.'], gula: ['isin', 'A temple with two dog statues beside its door.'], canal: ['wheel', 'A tall wooden water wheel lifts a river into an aqueduct.'], gates: ['gates', 'An army’s view of the open gate, with palm branches laid on the road.'], moon: ['moon', 'Seleucia’s colonnades beside the Tigris under a full moon.'], logic: ['monastery', 'A small brick monastery among orchards.'], arch: ['arch', 'The great brick arch of Ctesiphon at sunset.'], barrage: ['barrage', 'A long brick barrage with iron gates across a wide river.'], tablets: ['nippur', 'The stepped temple of Nippur above its canal at noon.'] };
    for (const [k, [n, alt]] of Object.entries(ev)) ART_REGISTRY[`event:${ID}-${k}`] = { status: 'final', credit, alt, slots: { image: slot(n) }, variants: {} };
  }
  if (typeof EVART !== 'undefined' && HERE) EVART[ID] = ['boats', 'flood', 'moon', 'harvest', 'wheel'].map(art);
  // if a picture is missing, the game asks for its own small drawing
  if (typeof mapArt === 'function') {
    const was = mapArt, zig = Array.from({ length: 6 }, (_, i) => `<rect x="${132 + i * 7}" y="${74 - i * 8}" width="${84 - i * 14}" height="9" fill="${['#8a5236', '#7c4830', '#8a5236', '#7c4830', '#8a5236', '#1c55bd'][i]}"/>`).join('');
    const tooth = (x, y) => `M${x} ${y}v-2h1.6v-2h2.8v2h1.6v2z`;
    mapArt = (id, sx = '') => id !== ID ? was(id, sx) : `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="${ID + sx}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a4a"/><stop offset=".6" stop-color="#6b4f86"/><stop offset="1" stop-color="#e9a25e"/></linearGradient></defs><rect width="240" height="100" fill="url(#${ID + sx}s)"/><circle cx="96" cy="62" r="9" fill="#ffe0a0"/>${zig}<path d="M34 84V42H54V52H76V42H96V84H74V70a9 9 0 0 0-18 0V84Z" fill="#1c55bd"/><path d="${[34, 41, 48, 76, 83, 90].map(x => tooth(x, 42)).join('') + [55, 62, 69].map(x => tooth(x, 52)).join('')}" fill="#3f78d8"/><path d="M34 46H54M76 46H96M54 56H76" stroke="#deb45c" stroke-width="1.4"/>${[[40, 54], [48, 54], [40, 64], [48, 64], [82, 54], [90, 54], [82, 64], [90, 64]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2" fill="#f5d991"/>`).join('')}<path d="M0 82H240V100H0Z" fill="#5c3a24"/><path d="M0 90Q120 84 240 91V100H0Z" fill="#123a8a"/></svg>`;
  }

  // ---------- the frame of every panel: lapis glaze and baked brick, from Concord's set for Babylon (look/babylon) ----------
  if (typeof document !== 'undefined' && document.head && HERE) {
    const V = { 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron', 'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque',
      'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr', 'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'u-gold': 'w-btn', 'u-rim': 'w-rim' };
    document.head.append(Object.assign(document.createElement('style'), { textContent: `html[data-campaign=${ID}] { --en: #1c55bd; --en2: #0c2b6e; --disp: "Caesar Dressing", "Cinzel", "Times New Roman", serif; --ts: 1;
      --c0: #050915; --c1: #0b1226; --c2: #121c39; --c2b: #17244a; --c3: #1b2c5b; --c4: #243d78; --c5: #365a9c; --k0: 5, 9, 21; --k1: 11, 18, 38;
      --kg: 222, 180, 92; --gold: #deb45c; --gold2: #f5d991; --gold-d: #9a7634; --acc: #6fae5c; --mut: #b6b4bd;
      ${Object.entries(V).map(([k, n]) => `--${k}: url(${HERE}ui/${n}.webp)`).join('; ')} }
      /* the flat atlas and the corner map: the round world lies on clay, with no grey corners */
      html[data-campaign=${ID}] body:not(.three) .mapwrap { background: radial-gradient(120% 90% at 50% 40%, #b98f5b 0%, #96703f 55%, #5d4224 100%) }
      html[data-campaign=${ID}] #map { clip-path: circle(41.3%); box-shadow: none }
      html[data-campaign=${ID}] #mini { clip-path: circle(41.3%) }
      html[data-campaign=${ID}] .minimap { background: radial-gradient(circle, #6e5230 30%, #a57d4b 58%, #7d5c34 100%) }` }));
  }

  // ---------- the models: every one made for this map (build/models), and nothing borrowed from another country ----------
  // name: footprint in the game's scenery units. Pieces of a town use the game's own names; the rest are sights.
  const PIECES = { town: ['town', 1.12], village: ['village', 0.98], farm: ['farm', 1.02], mine: ['kiln', 0.8], house: ['house', 0.46], 'house~2': ['house2', 0.5], castle: ['castle', 1.12], stall: ['stall', 0.34], mill: ['shaduf', 0.62] }; // where another country builds a windmill, this one lifts water with a shaduf
  // name: footprint, height (footprint = 1), and an extra turn so its good side faces the viewer
  const SIGHT = { ishtar: [2.5, 0.44], etemenanki: [2.5, 0.65], gardens: [1.7, 0.75], borsippa: [2.2, 0.59], nippur: [2.5, 0.35], kish: [2.1, 0.37], isin: [2.1, 0.29], ebabbar: [2.2, 0.42], seleucia: [2.5, 0.18], taqkasra: [2.3, 0.47],
    khan: [1.9, 0.29], powerhouse: [1.9, 0.53], grove: [2.1, 0.43], bazaar: [2.0, 0.27], granary: [1.7, 0.31], flock: [1.9, 0.26], paddies: [2.1, 0.28], potters: [1.8, 0.33], mound: [1.9, 0.18], harbour: [2.1, 0.24], monastery: [1.9, 0.29], weir: [2.0, 0.23], noria: [1.9, 0.43], kiln: [1.3, 0.37] };
  const WATER = ['bridge', 'barrage', 'boats'], KEY = n => `${ID}-${n}`;
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need && typeof THREE !== 'undefined') {
    const M = MODELS3D, was = { need: M.need, versions: M.versions, get: M.get }, names = [...new Set([...Object.values(PIECES).map(p => p[0]), ...Object.keys(SIGHT), ...WATER])];
    const AR = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, TOP = { 5120: 127, 5121: 255, 5122: 32767, 5123: 65535 }, NC = { SCALAR: 1, VEC2: 2, VEC3: 3 };
    // one painted mesh to a file, as build/models/kit.py writes it
    async function load(n) {
      const r = await fetch(`${HERE}models/${ID}-${n}.glb`); if (!r.ok) throw new Error(`${n}: ${r.status}`);
      const buf = await r.arrayBuffer(), dv = new DataView(buf), jl = dv.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl;
      const read = i => { const a = j.accessors[i], v = j.bufferViews[a.bufferView], A = AR[a.componentType], c = NC[a.type], z = A.BYTES_PER_ELEMENT, at = bin + (v.byteOffset || 0) + (a.byteOffset || 0), step = (v.byteStride || c * z) / z, src = new A(buf.slice(at, at + ((a.count - 1) * step + c) * z)); if (a.type === 'SCALAR') return src;
        const out = new Float32Array(a.count * c), k = a.normalized ? 1 / TOP[a.componentType] : 1; for (let q = 0; q < a.count; q++) for (let e = 0; e < c; e++) out[q * c + e] = src[q * step + e] * k; return out; };
      const node = j.nodes.find(q => q.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], s = node.scale || [1, 1, 1], t = node.translation || [0, 0, 0], g = new THREE.BufferGeometry(), pos = read(pr.attributes.POSITION);
      for (let i = 0; i < pos.length; i++) pos[i] = pos[i] * s[i % 3] + t[i % 3];
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new THREE.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new THREE.BufferAttribute(read(pr.indices), 1));
      g.computeBoundingBox(); g.computeBoundingSphere();
      const im = j.images[0], v = j.bufferViews[im.bufferView], at = bin + (v.byteOffset || 0), url = URL.createObjectURL(new Blob([buf.slice(at, at + v.byteLength)], { type: im.mimeType })), pic = new Image(); pic.src = url;
      try { await pic.decode(); } finally { URL.revokeObjectURL(url); }
      const tx = new THREE.Texture(pic); tx.flipY = false; tx.encoding = THREE.sRGBEncoding; tx.anisotropy = 8; tx.needsUpdate = true;
      M.geo[KEY(n)] = g; M.size[KEY(n)] = g.boundingBox.max.y; M.pic[KEY(n)] = tx;
    }
    let asked = null;
    M.need = id => id !== ID ? was.need(id) : asked || (asked = Promise.all(names.map(n => load(n).catch(e => { M.failed.push(KEY(n)); console.warn('Babylon model missing', e.message); }))).then(() => { M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
    M.versions = (id, piece) => id !== ID ? was.versions(id, piece) : Object.keys(PIECES).filter(k => k === piece || k.startsWith(piece + '~')).map(k => KEY(PIECES[k][0]));
    const width = Object.fromEntries(Object.values(PIECES).map(([n, w]) => [KEY(n), w]));
    M.get = (key, s) => !(key in width) ? was.get(key, s) : M.geo[key] ? { g: M.geo[key], k: 1.3 * width[key] * s } : null;
  }

  // ---------- the sights: what stands beside each city ----------
  const AT = {
    Babylon: ['ishtar', 'etemenanki', 'gardens', 'kiln'], Borsippa: ['borsippa'], Kish: ['kish'], Kutha: ['granary', 'grove'], 'Jemdet Nasr': ['potters', 'mound'], 'Al-Nil': ['noria', 'grove'], Sippar: ['ebabbar'], Seleucia: ['seleucia'],
    Iskandariyah: ['khan'], Musayyib: ['powerhouse'], Suwaira: ['grove'], Hashimiyah: ['grove', 'noria'], Hindiyah: ['grove', 'noria'], Kifl: ['bazaar'], Dilbat: ['granary'], Marad: ['flock', 'mound'], Numaniyah: ['flock', 'khan'], Diwaniyah: ['paddies', 'paddies'],
    Nippur: ['nippur', 'mound'], Isin: ['isin', 'flock'], 'Abu Salabikh': ['mound'], 'Mashkan-shapir': ['harbour', 'kiln', 'mound'], Zubaydiyah: ['grove', 'granary'], Ctesiphon: ['taqkasra'], 'Dayr Qunna': ['monastery', 'grove'], 'Dayr al-Aqul': ['harbour'], Uskaf: ['weir', 'kiln', 'grove'], Jarjaraya: ['granary', 'noria'], Kut: ['harbour', 'khan'],
  };
  let placed = []; // what this tile's scenery asked for, waiting for the tile itself
  if (typeof SIGHTS !== 'undefined') {
    const was = { at: SIGHTS.at, meta: SIGHTS.meta, build: SIGHTS.build };
    SIGHTS.at = (map, name, biome) => map === ID ? (AT[name] || []).map(KEY) : was.at(map, name, biome);
    SIGHTS.meta = k => { const s = SIGHT[k.slice(4)]; return k.startsWith(ID + '-') && s ? { r: s[0] * 0.56, h: s[0] * s[1] } : was.meta(k); };
    SIGHTS.build = (kind, api, x, y, z, s, ry, R, seed) => { const n = kind.slice(4);
      if (api.map === ID && n === 'grove' && typeof MAPLIGHT !== 'undefined' && MAPLIGHT) { for (let r = 0; r < 6; r++) for (let c = 0; c < 7; c++) { if (R() < 0.1) continue; const a = (c - 3) * 0.27 + (R() - 0.5) * 0.12, b = (r - 2.5) * 0.29 + (R() - 0.5) * 0.12; api.tree('palm', x + (a * Math.cos(ry) + b * Math.sin(ry)) * s, y, z + (b * Math.cos(ry) - a * Math.sin(ry)) * s, s * (0.58 + R() * 0.26), seed + r * 7 + c); } return; } // a planted grove, in rows
      if (api.map === ID && SIGHT[n]) placed.push({ n, x, y, z, k: SIGHT[n][0] * s, ry: ry * 0.8 }); else was.build(kind, api, x, y, z, s, ry, R, seed); };
  }

  // ---------- moments from history, for the full game ----------
  if (typeof CHRONICLE !== 'undefined') CHRONICLE[ID] = [
    { id: 'gula', n: 'The Healer’s Dogs', y: 'c. 2000 BC', good: 1, art: 'har', at: ['Isin', 'Nippur', 'Diwaniyah'], t: 'Pilgrims come to the temple of Gula at Isin, the goddess who heals. Her animal is the dog, and dogs are buried with care beside the temple ramp. The road there runs through {p}.',
      o: [{ t: 'Build rest houses on the road', d: 'The sick can sleep on the way.', fx: { M: -2, calm: 1, mk: 1 } }, { t: 'Copy the healers’ lists', d: 'Plants, signs and cures, written on clay.', fx: { G: -1, rp: 4 } }, { t: 'Sell little clay dogs', d: 'Every pilgrim wants one.', fx: { G: 2 } }] },
    { id: 'canal', n: 'A Canal with a Year Named after It', y: 'c. 1760 BC', good: 1, art: 'har', at: ['Kish', 'Al-Nil', 'Kutha', 'Hashimiyah'], t: 'Kings here name each year after the best thing they did in it. Digging a canal is good enough for a whole year. The one through {p} is full of silt.',
      o: [{ t: 'Dig it out, all the way', d: 'Everyone digs, and everyone gets water.', fx: { M: -2, F: 4 } }, { t: 'Clear the king’s stretch', d: 'His fields come first.', fx: { M: -1, F: 2, un: 1 } }, { t: 'Name the year anyway', d: 'The scribes can be persuaded.', fx: { G: 1 } }] },
    { id: 'tablets', n: 'School Days in Nippur', y: 'c. 1740 BC', good: 1, art: 'tra', at: ['Nippur', 'Abu Salabikh', 'Mashkan-shapir'], t: 'In a small house in Nippur, boys press the same signs into clay again and again until they can write. One day nearly 1,500 broken pieces of their homework will be dug up there. {p} needs scribes.',
      o: [{ t: 'Pay for the school', d: 'Ten years of practice for each good scribe.', fx: { G: -2, rp: 5 } }, { t: 'Hire the ones who are ready', d: 'Contracts, letters and tax lists, done by Friday.', fx: { G: 1, rp: 1 } }, { t: 'Keep your own accounts', d: 'What could go wrong?', fx: { sp: 1, G: 1 } }] },
    { id: 'wall', n: 'The Blue Gate', y: 'c. 575 BC', good: 1, art: 'tra', at: ['Babylon', 'Borsippa', 'Uskaf'], t: 'Nebuchadnezzar wants the northern gate of Babylon faced in blue glazed brick, with rows of bulls and dragons. The kilns of {p} have the orders.',
      o: [{ t: 'Fire every brick', d: 'The city will be talked about for a very long time.', fx: { M: -3, G: 1, calm: 2 } }, { t: 'Teach the glaze to others', d: 'Copper, sand, ash and a hot kiln.', fx: { M: -1, rp: 4 } }, { t: 'Sell plain brick instead', d: 'Walls do not have to be blue.', fx: { G: 2 } }] },
    { id: 'gates', n: 'The City That Did Not Fight', y: '539 BC', art: 'ban', at: ['Babylon', 'Sippar', 'Kutha'], t: 'The army of Cyrus has beaten Babylon’s at Opis, on the Tigris. Sippar has given up without a battle. The army is now in sight of {p}.',
      o: [{ t: 'Open the gate', d: 'The shops stay open and the walls stay up.', fx: { G: -2, calm: 1 } }, { t: 'Hold the wall', d: 'It was built for this.', fx: { a: -2, odds: [0.4, { G: 3, a: 1 }, { wreck: 1 }] }, ok: 'They go round you, and leave their baggage behind.', bad: 'They come in along the river bed.' }, { t: 'Ask for terms, slowly', d: 'Every day of talking is a day to hide the silver.', fx: { G: -1, F: -1 } }] },
    { id: 'moon', n: 'The Moon and the Tide', y: 'c. 150 BC', good: 1, art: 'tra', at: ['Seleucia', 'Ctesiphon', 'Kut'], t: 'Seleucus of Seleucia says the Earth goes round the Sun, and that the Moon pulls the tides. Some people in {p} would like him to stop.',
      o: [{ t: 'Give him a room and a pupil', d: 'If he is wrong, someone will find out.', fx: { G: -1, rp: 4 } }, { t: 'Sell tide tables', d: 'Sailors care less why it works.', fx: { G: 2 } }, { t: 'Ask him to keep quiet', d: 'The Earth goes on turning.', fx: { un: 1 } }] },
    { id: 'arch', n: 'The Widest Arch', y: '200s to 500s', good: 1, art: 'tra', at: ['Ctesiphon', 'Seleucia', 'Dayr Qunna'], t: 'Nobody is sure which king ordered it. At Ctesiphon a hall is to be roofed with one brick arch, 26 metres wide, and no wooden frame to hold it up. They want bricklayers from {p}.',
      o: [{ t: 'Send your best', d: 'They will lean each ring of bricks on the last.', fx: { M: -2, G: 2, calm: 1 } }, { t: 'Send your students', d: 'They will come home knowing how.', fx: { M: -1, rp: 4 } }, { t: 'Stand well back', d: 'You would like to see it stay up first.', fx: { M: 1 } }] },
    { id: 'logic', n: 'Lessons at Dayr Qunna', y: 'c. 900', good: 1, art: 'har', at: ['Dayr Qunna', 'Dayr al-Aqul', 'Jarjaraya'], t: 'Christian and Muslim scholars read Aristotle together. One teacher trained at the monastery school of Dayr Qunna will soon teach Al-Farabi. {p} could host them.',
      o: [{ t: 'Open a translation house', d: 'Greek into Syriac, Syriac into Arabic.', fx: { G: -2, rp: 6 } }, { t: 'Invite them to argue in public', d: 'It draws a crowd, and the crowd buys lunch.', fx: { rp: 2, G: 1 } }, { t: 'Send them on to Baghdad', d: 'They were going anyway.', fx: { calm: 1 } }] },
    { id: 'barrage', n: 'The River Changes Its Mind', y: '1913', art: 'dis', at: ['Hindiyah', 'Musayyib', 'Babylon', 'Hashimiyah'], t: 'The Euphrates has moved west into its other branch, and the one past Babylon is almost dry. A new barrage at Hindiyah, with 36 gates, can share the water again. {p} is asked to help.',
      o: [{ t: 'Send stone and workers', d: 'Water for both branches.', fx: { M: -3, F: 4 } }, { t: 'Dig wells while you wait', d: 'Enough for the gardens.', fx: { M: -1, F: 1 } }, { t: 'Move to the wet side', d: 'Half the town packs up.', fx: { un: 1, G: -1, F: 1 } }] },
  ];

  // ---------- voices ----------
  if (typeof VOICES !== 'undefined') {
    VOICES[ID] = {
      ev: [{ n: 'The New Year walk', t: 'Eleven days of festival. The gods’ statues go out along the street of lions, and everybody sells something to eat.', fx: { G: 1 } }, { n: 'High water', t: 'Snow is melting far to the north, and the canals fill to the lip.', fx: { G: 2 } }, { n: 'A night in the reeds', t: 'A patrol takes a short cut through the reeds. It isn’t one.', fx: { a: -1 } },
        { n: 'Jupiter, again', t: 'The sky watchers have worked out where Jupiter will be next year. They are rather pleased.', fx: { rp: 1 } }, { n: 'Date harvest', t: 'Climbers go up with ropes and come down with half a tree’s worth each.', fx: { G: 1 } }],
      msg: { win: 'They held the bridge. We held the boats. By evening they were asking the price of a boat.', loss: 'The wall was perfect. The gate was open.', draw: 'Both sides dug in along the canal. The canal has since been cleaned, and is much improved.' },
      tips: ['Two rivers cut this land up, and only eleven crossings join it together. Hold a bridge and you hold both ends of it.', 'The land Between the Branches is almost an island. There are five ways in, and all five are bridges.', 'Hold a whole region for bonus points. The Tigris Shore has four bridges to watch, and nothing else.'],
      treaty: ['Water shall be shared by the hour, and the hours shall be measured by whoever owns the better water clock.', 'The disputed bridge shall belong to both houses. Its planks shall be taken up at night, by one man from each.', 'The loser shall make ten thousand bricks, stamped with the winner’s name, spelled correctly.'],
      adv: ['A wall is a promise to whoever is behind it, my king. Do try to be behind it.', 'Clean the canals before you count the soldiers. Soldiers eat.', 'Every king here stamped his name on his bricks. The bricks lasted.', 'Two rivers, eleven crossings. I would start by counting bridges.'],
      chron: { win: 'The city changed hands, and the tablet recording it was still damp when the next caravan arrived.', loss: 'The army came home by water, sitting down, which is the most that can be said.', quiet: 'The canals ran, the dates were sweet, and a scribe was fined for falling asleep on wet clay.' },
      dip: { offer: 'Your canal begins where ours ends. Let us both keep it clean, and let neither of us mention who dug it.', threat: 'We are upstream of you. We say so only as geography.', refuse: 'Your letter was pressed in good clay. We have used it to mend the floor.' },
      epi: [['the Brick Maker', 'stamped a name on nine million bricks and ran out of walls'], ['the Canal Digger', 'moved more earth than any army, and had more to show for it'], ['the Moon Watcher', 'saw every eclipse coming, and one or two of the invasions'], ['the Late', 'finished the tower in time to begin repairing it']],
      tax: ['We counted the sheep twice and got two answers. We send the smaller.', 'The barley was weighed, taxed, and then eaten by the mice in that order. It was very lawful.', 'The tablet with our debt on it has been dropped. We are as sorry as anyone.'],
      decree: ['Whoever leaves a sluice open at night shall explain it in the morning to everyone downstream.', 'All dogs near the temple of Gula shall be greeted politely.', 'No more than one astronomer may say “I told you so” after each eclipse.'],
      rumour: ['They say there was a garden here that climbed like a hill. Everyone’s cousin has seen it. Nobody has seen it.', 'A boatman says his boat is round so that it can never be going the wrong way.', 'The lions on the wall are said to move at night. It is the lamp.'],
      end: { win: 'So one hand held both rivers. The canals were cleaned, the planks went back on the bridges, and in the evening the blue gate stood open with the light going through it.', loss: 'The gate went to someone else, and then the bricks did. The rivers kept coming, and before long somebody was digging a canal.' },
    };
  }

  // ---------- the living board: canals, strip fields and date palms, bridges at the crossings, and the clay tablet round it all ----------
  // The game builds its board as usual. As each finished piece is added to the scene, this adds to it. The canals are found
  // last, once everything else has its place, so they bend round the houses instead of running under them.
  if (typeof THREE !== 'undefined' && typeof P !== 'undefined' && typeof G !== 'undefined' && typeof MODELS3D !== 'undefined') {
    const T = THREE, DISC = { x: 78.5, z: 78.5, land: 57, sea: 64 }; // cells: the round land, then the ring of water (build/places.json)
    // each crossing's two banks, in cells (build/grid.py); b marks the barrage at Hindiyah, m a crossing by boat bridge or masonry alike
    const CROSS = [[34.5, 66.5, 37.5, 67.5, 'barrage'], [34.5, 86.5, 37.5, 85.5], [39.5, 105.5, 42.5, 105.5], [48.5, 87.5, 45.5, 88.5], [64.5, 97.5, 67.5, 96.5], [68.5, 107.5, 71.5, 106.5], [78.5, 126.5, 81.5, 126.5], [52.5, 40.5, 55.5, 39.5], [76.5, 57.5, 78.5, 54.5], [99.5, 73.5, 100.5, 70.5], [122.5, 83.5, 121.5, 80.5, 'barrage']];
    // the great canals of the plain, through the cities they fed: the Shatt al-Nil, the Royal Canal and the Nahrawan
    const GREAT = [['Babylon', 'Kish', 'Al-Nil', 'Abu Salabikh', 'Nippur', 'Isin'], ['Sippar', 'Seleucia'], ['Kutha', 'Jemdet Nasr'], ['Ctesiphon', 'Dayr Qunna', 'Uskaf', 'Jarjaraya']];
    const here = () => typeof MAPD !== 'undefined' && MAPD.id === ID, lin = h => new T.Color(h).convertSRGBToLinear();
    const noise = seed => { let a = seed >>> 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
    let tiles = [], ground = null, palmMat = null, tablet = null;

    // the ground picture, taken at twice the game's size so that fields and furrows stay sharp
    const Canvas = T.CanvasTexture;
    T.CanvasTexture = function (cv, ...rest) {
      const R = here() && cv && cv.width ? cv.width / W : 0;
      if (!R || R !== Math.floor(R) || cv.height !== H * R || R > 32) return new Canvas(cv, ...rest);
      const big = document.createElement('canvas'), k = Math.min(2, 4096 / cv.width); big.width = cv.width * k | 0; big.height = cv.height * k | 0;
      big.getContext('2d').drawImage(cv, 0, 0, big.width, big.height);
      const tex = new Canvas(big, ...rest); ground = { from: cv, big, tex }; return tex;
    };
    T.CanvasTexture.prototype = Canvas.prototype;

    const add = T.Object3D.prototype.add;
    T.Group.prototype.add = function (...o) {
      const m = o[0];
      if (o.length === 1 && m && m.isLine && m.material.isLineDashedMaterial && here()) return this; // the game draws a dashed arc over each crossing; here there are real bridges
      if (o.length === 1 && m && m.isMesh && here()) {
        try {
          if (m.userData.p >= 0 && Array.isArray(m.material) && !m.isInstancedMesh) { if (m.userData.p === 0) tiles = []; tile(m); }
          else if (m.isInstancedMesh && m.userData.key === 'tree-palm') palmMat = m;
          else if (m.isInstancedMesh && String(m.userData.key).startsWith(ID + '-')) m.material.color.setRGB(1.22, 1.2, 1.16);
          else if (m.material && m.material.uniforms && m.material.uniforms.uDist && tiles.length === P.length) { still(m.material.uniforms.uDist.value); finish(this); }
        } catch (e) { console.warn('Babylon land', e); }
      }
      return add.apply(this, o);
    };
    const model = n => MODELS3D.geo[KEY(n)] && new T.Mesh(MODELS3D.geo[KEY(n)], new T.MeshStandardMaterial({ map: MODELS3D.pic[KEY(n)], roughness: 0.84, metalness: 0, envMapIntensity: 1.25, color: new T.Color(1.22, 1.2, 1.16) }));
    function stand(n, parent, p, x, y, z, k, ry, sy) { const m = model(n); if (!m) return null; m.position.set(x, y, z); m.scale.set(k, sy || k, k); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; m.userData.p = p; add.call(parent, m); return m; }
    function tile(mesh) {
      const i = mesh.userData.p, deco = mesh.children.find(c => c.userData.p === i && c.isMesh), top = (mesh.geometry.computeBoundingBox(), mesh.geometry.boundingBox.max.y), sights = placed; placed = [];
      tiles[i] = { mesh, deco, top, sights }; if (!deco) return;
      // the game strews boulders, stone ruins, barns and stock sheds about, cut from plain blocks. None belong on this plain of clay,
      // and beside the made models they look rough, so they are left out: the villages, farms, groves and canals stay
      const c = deco.geometry.attributes; for (const k in c) deco.geometry.setAttribute(k, new T.Float32BufferAttribute(new Float32Array(3 * c[k].itemSize), c[k].itemSize)); deco.geometry.setIndex(null); deco.geometry.computeBoundingBox(); deco.geometry.computeBoundingSphere();
      for (const s of sights) stand(s.n, deco, i, s.x, top - 0.01, s.z, s.k, s.ry);
    }

    // ---- finding the canals: the cheapest way over the plain from a river bank to each city and each dry corner ----
    const SUB = 3;
    function survey() {
      const w = W * SUB, h = H * SUB, n = w * h, cost = new Float32Array(n), size = P.map(() => 0); for (let k = 0; k < W * H; k++) if (G[k] > 0) size[G[k] - 1]++;
      const mean = size.reduce((a, b) => a + b) / P.length, ms = Math.max(1.1, Math.min(3, Math.sqrt(mean) * 0.27)), ring = P.map((p, i) => Math.max(1.6, ms * 0.95 * Math.max(0.62, Math.min(1, Math.sqrt(size[i] / mean) * 1.1))));
      const river = new Uint8Array(n);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const v = G[(y / SUB | 0) * W + (x / SUB | 0)], k = y * w + x; if (v > 0) { let edge = 0; for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) if (G[((y + a) / SUB | 0) * W + ((x + b) / SUB | 0)] !== v) edge = 1; cost[k] = 1 + edge * 0.8; } else { cost[k] = 1e9; if (v === 0 && Math.hypot((x + 0.5) / SUB - DISC.x, (y + 0.5) / SUB - DISC.z) < DISC.land - 1.5) river[k] = 1; } }
      const mark = (px, pz, r, c) => { const x0 = Math.max(0, Math.floor((px - r) * SUB)), x1 = Math.min(w - 1, Math.ceil((px + r) * SUB)), y0 = Math.max(0, Math.floor((pz - r) * SUB)), y1 = Math.min(h - 1, Math.ceil((pz + r) * SUB)); for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) if (Math.hypot((x + 0.5) / SUB - px, (y + 0.5) / SUB - pz) <= r) cost[y * w + x] += c; };
      P.forEach((p, i) => mark(p.lx + 0.5, p.ly + 0.5, ring[i] * 1.08, 60));
      for (const t of tiles) {
        for (const s of t.sights) mark(s.x, s.z, s.k * 0.56 + 0.3, 40);
        if (t.deco && t.deco.geometry.attributes.position) { const a = t.deco.geometry.attributes.position.array; for (let q = 0; q < a.length; q += 9) if (a[q + 1] > t.top + 0.04) mark(a[q], a[q + 2], 0.42, 0.6); }
      }
      return { w, h, n, cost, river, ring };
    }
    function pieces(parent, sv, mark) { // the game's own towns, farms and trees are drawn as copies of one shape: read where each stands
      const m4 = new T.Matrix4(), v = new T.Vector3(), q = new T.Quaternion(), s = new T.Vector3();
      for (const m of parent.children) if (m.isInstancedMesh && m.userData.key) { const tree = m.userData.key.startsWith('tree-'); for (let j = 0; j < m.count; j++) { m.getMatrixAt(j, m4); m4.decompose(v, q, s); mark(v.x, v.z, tree ? 0.4 : s.x * 0.55 + 0.35, tree ? 3 : 40); } }
    }
    // a lamp at the door of every house and a few in every town, lit as the sun goes down
    function hearths(root) {
      if (typeof MAPLIGHT === 'undefined' || !MAPLIGHT) return; const R = noise(1207), m4 = new T.Matrix4(), v = new T.Vector3(), q = new T.Quaternion(), s = new T.Vector3(), list = [];
      for (const m of root.children) if (m.isInstancedMesh && String(m.userData.key).startsWith(ID + '-')) { const n = /town|castle|village/.test(m.userData.key) ? 4 : 1; for (let j = 0; j < m.count; j++) { m.getMatrixAt(j, m4); m4.decompose(v, q, s); for (let i = 0; i < n; i++) { const a = R() * 6.28, r = s.x * (n > 1 ? 0.12 + R() * 0.32 : 0.30); list.push([v.x + Math.cos(a) * r, v.y + s.x * 0.10, v.z + Math.sin(a) * r, 0.30 + R() * 0.22]); } } }
      if (list.length) add.call(root, MAPLIGHT.lamps(list));
    }
    // the shortest ways out from every start at once
    function spread(sv, starts, stop) {
      const { w, n, cost } = sv, dist = new Float64Array(n).fill(1e9), from = new Int32Array(n).fill(-1), heap = [], up = (k, d) => { let i = heap.length; heap.push([d, k]); while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } };
      const pop = () => { const a = heap[0], b = heap.pop(); if (heap.length) { heap[0] = b; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= heap.length) break; if (c + 1 < heap.length && heap[c + 1][0] < heap[c][0]) c++; if (heap[i][0] <= heap[c][0]) break; [heap[c], heap[i]] = [heap[i], heap[c]]; i = c; } } return a; };
      for (const k of starts) { dist[k] = 0; up(k, 0); }
      while (heap.length) { const [d, k] = pop(); if (d > dist[k]) continue; if (k === stop) break; for (const [o, l] of [[-1, 1], [1, 1], [-w, 1], [w, 1], [-w - 1, 1.414], [-w + 1, 1.414], [w - 1, 1.414], [w + 1, 1.414]]) { const q = k + o; if (q < 0 || q >= n || cost[q] > 1e8) continue; const e = d + l * cost[q]; if (e < dist[q]) { dist[q] = e; from[q] = k; up(q, e); } } }
      return { dist, from };
    }
    const smooth = (pts, times) => { for (let t = 0; t < times; t++) { const o = [pts[0]]; for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]]; o.push([a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]); } o.push(pts[pts.length - 1]); pts = o; } return pts; };
    function canals(sv) {
      const { w, h, n, cost, river, ring } = sv, wet = new Uint8Array(n), out = [], at = (x, z) => Math.floor(z * SUB) * w + Math.floor(x * SUB), xy = k => [((k % w) + 0.5) / SUB, (Math.floor(k / w) + 0.5) / SUB];
      const banks = []; for (let k = w + 1; k < n - w - 1; k++) if (cost[k] < 1e8 && (river[k - 1] || river[k + 1] || river[k - w] || river[k + w])) banks.push(k);
      const gate = (i, tx, tz) => { let best = -1, bd = 1e9; for (let a = 0; a < 40; a++) { const x = P[i].lx + 0.5 + Math.cos(a * 0.157) * ring[i] * 1.22, z = P[i].ly + 0.5 + Math.sin(a * 0.157) * ring[i] * 1.22, k = at(x, z); if (cost[k] > 1e8) continue; const d = Math.hypot(x - tx, z - tz) + cost[k] * 0.4; if (d < bd) { bd = d; best = k; } } return best; };
      const trail = (from, end) => { const run = []; let k = end; while (k >= 0) { run.push(k); if (run.length > 1 && wet[k]) break; k = from[k]; } return run; }, flood = q => { wet[q] = 1; cost[q] = Math.min(cost[q], 0.3); };
      const lay = (from, end, wide) => { // follow a way back to where it started, stopping at water already flowing
        const run = trail(from, end); if (run.length < 5) return; run.forEach(flood);
        return course(run, wide); };
      const course = (run, wide) => {
        const last = run[run.length - 1]; let pts = run.filter((q, i) => i % 3 === 0 || i === run.length - 1).map(xy);
        // the mouth reaches into the river
        const side = [-1, 1, -w, w].find(o => river[last + o]); if (side) { const [x, z] = xy(last), dx = side === 1 ? 1 : side === -1 ? -1 : 0, dz = side === w ? 1 : side === -w ? -1 : 0; pts.push([x + dx * 0.5, z + dz * 0.5]); }
        out.push({ pts: smooth(pts, 2), wide }); };
      const N = Object.fromEntries(P.map((p, i) => [p.n, i]));
      for (const line of GREAT) { let start = null, whole = null; line.forEach((name, j) => { const i = N[name], nx = P[N[line[Math.min(j + 1, line.length - 1)]]], end = gate(i, j ? P[N[line[j - 1]]].lx : nx.lx, j ? P[N[line[j - 1]]].ly : nx.ly); if (end < 0) return; const s = spread(sv, start === null ? banks : [start], end); if (s.dist[end] > 1e8) return; const run = trail(s.from, end); if (run.length < 5) return; run.forEach(flood); if (whole && run[run.length - 1] === whole[0]) whole = run.concat(whole.slice(1)); else { if (whole) course(whole, 0.3); whole = run; } start = end; }); if (whole) course(whole, 0.3); }
      const all = banks.slice(); for (let k = 0; k < n; k++) if (wet[k]) all.push(k);
      const net = spread(sv, all, -1);
      P.forEach((p, i) => { let best = -1, bd = 1e9; for (let a = 0; a < 40; a++) { const k = at(p.lx + 0.5 + Math.cos(a * 0.157) * ring[i] * 1.22, p.ly + 0.5 + Math.sin(a * 0.157) * ring[i] * 1.22); if (cost[k] < 1e8 && net.dist[k] < bd) { bd = net.dist[k]; best = k; } } if (best >= 0) lay(net.from, best, 0.2); });
      // then side channels out to the driest corners
      for (let t = 0; t < 46; t++) {
        const far = new Float32Array(W * H).fill(-1), q = []; for (let k = 0; k < n; k++) if (wet[k] || river[k]) { const c = Math.floor(Math.floor(k / w) / SUB) * W + Math.floor((k % w) / SUB); if (far[c] < 0) { far[c] = 0; q.push(c); } }
        for (let e = 0; e < q.length; e++) { const c = q[e]; for (const o of [c - 1, c + 1, c - W, c + W]) if (o >= 0 && o < W * H && far[o] < 0 && G[o] > 0) { far[o] = far[c] + 1; q.push(o); } }
        let best = -1, bd = 5; for (let c = 0; c < W * H; c++) if (G[c] > 0 && far[c] > bd) { const x = c % W, z = c / W | 0, k = at(x + 0.5, z + 0.5); if (cost[k] < 2.5 && Math.hypot(x - DISC.x, z - DISC.z) < DISC.land - 2.5 && net.dist[k] < 1e8) { bd = far[c]; best = k; } }
        if (best < 0) break; lay(net.from, best, 0.13);
      }
      return { runs: out, wet };
    }

    // ---- drawing them: a bank of dug earth each side with grass on it, and still blue water between ----
    const provAt = (x, z) => { const cx = Math.floor(x), cz = Math.floor(z); return cx >= 0 && cz >= 0 && cx < W && cz < H ? G[cz * W + cx] - 1 : -1; };
    function dig(runs) {
      const bank = P.map(() => ({ p: [], c: [], i: [] })), water = P.map(() => ({ p: [], c: [], i: [], r: [] })), GRASS = lin('#5e6638'), EARTH = lin('#6f6238'), DAMP = lin('#2b3018'), BLUE = lin('#1f6fd0'), DEEP = lin('#0b3a94'); let layer = 0;
      // is this spot in the water of some other canal? (looked up on a coarse grid)
      const near = new Map(), spot = (x, z) => Math.floor(x) * 1000 + Math.floor(z); for (const r of runs) for (const [x, z] of r.pts) { const k = spot(x, z); if (!near.has(k)) near.set(k, []); near.get(k).push([x, z, r]); }
      const inside = (x, z, own) => { for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (const [u, v, r] of near.get(spot(x + a, z + b)) || []) if (r !== own && Math.hypot(u - x, v - z) < r.wide + 0.06) return true; return false; };
      for (const run of runs) {
        const w = run.wide, y = 0.014 + (layer = (layer + 1) % 7) * 0.0012, pts = run.pts; let open = null, len = 0;
        const rows = [[-w - 0.55, 0.0, GRASS, 0], [-w - 0.14, 0.05, EARTH, 0.8], [-w, 0.0, DAMP, 1]], wat = [[-w - 0.02, 0, BLUE], [0, 0, DEEP], [w + 0.02, 0, BLUE]], all = [...rows, ...rows.map(([o, a, c, f]) => [-o, a, c, f]).reverse()];
        const line = pts.map(([x, z], i) => { const [ax, az] = pts[Math.max(0, i - 1)], [bx, bz] = pts[Math.min(pts.length - 1, i + 1)], l = Math.hypot(bx - ax, bz - az) || 1; if (i) len += Math.hypot(x - pts[i - 1][0], z - pts[i - 1][1]); return [x, z, -(bz - az) / l, (bx - ax) / l, provAt(x, z), len]; });
        run.at = line;
        const row = (p, i, joined) => {
          const [x, z, nx, nz] = line[i], top = tiles[p].top + y, B = bank[p], A = water[p], taper = Math.min(1, 0.35 + i / 10), b0 = B.p.length / 3, a0 = A.p.length / 3;
          for (const [o, a, c, f] of all) { const vx = x + nx * o * taper, vz = z + nz * o * taper, sunk = inside(vx, vz, run); B.p.push(vx, top + (sunk ? -0.12 : a * taper - 0.01), vz); B.c.push(c.r, c.g, c.b, f); }
          for (const [o, , c] of wat) { A.p.push(x + nx * o * taper, top, z + nz * o * taper); A.c.push(c.r, c.g, c.b); A.r.push(o / w, line[i][5]); }
          if (joined) { for (const q of [0, 1, 3, 4]) { const a = b0 - 6 + q, b = b0 + q; B.i.push(a, a + 1, b, a + 1, b + 1, b); } for (const q of [0, 1]) { const a = a0 - 3 + q, b = a0 + q; A.i.push(a, a + 1, b, a + 1, b + 1, b); } }
        };
        line.forEach((s, i) => {
          const p = s[4] < 0 ? open : s[4]; if (p === null) return;
          if (open !== null && p !== open) { row(open, i, true); row(p, i - 1, false); row(p, i, true); } else row(p, i, open === p);
          open = p;
        });
      }
      const mesh = (d, mat, p, shade) => { if (!d.i.length) return; const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(d.p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(d.c, d.r ? 3 : 4)); if (d.r) g.setAttribute('run', new T.Float32BufferAttribute(d.r, 2)); g.setIndex(d.i); g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.receiveShadow = true; m.castShadow = shade; m.userData.p = p; add.call(tiles[p].deco || tiles[p].mesh, m); };
      const E = new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.96, side: T.DoubleSide, transparent: true, depthWrite: false }) /* the grass at the outer edge melts into the field */, A = typeof MAPLIGHT !== 'undefined' && MAPLIGHT && MAPLIGHT.stream() || new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.22, metalness: 0.0, envMapIntensity: 0.7, side: T.DoubleSide });
      P.forEach((_, p) => { mesh(bank[p], E, p, false); mesh(water[p], A, p, false); });
    }

    // date palms in rows along the banks: tall ones by the great canals, a few by the small
    function plant(runs, sv) {
      if (!palmMat || typeof LOOK3D === 'undefined') return; const R = noise(4177), per = P.map(() => []), { w, cost } = sv, taken = [];
      const put = (x, z, k) => { const p = provAt(x, z); if (p < 0 || !tiles[p].deco) return; const c = cost[Math.floor(z * SUB) * w + Math.floor(x * SUB)]; if (c > 2.6 || c < 0.35) return; if (taken.some(t => Math.abs(t[0] - x) < 0.5 && Math.abs(t[1] - z) < 0.5)) return; taken.push([x, z]); per[p].push([x, z, k * (0.8 + R() * 0.45), R() * 6.28, R()]); };
      for (const run of runs) { let next = 1; const gap = run.wide > 0.25 ? 0.95 : run.wide > 0.15 ? 1.5 : 2.6; for (const [x, z, nx, nz, , len] of run.at) if (len > next) { next = len + gap * (0.7 + R() * 0.7); for (const q of R() < 0.55 ? [-1, 1] : [R() < 0.5 ? -1 : 1]) { const o = q * (run.wide + 0.46 + R() * 0.35); put(x + nx * o + (R() - 0.5) * 0.3, z + nz * o + (R() - 0.5) * 0.3, 1.25); } } }
      // and groves on the river banks, two and three deep
      for (let z = 1; z < H - 1; z++) for (let x = 1; x < W - 1; x++) if (G[z * W + x] > 0 && Math.hypot(x + 0.5 - DISC.x, z + 0.5 - DISC.z) < DISC.land - 2.5 && [1, -1, W, -W].some(o => G[z * W + x + o] === 0)) for (let t = 0; t < 2; t++) if (R() < 0.62) put(x + R(), z + R(), 1.3);
      // reeds stand in clumps along the wet edge, thick in some reaches and gone in others
      const rush = P.map(() => []); if (typeof MAPLIGHT !== 'undefined' && MAPLIGHT) {
        for (const run of runs) for (const [x, z, nx, nz, p, len] of run.at) for (const q of [-1, 1]) if (p >= 0 && R() < 0.62 * Math.max(0, Math.sin(len * 0.55 + q * 1.7 + x) + 0.35)) { const o = q * (run.wide + 0.02 + R() * 0.13); rush[p].push([x + nx * o, z + nz * o, 0.75 + R() * 0.55, R() * 6.28, R()]); }
      }
      const m4 = new T.Matrix4(), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), v = new T.Vector3(), s = new T.Vector3(), c = new T.Color(), GR = [lin('#5f8a3a'), lin('#456f30'), lin('#769443')];
      per.forEach((list, p) => { if (!list.length) return; const m = new T.InstancedMesh(palmMat.geometry, palmMat.material, list.length); list.forEach(([x, z, k, a, t], j) => { m.setMatrixAt(j, m4.compose(v.set(x, tiles[p].top - 0.02, z), q.setFromAxisAngle(up, a), s.set(k, k * (0.95 + t * 0.35), k))); m.setColorAt(j, c.copy(GR[Math.floor(t * 3)]).multiplyScalar(0.85 + t * 0.3)); }); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.userData.p = p; add.call(tiles[p].deco, m); });
      rush.forEach((list, p) => { if (!list.length || !tiles[p].deco) return; const m = new T.InstancedMesh(MAPLIGHT.plant('reed'), palmMat.material, list.length); list.forEach(([x, z, k, a, t], j) => { m.setMatrixAt(j, m4.compose(v.set(x, tiles[p].top - 0.01, z), q.setFromAxisAngle(up, a), s.set(k, k * (0.9 + t * 0.4), k))); m.setColorAt(j, c.copy(GR[Math.floor(t * 3)]).multiplyScalar(0.8 + t * 0.35)); }); m.receiveShadow = true; m.frustumCulled = false; m.userData.p = p; add.call(tiles[p].deco, m); });
    }

    // the ground: long thin fields lying side on to each canal, as they were laid out here for four thousand years
    function paint(runs) {
      if (!ground) return; const { from, big, tex } = ground, g = big.getContext('2d'), k = big.width / W, R = noise(9091), lit = typeof MAPLIGHT !== 'undefined' && MAPLIGHT;
      g.globalAlpha = 1; g.drawImage(from, 0, 0, big.width, big.height); g.lineCap = g.lineJoin = 'round';
      const trace = (at, w, c) => { g.lineWidth = w * k; g.strokeStyle = c; g.beginPath(); at.forEach(([x, z], i) => i ? g.lineTo(x * k, z * k) : g.moveTo(x * k, z * k)); g.stroke(); };
      // the green reach of the water, soft at its edge
      for (const run of runs) for (const [w, a] of [[8.5, 0.05], [7, 0.07], [5.6, 0.1]]) trace(run.at, w * (0.7 + run.wide), `rgba(104,128,58,${a})`);
      const CROP = ['#6f9440', '#7fa348', '#5f8638', '#c9a548', '#d9b95c', '#b98f3e', '#8a9c4a', '#7a5a38', '#8e6c46', '#a9b65e', '#4f7a3a', '#c8ae6a'];
      for (const run of [...runs].sort((a, b) => a.wide - b.wide)) for (const side of [-1, 1]) {
        let next = 0.6, i = 0; const at = run.at, end = at[at.length - 1][5];
        const find = l => { while (i < at.length - 2 && at[i + 1][5] < l) i++; const a = at[i], b = at[i + 1], t = Math.max(0, Math.min(1, (l - a[5]) / ((b[5] - a[5]) || 1))); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3] + (b[3] - a[3]) * t]; };
        while (next < end - 0.5) {
          const w = 0.34 + R() * 0.36, a = find(next), b = find(next + w - 0.05); next += w; if (R() < (lit ? 0.07 : 0.13) || a[2] * b[2] + a[3] * b[3] < 0.985) continue; // a bend is left as grass
          const o0 = side * (run.wide + 0.34), o1 = side * (run.wide + 0.34 + (run.wide > 0.25 ? 2.6 : run.wide > 0.15 ? 2.1 : 1.6) * (0.65 + R() * 0.55) * (lit ? 1.55 : 1)), Q = [[a, o0], [b, o0], [b, o1], [a, o1]].map(([s, o]) => [(s[0] + s[2] * o) * k, (s[1] + s[3] * o) * k]);
          const c = CROP[Math.floor(R() * CROP.length)]; g.globalAlpha = 0.86; g.fillStyle = c; g.beginPath(); Q.forEach(([x, z], j) => j ? g.lineTo(x, z) : g.moveTo(x, z)); g.closePath(); g.fill();
          g.globalAlpha = 0.5; g.lineWidth = Math.max(1, 0.05 * k); g.strokeStyle = '#5a4a2a'; g.stroke();
          g.globalAlpha = 0.22; g.lineWidth = Math.max(0.8, 0.035 * k); g.strokeStyle = R() < 0.5 ? '#fff0b8' : '#2c3a16'; const n = Math.max(2, Math.round(w / 0.11)); for (let f = 1; f < n; f++) { const u = f / n; g.beginPath(); g.moveTo(Q[0][0] + (Q[1][0] - Q[0][0]) * u, Q[0][1] + (Q[1][1] - Q[0][1]) * u); g.lineTo(Q[3][0] + (Q[2][0] - Q[3][0]) * u, Q[3][1] + (Q[2][1] - Q[3][1]) * u); g.stroke(); }
          g.globalAlpha = 0.6; g.lineWidth = Math.max(1, 0.06 * k); g.strokeStyle = '#3f6fb0'; if (R() < 0.16) { g.beginPath(); g.moveTo(...Q[0]); g.lineTo(...Q[3]); g.stroke(); }
        }
      }
      g.globalAlpha = 1; for (const run of runs) trace(run.at, run.wide * 2 + 0.9, 'rgba(112,130,62,.55)');
      tex.needsUpdate = true;
    }

    // surf belongs on the ring of sea. The rivers run smooth and deep blue: the water shader is told their banks are further off
    function still(tex) {
      const w = tex.image.width, h = tex.image.height, a = tex.image.data, U = T.DataUtils;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const r = Math.hypot((x + 0.5) * W / w - DISC.x, (y + 0.5) * H / h - DISC.z), k = (y * w + x) * 4, t = Math.max(0, Math.min(1, (DISC.land + 1.5 - r) / 3)); if (t) { const d = U.fromHalfFloat(a[k]); a[k] = a[k + 1] = a[k + 2] = U.toHalfFloat(d + (5.4 + d * 0.9 - d) * t); } }
      tex.needsUpdate = true;
    }

    // bridges and barrages stand on the river bed and meet both banks
    function cross() {
      for (const [x0, z0, x1, z1, kind] of CROSS) {
        const n = kind || 'bridge', a = provAt(x0, z0), b = provAt(x1, z1); if (a < 0 || b < 0 || !tiles[a].deco) continue;
        const dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz), ux = dx / l, uz = dz / l; let s = 0, e = l; // the water's own edges along this line
        while (s < l && provAt(x0 + ux * s, z0 + uz * s) >= 0) s += 0.05; while (e > s && provAt(x0 + ux * e, z0 + uz * e) >= 0) e -= 0.05;
        const gap = Math.max(1.4, e - s), k = (gap + 0.5) / (n === 'bridge' ? 0.8 : 0.86), mid = (s + e) / 2, deck = n === 'bridge' ? 0.1123 : 0.129, y0 = -0.25, top = (tiles[a].top + tiles[b].top) / 2 + 0.03;
        stand(n, tiles[a].deco, a, x0 + ux * mid, y0, z0 + uz * mid, k, Math.atan2(-uz, ux), (top - y0) / deck);
      }
      // round reed boats on the ring of water, each group facing its own way
      for (let q = 0; q < 9; q++) { const a = 0.35 + q * 0.698 + (q % 3) * 0.13, r = (DISC.land + DISC.sea) / 2 + 0.2; let near = 0, d = 1e9; P.forEach((p, i) => { const e = Math.hypot(p.lx - DISC.x - Math.cos(a) * r, p.ly - DISC.z - Math.sin(a) * r); if (e < d && tiles[i].deco) { d = e; near = i; } }); stand('boats', tiles[near].deco, near, DISC.x + Math.cos(a) * r, 0.02, DISC.z + Math.sin(a) * r, 4.6, q * 1.3); }
    }

    // ---- the tablet: the round world is cut into clay, as on the Babylonian Map of the World. The wedges are only a pattern: they spell nothing ----
    function clay() {
      const w = 182, h = 206, N = 2048, hN = Math.round(N * h / w), cv = document.createElement('canvas'), bv = document.createElement('canvas'); cv.width = bv.width = N; cv.height = bv.height = hN; const g = cv.getContext('2d'), b = bv.getContext('2d'), k = N / w, R = noise(605);
      const cx = w / 2, cz = h * 0.56; g.fillStyle = '#a58a68'; g.fillRect(0, 0, N, hN); b.fillStyle = '#b4b4b4'; b.fillRect(0, 0, N, hN);
      for (let i = 0; i < 900; i++) { const x = R() * N, y = R() * hN, r = (6 + R() * R() * 90), q = g.createRadialGradient(x, y, 0, x, y, r), c = ['120,78,44', '196,150,100', '150,104,64', '104,66,40'][i % 4]; q.addColorStop(0, `rgba(${c},.13)`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, r * 2, r * 2); }
      for (let i = 0; i < 16000; i++) { const x = R() * N, y = R() * hN, s = R() * 2.2; g.fillStyle = R() < 0.5 ? 'rgba(80,48,26,.22)' : 'rgba(225,184,134,.2)'; g.fillRect(x, y, s, s); if (i % 3 === 0) { b.fillStyle = R() < 0.6 ? 'rgba(90,90,90,.35)' : 'rgba(235,235,235,.3)'; b.fillRect(x, y, s * 1.5, s * 1.5); } }
      const both = (d, dark, deep) => { g.fillStyle = dark; g.fill(d); b.fillStyle = deep; b.fill(d); };
      // one press of the reed: a deep triangular head and a tapering tail
      const wedge = (x, y, s, a) => { const c = Math.cos(a), n = Math.sin(a), at = (u, v) => [(x + (u * c - v * n) * s) * k, (y + (u * n + v * c) * s) * k], d = new Path2D(), e = new Path2D(); [[0, -0.34], [0.42, 0], [1.25, 0.02], [0.4, 0.08], [0, 0.34]].forEach((q, i) => i ? d.lineTo(...at(...q)) : d.moveTo(...at(...q))); d.closePath(); both(d, '#6a4527', '#3c3c3c'); [[0, -0.34], [0.42, 0], [0, 0.02]].forEach((q, i) => i ? e.lineTo(...at(...q)) : e.moveTo(...at(...q))); e.closePath(); g.fillStyle = '#4c2f1a'; g.fill(e); g.strokeStyle = 'rgba(232,192,142,.6)'; g.lineWidth = 0.05 * s * k; g.beginPath(); g.moveTo(...at(0, 0.36)); g.lineTo(...at(0.42, 0.1)); g.lineTo(...at(1.2, 0.05)); g.stroke(); };
      const sign = (x, y, s) => { const n = 2 + Math.floor(R() * 4); for (let i = 0; i < n; i++) { const t = R(); wedge(x + R() * s * 0.9, y + (R() - 0.4) * s * 0.8, s * (0.45 + R() * 0.25), t < 0.55 ? 0 : t < 0.9 ? Math.PI / 2 : 0.75); } };
      const rule = y => { const d = new Path2D(); d.rect(8 * k, y * k, (w - 16) * k, 0.28 * k); both(d, '#7c5433', '#6a6a6a'); };
      const far = (x, y) => Math.hypot(x - cx, y - cz) - DISC.sea;
      for (let y = 9; y < 40; y += 6) { rule(y - 3.2); for (let x = 11; x < w - 14; x += 4.4 + R() * 1.6) if (far(x + 2, y) > 21) sign(x, y, 4.2); }
      // the circles that hold the sea, and beyond it the far regions, drawn as triangles
      for (const r of [DISC.sea + 1.2, DISC.sea + 2.6]) { g.strokeStyle = '#6a4527'; b.strokeStyle = '#505050'; for (const c of [g, b]) { c.lineWidth = 0.45 * k; c.beginPath(); c.arc(cx * k, cz * k, r * k, 0, 7); c.stroke(); } }
      for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 + 0.39, c = Math.cos(a), n = Math.sin(a), r = DISC.sea + 3.4, L = 18, hw = 8.5, q = (u, v) => [(cx + c * u - n * v) * k, (cz + n * u + c * v) * k]; const d = new Path2D(); d.moveTo(...q(r, -hw)); d.lineTo(...q(r + L, 0)); d.lineTo(...q(r, hw)); for (const [cc, col] of [[g, '#6a4527'], [b, '#484848']]) { cc.strokeStyle = col; cc.lineWidth = 0.6 * k; cc.stroke(d); } for (let j = 0; j < 3; j++) sign(cx + c * (r + 3 + j * 3.2) - 1.5, cz + n * (r + 3 + j * 3.2), 3.2); }
      for (const y of [h - 12, h - 6.5]) { rule(y - 3.2); for (let x = 12; x < w - 14; x += 5 + R() * 2) if (far(x + 2, y) > 8) sign(x, y, 3.8); }
      for (let i = 0; i < 26; i++) { let x = R() * N, y = R() * hN, a = R() * 6.3; g.strokeStyle = 'rgba(70,42,22,.55)'; b.strokeStyle = 'rgba(40,40,40,.7)'; for (const c of [g, b]) { c.lineWidth = 0.7 + R() * 1.4; c.beginPath(); c.moveTo(x, y); } for (let j = 0; j < 14; j++) { a += (R() - 0.5) * 0.9; x += Math.cos(a) * 16; y += Math.sin(a) * 16; g.lineTo(x, y); b.lineTo(x, y); } g.stroke(); b.stroke(); }
      // the outline: a pillow of clay with one corner lost
      const s = new T.Shape(), pt = [], rr = 20, corner = (x, y, a0) => { for (let i = 0; i <= 8; i++) { const a = a0 + i / 8 * Math.PI / 2; pt.push([x + Math.cos(a) * rr, y + Math.sin(a) * rr]); } };
      corner(w - rr, h - rr, 0); corner(rr, h - rr, Math.PI / 2); corner(rr, rr, Math.PI); for (const q of [[w - 58, 0], [w - 53, 5], [w - 45, 6.5], [w - 40, 12], [w - 31, 14], [w - 26, 21], [w - 17, 24], [w - 13, 32], [w - 5, 36], [w, 44]]) pt.push(q);
      const bulge = (x, y) => { const u = (x / w - 0.5) * 2, v = (y / h - 0.5) * 2; return [x + u * (1 - v * v) * 5, y + v * (1 - u * u) * 4]; }, fine = []; pt.forEach((q, i) => { const n = pt[(i + 1) % pt.length], m = Math.max(1, Math.round(Math.hypot(n[0] - q[0], n[1] - q[1]) / 6)); for (let j = 0; j < m; j++) fine.push(bulge(q[0] + (n[0] - q[0]) * j / m, q[1] + (n[1] - q[1]) * j / m)); });
      fine.forEach(([x, y], i) => i ? s.lineTo(x - cx, -(y - cz)) : s.moveTo(x - cx, -(y - cz))); const hole = new T.Path(); hole.absarc(0, 0, DISC.sea + 0.6, 0, Math.PI * 2, true); s.holes.push(hole);
      const geo = new T.ExtrudeGeometry(s, { depth: 4, bevelEnabled: true, bevelThickness: 1.1, bevelSize: 1.5, bevelOffset: -1.5, bevelSegments: 4, curveSegments: 120 }); geo.rotateX(-Math.PI / 2); geo.translate(0, -4, 0);
      const p = geo.attributes.position, uv = new Float32Array(p.count * 2); for (let i = 0; i < p.count; i++) { uv[i * 2] = (p.getX(i) + cx) / w; uv[i * 2 + 1] = 1 - (p.getZ(i) + cz) / h; } geo.setAttribute('uv', new T.BufferAttribute(uv, 2));
      const map = new Canvas(cv), bump = new Canvas(bv); map.encoding = T.sRGBEncoding; map.anisotropy = bump.anisotropy = 8;
      return { geo, map, bump };
    }
    function finish(root) {
      const t0 = performance.now(), sv = survey(), { w, h, cost } = sv;
      pieces(root, sv, (px, pz, r, c) => { for (let y = Math.max(0, Math.floor((pz - r) * SUB)); y <= Math.min(h - 1, Math.ceil((pz + r) * SUB)); y++) for (let x = Math.max(0, Math.floor((px - r) * SUB)); x <= Math.min(w - 1, Math.ceil((px + r) * SUB)); x++) if (Math.hypot((x + 0.5) / SUB - px, (y + 0.5) / SUB - pz) <= r) cost[y * w + x] += c; });
      const net = canals(sv); dig(net.runs); plant(net.runs, sv); paint(net.runs); cross(); hearths(root);
      if (!tablet) tablet = clay();
      const slab = new T.Mesh(tablet.geo.clone(), new T.MeshStandardMaterial({ map: tablet.map, bumpMap: tablet.bump, bumpScale: 1.6, roughness: 0.92, color: lin(typeof MAPLIGHT !== 'undefined' && MAPLIGHT ? '#bcae9e' : '#cfc9bd') })); slab.position.set(DISC.x, 0, DISC.z); slab.receiveShadow = slab.castShadow = true; slab.userData.p = -1; add.call(root, slab);
      window.__babLand = { ms: Math.round(performance.now() - t0), runs: net.runs.length };
    }
  }
})();
