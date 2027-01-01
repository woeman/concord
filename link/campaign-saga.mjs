// Public Concord campaigns are intentionally open; no fabricated wins or
// unlock storage. Keep all native Saga progress, records and arrivals.
import * as Native from '../../Agora/bestiary/modes/js/saga-progress.js?own';
export * from '../../Agora/bestiary/modes/js/saga-progress.js?own';
export function playable(n, won=Native.wins()){
  const access=globalThis.CONCORD?.campaignAccess, mode=Native.encounter(n)?.mode;
  return !!(access && access.n===n && access.mode===mode && globalThis.CONCORD?.game==='agora') || Native.playable(n,won);
}
