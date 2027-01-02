// The colours and carvings of the places, one entry for each match, and the materials a player can have them cut in.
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
    { n: 8, name: 'dhiban', // Moab: dark wine-brown, wheat gold, the red of Madaba's floors
      dark: '#150f10', deep: '#1c1415', mid: '#281b1c', soft: '#33211f', pale: '#4a302b', light: '#6e4a40', metal: '#c9a566', shine: '#f3e4bd', worn: '#8a6a3c', accent: '#d0705a', glaze: '#7a3028', glaze2: '#421a17', stone: '#b98a5c', water: '#3f8a88', muted: '#d2c3b1', agora: { panel: [25,.24], glow: [74,.55], trim: [80,.55] } },
    { n: 9, name: 'palmyra', // Tyrian purple, old gold, oasis turquoise
      dark: '#150a19', deep: '#1d0f22', mid: '#2f1a37', soft: '#392141', pale: '#4f3059', light: '#6c4876', metal: '#d9a64e', shine: '#f6dfa6', worn: '#a87434', accent: '#37b5ac', glaze: '#6a2f78', glaze2: '#371640', stone: '#d09a78', water: '#2f95a0', muted: '#cdbbc9', agora: { panel: [315,.3], glow: [74,.6], trim: [80,.6] } },
    { n: 10, name: 'megiddo', // pomegranate near black, olive bronze, worn ivory, fresh olive leaf
      dark: '#14060b', deep: '#1f0a12', mid: '#351320', soft: '#43192a', pale: '#5a2438', light: '#7a3247', metal: '#c9b27a', shine: '#f6ebcd', worn: '#8a7440', accent: '#a9c48a', glaze: '#4f6238', glaze2: '#28341c', stone: '#cdb483', water: '#2f9aa6', muted: '#cdbcb2', agora: { panel: [5,.26], glow: [80,.5], trim: [95,.45] } },
  ].map(p => p && { ...all, ...p });

  // The materials. The first is each place's own colours, as above. The others give one stone to every place, and the place keeps
  // its glaze, its sign and its beasts. day: light stone and dark letters. floor, land: how Agora's floor and Vassalia's board are
  // graded to sit in it. sea: what the map's water leans towards, how far, and how much it is lifted (maps/light.js).
  root.CONCORD_THEMES = {
    slate: { name: 'Slate' },
    basalt: { name: 'Basalt', floor: 'saturate(.42) sepia(.12) brightness(.87)', sea: ['#30352c', .85],
      dark: '#080807', deep: '#100f0e', mid: '#191715', soft: '#2a2622', pale: '#40392f', light: '#5e5342', metal: '#b08a50', shine: '#e6cc98', worn: '#6a5230', accent: '#c69a58', glaze: '#6b4d26', glaze2: '#33240f', letter: '#eedbb4', ink: '#f4e2bd', muted: '#b3a68e', agora: { panel: [75, .12], glow: [72, .48], trim: [78, .55] } },
    limestone: { name: 'Limestone', day: true, floor: 'saturate(.42) sepia(.12) brightness(.99)', land: 'saturate(.94) brightness(.98)', sea: ['#738078', .64, .05],
      dark: '#b7ad9e', deep: '#c2b7a7', mid: '#c7bdae', soft: '#afa491', pale: '#9d9282', light: '#887e70', metal: '#715a3e', shine: '#3e3025', worn: '#88755c', accent: '#73533a', glaze: '#70543f', glaze2: '#4d3527', letter: '#211e19', ink: '#f3ead8', muted: '#51483c', agora: { panel: [80, .08], glow: [72, .35], trim: [80, .35] } },
    clay: { name: 'Clay', floor: 'saturate(.48) sepia(.31) brightness(.93)', sea: ['#4a4a36', .8],
      dark: '#160c08', deep: '#22140d', mid: '#301d13', soft: '#4a2e1f', pale: '#614735', light: '#785743', metal: '#b79570', shine: '#e2c6a5', worn: '#785d43', accent: '#b28b61', glaze: '#6e4930', glaze2: '#3d291a', letter: '#f7e4c8', ink: '#fbe9cf', muted: '#c9ad92', agora: { panel: [52, .36], glow: [60, .48], trim: [68, .52] } },
    manuscript: { name: 'Manuscript', day: true, floor: 'saturate(.44) sepia(.28) brightness(.96)', land: 'sepia(.18) saturate(.88) brightness(.97)', sea: ['#90917d', .62, .12],
      dark: '#b8aa8d', deep: '#c3b594', mid: '#cdc09f', soft: '#b6a47f', pale: '#a3916c', light: '#8e7a58', metal: '#856336', shine: '#593c28', worn: '#95805c', accent: '#744932', glaze: '#744932', glaze2: '#4f3022', letter: '#2a2117', ink: '#f4e7c9', muted: '#554633', agora: { panel: [48, .3], glow: [70, .42], trim: [82, .48] } },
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
  // Marib and the three after it bring their own frames with their maps. Where one is missing, or for another material, a neighbour's stands in: [map folder, neighbour]
  const OWN_UI = { 7: ['yemen', 'qurna'], 8: ['jordan', 'hegra'], 9: ['palmyra', 'babylon'], 10: ['israel', 'hegra'] };
  const MARIB_UI = new Set(['frame','panel','band','bandv','rule-l','rule-r','medal','ring','cloth','canopy','crest','apron','pillar-top','pillar-mid','pillar-foot','pendant','swag','fringe','plaque','w-top','w-ledge','w-wall','w-spl','w-spr','w-tab','w-tab-on','w-end','w-tile','w-btn','w-rim']);
  root.CONCORD_FRAME = (p, piece, base) => {
    // The map's own new frames are used wherever supplied. Generic shared carvings fill the remaining slots.
    if (OWN_UI[p.n] && p.theme === 'slate' && MARIB_UI.has(piece)) return new URL(`maps/${OWN_UI[p.n][0]}/ui/${piece}.webp`, base).href;
    piece = ALIAS[piece] || piece;
    const name = OWN_UI[p.n]?.[1] || p.name;
    return new URL(p.theme === 'slate' || !p.theme ? `look/${name}/${piece}.webp` : `look/themes/${p.theme}/${OWN.has(piece) ? name + '/' : ''}${piece}.webp`, base).href;
  };
})(globalThis);
