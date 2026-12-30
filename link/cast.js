// The rivals the two games share in match 1. You are Ur. Two powers hold land in Iraq and also sit at Agora's table; a third
// sits at the table only. Names, capitals and colours are the ones Vassalia's Iraq map uses, and so are the coats of arms.
// The page that starts a session picks the cast (shell/shell.js) and keeps it there, so both games agree whichever opens first.
// A session with no cast, and either game on its own, keeps the rivals that game always had.
//   ruler   a real or legendary ruler of that power. They never speak: Agora gives no lines to anyone who really lived.
//           Nobody here is also an adviser in Vassalia's Iraq, so nobody serves two houses.
//   realm, kind   the homeland and class they buy first in Agora
//   people        the homeland instead, in a match at Ur that counts Sumer and Babylon apart (origins/ten/iraq.js)
//   origin        the homeland instead, in a match that opens the ten peoples (origins/ten/lands.js)
(() => {
  const C = window.CONCORD ||= {};
  C.CAST = {
    irq0: { name: 'Babylonians', the: 'the Babylonians', capital: 'Babil', col: '#e2473a', ruler: 'Nabopolassar', realm: 'mesopotamia', people: 'babylon', kind: 'serpent' },
    irq1: { name: 'Assyrians', the: 'the Assyrians', capital: 'Nineveh', col: '#9a5bd6', ruler: 'Sennacherib', realm: 'mesopotamia', people: 'babylon', kind: 'guardian' },
    irq3: { name: 'Abbasids', the: 'the Abbasids', capital: 'Baghdad', col: '#f07f1f', ruler: 'Al-Mansur', realm: 'arabia', origin: 'babylon', kind: 'winged' },
    irq4: { name: 'Adiabene', the: 'Adiabene', capital: 'Erbil', col: '#4f7be8', ruler: 'Queen Helena', realm: 'persia', origin: 'persians', kind: 'winged' },
    irq5: { name: 'Characene', the: 'Characene', capital: 'Basra', col: '#e05a9d', ruler: 'Hyspaosines', realm: 'arabia', origin: 'sumer', kind: 'trickster' },
    irq6: { name: 'Uruk', the: 'Uruk', capital: 'Muthanna', col: '#e3b62e', ruler: 'Enmerkar', realm: 'mesopotamia', people: 'sumer', kind: 'beast' },
    irq7: { name: 'Babans', the: 'the Babans', capital: 'Sulaymaniyah', col: '#79c843', ruler: 'Ibrahim Pasha', realm: 'persia', origin: 'persians', kind: 'beast' },
  };
  const PAIRS = [['irq1', 'irq7'], ['irq0', 'irq4']]; // the two pairs Vassalia itself puts on the map when you are Ur
  C.pickCast = (random = Math.random) => {
    const land = PAIRS[Math.floor(random() * PAIRS.length)], rest = Object.keys(C.CAST).filter(id => !land.includes(id));
    return { land: [...land], table: rest[Math.floor(random() * rest.length)] };
  };
  // this session's cast, or null: only when both games are being played
  C.cast = () => { const s = C.session_?.(), c = s?.cast; return c && s.games?.includes('vassalia') && s.games.includes('agora') && [...c.land, c.table].every(id => C.CAST[id]) ? c : null; };
  C.crestOf = id => new URL(`../Anatolia/play/assets/houses/${id}/crest-192.webp`, C.base || new URL('./', document.baseURI)).href;
})();
