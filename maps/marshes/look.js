(() => { const ID='ahw';
if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 10; EASY_RULES.HEAD[ID] = 0; }
if (typeof THEMES !== 'undefined') THEMES[ID] = { biome: { GHA: 'alluvial', EUP: 'alluvial', TIG: 'alluvial', HOR: 'marsh', QUR: 'alluvial', GUL: 'desert' }, build: 'mud', landmark: 'ziggurat', accent: '#4f7a4a', accent2: '#c9c79b', sea: ['#2a4f55', '#6f9a98', '#b9d2c9'] };
})();
