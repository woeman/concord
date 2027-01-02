// How Moab is dressed in Vassalia: the frames and colours of its panels, its line ornaments, skyline, shields, emblems, music and title scene.
// A plain script: runs after js/easy-rules.js and before js/easy.js, beside look.js (docs/MAPS.md). Every table is checked before it is
// touched, so the bot tests can run this file without a page. All art is drawn here or by build/ui-design.mjs and build/title.cpp.
// Drawn from: the egg-crowned volute capitals of Ammon and Moab, Petra's crow-steps, the mosaics of Madaba, wheat, the slab of the Mesha Stone.
// To restyle: the panels are the --c, --gold and --acc lines below; the metal and stones of the frames are in build/ui-design.mjs.
(() => {
  const ID = 'jor';
  const HERE = typeof document !== 'undefined' && document.currentScript ? new URL('ui/', document.currentScript.src).href : '';

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  if (HERE && document.head) {
    const u = (k, f) => `--${k}:url("${HERE}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // basalt with a breath of madder wine, limestone gold, madder red
      '--en:#8c2b24;--en2:#431512;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#150f10;--c1:#1c1415;--c2:#221719;--c2b:#281b1c;--c3:#33211f;--c4:#4a302b;--c5:#6e4a40;--k0:21,15,16;--k1:34,23,25',
      '--kg:201,165,102;--gold:#c9a566;--gold2:#f3e4bd;--gold-d:#8a6a3c;--acc:#c4483a;--mut:#d2c3b1;--parch:#f6ebd3;--parch2:#e6d5b4',
    ].join(';') + '}' + `html[data-campaign=${ID}] :is(.drawer,.box,.advise,.events){background-color:#1c1415}` +
      `html[data-campaign=${ID}] #stabs button{font-size:9px;letter-spacing:-.25px}html[data-campaign=${ID}] #stabs button[aria-selected=true]{box-shadow:none}`;
    document.head.append(tag);
  }

  // ---------- line ornaments: the volute capital, the wave of Madaba's borders, crow-steps, pomegranates and a gazelle ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const put = (x, y, s, body, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${body}</g>`, both = s => s + `<g transform="scale(-1 1)">${s}</g>`;
    const coil = (x, y, r0, r1, a0, a1) => Array.from({ length: 29 }, (_, i) => { const t = i / 28, a = (a0 + (a1 - a0) * t) * Math.PI / 180, r = r0 + (r1 - r0) * t; return `L${(x + r * Math.cos(a)).toFixed(2)} ${(y + r * Math.sin(a)).toFixed(2)}`; }).join('');
    const egg = (x, y, s) => put(x, y, s, F('M0-5.4C3.7-5.4 4.7-1.6 4.3 1.2C3.9 4.2 1.9 5.9 0 5.9C-1.9 5.9-3.9 4.2-4.3 1.2C-4.7-1.6-3.7-5.4 0-5.4Z'));
    const capital = w => both(P(`M8.5 19C5.5 12 3.4 6 4.4-1${coil(14, -1, 9.6, 2.4, 180, 740)}`, w)) + F('M0 2L5.4 19H-5.4Z') + P('M-26-14H26', w * .9) + [-2, -1, 0, 1, 2].map(i => egg(i * 10.2, -21.6, .86)).join('') + P('M-28-29H28', w * .9);
    const fruit = F('M-5.4 16.4L-2.6 11.2C-5.2 10.6-10 7.4-10.6 1.2C-11.2-5.2-7.4-10.4 0-10C7.4-10.4 11.2-5.2 10.6 1.2C10 7.4 5.2 10.6 2.6 11.2L5.4 16.4L1.7 14.6L0 18L-1.7 14.6ZM0-6.4C-4.8-3-4.8 4 0 7.8C4.8 4 4.8-3 0-6.4Z') + C(0, -2.3, 1.4, 1, true) + C(0, 1, 1.4, 1, true) + C(0, 4.2, 1.2, 1, true), pome = fruit + P('M0-10C0-14-1-16-4-18M0-13C4-18 9-18 12-16C9-12 4-11 0-13', 1.1);
    const ear = n => P(`M0 0H${8 + n * 5}`, .9) + Array.from({ length: n }, (_, i) => both2(F(`M${6 + i * 5} .6c1.4-4.2 5-5.4 8-5.2c-1.2 3-4 5-8 5.2Z`))).join('') + F(`M${5 + n * 5} 0c2.6-2.6 6-2.6 9 0c-3 2.6-6.4 2.6-9 0Z`), both3 = s => s + `<g transform="translate(64 0) scale(-1 1)">${s}</g>`, both2 = s => s + `<g transform="scale(1 -1)">${s}</g>`;
    const gazelle = F('M-15-5C-12-8-4-7.5 2-7C6-6.6 8.4-9 10-14C10.8-17 12-19.6 14.6-20C17-20.2 18.4-18.4 21.4-16.4C21.8-15.2 20.8-14.6 19.4-14.8C17.4-15 16.2-14.8 15.4-13.6C13.8-10 13.4-4 11-.6L11.6 6L10.6 17H9L8.6 7L6.6 2.4C3 3.6-3 2.8-7 .8L-9.6 6L-8 10.4L-9.8 17H-11.4L-10.6 10.8L-14 5C-15.6 1-16.4-2-15-5Z')
      + F('M8.6 1L14.4 5.4L12.4 11L13.6 11.6L16.4 5L11-1ZM-13 1L-17.6 7L-17 16.6H-18.6L-20 6.6L-15.4-2ZM-15-5L-18.4-1L-17.2-.2L-14-3ZM12.6-18.6L7.6-19.8L11-16.8Z') + P('M13.4-20C11-23 13-27 10-31M15.4-20C13.4-23.4 15.6-27 13-31', 1.1);
    MOTIFS[ID] = {
      band: [20, motifRules(20) + [-20, 0].map(x => P(`M${x - 3} 11.3C${x + 6} 11.3 ${x + 6} 2.6 ${x + 13.2} 2.6C${x + 18.4} 2.6 ${x + 19.6} 8.6 ${x + 15} 9C${x + 12.4} 9.2 ${x + 11.8} 6.1 ${x + 14} 5.8`, 1.15)).join('')],
      corner: P('M3 61V3H61', 1, .85) + P('M8 61V38H13V31H19V25H25V19H31V13H38V8H61', 1.1) + put(37, 37, .74, pome, 135) + put(40, 14, .54, ear(5), 0) + put(14, 40, .54, ear(5), 90),
      pattern: [56, put(14, 15, .56, pome) + put(42, 42, .62, gazelle) + P('M42 4v3h3v3h3v3h-3v3h-3v3h-3v-3h-3v-3h-3v-3h3v-3h3v-3ZM14 32v3h3v3h3v3h-3v3h-3v3h-3v-3h-3v-3h-3v-3h3v-3h3v-3Z', .8, .75)],
      // a pomegranate between two ears of wheat, over crow-steps and the mosaic's wave
      emblem: C(32, 32, 29, .9, false, 1.1) + C(32, 32, 26.4, .5, false, .7) + put(32, 30, 1.02, fruit, 180) + both3(put(38.5, 47, .84, ear(6), -58)) + P('M18 54V51H23V48H28V45H36V48H41V51H46V54', 1.2),
    };
    if (typeof SKY !== 'undefined') {
      const G = 48, r = (x, y, w, h = G - y) => `M${x} ${y}h${w}v${h}h${-w}Z`, many = (k, f) => Array.from({ length: k }, (_, i) => f(i)).join('');
      const crow = (x, y, w, k) => many(k, i => { const a = w / k, q = x + i * a; return `M${q} ${y}v-1h${a * .25}v-1h${a * .5}v1h${a * .25}v1Z`; }), tower = (x, y, w) => r(x, y, w) + crow(x - .5, y, w + 1, 3);
      // the tableland cut by the gorge, in level beds; then, from the left: a columned oval, a walled city on the lip, a fortress on its ridge, and a front cut in the rock
      SKY[ID] = F('M0 48V30H22L26 28H60L66 30L69 35H73L75 41H79L81 47H87L89 40H93L95 33H99L101 29H150L156 31L162 27H176L184 23H200L204 19H240V48Z', .24) + F('M69 35H73L75 41H79L81 48H74L70 41H66L63 33H67ZM99 33H95L93 40H89L87 48H95L97 42H102L104 34Z', .3)
        + F(many(13, i => { const a = Math.PI * (1 - i / 12), x = 31 + 25 * Math.cos(a), h = 11 - 3.6 * Math.sin(a), y = 43 - 5 * Math.sin(a); return `M${(x - .65).toFixed(1)} ${y.toFixed(1)}v${-h.toFixed(1)}h1.3v${h.toFixed(1)}ZM${(x - 1.3).toFixed(1)} ${(y - h).toFixed(1)}h2.6v-1.1h-2.6Z`; }) + 'M4.4 31.2Q31 28.2 57.6 31.2V29.4Q31 26.4 4.4 29.4Z', .72) + F('M1 48V44.2Q31 33.6 61 44.2V48Z', .3) + F('M1 48V45.6H61V48Z', .72)
        + F(r(104, 29, 34) + crow(104, 29, 34, 9) + tower(102, 25, 5) + tower(118, 24, 4.6) + tower(124.6, 24, 4.6) + tower(136, 25, 5) + r(109, 22, 7, 8) + r(129, 21, 6, 9) + r(113, 17, 12, 12) + crow(113, 17, 12, 4) + 'M119 48', .78)
        + F('M150 48L158 36L164 34H194L202 48Z' + r(160, 27, 31, 9) + crow(160, 27, 31, 8) + tower(157, 22, 6) + tower(171, 19, 7) + tower(187, 23, 6), .7)
        + F('M206 48V16L211 11L217 12L222 8L231 10L236 15L240 16V48H233V21H213V48ZM214.5 48V34H216.7V48ZM219 48V34H221V48ZM225 48V34H227V48ZM229.3 48V34H231.5V48ZM213.6 33.4V31.6H232.4V33.4ZM221 31V25C221 23.4 223 22 223 20.6C223 22 225 23.4 225 25V31ZM215 31V25L219 22.4V31ZM227 31V22.4L231 25V31Z', .74);
    }
  }

  // ---------- arms: a round-headed slab, the shape of the Mesha Stone, under a volute capital and between ears of wheat ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION && HERALD.H) {
    const GOLD = 'url(#hgGold)', DARK = '#1b0f0d', wine = '#7d2620', st = (w = .5) => `stroke="${DARK}" stroke-width="${w}" stroke-linejoin="round"`;
    const roll = (x, y, r, k) => { let d = ''; for (let i = 0; i <= 40; i++) { const t = i / 40, a = (180 + 560 * t) * Math.PI / 180, q = r * (1 - .8 * t); d += `L${(x + k * q * Math.cos(a)).toFixed(2)} ${(y + q * Math.sin(a)).toFixed(2)}`; } return d; };
    HERALD.NATION[ID] = {
      shape: 'arch', band: 'hpMoab', bandCol: wine, metal: GOLD, charge: '#f8ebc8',
      crown: () => [1, -1].map(k => { const d = `M${50 + k * 6.6} 25.6C${50 + k * 4.6} 21 ${50 + k * 2.8} 18 ${50 + k * 3.2} 13.6${roll(50 + k * 9.4, 13.6, 6.2, k)}`; return `<path d="${d}" fill="none" stroke="${DARK}" stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${GOLD}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`; }).join('')
        + `<path d="M50 14.6L54.6 26H45.4Z" fill="${wine}" ${st()}/><path d="M33.4 7.6H66.6V5.6H33.4Z" fill="${GOLD}" ${st(.4)}/>${[-2, -1, 0, 1, 2].map(i => `<path transform="translate(${50 + i * 6.3} 2.9)" d="M0-3C2-3 2.7-1 2.5.6C2.2 2 1 2.7 0 2.7C-1 2.7-2.2 2-2.5.6C-2.7-1-2-3 0-3Z" fill="${GOLD}" ${st(.4)}/>`).join('')}<path d="M40 27.4Q50 23.6 60 27.4L58.6 29.6Q50 26.4 41.4 29.6Z" fill="${GOLD}" ${st(.4)}/>`,
      sides: () => { const grain = (x, y, a) => `<path transform="translate(${x} ${y}) rotate(${a})" d="M0 0C1.4-2.3 4.4-2.6 6.8-.4C4.6 1.6 1.6 1.8 0 0Z" fill="${GOLD}" ${st(.35)}/>`;
        const ear = `<path d="M31 104C17 100 10 88 9.6 74" fill="none" stroke="${DARK}" stroke-width="2"/><path d="M31 104C17 100 10 88 9.6 74" fill="none" stroke="${GOLD}" stroke-width="1.1"/>${[0, 1, 2, 3, 4, 5].map(i => { const x = 9.6 - i * .05, y = 75 - i * 5.2; return `<path d="M${x - 3} ${y - 5}l-2.4-8M${x + 3} ${y - 5}l2.2-8" stroke="${GOLD}" stroke-width=".45"/>` + grain(x, y, -128) + grain(x, y, -52); }).join('')}${grain(9.3, 45.6, -90)}<path d="M9.3 39v-8" stroke="${GOLD}" stroke-width=".45"/><path d="M15 92C9 92 5 95 3.6 99.6C9.4 100 13.6 97.4 15 92Z" fill="#6f8340" ${st(.4)}/><path d="M11 84C14.6 80.6 15.4 77 14.4 73C10.8 76 9.8 80 11 84Z" fill="#6f8340" ${st(.4)}/>`;
        return ear + `<g transform="translate(100 0) scale(-1 1)">${ear}</g>`; },
      jewels: [[50, 98.4, 'hgTurq'], [20.6, 66, 'hgRuby'], [79.4, 66, 'hgRuby']],
    };
    // second colour, division and small charges of each house. The Abbasids already have theirs on the map of Iraq: a black chief
    Object.assign(HERALD.H, {
      Moabites: ['#8a2a24', 'fess', ''], Ammonites: ['#2c1747', 'orle', 'roundel'], Edomites: ['#5c0f1c', 'pily', ''], Nabataeans: ['#0a5a5e', 'chevron', ''],
      Ghassanids: ['#8f2f12', 'quarterly', ''], Umayyads: ['#f0e6cf', 'base', 'star8'], Abbasids: HERALD.H.Abbasids || ['#161616', 'chief', 'lozenge'], Ayyubids: ['#7c1a58', 'bend', 'star8'],
    });
    // the slab is not among the game's shields, so its outline takes the place of the arch on this map's arms. If the game's arch ever changes, the arch is drawn
    if (HERALD.crest && HERALD.defs) {
      const arch = 'M22 100V58Q22 51 27.5 49Q28 40.5 35.5 38.5Q38 30.5 45.5 29.5L50 22L54.5 29.5Q62 30.5 64.5 38.5Q72 40.5 72.5 49Q78 51 78 58V100Z', slab = 'M20.5 98V57C20.5 37.5 33 26 50 26C67 26 79.5 37.5 79.5 57V98Q79.5 100 77.5 100H22.5Q20.5 100 20.5 98Z', own = HERALD.crest;
      const ready = () => {
        if (document.getElementById('hc-slab')) return true; HERALD.defs(); const gold = document.getElementById('hgGold'), defs = gold && gold.closest('defs'); if (!defs) return false;
        const t = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
        t.innerHTML = `<clipPath id="hc-slab"><path d="${slab}" transform="translate(50 63) scale(.78 .82) translate(-50 -63)"/></clipPath><pattern id="hpMoab" width="6" height="5" patternUnits="userSpaceOnUse"><rect width="6" height="5" fill="${wine}"/><path d="M-1 3.9C1.6 3.9 1.6 1 3.7 1C5.3 1 5.6 3 4.2 3.1C3.4 3.1 3.3 2.2 3.9 2.1M5 3.9H7" fill="none" stroke="#f0d592" stroke-width=".62" stroke-linecap="round"/></pattern>`;
        defs.append(...t.childNodes); return true;
      };
      HERALD.crest = (f, s, mid, o) => { const on = mid === ID && typeof document !== 'undefined' && ready(), svg = own(f, s, mid, o); return on ? svg.split(arch).join(slab).split('hc-arch').join('hc-slab') : svg; };
    }
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Moabites: 'ox', Ammonites: 'crown', Edomites: 'mountain', Nabataeans: 'camel', Ghassanids: 'horse', Umayyads: 'lion', Abbasids: EMBLEM.Abbasids || 'book', Ayyubids: 'fortress',
    'Mesha of Moab': 'gateArch', 'Kamas-halta': 'bow', 'Al-Harith ibn Jabala': 'shieldR', 'Antiochus III': 'elephant', 'Obodas I': 'camel', 'Aretas III': 'sword', 'Pagan the Butler': 'fortress', Mavia: 'spear',
    'Toubias of Ammon': 'horse', 'Theodoros of Petra': 'scroll', 'Johann Burckhardt': 'path', 'Amat-Isi': 'scales', 'Ibn al-Quff': 'flask', 'Amminadab of Ammon': 'wine',
    'Aisha al-Ba’uniyya': 'book', 'Babatha of Zoar': 'chest', 'Aretas IV': 'coin', 'Philodemus of Gadara': 'bowl', 'Meleager of Gadara': 'globe', 'Oenomaus of Gadara': 'torch',
  });

  // ---------- the game's own recordings, until Moab has music of its own ----------
  if (typeof MUSIC_SETS !== 'undefined' && MUSIC_SETS.irq) MUSIC_SETS[ID] = { peace: ['irq-5', 'irq-2', 'irq-3', 'turk-1', 'irq-1'] };

  // ---------- the title scene: the King's Highway going down into the Arnon at the last light, Dhiban on the far lip, the pale sea beyond ----------
  // The land is a painting (ui/title.webp, worked out by build/title.cpp). The caravan and the birds are drawn over it. Under it lies a plain
  // drawing of the same view, which shows until the picture arrives.
  if (typeof mapArt === 'function') {
    const others = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = (ID + sx).replace(/[^\w-]/g, ''), n = v => +v.toFixed(2);
      const beast = 'M-4.6-3.5C-4.8-5-3.6-5.7-2.3-5.8C-1.5-7.2-.1-7.3.7-5.9C1.7-5.6 2.4-5.2 2.9-4.9C3.6-4.8 3.9-5.5 4-6.5C4.1-7.7 4.7-8.3 5.5-8.3L7.1-7.6L6.9-7L5.7-6.9C5.3-5.4 4.9-3.6 3.4-3.1L3.5 0H2.8L2.5-2.9L1.9-2.8L1.5 0H.8L1.1-2.9C0-2.6-1.6-2.6-2.5-3L-2.3 0H-3L-3.3-2.9L-3.7-2.4L-4.2 0H-4.9L-4.6-2.4Z', man = 'M-1 0L-.8-3.1C-.8-4.1-.4-4.5 0-4.5C.5-4.5.9-4.1.9-3.1L1.2 0ZM0-4.5A.72.72 0 1 1 .01-4.5Z';
      const load = c => `<path d="M-2.5-6L1-6.1L1.7-3.5L-2.9-3.4Z" fill="${c}"/><path d="M-2.7-4.7L1.4-4.8" stroke="#e3b35c" stroke-width=".35"/>`;
      // who walks where: along, down, size, what, colour
      const train = [[9, 82.6, .5, 1, '#33456b'], [13, 79.7, .46, 2, '#96372c'], [17.7, 76.4, .42, 2, '#c98f38'], [22.2, 73.6, .38, 2, '#33456b'], [25.4, 71.9, .36, 1, '#96372c']];
      const walkers = train.map(([x, y, s, k, c]) => `<path transform="matrix(${s} 0 ${n(-s * 3.1)} ${n(-s * .42)} ${x} ${y})" d="${k > 1 ? beast : man}" fill="#4a2b2c" opacity=".42"/><g transform="translate(${x} ${y}) scale(${s})">${k > 1 ? `<path d="${beast}" fill="#6b4630"/><path d="M-4.6-3.5C-4.8-5-3.6-5.7-2.3-5.8M4-6.5C4.1-7.7 4.7-8.3 5.5-8.3" fill="none" stroke="#ffd9a0" stroke-width=".4"/>${load(c)}` : `<path d="${man}" fill="${c}"/><path d="M-1 0L-.8-3.1C-.8-4.1-.4-4.5 0-4.5" fill="none" stroke="#ffd9a0" stroke-width=".35"/>`}</g>`).join('');
      const birds = [[97, 19.5, .42], [99.4, 18.4, .36], [101.6, 19.8, .33], [95.2, 18, .3], [103.4, 18.1, .27], [92.6, 20.1, .3]].map(([x, y, s]) => `<path transform="translate(${x} ${y}) scale(${s})" d="M-2.6-.8C-1.5-1.3-.6-.7 0 .1C.6-.7 1.5-1.3 2.6-.8C1.5-.7.6-.1 0 .7C-.6-.1-1.5-.7-2.6-.8Z" fill="#54395a" opacity=".75"/>`).join('');
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg"><defs>
        <linearGradient id="${p}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5789a"/><stop offset=".2" stop-color="#dda09a"/><stop offset=".3" stop-color="#eec39a"/></linearGradient>
        <linearGradient id="${p}w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b488"/><stop offset=".5" stop-color="#b5764c"/><stop offset="1" stop-color="#5b3a3c"/></linearGradient>
        <linearGradient id="${p}f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1f1e" stop-opacity="0"/><stop offset="1" stop-color="#2a1516" stop-opacity=".55"/></linearGradient></defs>
        <rect width="240" height="100" fill="url(#${p}s)"/><path d="M0 24L80 23L158 25L188 30H240V60H0Z" fill="#d3a9b0"/><path d="M0 37.500L190 30.500V60H0Z" fill="#a9cbc9"/><path d="M76 44L140 38L240 27V100H76Z" fill="#c89a4e"/><path d="M68 48L76 44L110 49L138 50L190 58L240 66V100H110Z" fill="url(#${p}w)"/><path d="M0 51L40 48L70 57L52 72L84 88V100H0Z" fill="#c49a48"/><path d="M132 49V43L152 36L164 34L175 43V50Z" fill="#e6cfa4"/><path d="M0 97L30 77L56 65L60 65.500L34 79L8 100H0Z" fill="#eadbb8"/>
        ${HERE ? `<image href="${HERE}title.webp" width="240" height="100" preserveAspectRatio="none"/>` : ''}
        ${birds}${walkers}<path d="M0 88H240V100H0Z" fill="url(#${p}f)"/></svg>`;
    };
  }
})();

// On a phone: the frame gives way, so that the map keeps the middle of the screen (the same arrangement as Yemen's).
(() => {
  if(typeof document==='undefined')return;
  const style=document.createElement('style');
  style.textContent=`
  @media (max-width:860px){
    html[data-campaign=jor] .turnctl{bottom:auto!important}
    html[data-campaign=jor] .inspector,html[data-campaign=jor] body.dock-lift .inspector{top:auto!important;bottom:62px;max-height:min(46vh,calc(100vh - var(--top) - 160px))}
    html[data-campaign=jor] .rail{padding:4px;overflow:visible;background:var(--w-wall) 0 0/64px 128px repeat}
    html[data-campaign=jor] .rail::after,html[data-campaign=jor] .turnctl::after{display:none}
    html[data-campaign=jor] #stabs{flex-direction:row;justify-content:center;gap:14px;padding:0}
    html[data-campaign=jor] #stabs button,html[data-campaign=jor] #stabs button:hover,html[data-campaign=jor] #stabs button[aria-selected=true]{flex:none;width:54px;min-height:52px;padding:6px 0 2px;background-size:54px 52px}
    html[data-campaign=jor] .mapctl{bottom:74px!important}
    html[data-campaign=jor] body.inspecting .mapctl,html[data-campaign=jor] body.drawer-open .mapctl{display:none}
    html[data-campaign=jor] .drawer{top:calc(var(--top) + 84px);bottom:62px}
  }
  @media (max-width:520px){
    html[data-campaign=jor] .topbar{gap:4px 6px;justify-content:space-between;align-content:center;padding:4px 6px}
    html[data-campaign=jor] .brand h1,html[data-campaign=jor] .brand #houseName,html[data-campaign=jor] .brandemb{display:none}
    html[data-campaign=jor] .brand{flex:0 0 auto}
    html[data-campaign=jor] .hud{order:5;flex-basis:100%;min-width:0;justify-content:center}
    html[data-campaign=jor] .hud .res{padding:1px 5px;column-gap:3px}
    html[data-campaign=jor] .status{margin-left:0;gap:4px;font-size:12px}
    html[data-campaign=jor] .turnctl{left:4px;right:4px;width:auto;top:calc(var(--top) + 17px);gap:3px;justify-content:center;padding:3px;min-height:0}
    html[data-campaign=jor] .turnctl .endturn,html[data-campaign=jor] .turnctl .endturn:disabled{min-width:112px;min-height:44px;padding:0 13px;font-size:13px}
    html[data-campaign=jor] .turnctl .die{width:26px;height:26px;padding:4px}
    html[data-campaign=jor] .turnctl .hintbtn{font-size:13px;padding:3px 5px!important}
    html[data-campaign=jor] .mapctl{left:4px;right:4px;max-width:calc(100vw - 8px);width:auto;justify-content:center;gap:3px;transform:none}
    html[data-campaign=jor] .mapctl select{display:block;width:110px;max-width:30vw}
    html[data-campaign=jor] .mapctl button.icon{width:30px}
    html[data-campaign=jor] .drawer{padding-top:14px}
    html[data-campaign=jor] .inspector{max-height:46vh}
  }`;
  document.head.append(style);
})();
