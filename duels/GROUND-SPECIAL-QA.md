# Ground special private candidate — native browser QA

Status: **review only; no merge or publication.** The shared Peri/Mushussu
private presentation branch is the base. No combat data, simulation code,
stats, damage, targeting, timings or original GLBs changed. Scope is two
surviving opposing figures only; not a general multiplayer collision solver.

## Candidate motion
- Ziz remains predominantly grounded, follows native logical stance, and
  an ordinary melee preview uses a bounded signed contact correction against
  an estimated leg/hip surface (actual model bone projection, .82–1.15
  centre-spacing estimate; max .65 backwards).
- Fountain Leopard bounded stalk, short paw pounce (height .15), narrower
  visual reach and grounded recovery; no orbit. Authored cast remains native.
- Ibex straight charge and recover, no orbit or presentation lift for its
  ordinary charge; authored special jump remains native.

## Actual native browser proof
Chromium/software-rendering harness loaded original native Board, arena,
GLBs and registered signature modules. Fixed-step native renderer plus
simulation, not a mocked drawing. Test-only seeded per-tick presentation RNG
matches attack clip takes; sim RNG unaffected. Results:

| Case | Opponent | Deterministic events | Winner | Notes |
|---|---|---:|---|---|
| Ziz v2 | White Div | 290 steps identical | A | Both attack2 takes at sample. At .85s body-centre gap .888 vs baseline .363, intended proxy .82, 282 logged active proxy samples. Grounded. |
| Fountain Leopard v3 | White Div | 159 steps identical | B | Same attack2 sampled. At 2.60s gap .800 vs v2 1.019 and baseline .670; at 2.65s .749 vs .954 and .649. Second attack3 at 3.85s .659 vs .942 and .621. Pounce height .15. |
| Ibex initial charge | Kusarikku | 269 steps identical | A | Outgoing authored contact clock 132 samples. At .85s gap 1.196 vs baseline 1.240; at 1.0s .976 vs 1.131. Height unchanged. |

All checked cases: both original real models loaded and zero page/JS/model
HTTP errors. Ibex footage from before deterministic presentation RNG was
added, so its comparison proves simulation parity, not identical attack-clip
selection. Kusarikku's own native special jaw strike is not an ordinary attack
lunge; no claim that incoming authored special contact has been corrected.
Body centre and bone-projection spacing are visual proxies, not verified
physical mesh collision.

## 390px native animation timing
Ordinary rAF loop, 390×844 touch emulation, low quality, Chromium SwiftShader.
Contested software host — not a physical phone and not a performance pass.
15-second windows: Ziz 18 intervals 1.23 callbacks/s; Leopard 15 intervals
1.00/s; Ibex 12 intervals 0.90/s. All original models loaded, no browser
errors. No baseline timing under controlled hardware; no claim of regression
or practical handset FPS.

## Remaining gates
- Review short real sampled-frame clips (not continuous real-time capture).
- Integrate with other staged movement groups and exercise full campaign
  Round 2, multi-unit behavior and physical device performance.
- Verify authored special contact path, larger anatomy silhouettes, and
  compare actual handset performance. No release until Will's explicit yes.
