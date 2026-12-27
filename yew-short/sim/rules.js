// Yew's rules with these battles' own laid round them. over/play.js imports this in place of sim/battle.js.
import * as S from '../over/sim/battle.js';
import { makeWorks } from './works.js';

export * from '../over/sim/battle.js';
export const { step, startWave, actReady, act, actGood } = makeWorks(S);
