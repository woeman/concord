# Close pursuit – private visual prototype
Concord base `3197e02f22370d3c4bc95e37df1d43400284f59a`; Agora source inspected at `4c4ce2bd3f794ddbc10c3ef92b4d97df9f0e4f45`.

**Status:** source/fixture prototype. Not merged, not a full game's browser proof. User review required.

## Cause
Agora's Board.awaitFliers() calls meetGround() when a grounded attacker strikes a distant visible flier. winged-flight.js then blends the flier to its logical cell via drop/anchor. Peri's rapid orbit-to-podium return is therefore an intentional old presentation correction, not a change in board coordinates from the damage itself.
Mushussu uses a separate simulator rule: a guarding sortie emits a return timeline. The renderer's sortieTo() follows that timeline toward the home cell. We don't remove those simulation events.

## Candidate
Only when exactly one Peri or Mushussu and one grounded close-range opponent remain, retain the visible roamer's world position, ease to a close orbit, keep brief recoil in place, and add a bounded contact-follow for the ordinary melee swing. The two game units, their square coordinates, RNG, attack clocks, damage and results are untouched. Grounded and aerial special attacks still use their authored clips and schedulers. Other fights, original models, accessibility still mode, native Agora and unrelated Concord routes are unchanged. The Concord door only opts in with `duels=1`.

## Test
`node duels/motion.test.mjs`: frozen simulation-object fixture checks for both champions, bounded movement, melee contact, inactivity in reduced motion/multi-unit/ranged fights, and reset. These checks passed in V8, not actual WebGL.
Serve this repo beside **Agora** as usual, same-origin:
- `/concord/duels/review.html?species=peri` then `?species=peri&after=1`
- `/concord/duels/review.html?species=mushussu` then `?species=mushussu&after=1`
Each uses the real Board renderer, actual Agora model files, Concord data and combat wrappers, fixed camera / Sapphire Nocturne and seed 87. Wait until the **real models loaded** status enables Start duel, then click. Inspect visually, record before/after motion (no screenshots have been captured yet); `window.__duel` exposes model status, deterministic event/state trace, sampled world-body and home coordinates, winner and done flag. Compare `trace` and winner exactly; compare movement discontinuities and contact distance, and check that special effects, deaths, and final poses read. Run both desktop and reasonable reduced size before considering a wider rollout. This harness is not a full shell playthrough.

## Boundaries
No simulation file changes, no external upstream repo changes, no main updates, no global application to all fliers or full teams. The browser comparison and review are mandatory before rollout. 
