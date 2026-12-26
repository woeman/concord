// Yew's rules with this battle's own laid round them. play.js imports this in place of sim/battle.js.
import * as S from '../../../yew/sim/battle.js';
import { makeWorks } from './works.js';

export * from '../../../yew/sim/battle.js';
const W = makeWorks(S);
export const { step, startWave, sluiceReady, openSluice, worstRoad, flooding, courses, height } = W;
