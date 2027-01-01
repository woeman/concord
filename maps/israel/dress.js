// The Israel map's interface dress: frames and colours, line ornaments, skyline, arms, emblems and the drawn title scene.
// A plain script. Every table of the game is checked before it is touched, so it also runs without a page.
// Drawn from finds in the ground: volute capitals (Megiddo, Hazor, Samaria, Ramat Rahel), the ivories of Samaria and Megiddo,
// pomegranates, almond blossom, olive sprays, and the rosette and winged stamps on Judah's jar handles.
(() => {
  const ID = 'isr';

  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs from build/ui-design.mjs) and the colours of the panels ----------
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      // pomegranate near black, olive bronze, worn ivory for titles, and an accent of fresh olive leaf
      '--en:#74294a;--en2:#3c1226;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#14060b;--c1:#1f0a12;--c2:#2b0f19;--c2b:#351320;--c3:#43192a;--c4:#5a2438;--c5:#7a3247;--k0:20,6,11;--k1:36,12,21',
      '--kg:201,178,122;--gold:#d3bd86;--gold2:#f6ebcd;--gold-d:#8a7440;--acc:#a9c48a;--mut:#cdbcb2;--parch:#f0e6cf',
    ].join(';') + '}' + `html[data-campaign=${ID}] :is(.drawer,.box,.advise,.events,.inspector){background-color:#1f0a12}`;
    document.head.append(tag);
  }

  // ---------- line ornaments: the volute capital, the lotus, the pomegranate and almond blossom ----------
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const at = (x, y, s, body, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${body}</g>`, n = v => +v.toFixed(2);
    const volute = q => { let d = `M${n(q * 7.2)} 13L${n(q * 2.1)} -1`; for (let i = 0; i <= 26; i++) { const t = i / 26, a = (188 + 540 * t) * Math.PI / 180, r = 10.4 - 8.8 * Math.pow(t, .86); d += `L${n(q * (12.4 + r * Math.cos(a)))} ${n(-1.4 + r * Math.sin(a))}`; } return d; };
    const capital = (x, y, s, w = 1.5, r = 0) => at(x, y, s, P(volute(1) + volute(-1), w) + F('M0 1.5L4.9 13H-4.9ZM-17 -15.2H17L15 -12.4H-15ZM-9.4 13.6H9.4V16.2H-9.4ZM-7.4 17.4H-3.1V29H-7.4ZM-2 17.4H2V29H-2ZM3.1 17.4H7.4V29H3.1Z'), r);
    const lotus = (x, y, s, r = 0) => at(x, y, s, F('M0 -13C3 -8.4 3.4 -3 0 3C-3.4 -3 -3 -8.4 0 -13ZM-2 3.4C-6.6 0 -8 -5.6 -6.6 -10.8C-3.4 -7.6 -1.8 -2.6 -2 3.4ZM2 3.4C6.6 0 8 -5.6 6.6 -10.8C3.4 -7.6 1.8 -2.6 2 3.4ZM-3 4.6C-8.6 3.8 -12.4 0 -13 -5.6C-8.4 -4.4 -4.4 -.6 -3 4.6ZM3 4.6C8.6 3.8 12.4 0 13 -5.6C8.4 -4.4 4.4 -.6 3 4.6Z'), r);
    const pomegranate = (x, y, s, r = 0) => at(x, y, s, F('M0 -8C6 -8 8.6 -4 8.6 0C8.6 4.6 5.4 7.6 2.6 8.4L5 13L1.6 11.2L0 14L-1.6 11.2L-5 13L-2.6 8.4C-5.4 7.6 -8.6 4.6 -8.6 0C-8.6 -4 -6 -8 0 -8Z'), r);
    const almond = (x, y, s, r = 0) => at(x, y, s, motifRot(0, 0, 5, () => F('M0 -1.4C-4.6 -3 -5 -8.4 -1.5 -10L0 -8.8L1.5 -10C5 -8.4 4.6 -3 0 -1.4Z')), r);
    const leaf = (x, y, r, s = 1) => at(x, y, s, F('M0 0C2 -2 6 -2 9 0C6 1.7 2 1.7 0 0Z'), r);
    MOTIFS[ID] = {
      band: [44, motifRules(44) + capital(11, 5.4, .31, 2.6) + lotus(33, 7.6, .5) + P('M15 11.9Q22 9 29 11.9M37 11.9Q44 9 51 11.9M-7 11.9Q0 9 7 11.9', .9, .85) + C(22, 5.6, 1, .9, true) + C(0, 5.6, 1, .9, true) + C(44, 5.6, 1, .9, true)],
      corner: P('M4 60V4H60M8 60V8H60', 1, .8) + capital(28, 28, .84, 1.6, 135) + almond(43, 43, .5, 135) + leaf(40, 13, 8) + leaf(49, 13, -12) + leaf(13, 40, 82) + leaf(13, 49, 102) + C(38, 13, 1.3, 1, true) + C(13, 38, 1.3, 1, true),
      pattern: [56, capital(14, 15, .5, 1.5) + capital(42, 43, .5, 1.5) + almond(42, 14, .62) + almond(14, 42, .62, 36) + P('M28 0V8M28 20V36M28 48V56M0 28H8M20 28H36M48 28H56', .7, .5)],
      emblem: C(32, 32, 29, .8) + C(32, 32, 26, .45) + capital(32, 26.4, .8, 2.2) + F('M26.2 50.5H37.8V52.1H26.2ZM24.4 53H39.6V54.8H24.4Z') + at(0, 1, 1, F('M32 12.6C29.4 9.4 30 6.4 32 4.6C34 6.4 34.6 9.4 32 12.6ZM29.8 12.6C26 12.4 23.8 10 23.6 7.2C26.6 7.4 29 9.4 29.8 12.6ZM34.2 12.6C38 12.4 40.2 10 40.4 7.2C37.4 7.4 35 9.4 34.2 12.6Z')),
    };
    if (typeof SKY !== 'undefined') {
      // blue hills, a town on its mound with a six-chambered gate's two towers, olive trees and an almond
      const G = 48, r = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}Z`, teeth = (x, y, w, k) => Array.from({ length: k }, (_, i) => r(x + i * w / k + .4, y - 1.7, w / k - .9, 1.8)).join('');
      const tower = (x, y, w, h) => r(x, y, w, h) + teeth(x, y, w, 4), olive = (x, y, s) => `M${x - .6 * s} ${G}c1-4 .4-6-1-8l1-1 1.6 2 1.8-2 .8 1c-1.6 2-1.6 5-.6 8ZM${x - 7 * s} ${y + 5 * s}c-3-3 0-7 3-6.4c1-4 6-4.6 7.6-1.8c3.4-1 6 2 4.6 4.6c2.4 2.6-.4 5.6-3.4 4.6c-3 2-9 2-11.8-1Z`;
      SKY[ID] = F(`M0 27Q18 19 34 22Q48 12 66 17Q84 23 100 20Q128 12 150 17Q168 10 182 7Q196 11 208 17Q226 15 240 20V${G}H0Z`, .2) + F(`M0 37Q24 29 52 33Q84 37 112 33Q168 28 196 31Q220 29 240 34V${G}H0Z`, .28)
        + F(`M78 ${G}L96 31Q100 29 106 29H160Q167 29 170 31L190 ${G}Z`, .5) + F(r(100, 24, 64, 6) + teeth(100, 24, 64, 18) + tower(118, 17, 9, 13) + tower(133, 17, 9, 13) + r(127, 20, 6, 3) + tower(100, 21, 6, 8) + tower(158, 21, 6, 8) + r(146, 19, 8, 6) + r(108, 20, 7, 5), .8)
        + F(olive(20, 30, 1) + olive(50, 34, .8) + olive(206, 31, .95) + olive(229, 34, .8), .72) + [[14, 28], [22, 30], [214, 29]].map(([x, y]) => C(x, y, .9, .6, true)).join('');
    }
  }

  // ---------- arms: a round shield edged with the rosette of Judah's jar stamps, under a volute capital, between an olive and an almond branch ----------
  if (typeof HERALD !== 'undefined' && HERALD.NATION && HERALD.H) {
    const GOLD = 'url(#hgGold)', DARK = '#1c0910', IVORY = '#efe3c6', n = v => +v.toFixed(2);
    // the rosette border is ours, so its pattern is put on the page beside the game's own
    if (typeof document !== 'undefined' && document.createElementNS) {
      const put = () => { if (!document.body || document.getElementById('hpIsr')) return; const v = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); v.setAttribute('width', '0'); v.setAttribute('height', '0'); v.setAttribute('aria-hidden', 'true'); v.style.position = 'absolute';
        v.innerHTML = `<defs><pattern id="hpIsr" width="7.6" height="7.6" patternUnits="userSpaceOnUse"><rect width="7.6" height="7.6" fill="#4a1428"/><g transform="translate(3.8 3.8)">${[0, 45, 90, 135, 180, 225, 270, 315].map(a => `<ellipse transform="rotate(${a})" cy="-1.75" rx=".62" ry="1.15" fill="${IVORY}"/>`).join('')}<circle r=".62" fill="#a9c48a"/></g></pattern></defs>`; document.body.append(v); };
      if (document.body) put(); else document.addEventListener('DOMContentLoaded', put);
    }
    const volute = q => { let d = `M${n(50 + q * 7.2)} 26.6L${n(50 + q * 2.1)} 14`; for (let i = 0; i <= 28; i++) { const t = i / 28, a = (188 + 530 * t) * Math.PI / 180, r = 10.6 - 8.8 * Math.pow(t, .86); d += `L${n(50 + q * (12.6 + r * Math.cos(a)))} ${n(14 + r * Math.sin(a))}`; } return d; };
    const petal = (x, y, s, r) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${[0, 72, 144, 216, 288].map(a => `<path transform="rotate(${a})" d="M0 0C-4.4-2.4-4.8-8-1.5-9.6L0-8.6L1.5-9.6C4.8-8 4.4-2.4 0 0Z" fill="#f6dcd8" stroke="#7a3247" stroke-width=".7"/>`).join('')}<circle r="2" fill="#b4506a"/>${[20, 92, 164, 236, 308].map(a => `<path transform="rotate(${a})" d="M0-1.5V-4.4" stroke="#b4506a" stroke-width=".7"/><circle transform="rotate(${a})" cy="-4.6" r=".6" fill="#e8c56a"/>`).join('')}</g>`;
    const leaf = (x, y, l, w, a, c, c2) => `<g transform="translate(${x} ${y}) rotate(${a})"><path d="M0 0C${n(l * .25)} ${-w} ${n(l * .7)} ${-w} ${l} 0C${n(l * .7)} ${w} ${n(l * .25)} ${w} 0 0Z" fill="${c}" stroke="${DARK}" stroke-width=".4"/><path d="M0 0C${n(l * .25)} ${-w} ${n(l * .7)} ${-w} ${l} 0Z" fill="${c2}"/></g>`;
    HERALD.NATION[ID] = {
      shape: 'round', band: 'hpIsr', bandCol: '#4a1428', metal: GOLD, charge: '#fbf0d2',
      crown: () => { const v = volute(1) + volute(-1);
        return ''
          + `<path d="${v}" fill="none" stroke="${DARK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="${v}" fill="none" stroke="${GOLD}" stroke-width="3.8" stroke-linejoin="round" stroke-linecap="round"/><path d="${v}" fill="none" stroke="#fff6dc" stroke-opacity=".55" stroke-width=".7" transform="translate(-.5 -.7)"/>`
          + `<path d="M50 15.4L54.8 26.4H45.2Z" fill="${IVORY}" stroke="${DARK}" stroke-width=".6"/><path d="M50 19.2L52.5 25H47.5Z" fill="#7a3247"/><path d="M30.6 .5H69.4L66 5H34Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".6"/><path d="M33.4 1.7H66.6" stroke="#fff6dc" stroke-opacity=".6" stroke-width=".6"/><path d="M38.6 26.2H61.4L60.2 29.8H39.8Z" fill="${GOLD}" stroke="${DARK}" stroke-width=".6"/>`; },
      sides: () => { // olive on the left, almond in flower on the right
        const stem = `M34 101.6C21 97.6 11 84 9.8 64C9.4 54 11.4 46 15.4 39`, pts = [[28, 98.6, 196], [20.4, 92.6, 214], [14.4, 83, 236], [11, 73, 256], [9.8, 63, 272], [10.8, 52, 284]];
        const olive = `<path d="${stem}" fill="none" stroke="${DARK}" stroke-width="2.4" stroke-linecap="round"/><path d="${stem}" fill="none" stroke="#8a7440" stroke-width="1.4" stroke-linecap="round"/>` + pts.map(([x, y, a], i) => leaf(x, y, 9.6 - i * .4, 1.9, a - 30, '#5f7c48', '#8fae72') + leaf(x, y, 9.2 - i * .4, 1.9, a + 30, '#7d9a62', '#bcd3a0')).join('') + leaf(15.4, 39, 8, 1.8, -60, '#7d9a62', '#bcd3a0') + [[17, 82], [12, 67], [24.6, 91.6]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="1.9" ry="2.5" fill="#3a2436" stroke="${DARK}" stroke-width=".4"/><circle cx="${x - .6}" cy="${y - .9}" r=".5" fill="#fff" fill-opacity=".7"/>`).join('');
        const almond = `<g transform="translate(100 0) scale(-1 1)"><path d="${stem}M11 72L6.4 68M16 86L10.6 88" fill="none" stroke="${DARK}" stroke-width="2.6" stroke-linecap="round"/><path d="${stem}M11 72L6.4 68M16 86L10.6 88" fill="none" stroke="#7d5646" stroke-width="1.5" stroke-linecap="round"/></g>` + [[74, 98.4, .4, 10], [82.6, 91.4, .5, 40], [89.6, 87.6, .36, 0], [88.6, 78, .52, 15], [93.4, 68.6, .38, 60], [90, 60, .5, 30], [88.4, 48, .44, 5]].map(p => petal(...p)).join('') + [[85.4, 39.6, .24, 0], [92.6, 53, .22, 20]].map(p => petal(...p)).join('');
        return olive + almond; },
      jewels: [[50, 98.6, 'hgRuby'], [21.5, 74, 'hgJade'], [78.5, 74, 'hgJade']],
    };
    // second colour, division of the field, small charges. No quarters or saltires, which would draw a cross
    Object.assign(HERALD.H, {
      Israelites: ['#4d0614', 'chevron', ''], Judahites: ['#7a3247', 'chief', 'roundel'], Canaanites: ['#0e3566', 'bend', ''], Philistines: ['#3c170a', 'base', ''],
      Phoenicians: ['#3f1463', 'wavy', ''], Egyptians: ['#05504a', 'fess', 'lozenge'], Scythopolitans: ['#6e2450', 'pale', ''], Nabataeans: ['#b0684a', 'base', 'lozenge'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    // the houses: Megiddo's gate, Judah's stamped jar, Hazor's stone lion, the sea ship, the trading ship, lotus, columned city, camel train
    Israelites: 'gateArch', Judahites: 'gourd', Canaanites: 'lion', Philistines: 'longship', Phoenicians: 'ship', Egyptians: 'lotus', Scythopolitans: 'column', Nabataeans: 'camel',
    // the leaders and thinkers of build/words.mjs (visitors already in the game keep their own)
    Merneptah: 'scimitar', 'Ya’ush': 'flame', Shuwardata: 'chariot', Djehuty: 'chest', Milkilu: 'pincer', 'Seti I': 'chevrons', Biridiya: 'fortress', 'Thutmose III': 'horse',
    'Ikausu of Ekron': 'leaf', Gaddiyaw: 'slate', 'Zenon of Kaunos': 'map', Babatha: 'coins', 'The Gezer scribe': 'sprout', 'Beder of Dor': 'bowl', 'Eliashib of Arad': 'gourd',
    'Abdi-Tirshi': 'house', 'Julian of Ascalon': 'square', 'The reaper': 'wheat', 'Antiochus of Ashkelon': 'bridge', 'Philodemus of Gadara': 'garden', Labayu: 'hand', 'Meleager of Gadara': 'tulip', Hoshaiah: 'scroll',
  });

  // ---------- the title scene: an early spring morning, across olives and almond blossom to Megiddo on its mound ----------
  // Painted by build/scene.mjs and build/scene.py into ui/scene.webp. The small drawing under it shows while the picture loads, or if it cannot.
  // Cropped to the middle, so a wide banner still shows the town.
  if (typeof mapArt === 'function') {
    const others = mapArt, pic = typeof document !== 'undefined' && document.currentScript ? new URL('ui/scene.webp', document.currentScript.src).href : '';
    mapArt = (id, sx = '') => {
      if (id !== ID) return others(id, sx);
      const p = ID + String(sx).replace(/[^\w-]/g, ''), teeth = (x, y, w, k) => Array.from({ length: k }, (_, i) => `M${x + i * w / k} ${y}v-1h${w / k * .58}v1Z`).join('');
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="${p}k" x2="0" y2="1"><stop stop-color="#7ba5bf"/><stop offset=".3" stop-color="#c3d5d3"/><stop offset=".5" stop-color="#f6dfc0"/></linearGradient><linearGradient id="${p}g" x2="0" y2="1"><stop stop-color="#aebb86"/><stop offset=".5" stop-color="#6f8f50"/><stop offset="1" stop-color="#33502f"/></linearGradient></defs>
        <rect width="240" height="100" fill="url(#${p}k)"/><path d="M118 45L150 38L165 32L178 34L206 42L240 42V60H0V43L26 42L70 48Z" fill="#9db4c4"/><path d="M0 51L70 53L124 49L186 47L240 47V60H0Z" fill="#7f9a94"/><path d="M0 56H240V100H0Z" fill="url(#${p}g)"/>
        <path d="M70 69.6C80 66.6 87 60.4 93 54.6L100 51.4L178 50.6L185 54C192 60 200 65.6 212 68.4C180 72.4 104 73.4 70 69.6Z" fill="#a5a267"/><path d="M101 51V45h12v-5h12v-2h7v-2h15v4h10v3h10v2h12v6h3v3H97v-3Z${teeth(132.6, 36.2, 15, 9)}" fill="#e2c795"/><path d="M134 38h11.4v5.6H134ZM132.6 55v-5.6q2.9-3 5.8 0V55Z" fill="#6b4a4c"/><path d="M137 55C132 60 122 60 124 63S138 68 134 73S106 84 108 100h17C118 88 130 84 138 76S134 65 128 62.6S138 59 139 55Z" fill="#dcbf8e"/>
        ${pic ? `<image href="${pic}" width="240" height="100" preserveAspectRatio="xMidYMid slice"/>` : ''}</svg>`;
    };
  }
})();
