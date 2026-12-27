// The Saudi Arabia map as data: territories, houses, councils and events. build.mjs turns this and the
// Natural Earth province borders into ../map.js. Where a fact came from is in ../SOURCES.md.

// province: Natural Earth's iso_3166_2 code. seats: [lon, lat] points. Every spot in a province goes to the nearest seat,
// so lines INSIDE a province are ours. The province borders are the real ones.
export const PROVINCES = {
  'SA-01': 'Riyadh', 'SA-02': 'Makkah', 'SA-03': 'Madinah', 'SA-04': 'Eastern Province', 'SA-05': 'Qassim', 'SA-06': 'Hail', 'SA-07': 'Tabuk',
  'SA-08': 'Northern Borders', 'SA-09': 'Jazan', 'SA-10': 'Najran', 'SA-11': 'Al Bahah', 'SA-12': 'Al Jawf', 'SA-14': 'Asir',
};

// Two corrections to Natural Earth and one repair at this scale. Each moves cells of one province into another inside a box [west, south, east, north].
// The towns named are listed in the receiving province by Saudipedia (and see TOWNS below).
export const FIXES = [
  { from: 'SA-12', to: 'SA-07', box: [34, 27, 36.9, 30.4], why: 'Haql and the Gulf of Aqaba are in Tabuk, not Al Jawf' },
  { from: 'SA-02', to: 'SA-14', box: [40, 17, 43, 18.7], why: 'Al Birk and its coast are in Asir, not Makkah' },
  { from: 'SA-11', to: 'SA-02', box: [40, 18.95, 41.2, 19.9], why: 'the coastal strip of Makkah Province beside Al Bahah is thinner than a cell here, so it is widened to stay whole' },
];
// towns that must land in the right province once the fixes are made
export const TOWNS = [['Haql', 34.99, 29.29, 'SA-07'], ['Umluj', 37.3, 25.06, 'SA-07'], ['Turaif', 38.66, 31.68, 'SA-08'], ['Dumat al-Jandal', 39.87, 29.81, 'SA-12'], ['Unaizah', 43.99, 26.09, 'SA-05'], ['Khaybar', 39.29, 25.68, 'SA-03'],
  ['Badr', 38.79, 23.78, 'SA-03'], ['Al Lith', 40.3, 20.17, 'SA-02'], ['Al Qunfudhah', 41.1, 19.13, 'SA-02'], ['Baljurashi', 41.56, 19.86, 'SA-11'], ['Al Makhwah', 41.44, 19.76, 'SA-11'], ['Al Birk', 41.56, 18.22, 'SA-14'],
  ['Khamis Mushait', 42.73, 18.3, 'SA-14'], ['Sabya', 42.63, 17.15, 'SA-09'], ['As Sulayyil', 45.57, 20.46, 'SA-01'], ['Afif', 42.92, 23.91, 'SA-01'], ['Jubail', 49.6, 27.0, 'SA-04'], ['Khafji', 48.45, 28.4, 'SA-04'], ['Baqa', 42.4, 27.9, 'SA-06'], ['Yadamah', 44.25, 18.6, 'SA-10']];

export const REGIONS = { HEJ: 'The Hejaz', NAJ: 'Najd', NOR: 'The North', SOU: 'The South', EAS: 'The East' };

// n name · in province · r region · pr product · res Food, Materials or Gold · h highland · a Arabic name · seats
export const LAND = [
  { n: 'Tabuk', in: 'SA-07', r: 'NOR', pr: 'Wheat and fruit', res: 'F', h: 1, a: 'تبوك', seats: [[36.57, 28.38], [35.6, 28.6]] },
  { n: 'Al Wajh', in: 'SA-07', r: 'NOR', pr: 'Fishing', res: 'F', h: 0, a: 'الوجه', seats: [[36.7, 26.3], [37.3, 25.3]] },
  { n: 'Tayma', in: 'SA-07', r: 'NOR', pr: 'Dates', res: 'F', h: 0, a: 'تيماء', seats: [[38.5, 27.63]] },
  { n: 'Sakaka', in: 'SA-12', r: 'NOR', pr: 'Olives', res: 'F', h: 0, a: 'سكاكا', seats: [[40.2, 29.9]] },
  { n: 'Al Qurayyat', in: 'SA-12', r: 'NOR', pr: 'Salt', res: 'M', h: 0, a: 'القريات', seats: [[37.4, 31.2]] },
  { n: 'Arar', in: 'SA-08', r: 'NOR', pr: 'Phosphate', res: 'M', h: 0, a: 'عرعر', seats: [[41.0, 30.95], [39.0, 31.6]] },
  { n: 'Rafha', in: 'SA-08', r: 'NOR', pr: 'Livestock', res: 'F', h: 0, a: 'رفحاء', seats: [[43.7, 29.5]] },
  { n: 'Hail', in: 'SA-06', r: 'NAJ', pr: 'Wheat', res: 'F', h: 1, a: 'حائل', seats: [[41.69, 27.52]] },
  { n: 'Buraydah', in: 'SA-05', r: 'NAJ', pr: 'Date trade', res: 'G', h: 0, a: 'بريدة', seats: [[43.97, 26.33]] },
  { n: 'AlUla', in: 'SA-03', r: 'HEJ', pr: 'Tourism', res: 'G', h: 1, a: 'العلا', seats: [[38.1, 26.6], [39.6, 26.2]] },
  { n: 'Yanbu', in: 'SA-03', r: 'HEJ', pr: 'Oil refining', res: 'M', h: 0, a: 'ينبع', seats: [[38.3, 24.2], [38.2, 25.0]] },
  { n: 'Al Mahd', in: 'SA-03', r: 'HEJ', pr: 'Gold mining', res: 'G', h: 0, a: 'المهد', seats: [[40.86, 23.5], [40.7, 24.7]] },
  { n: 'Jeddah', in: 'SA-02', r: 'HEJ', pr: 'Port trade', res: 'G', h: 0, a: 'جدة', seats: [[39.3, 21.6]] },
  { n: 'Taif', in: 'SA-02', r: 'HEJ', pr: 'Attar and pomegranates', res: 'G', h: 1, a: 'الطائف', seats: [[41.3, 21.5], [41.8, 22.3]] },
  { n: 'Al Qunfudhah', in: 'SA-02', r: 'HEJ', pr: 'Fish and grain', res: 'F', h: 0, a: 'القنفذة', seats: [[41.0, 19.4]] },
  { n: 'Al Bahah', in: 'SA-11', r: 'SOU', pr: 'Honey', res: 'F', h: 1, a: 'الباحة', seats: [[41.47, 20.0]] },
  { n: 'Abha', in: 'SA-14', r: 'SOU', pr: 'Mountain tourism', res: 'G', h: 1, a: 'أبها', seats: [[42.5, 18.22]] },
  { n: 'Bisha', in: 'SA-14', r: 'SOU', pr: 'Dates', res: 'F', h: 0, a: 'بيشة', seats: [[42.9, 19.9]] },
  { n: 'Jazan', in: 'SA-09', r: 'SOU', pr: 'Coffee', res: 'G', h: 0, a: 'جازان', seats: [[42.6, 16.9]] },
  { n: 'Najran', in: 'SA-10', r: 'SOU', pr: 'Copper', res: 'M', h: 1, a: 'نجران', seats: [[44.6, 17.6]] },
  { n: 'Sharurah', in: 'SA-10', r: 'SOU', pr: 'Livestock', res: 'F', h: 0, a: 'شرورة', seats: [[48.0, 18.1]] },
  { n: 'Riyadh', in: 'SA-01', r: 'NAJ', pr: 'Finance', res: 'G', h: 0, a: 'الرياض', seats: [[46.8, 24.7], [45.3, 26.0]] },
  { n: 'Al Kharj', in: 'SA-01', r: 'NAJ', pr: 'Dairy', res: 'F', h: 0, a: 'الخرج', seats: [[47.5, 23.3]] },
  { n: 'Al Dawadimi', in: 'SA-01', r: 'NAJ', pr: 'Silver and granite', res: 'M', h: 0, a: 'الدوادمي', seats: [[44.2, 24.2]] },
  { n: 'Wadi ad-Dawasir', in: 'SA-01', r: 'NAJ', pr: 'Wheat', res: 'F', h: 0, a: 'وادي الدواسر', seats: [[45.6, 20.9]] },
  { n: 'Dammam', in: 'SA-04', r: 'EAS', pr: 'Oil', res: 'M', h: 0, a: 'الدمام', seats: [[49.7, 26.2]] },
  { n: 'Jubail', in: 'SA-04', r: 'EAS', pr: 'Petrochemicals and steel', res: 'M', h: 0, a: 'الجبيل', seats: [[49.0, 27.2], [48.3, 28.1]] },
  { n: 'Al Ahsa', in: 'SA-04', r: 'EAS', pr: 'Dates', res: 'F', h: 0, a: 'الأحساء', seats: [[49.5, 24.3]] },
  { n: 'Hafar al-Batin', in: 'SA-04', r: 'EAS', pr: 'Sheep', res: 'F', h: 0, a: 'حفر الباطن', seats: [[46.2, 28.2]] },
  { n: 'Rub al Khali', in: 'SA-04', r: 'EAS', pr: 'Shaybah oil', res: 'M', h: 0, a: 'الربع الخالي', seats: [[52.6, 20.8], [50.0, 20.2]] },
];

// The two holy cities are on the map but outside the game: no house can hold them, tax them or fight over them.
export const SANCTUARIES = [{ n: 'Makkah', at: [39.95, 21.42] }, { n: 'Madinah', at: [39.61, 24.47] }];

export const KEYS = ['Riyadh', 'Dammam', 'Bisha'];

const i = n => { const k = LAND.findIndex(p => p.n === n); if (k < 0) throw new Error('no territory called ' + n); return k; };
const list = (...a) => a.map(i);

export const MAP = {
  id: 'sau', name: 'Saudi Arabia', title: 'Arabia 30', unit: 'territory', units: 'territories', bots: 3, alt: 'Arabic name',
  blurb: '30 territories in 13 provinces, from the wells of Tayma to the Empty Quarter.',
  hl: 'the western mountains and Jabal Shammar',
  houses: [
    { name: 'Nabataeans', cap: 'AlUla', col: '#e2473a', dk: '#7a1d15', blurb: 'Carved more than a hundred tombs into the sandstone at Hegra, near AlUla, about 2,000 years ago.' },
    { name: 'Kinda', cap: 'Wadi ad-Dawasir', col: '#9a5bd6', dk: '#43226a', blurb: 'Their capital was Qaryat al-Faw, a caravan city with wells and wall paintings on the edge of the Empty Quarter.' },
    { name: 'Gerrhaeans', cap: 'Jubail', col: '#2fb8a8', dk: '#0f4e47', blurb: 'Grew rich carrying incense from the Gulf. Their lost city may be the walled ruin at Thaj, inland from Jubail.' },
    { name: 'Al Rashid', cap: 'Hail', col: '#f07f1f', dk: '#6e3305', blurb: 'Emirs of Jabal Shammar, who ruled from Hail from the 1830s to 1921.' },
    { name: 'Qedar', cap: 'Sakaka', col: '#4f7be8', dk: '#1b2f6e', blurb: 'A tribal kingdom with queens. The Assyrians knew their stronghold as Adummatu, now Dumat al-Jandal near Sakaka.' },
    { name: 'Najranites', cap: 'Najran', col: '#e05a9d', dk: '#6a1a44', blurb: 'Kept a walled caravan city at Al-Ukhdud, where the incense road split in two.' },
    { name: 'Taymanites', cap: 'Tayma', col: '#e3b62e', dk: '#6b520a', blurb: 'An oasis people with their own script. Babylon’s king Nabonidus lived among them for about ten years.' },
    { name: 'Emirs of Asir', cap: 'Abha', col: '#79c843', dk: '#2d5713', blurb: 'Held the stone towers and terraces of the Asir highlands through much of the 1800s.' },
  ],
  gens: [
    ['alex', 'Nabonidus', 'King of Babylon who marched across the desert about 552 BC and took a string of oases, starting with Tayma.'],
    ['castle', 'Ghaliyya al-Baqmiyya', 'Rallied the defenders of Turabah in 1813 and drove off an Ottoman army sent from Egypt.'],
    ['belisarius', 'Samsi', 'Queen of the Arabs who fought Assyria in the 730s BC, lost, and kept her throne.'],
    ['momentum', 'Imru’ al-Qays ibn Amr', 'His tomb, dated AD 328, calls him king of the Arabs and says he drove his enemies to the gates of Najran.'],
    ['pincer', 'Mavia', 'Queen who raided Rome’s eastern provinces on several fronts in about 378, until Rome made peace on her terms.'],
    ['plunder', 'Antarah ibn Shaddad', 'Knight and poet of the tribe of Abs in the 500s, born to an enslaved mother.'],
    ['alp', 'Hujr Akil al-Murar', 'Drew the tribes of central Arabia into one kingdom under Kinda in the 400s.'],
    ['mehmed', 'Aelius Gallus', 'Roman governor of Egypt who took Najran in about 25 BC, then turned back, beaten by thirst and sickness.'],
  ],
  treas: [
    ['smith', 'Al-Muqaddasi', 'About 945–991. Geographer who walked Arabia’s roads and wrote down its ports, goods, weights and taxes.', 'The best divisions', '', 0],
    ['granary', 'Zubaydah', 'Died 831. She paid for wells and pools along the desert road from Kufa to Makkah, still called Darb Zubaydah.', 'The road of wells', '', 0],
    ['interest', 'Al-Hamdani', 'About 893–945. Wrote on gold and silver, how they are mined and refined, and a geography of Arabia.', 'The two precious metals', '', 0],
    ['tax', 'Abu Yusuf', '731–798. Baghdad’s chief judge, who wrote the Kitab al-Kharaj, the Book of Land Tax.', 'Book of Land Tax', '', 1],
    ['keynes', 'John Maynard Keynes', '1883–1946. Wrote The General Theory (1936): spend your way out of a slump.', 'The General Theory', 'Keynes', 1],
    ['ricardo', 'David Ricardo', '1772–1823. London stockbroker who set out comparative advantage (1817).', 'Comparative advantage', 'Ricardo', 1],
    ['malthus', 'Thomas Malthus', '1766–1834. Warned that population outruns food (1798).', 'Population trap', 'Malthus', 1],
    ['catchup', 'Adam Smith', '1723–1790. Scottish author of The Wealth of Nations (1776): the invisible hand.', 'The invisible hand', 'Smith', 1],
    ['hayek', 'Friedrich Hayek', '1899–1992. Austrian who saw prices as signals; wrote The Road to Serfdom (1944).', 'Prices as signals', 'Hayek', 1],
    ['friedman', 'Milton Friedman', '1912–2006. Monetarist: “inflation is always and everywhere a monetary phenomenon”.', 'Sound money', 'Friedman', 1],
  ],
  phil: [
    ['concord', 'Hatim al-Tai', 'Died about 578. Poet of the tribe of Tayy, near Hail. In the stories he gives away everything he owns to feed a guest.', 'The open tent', '', 0],
    ['virtue', 'Zuhayr ibn Abi Sulma', 'About 520–609. Poet who praised the two men who paid to end a long tribal war.', 'The cost of peace', 'Zuhayr', 0],
    ['confucius', 'Al-Kindi', 'About 801–873. “Philosopher of the Arabs”, from the line of Kinda. He said to take truth from wherever it comes.', 'Truth from anywhere', '', 0],
    ['khaldun', 'Ibn Khaldun', '1332–1406. His Muqaddimah (1377) traced how desert peoples found dynasties, and how comfort ends them.', 'Asabiyyah', '', 1],
    ['locke', 'Al-Farabi', 'About 872–950. Wrote The Virtuous City; called “the second teacher” after Aristotle.', 'The virtuous city', '', 1],
    ['hobbes', 'Al-Ghazali', '1058–1111. Left a famous post in Baghdad to travel and think; held that even a harsh ruler beats chaos.', 'Order before all', '', 1],
    ['codifier', 'Plato', 'About 428–348 BC. Wrote The Republic and The Laws.', 'The Laws', '', 1],
    ['machiavelli', 'Niccolò Machiavelli', '1469–1527. Florentine who wrote The Prince (1513): better to be feared than loved.', 'The Prince', 'Machiavelli', 1],
    ['mill', 'Al-Asma’i', 'About 740–828. Scholar of Basra who went to desert Arabs to record their words for horses, camels and plants.', 'Words of the desert', '', 0],
    ['rousseau', 'Jean-Jacques Rousseau', '1712–1778. Wrote The Social Contract (1762).', 'The general will', 'Rousseau', 1],
  ],
  ev: {
    dis: ['A flash flood tears down the wadi at', list('Jeddah', 'Taif', 'Bisha', 'Najran', 'Wadi ad-Dawasir', 'Jazan')],
    ban: 'Raiders wait at the wells',
    har: ['A heavy date harvest fills the oases', list('Al Ahsa', 'Buraydah', 'Tayma', 'Bisha', 'AlUla', 'Sakaka')],
    tra: ['Incense caravans water their camels at', list('Najran', 'Bisha', 'Taif', 'AlUla', 'Tayma', 'Tabuk')],
  },
};
