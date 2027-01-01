// Loaded only by Concord's normal Agora door. Keep its native rules and the
// experimental Letters trial separate; the query is the original, unmapped URL.
import * as A from '../../Agora/bestiary/modes/js/agora/rules.js?own';
import { makeAutoFill } from './autofill.mjs';
import { makeChoiceSave } from './choice-save.mjs';
import { saveSlot } from '../../Agora/bestiary/js/edition.js';
import { withPeoples } from '../origins/ten/match.js';
export * from '../../Agora/bestiary/modes/js/agora/rules.js?own';

const browser = typeof document !== 'undefined';
const q = typeof location !== 'undefined' ? new URLSearchParams(location.search) : new URLSearchParams();
let joins = false;
const root = browser && document.documentElement;
// Keep the native button in the DOM: Agora's planning() uses it and
// Concord's traits/list.mjs recognises its normal tool strip by that button.
// The disabled-visible logic remains native; the redundant control itself is
// hidden and excluded from keyboard navigation in ordinary matches.
if (browser) {
  const style = document.createElement('style');
  style.textContent = 'html[data-concord-auto-fill] #tools [data-fill]{display:none!important}';
  document.head.append(style);
  const advice = document.getElementById('advice'), toast = document.getElementById('toast');
  if (advice) new MutationObserver(() => {
    if (!root.hasAttribute('data-concord-auto-fill')) return;
    const phrase = ' onto the board, or tap Fill to place your reserves.';
    if (advice.textContent.endsWith(phrase)) advice.textContent = advice.textContent.replace(phrase, ' onto the board.');
  }).observe(advice, {childList: true, characterData: true, subtree: true});
  if (toast) new MutationObserver(() => {
    const was = joins; joins = false;
    if (!was || !root.hasAttribute('data-concord-auto-fill')) return;
    if (toast.textContent.endsWith(' joins your bench.')) toast.textContent = toast.textContent.replace(/ joins your bench\.$/, ' joins your team.');
  }).observe(toast, {childList: true, characterData: true, subtree: true});
}

const R = makeAutoFill(withPeoples(A), { // Agora's rules, the ten peoples' gold over them, and the filling over both
  enabled: G => !G.setup?.lesson && !G.setup?.trial && !G.setup?.previewArena && q.get('auto') !== '1' && q.get('preview') !== '1',
  state: on => { if (root) root.toggleAttribute('data-concord-auto-fill', on); },
  bought: on => { joins = on; },
});
export const {buy, buyXP, place, toBench, sell} = R;
// The native view intentionally skips pending-choice persistence. Checkpoint
// only settled native decisions, after the ten-peoples and autofill layers
// finish and the link's round setter applies/postmarks its aid. Never save a
// live fight, preview, automated run or a standalone Agora game's storage.
const choices = makeChoiceSave({...A, restore: R.restore}, {
  enabled: G => !!globalThis.CONCORD?.session && CONCORD.game === 'agora' &&
    q.get('saves') === '1' && q.get('auto') !== '1' && q.get('preview') !== '1' &&
    !!G?.setup && !G.setup.lesson && !G.setup.trial && !G.setup.previewArena,
  storage: {getItem: k => localStorage.getItem(k), setItem: (k, v) => localStorage.setItem(k, v)}, key: saveSlot,
  warn: e => {
    console.warn('Concord could not save a pending choice:', e);
    const t = browser && document.getElementById('toast'), msg = 'Saving is unavailable on this device. Keep this page open.';
    if (t) { t.textContent = msg; t.classList.add('show'); setTimeout(() => { if (t.textContent === msg) t.classList.remove('show'); }, 4500); }
  },
});
export function newGame(setup) {
  const G = R.newGame(setup);
  // Native begin supplies its arena flags before its first modal is shown.
  // No user action or reload can run in between this microtask and that setup.
  if (choices.due(G)) queueMicrotask(() => { if (!globalThis.CONCORD?.match || CONCORD.match() === G) choices.keep(G); });
  return G;
}
// Native view records the finished battle's recap after the rules return,
// sometimes after an arena cinematic. Keep the immediate checkpoint above
// as protection during that cut, then refresh that same slot once the actual
// pending decision is on screen. This includes the just-recorded crew/recap
// and never re-runs a rule. Native ordinary shopping/Undo still owns its saves.
const choiceModal = browser && document.getElementById('modal');
if (choiceModal) new MutationObserver(() => {
  if (!choiceModal.classList.contains('show')) return;
  const G = globalThis.CONCORD?.match?.();
  if (G && choices.due(G)) choices.keep(G);
}).observe(choiceModal, {childList:true, subtree:true, attributes:true, attributeFilter:['class']});
export const restore = choices.restore;
export function answer(G, choice) {
  const due = choices.due(G), result = R.answer(G, choice);
  // A multistep market or a queue of consecutive cards is committed after
  // each accepted answer as well as the final answer. Opening Counsel keeps
  // its existing planning/Undo behaviour.
  if (due && result) choices.keep(G, true);
  return result;
}
export function startFight(G) {
  const round = G.round, result = R.startFight(G);
  if (!result && G.round !== round) choices.keep(G);
  return result;
}
export function finishFight(G) {
  const result = R.finishFight(G);
  if (result) choices.keep(G);
  return result;
}

// The planning-only preview has private negative unit IDs and no battle step.
// Match the temporary kin alias that battle.js already uses before native layers,
// but put the original data reference back before the inspector presents it.
import {on as forecastOrigins, kin as forecastKin} from '../origins/ten/lands.js';
export function applyLayers(G, B, side, p, specs) {
  if (!forecastOrigins || side !== 'A' || typeof B?.step === 'function' || !B?.units?.length || !B.units.every(u => u.side === 'A' && Number.isInteger(u.uid) && u.uid < 0))
    return A.applyLayers(G, B, side, p, specs);
  const aliases = B.units.filter(u => forecastKin.has(u.d.realm)).map(u => [u, u.d]);
  for (const [u, d] of aliases) u.d = {...d, realm: 'mesopotamia'};
  try { return A.applyLayers(G, B, side, p, specs); }
  finally { for (const [u, d] of aliases) u.d = d; }
}
