// The colours and carvings of the six places, one entry for each match, and the materials a player can have them cut in.
// Everything Concord dresses reads them from here.
// A plain script: it only sets names on window, so a page can use <script src> and a module can use import for its effect.
//
//   dark, deep, mid, soft, pale, light   the field of panels, from the deepest shadow to the lightest tone
//   metal, shine, worn                   thin lines, their highlight, and their shadow side
//   letter, muted                        words on that field, and quiet ones
//   accent                               the jewel. Small things only
//   glaze, glaze2                        the glaze of what is chosen, light end and dark end
//   press, ink                           the main button, and the letters on it
//   stone, water                         flat colours for a drawing of the place: its ground and its water
//   agora                                for Agora's painter: [hue, how much colour] of its panels, glow and trim
(root => {
  const all = { face: 'Cinzel', size: .92, press: '#a8793a', ink: '#f6eddb', letter: '#efe6d2' };
  root.CONCORD_PLACES = [null,
    { n: 1, name: 'ur', // weathered limestone and slate, old bronze, a little worn lapis
      dark: '#090b10', deep: '#10131a', mid: '#181c26', soft: '#272d3b', pale: '#39425a', light: '#54607c', metal: '#b39a6b', shine: '#eadfc4', worn: '#6d5c3f', accent: '#6d8fb8', glaze: '#33507d', glaze2: '#1b2b47', stone: '#c9a873', water: '#1f6f8f', muted: '#b0b1ae', agora: { panel: [262, .22], glow: [75, .55], trim: [85, .5] } },
    { n: 2, name: 'hasankeyf', // cold highland: grey stone, pewter and snowmelt
      dark: '#090c0e', deep: '#12171a', mid: '#1b2225', soft: '#2a3337', pale: '#3c474b', light: '#57646a', metal: '#a9a592', shine: '#e6e3d6', worn: '#6b695e', accent: '#7fb0b8', glaze: '#2f5f69', glaze2: '#193238', stone: '#8d949a', water: '#4fa9c4', muted: '#a9b0b0', agora: { panel: [225, .14], glow: [75, .5], trim: [90, .3] } },
    { n: 3, name: 'hegra', // red sandstone, umber and desert gold
      dark: '#0e0806', deep: '#1a100c', mid: '#271812', soft: '#3e271d', pale: '#563829', light: '#795140', metal: '#c29a62', shine: '#f0d9ae', worn: '#7d5e3a', accent: '#c98a62', glaze: '#7c3a24', glaze2: '#421d12', stone: '#c4774a', water: '#3f9c96', muted: '#c2ad98', agora: { panel: [45, .4], glow: [70, .6], trim: [78, .6] } },
    { n: 4, name: 'susa', // pale stone, deep green-blue and old turquoise
      dark: '#060c0d', deep: '#0d1718', mid: '#152325', soft: '#22373a', pale: '#314c50', light: '#4a6a6e', metal: '#b89a63', shine: '#efdcb4', worn: '#70593a', accent: '#6fb0ac', glaze: '#245f62', glaze2: '#123435', stone: '#c2a878', water: '#1d93a3', muted: '#adb5b0', agora: { panel: [200, .32], glow: [75, .55], trim: [82, .6] } },
    { n: 5, name: 'babylon', // baked brick, worn lapis, palm green
      dark: '#090a10', deep: '#11131c', mid: '#1a1d2a', soft: '#292e42', pale: '#3b425d', light: '#566080', metal: '#b8965c', shine: '#efdbb0', worn: '#725938', accent: '#8fae7a', glaze: '#2e4674', glaze2: '#182542', stone: '#a8623f', water: '#2b6f86', muted: '#b4b1b0', agora: { panel: [268, .24], glow: [70, .6], trim: [80, .65] } },
    { n: 6, name: 'qurna', // the marshes: reed green, silver, still water
      dark: '#080b08', deep: '#111811', mid: '#1a231b', soft: '#29362a', pale: '#3b4b3c', light: '#576b58', metal: '#aeab90', shine: '#eae8d4', worn: '#6d6c58', accent: '#96bcb8', glaze: '#3d6144', glaze2: '#203524', stone: '#8f9a63', water: '#9fc0c2', muted: '#afb5a6', agora: { panel: [150, .22], glow: [80, .5], trim: [100, .4] } },
    { n: 7, name: 'marib', // Sheba: green terraces, irrigation turquoise, worn red stone
      dark: '#091b1d', deep: '#102729', mid: '#163639', soft: '#20484b', pale: '#31595a', light: '#58756a', metal: '#d4aa6c', shine: '#f4e5c3', worn: '#ac763d', accent: '#42b9b0', glaze: '#206363', glaze2: '#123839', stone: '#a55339', water: '#2b989e', muted: '#b9c2b7', agora: { panel: [158,.28], glow: [74,.55], trim: [80,.5] } },
  ].map(p => p && { ...all, ...p });

  // The materials. The first is each place's own colours, as above. The others give one stone to every place, and the place keeps
  // its glaze, its sign and its beasts. day: light stone and dark letters. floor, land: how Agora's floor and Vassalia's board are
  // graded to sit in it. sea: what the map's water leans towards, how far, and how much it is lifted (maps/light.js).
  root.CONCORD_THEMES = {
    slate: { name: 'Slate' },
    basalt: { name: 'Basalt', floor: 'saturate(.4) sepia(.18) brightness(.88)', sea: ['#30352c', .85],
      dark: '#080807', deep: '#100f0e', mid: '#191715', soft: '#2a2622', pale: '#40392f', light: '#5e5342', metal: '#b08a50', shine: '#e6cc98', worn: '#6a5230', accent: '#c69a58', glaze: '#6b4d26', glaze2: '#33240f', letter: '#eedbb4', ink: '#f4e2bd', muted: '#b3a68e', agora: { panel: [75, .12], glow: [72, .7], trim: [78, .8] } },
    limestone: { name: 'Limestone', day: true, floor: 'saturate(.42) sepia(.2) brightness(1.08)', sea: ['#6b7568', .75, .12],
      dark: '#cbc0aa', deep: '#d5cbb6', mid: '#ddd4c1', soft: '#c2b69e', pale: '#b0a38a', light: '#978a72', metal: '#7a5e3a', shine: '#4a3420', worn: '#8f7d5e', accent: '#7a4a28', glaze: '#8a5a34', glaze2: '#5a3820', letter: '#2a2219', ink: '#f8efdc', muted: '#574c3d', agora: { panel: [80, .1], glow: [72, .6], trim: [80, .5] } },
    clay: { name: 'Clay', floor: 'saturate(.55) sepia(.42) brightness(.96)', sea: ['#4a4a36', .8],
      dark: '#160c08', deep: '#22140d', mid: '#301d13', soft: '#4a2e1f', pale: '#69442f', light: '#8c6146', metal: '#c69468', shine: '#f0d2ac', worn: '#80553a', accent: '#d08c58', glaze: '#7c4626', glaze2: '#40220f', letter: '#f7e4c8', ink: '#fbe9cf', muted: '#c9ad92', agora: { panel: [52, .6], glow: [60, .9], trim: [68, .8] } },
    manuscript: { name: 'Manuscript', day: true, floor: 'saturate(.5) sepia(.38) brightness(1.1)', land: 'sepia(.28) saturate(.86) contrast(.98)', sea: ['#b3b391', .8, .5],
      dark: '#e2d1ac', deep: '#e6d7b6', mid: '#ecdfc2', soft: '#d2bd92', pale: '#bfa777', light: '#a58c5c', metal: '#9a6f2c', shine: '#7a2a1a', worn: '#a88a54', accent: '#8c2c1c', glaze: '#8c2c1c', glaze2: '#5a160e', letter: '#33200f', ink: '#fbeccb', muted: '#5f4a31', agora: { panel: [48, .7], glow: [70, 1], trim: [82, 1] } },
  };
  // localStorage 'concord.theme' is the player's choice of material
  root.CONCORD_THEME = () => { let t; try { t = localStorage.getItem('concord.theme'); } catch { /* closed */ } return root.CONCORD_THEMES[t] ? t : 'slate'; };
  // a place, as it looks in a material: its colours, and where its pieces are
  root.CONCORD_WEAR = (n, theme = root.CONCORD_THEME()) => {
    const p = root.CONCORD_PLACES[n] || root.CONCORD_PLACES[1], t = root.CONCORD_THEMES[theme], own = theme === 'slate' || p.n === 1 ? {} : { accent: t.day ? p.glaze : p.accent, glaze: p.glaze, glaze2: p.glaze2 };
    return { floor: 'none', land: 'none', ...p, ...t, ...own, theme, name: p.name, title: t.name, day: !!t.day };
  };
  // The first look's names for things, and what stands for them now. swag is an empty picture.
  const ALIAS = { frame: 'panel', 'w-btn': 'w-rim', 'w-top': 'slab', 'w-wall': 'slab', 'w-ledge': 'w-parapet', pendant: 'w-stele', 'w-spl': 'swag', 'w-spr': 'swag', 'w-statue': 'swag', 'pillar-top': 'swag', 'pillar-mid': 'swag', 'pillar-foot': 'swag' };
  // within a material, the pieces that differ from place to place (OWN in look/build/regalia.py)
  const OWN = new Set(['panel', 'w-frieze', 'medal', 'crest', 'apron', 'band', 'bandv', 'w-end', 'w-parapet', 'w-stele', 'standard']);
  // where a piece is, from Concord's own address
  const MARIB_UI = new Set(['frame','panel','band','bandv','rule-l','rule-r','medal','ring','cloth','canopy','crest','apron','pillar-top','pillar-mid','pillar-foot','pendant','swag','fringe','plaque','w-top','w-ledge','w-wall','w-spl','w-spr','w-tab','w-tab-on','w-end','w-tile','w-btn','w-rim']);
  root.CONCORD_FRAME = (p, piece, base) => {
    // The map's own new frames are used wherever supplied. Generic shared carvings fill the remaining slots.
    if (p.n === 7 && p.theme === 'slate' && MARIB_UI.has(piece)) return new URL(`maps/yemen/ui/${piece}.webp`, base).href;
    piece = ALIAS[piece] || piece;
    const name = p.n === 7 ? 'qurna' : p.name;
    return new URL(p.theme === 'slate' || !p.theme ? `look/${name}/${piece}.webp` : `look/themes/${p.theme}/${OWN.has(piece) ? name + '/' : ''}${piece}.webp`, base).href;
  };
})(globalThis);
