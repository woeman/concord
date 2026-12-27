// The colours and carvings of the six places, one entry for each match. Everything Concord dresses reads them from here.
// A plain script: it only sets window.CONCORD_PLACES, so a page can use <script src> and a module can use import for its effect.
//
//   dark, deep, mid, soft, pale, light   the lacquer of panels, from the deepest shadow to the lightest tone
//   metal, shine, worn                   the metal of frames, its highlight, and its shadow side
//   accent                               the jewel. Small things only
//   glaze, glaze2                        the enamel of what is chosen, light end and dark end
//   press, ink                           the main button, and the letters on it
//   stone, water                         flat colours for a drawing of the place: its ground and its water
//   muted                                quiet words on the dark
//   drop                                 how far down Agora's title plaque a high-sitting face needs to go
//   face, size                           the lettering of large titles, and how much to scale it so the faces look equal
//   ui                                   where the frames are: 'irq' is Vassalia's own set, a path is one of Concord's
//   carved                               the newer, graver look (look/carved/, look/build/regalia.py). The other places still wear the first one
//   own                                  frames this place has in look/<name>/ instead: true for all of them, or a list
//   agora                                for Agora's painter: [hue, how much colour] of its panels, glow and trim
(root => {
  root.CONCORD_PLACES = [null,
    { n: 1, name: 'ur', ui: 'irq', own: true, carved: true, face: 'Cinzel', size: .92, // weathered limestone and slate, old bronze, a little worn lapis
      dark: '#090b10', deep: '#10131a', mid: '#181c26', soft: '#272d3b', pale: '#39425a', light: '#54607c', metal: '#b39a6b', shine: '#eadfc4', worn: '#6d5c3f', accent: '#6d8fb8', glaze: '#33507d', glaze2: '#1b2b47', press: '#a8793a', ink: '#f6eddb', stone: '#c9a873', water: '#1f6f8f', muted: '#b0b1ae', agora: { panel: [262, .22], glow: [75, .55], trim: [85, .5] } },
    { n: 2, name: 'hasankeyf', ui: 'tur', own: true, face: 'Cinzel', size: .94, // cold highland: wet grey stone, pewter and snowmelt
      dark: '#080b0f', deep: '#11161c', mid: '#1a2129', soft: '#29333e', pale: '#384653', light: '#52646f', metal: '#b9b7ae', shine: '#eceae1', worn: '#75746e', accent: '#58b9cf', glaze: '#2c7f96', glaze2: '#15424f', press: '#14789a', ink: '#f4fbff', stone: '#8d949a', water: '#4fa9c4', muted: '#a9b3ba', agora: { panel: [238, .28], glow: [215, .75], trim: [90, .22] } },
    { n: 3, name: 'hegra', ui: 'maps/saudi/ui', own: [], face: 'El Messiri', size: 1, drop: '13%', // red sandstone and desert gold
      dark: '#110905', deep: '#1c100a', mid: '#291810', soft: '#44291b', pale: '#5c3824', light: '#7d4e33', metal: '#ddb46c', shine: '#f6dba0', worn: '#96713a', accent: '#58c4b6', glaze: '#a8522a', glaze2: '#5a2812', press: '#c97a14', ink: '#fff6e2', stone: '#c4774a', water: '#3f9c96', muted: '#c9b49c', agora: { panel: [45, .62], glow: [185, .8], trim: [80, 1.15] } },
    { n: 4, name: 'susa', ui: 'maps/iran/ui', own: ['w-end'], face: 'El Messiri', size: 1, drop: '13%', // turquoise tile and saffron, high plateau
      dark: '#03121a', deep: '#061f2a', mid: '#092b39', soft: '#104457', pale: '#16576d', light: '#22788f', metal: '#dcae58', shine: '#f7dc9a', worn: '#96702f', accent: '#3cc6bf', glaze: '#137f9a', glaze2: '#0a4459', press: '#d06a0c', ink: '#fff6e2', stone: '#c2a878', water: '#1d93a3', muted: '#adbdc0', agora: { panel: [222, .7], glow: [190, 1], trim: [80, 1.15] } },
    { n: 5, name: 'babylon', ui: 'irq', own: true, face: 'Caesar Dressing', size: .96, // lapis battlements on baked brick, and palm green
      dark: '#050915', deep: '#0b1226', mid: '#121c39', soft: '#1b2c5b', pale: '#243d78', light: '#365a9c', metal: '#deb45c', shine: '#f5d991', worn: '#9a7634', accent: '#6fae5c', glaze: '#1c55bd', glaze2: '#0c2b6e', press: '#34702e', ink: '#fbf7e4', stone: '#a8623f', water: '#2b6f86', muted: '#b6b4bd', agora: { panel: [262, .95], glow: [142, .75], trim: [80, 1.15] } },
    { n: 6, name: 'qurna', ui: 'irq', own: true, face: 'El Messiri', size: 1, drop: '13%', // the marshes: reed green, silver, still water and mist
      dark: '#070d08', deep: '#0e180f', mid: '#162417', soft: '#243a26', pale: '#324f34', light: '#4d724d', metal: '#c4c5b2', shine: '#f0f1e2', worn: '#7e8070', accent: '#8fc3cb', glaze: '#3f7a48', glaze2: '#1f4226', press: '#3d8a92', ink: '#f6fffb', stone: '#8f9a63', water: '#9fc0c2', muted: '#b0bba9', agora: { panel: [140, .5], glow: [205, .6], trim: [105, .32] } },
  ];
  // carved places have fewer pieces: what the first look calls by one name may be another here, or nothing at all
  root.CONCORD_CARVED = { frame: 'panel', 'w-btn': 'w-rim', 'w-top': 'slab', 'w-wall': 'slab', 'w-ledge': 'w-parapet', pendant: 'w-stele', 'w-spl': 'swag', 'w-spr': 'swag', 'w-statue': 'swag', 'pillar-top': 'swag', 'pillar-mid': 'swag', 'pillar-foot': 'swag' };
  // where a frame is, from Concord's own address
  root.CONCORD_FRAME = (p, piece, base) => (piece = p.carved && root.CONCORD_CARVED[piece] || piece, new URL(p.own === true || p.own.includes(piece) ? `look/${p.name}/${piece}.webp` : p.ui.includes('/') ? `${p.ui}/${piece}.webp` : `../Anatolia/play/assets/ui/${p.ui}/${piece}.webp`, base).href);
})(globalThis);
