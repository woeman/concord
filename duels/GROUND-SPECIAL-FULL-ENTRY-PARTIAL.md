# Actual game-entry Round 2 gate — partial observed result

Scope: actual deployed Concord play entry, fresh synthetic test session and
pinned private route modules from 880b30e089ec66a2194471c42d36f76d4115eccc.
No site changes, merge or publication. Fresh seed 99, 390×844 browser.
Baseline was actual flat presentation; candidate actual native WebGL canvas.
Synthetic setup moved a native bench unit to board and replaced its cid with
Ziz (rank 1, 3/6). The actual game generated rivals. In both versions, each
battle kept the first real generated girtablilu opponent and disabled the
other PvE rivals (test-only hp=0/alive=false). This is not a natural game
playthrough; it isolates the intended two-survivor condition.

Observed browser output before cloud reset:
- Ziz baseline: actual round 1 → 2 → 3, 314 + 314 steps,
  winner A/A, each battle ends 15.700000000000088s.
- Ziz native candidate: actual round 1 → 2 → 3, same step counts,
  winner A/A and identical end times.
- The harness executed assert.deepEqual(baseline.output.qa, candidate.output.qa)
  and assert.deepEqual(baseline.initial.record, candidate.initial.record).
  It printed EXACT_TRACE_MATCH ziz.
- Both contexts: 0 JS errors and 0 HTTP error statuses; one identical
  optional shielded.webm navigation abort.
- Candidate served pinned duels board/motion/ground-special modules (asserted).
  Its canvas was 390×844; not a physical phone. Instrumentation wrapped
  Board.prototype.frame after construction and recorded zero callbacks,
  likely because the actual instance was bound earlier. Native profile
  callback execution is therefore **not verified** by this test.
- Fountain Leopard baseline reached planning/fixture setup; no round-two
  proof observed. Ibex R1/R2 not reached.

The cloud executor changed key and reset during continuation. The temporary
raw JSON trace files were lost before upload. The statement above is direct
observed tool output, not re-created or fabricated data. Do not substitute
this note for the missing raw trace archive. The reproducible script is
provided separately. Stop on unreliable actual browser; repeat in a stable
environment to obtain raw evidence, with hook installed before Board
construction if required. All earlier native isolated duel evidence remains
valid separately. No approval to release.
