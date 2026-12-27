// What the five short battles share: how the lines are set out, and the words Yew's page asks for.
export const archers = (x, z, face = 0) => ({ unit: 'archers', x, z, face }), spears = (x, z) => ({ unit: 'menAtArms', x, z });
export const WIDE = [archers(-46, -3, -.24), archers(-28, -1, -.12), spears(-13, 0), archers(0, 2), spears(13, 0), archers(28, -1, .12), archers(46, -3, .24)];
export const NARROW = [archers(-31, -2, -.16), spears(-16, 0), archers(0, 2), spears(16, 0), archers(31, -2, .16)];
export const pool = army => ({ archers: army.filter(c => c.unit === 'archers').length, menAtArms: army.filter(c => c.unit === 'menAtArms').length, cart: 2 });
export const base = army => ({
  start: 60, stakesPerMan: 0, shop: ['arrows', 'reinforce'], stakeGap: 5, king: 'The Under-Scribe', army,
  weather: ['dry', 'dry', 'dry'], baggage: { x: 0, z: 56 }, carts: [{ x: -30, z: 21 }, { x: 30, z: 21 }],
  deploy: { pool: pool(army), zone: [-30, 16], stakeZone: [-30, 5], gap: 1.5, stakeSpacing: 1.1 },
});
