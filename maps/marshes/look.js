(() => {
  const ID = 'ahw', HERE = typeof document !== 'undefined' && document.currentScript ? new URL('.', document.currentScript.src).href : '';
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 10; EASY_RULES.HEAD[ID] = 0; }
  if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { GHA: 'ahw-field', EUP: 'ahw-bank', TIG: 'ahw-field', HOR: 'ahw-reed', QUR: 'ahw-grove', GUL: 'ahw-salt' }, build: 'mud', landmark: 'ziggurat', accent: '#4f7a4a', accent2: '#c9c79b', sea: ['#4f716c', '#6d918b', '#8fb3ac'] };
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID] = { 'Abu al-Khasib': 'ahw-grove', Basra: 'ahw-grove', 'Suq al-Shuyukh': 'ahw-grove', Majnoon: 'ahw-reed', 'Al-Tayyib': 'ahw-salt', 'Ali al-Gharbi': 'ahw-bank' };
  if (typeof MODELS3D !== 'undefined' && MODELS3D.versions && MODELS3D.need) {
    const v = MODELS3D.versions, need = MODELS3D.need;
    MODELS3D.versions = (id, piece) => id === ID ? (piece === 'shrine' || piece === 'sign' ? [] : v('irq', piece)) : v(id, piece);
    MODELS3D.need = id => id !== ID ? need(id) : Promise.resolve(need('irq')).then(() => { if (MODELS3D.onReady) MODELS3D.onReady(ID); });
  }
  // the board: models.js sculpts, board.js sets them in place. Written into the page so they load in order, before the game starts
  if (HERE && typeof THREE !== 'undefined') document.write(`<script src="${HERE}models.js"><\/script><script src="${HERE}board.js"><\/script>`);
})();
