// The shared look. The place you are playing in dresses every window: carved stone, one set of lettering, one colour for the thing
// to press, one light. Each game keeps its own pictures, creatures, maps and rules.
// Runs before the game's own page. localStorage 'concord.look' is 'off' when the player has turned it off, and 'concord.theme' is
// the material they chose (look/places.js). Both change at once in every open window.
(() => {
  const C = window.CONCORD, root = document.documentElement, base = C.base || new URL('.', location.href).href, vass = new URL('../Anatolia/play/', base).href;
  let n = 1; try { n = JSON.parse(localStorage.getItem('concord.' + C.session))?.n || 1; } catch { /* the first place, then */ }
  let P = CONCORD_WEAR(n); const at = f => `url("${CONCORD_FRAME(P, f, base)}")`, rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)).join(',');
  const on = () => { try { return localStorage.getItem('concord.look') !== 'off'; } catch { return true; } };

  // ---------- the names every stylesheet here uses, and Vassalia's own names for the same things ----------
  const FRAMES = { slab: 'slab', cloth: 'cloth', panel: 'panel', tile: 'w-tile', 'tile-on': 'w-tile-on', rim: 'w-rim', end: 'w-end', plain: 'w-plain', plaque: 'plaque', frieze: 'w-frieze', parapet: 'w-parapet', edge: 'w-edge', stele: 'w-stele', tablet: 'tablet', die: 'die', band: 'band', medal: 'medal', ring: 'ring', crest: 'crest', 'rule-l': 'rule-l', 'rule-r': 'rule-r' };
  const VASSALIA = { 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron', 'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'u-parch': 'tablet',
    'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr', 'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'w-statue': 'w-statue', 'u-gold': 'w-btn', 'u-rim': 'w-rim' };
  const colours = ['dark', 'deep', 'mid', 'soft', 'pale', 'light', 'metal', 'shine', 'worn', 'accent', 'glaze', 'glaze2', 'press', 'ink', 'muted', 'letter', 'floor', 'land'];
  const names = () => `html[data-look]{${Object.entries(FRAMES).map(([k, f]) => `--l-${k}:${at(f)}`).join(';')};${colours.map(k => `--l-${k}:${P[k]}`).join(';')};--l-night:url("${new URL(`look/themes/${P.theme === 'manuscript' ? 'clay' : 'basalt'}/slab.webp`, base).href}");--l-shade:${rgb(P.dark)};--l-gold:${rgb(P.metal)};--l-field:${P.mid};--l-title:"${P.face}",Cinzel,Georgia,serif;--l-size:${P.size};--l-cap:Cinzel,Georgia,serif;--l-text:"Alegreya Sans","Gill Sans",sans-serif}`
    + (C.game !== 'vassalia' ? '' : `html[data-look][data-campaign]{${Object.entries(VASSALIA).map(([k, f]) => `--${k}:${at(f)}`).join(';')};--c0:${P.dark};--c1:${P.deep};--c2:${P.mid};--c2b:${P.mid};--c3:${P.soft};--c4:${P.pale};--c5:${P.light};--k0:${rgb(P.dark)};--k1:${rgb(P.deep)};--kg:${rgb(P.metal)};--gold:${P.metal};--gold2:${P.shine};--gold-d:${P.worn};--acc:${P.accent};--mut:${P.muted};--en:${P.glaze};--en2:${P.glaze2};--disp:Cinzel,"Times New Roman",serif;--ts:${P.size}}`);

  // ---------- lettering ----------
  // The games name their typefaces in hundreds of places. Giving those names the shared faces changes them all at once.
  const font = (family, file, weight, style = 'normal', more = '') => `@font-face{font-family:"${family}";src:url("${vass}fonts/${file}.woff2") format("woff2");font-weight:${weight};font-style:${style};font-display:swap;${more}}`;
  // A face given again only replaces the old one if it has exactly the same weight, so each weight is named.
  const text = (family, more, weights = [400, 500, 600, 700]) => weights.map(w => font(family, `alegreya-sans-latin-${w > 500 ? 700 : w}-normal`, w, 'normal', more)).join('') + weights.map(w => font(family, 'alegreya-sans-latin-400-italic', w, 'italic', more)).join('');
  const shared = text('Alegreya Sans') + [400, 500, 600, 700, 800, 900].map(w => font('Cinzel', `cinzel-latin-${w > 600 ? 700 : 600}-normal`, w)).join('');
  const letters = {
    vassalia: '',
    agora: shared + text('Look Text', 'size-adjust:112%;') + text('Georgia', 'size-adjust:112%;') + text('Inter', 'size-adjust:112%;') + text('Cormorant Garamond', '', [400, 500]) + [600, 700].map(w => font('Cormorant Garamond', 'cinzel-latin-600-normal', w, 'normal', 'size-adjust:88%;') + font('Cormorant Garamond', 'alegreya-sans-latin-400-italic', w, 'italic')).join(''),
    yew: shared + text('Fell', 'size-adjust:103%;'),
  }[C.game];

  // ---------- on and off, and from one material to another ----------
  // the third sheet fits the look to this game, and the fourth is only for light stone with dark letters
  const style = t => Object.assign(document.createElement('style'), { textContent: t }), link = f => Object.assign(document.createElement('link'), { rel: 'stylesheet', href: new URL(`look/carved/${f}.css`, base).href });
  const sheets = [style(names()), style(letters), link(C.game), link('day-' + C.game)];
  for (const s of sheets) { s.dataset.uiStyle = ''; document.head.append(s); } // the mark keeps Agora's own painter from repainting them
  let ui = null, was = null;
  // Agora already knows how to wear a style. This one is added to its list while the look is on, and never saved as the player's choice.
  let mine = null; const fit = () => { if (C.game !== 'agora') return; const old = mine; mine = { name: 'This place', note: 'The same as the other window', ...P.agora, id: `../../../../../${new URL(CONCORD_FRAME(P, 'ui', base)).pathname.slice(1, -5)}` }; if (ui && old) ui.STYLES.splice(ui.STYLES.indexOf(old), 1, mine); }; fit();
  function wear() {
    const yes = on(), next = CONCORD_THEME(); if (next !== P.theme) { P = CONCORD_WEAR(n); sheets[0].textContent = names(); fit(); }
    if (yes) root.dataset.look = P.name; else delete root.dataset.look; if (yes && P.day) root.dataset.day = ''; else delete root.dataset.day; root.dataset.theme = P.theme;
    sheets.forEach((s, i) => { const show = yes && (i < 3 || P.day); s.disabled = !show; if (i > 1) s.media = show ? 'all' : 'not all'; });
    if (ui && mine) { if (yes) { if (!ui.current.startsWith('../')) was = ui.current; if (!ui.STYLES.includes(mine)) ui.STYLES.unshift(mine); ui.set(mine.id, false); } else if (ui.current.startsWith('../')) ui.set(was, false); }
    dispatchEvent(new CustomEvent('concord-look', { detail: P }));
  }
  if (mine) {
    Object.defineProperty(window, 'uiStyle', { configurable: true, get: () => ui, set(v) { ui = v; wear(); } });
    const put = Storage.prototype.setItem; Storage.prototype.setItem = function (k, v) { if (k === 'agora-ui-style' && v === mine.id) return; return put.call(this, k, v); };
  }
  wear();
  addEventListener('storage', e => { if (e.key === 'concord.look' || e.key === 'concord.theme' || e.key === null) wear(); });

  // The names that are given again have to come after the game's own, and the wall has to be in the page.
  document.addEventListener('DOMContentLoaded', () => {
    document.head.append(sheets[1]); sheets[1].disabled = !on();
    if (C.game === 'vassalia') return;
    const wall = document.createElement('div'); wall.id = 'concordWall'; wall.setAttribute('aria-hidden', 'true'); wall.innerHTML = '<i class="light"></i><i class="foot"></i><i class="head"></i>';
    (C.game === 'yew' && document.querySelector('.shade') || document.body.lastElementChild).after(wall);
  });
})();
