// Two full teams from a real late round, and who would join them if there were more places. node --import ./hook.mjs armies.mjs > out/armies.json
import * as R from '../../../Agora/bestiary/modes/js/agora/rules.js';
import { encounter } from '../../../Agora/bestiary/modes/js/saga-progress.js';
const G = R.newGame({ layers: encounter(3).layers, region: 'mideast', quick: true, saga: true, sagaMap: 3, seed: 41 }), me = R.you(G);
for (let i = 0; i < 80 && G.round < 25; i++) { me.gold += 3; for (const q of G.players) q.hp = Math.max(q.hp, 40); R.autoTurn(G); if (R.startFight(G)) R.finishFight(G); }
const keep = u => ({ cid: u.cid, star: u.star, items: [] }), rich = G.players.slice(1).sort((a, b) => b.roster.length - a.roster.length)[0];
process.stdout.write(JSON.stringify({ lvl: 9, mine: [...me.board, ...me.bench].map(keep), theirs: rich.roster.map(keep) }));
