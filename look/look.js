// The shared look. The place you are playing in dresses every window: Vassalia's carved frames, one set of lettering, one
// colour for the thing to press, one light. Each game keeps its own pictures, creatures, maps and rules.
// Runs before the game's own page. localStorage 'concord.look' is 'off' when the player has turned it off, and changes at once.
(() => {
  const C = window.CONCORD, root = document.documentElement, base = C.base || new URL('.', location.href).href, vass = new URL('../Anatolia/play/', base).href;
  let n = 1; try { n = JSON.parse(localStorage.getItem('concord.' + C.session))?.n || 1; } catch { /* the first place, then */ }
  const P = window.CONCORD_PLACES[n] || window.CONCORD_PLACES[1], at = f => `url("${CONCORD_FRAME(P, f, base)}")`, rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
  const on = () => { try { return localStorage.getItem('concord.look') !== 'off'; } catch { return true; } };

  // ---------- the names every stylesheet here uses, and Vassalia's own names for the same things ----------
  const FRAMES = { top: 'w-top', ledge: 'w-ledge', wall: 'w-wall', tile: 'w-tile', end: 'w-end', rim: 'w-rim', metal: 'w-btn', panel: 'panel', frame: 'frame', cloth: 'cloth', band: 'band', plaque: 'plaque', medal: 'medal', ring: 'ring', crest: 'crest', ...(P.carved && { slab: 'slab', frieze: 'w-frieze', parapet: 'w-parapet', edge: 'w-edge', stele: 'w-stele', plain: 'w-plain', 'tile-on': 'w-tile-on', tablet: 'tablet', die: 'die' }), 'rule-l': 'rule-l', 'rule-r': 'rule-r' };
  const VASSALIA = { 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron', 'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque',
    'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr', 'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'u-gold': 'w-btn', 'u-rim': 'w-rim', ...(P.carved && { 'u-parch': 'tablet', 'l-frieze': 'w-frieze', 'l-parapet': 'w-parapet', 'l-edge': 'w-edge', 'l-stele': 'w-stele', 'l-plain': 'w-plain', 'l-tile-on': 'w-tile-on', 'l-die': 'die', 'l-tile': 'w-tile' }) };
  const own = f => P.own === true || P.own.includes(f), colours = ['dark', 'deep', 'mid', 'soft', 'pale', 'light', 'metal', 'shine', 'worn', 'accent', 'glaze', 'glaze2', 'press', 'ink', 'muted'];
  const names = C.game === 'vassalia'
    ? `html[data-look][data-campaign]{${Object.entries(VASSALIA).filter(([, f]) => own(f)).map(([k, f]) => `--${k}:${at(f)}`).join(';')}${P.own === true ? `;--c0:${P.dark};--c1:${P.deep};--c2:${P.mid};--c2b:${P.mid};--c3:${P.soft};--c4:${P.pale};--c5:${P.light};--k0:${rgb(P.dark)};--k1:${rgb(P.deep)};--kg:${rgb(P.metal)};--gold:${P.metal};--gold2:${P.shine};--gold-d:${P.worn};--acc:${P.accent};--mut:${P.muted};--en:${P.glaze};--en2:${P.glaze2}${P.carved ? `;--disp:Cinzel,"Times New Roman",serif;--ts:${P.size}` : ''}` : ''}}`
    : `html[data-look]{${Object.entries(FRAMES).map(([k, f]) => `--l-${k}:${at(f)}`).join(';')};--l-parchment:url("${vass}assets/ui/common/parchment.webp");${colours.map(k => `--l-${k}:${P[k]}`).join(';')};--l-shade:${rgb(P.dark)};--l-gold:${rgb(P.metal)};--l-title:"${P.face}",Cinzel,Georgia,serif;--l-size:${P.size};${P.drop ? `--l-drop:${P.drop};` : ''}--l-cap:Cinzel,Georgia,serif;--l-text:"Alegreya Sans","Gill Sans",sans-serif}`;

  // ---------- lettering ----------
  // The games name their typefaces in hundreds of places. Giving those names the shared faces changes them all at once.
  const font = (family, file, weight, style = 'normal', more = '') => `@font-face{font-family:"${family}";src:url("${vass}fonts/${file}.woff2") format("woff2");font-weight:${weight};font-style:${style};font-display:swap;${more}}`;
  // A face given again only replaces the old one if it has exactly the same weight, so each weight is named.
  const text = (family, more, weights = [400, 500, 600, 700]) => weights.map(w => font(family, `alegreya-sans-latin-${w > 500 ? 700 : w}-normal`, w, 'normal', more)).join('') + weights.map(w => font(family, 'alegreya-sans-latin-400-italic', w, 'italic', more)).join('');
  const faces = { 'Caesar Dressing': 'caesar-dressing-latin-400-normal', 'El Messiri': 'el-messiri-latin-700-normal' };
  const shared = text('Alegreya Sans') + [400, 500, 600, 700, 800, 900].map(w => font('Cinzel', `cinzel-latin-${w > 600 ? 700 : 600}-normal`, w)).join('') + (faces[P.face] ? font(P.face, faces[P.face], '100 900', 'normal', 'unicode-range:U+0020-002F,U+003A-024F,U+2010-2027;') : '');
  const letters = {
    vassalia: '',
    agora: shared + text('Look Text', 'size-adjust:112%;') + text('Georgia', 'size-adjust:112%;') + text('Inter', 'size-adjust:112%;') + text('Cormorant Garamond', '', [400, 500]) + [600, 700].map(w => font('Cormorant Garamond', 'cinzel-latin-600-normal', w, 'normal', 'size-adjust:88%;') + font('Cormorant Garamond', 'alegreya-sans-latin-400-italic', w, 'italic')).join(''),
    yew: shared + text('Fell', 'size-adjust:103%;'),
  }[C.game];

  // ---------- on and off ----------
  const style = t => Object.assign(document.createElement('style'), { textContent: t }), sheets = [style(names), style(letters)];
  for (const f of P.carved ? ['carved/' + C.game] : C.game === 'vassalia' ? [] : [C.game]) sheets.push(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL(`look/${f}.css`, base).href }));
  for (const s of sheets) { s.dataset.uiStyle = ''; document.head.append(s); } // the mark keeps Agora's own painter from repainting them
  let ui = null, was = null;
  // Agora already knows how to wear a style. This one is added to its list while the look is on, and never saved as the player's choice.
  const mine = C.game === 'agora' && { id: `../../../../../${new URL('look/' + P.name + '/ui', base).pathname.slice(1)}`, name: 'This place', note: 'The same as the other window', ...P.agora };
  function wear() {
    const yes = on(); if (yes) root.dataset.look = P.name; else delete root.dataset.look;
    for (const s of sheets) s.disabled = !yes; if (sheets[2]) sheets[2].media = yes ? 'all' : 'not all';
    if (ui && mine) { if (yes) { if (ui.current !== mine.id) was = ui.current; if (!ui.STYLES.includes(mine)) ui.STYLES.unshift(mine); ui.set(mine.id, false); } else if (ui.current === mine.id) ui.set(was, false); }
  }
  if (mine) {
    Object.defineProperty(window, 'uiStyle', { configurable: true, get: () => ui, set(v) { ui = v; wear(); } });
    const put = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'agora-ui-style' && v === mine.id) return; return put.call(this, k, v); };
  }
  wear();
  addEventListener('storage', e => { if (e.key === 'concord.look' || e.key === null) wear(); });

  // The names that are given again have to come after the game's own, and the wall has to be in the page.
  document.addEventListener('DOMContentLoaded', () => {
    document.head.append(sheets[1]); sheets[1].disabled = !on();
    if (C.game === 'vassalia') return;
    const wall = document.createElement('div'); wall.id = 'concordWall'; wall.setAttribute('aria-hidden', 'true'); wall.innerHTML = '<i class="light"></i><i class="foot"></i><i class="head"></i>';
    (C.game === 'yew' && document.querySelector('.shade') || document.body.lastElementChild).after(wall);
  });
})();
