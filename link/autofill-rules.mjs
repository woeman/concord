// Loaded only by Concord's normal Agora door. Keep its native rules and the
// experimental Letters trial separate; the query is the original, unmapped URL.
import * as A from '../../Agora/bestiary/modes/js/agora/rules.js?own';
import { makeAutoFill } from './autofill.mjs';
import { withPeoples } from '../origins/ten/match.js';
export * from '../../Agora/bestiary/modes/js/agora/rules.js?own';

const browser = typeof document !== 'undefined';
const q = browser ? new URLSearchParams(location.search) : new URLSearchParams();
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
export const {newGame, restore, buy, buyXP, answer, place, toBench, sell, startFight, finishFight} = R;
