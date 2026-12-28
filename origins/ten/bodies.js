// The numbers of a champion's fight, when its entry in list.json does not give them. The kind of power sets its shape, the cost its size.
// A champion Agora or Concord already has keeps its own numbers. numbers.js then evens everybody out (trial/even.mjs writes it).
import {NUMBERS} from './numbers.js';
const POWER = { // shape, then how hard at each cost
  taunt:    [{r: 2, dur: 3},          [220, 270, 340, 420, 520]],  stomp:  [{r: 1, taunt: 2},          [130, 155, 185, 220, 270]],
  cleave:   [{},                      [130, 165, 200, 245, 310]],  blink:  [{},                        [170, 215, 270, 340, 430]],
  drain:    [{},                      [150, 185, 235, 300, 380]],  multi:  [{n: 3},                    [90, 115, 145, 180, 230]],
  storm:    [{r: 1, stun: .4},        [100, 125, 155, 195, 250]],  silence: [{stun: .6},               [130, 160, 195, 240, 300]],
  web:      [{stun: .8},              [100, 125, 155, 195, 250]],  heal:   [{n: 2},                    [110, 135, 165, 205, 260]],
  charge:   [{stun: 1},               [150, 190, 235, 290, 370]],  strike: [{stun: .8},                [160, 200, 250, 310, 400]],
  leap:     [{stun: .6},              [160, 200, 250, 310, 400]],  roots:  [{stun: .8},                [90, 115, 145, 180, 230]],
  devour:   [{exec: .22},             [150, 190, 240, 300, 380]],  stampede: [{stun: .8},              [130, 165, 210, 280, 350]],
  shield:   [{r: 1},                  [110, 140, 175, 215, 270]],  scream: [{r: 2, weak: .3},          [90, 110, 135, 170, 215]],
  row:      [{stun: .5},              [90, 110, 130, 165, 210]],   chain:  [{n: 3},                    [90, 110, 130, 165, 210]],
  blind:    [{miss: .4, dur: 3},      [60, 75, 100, 130, 170]],    cloud:  [{r: 1, dur: 4},            [35, 45, 60, 80, 100]],
  hydra:    [{n: 2},                  [100, 125, 160, 200, 260]],  haste:  [{dur: 4},                  [.25, .3, .35, .4, .5]],
  clone:    [{},                      [.5, .55, .6, .65, .7]],
};
const ROLE = {bulwark: 'taunt', juggernaut: 'stomp', brawler: 'cleave', assassin: 'blink', devourer: 'drain', hunter: 'multi', sorcerer: 'storm', hexer: 'silence', trapper: 'web', mystic: 'heal'};
const REACH = {hunter: 2, sorcerer: 3, hexer: 2, trapper: 2, mystic: 3};
// x: an entry of the list. was: the same champion as Agora or Concord has it now, if they do
export function fill(x, was) {
  const {kind, ab = {}, made, sure, source, stars, ...own} = x, type = ab.type || ROLE[x.role], [shape, p] = POWER[type];
  const same = was?.ab?.type === type, power = {name: x.name || x.id, txt: '{p}', ...shape, type, p: p[x.cost - 1], ...ab, ...(same ? was.ab : {})};
  const d = {name: x.id, vellum: 'x', myth: source || '', look: ['#888', '#aaa'], range: REACH[x.role] || 1, hpMul: was?.hpMul || 1, atkMul: was?.atkMul || 1, ...(was || {}), ...own, kinds: [kind], ab: power};
  const k = NUMBERS[x.id] || 1; // one number for the whole champion: half of it in body and blows, all of it in its power
  if (k !== 1) { d.hpMul *= Math.sqrt(k); d.atkMul *= Math.sqrt(k); power.p = power.p < 2 ? Math.round(power.p * k * 100) / 100 : Math.round(power.p * k); }
  return d;
}
