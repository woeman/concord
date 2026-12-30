# The Hint Council

Match 1 only. Will said yes on 30 December 2026. The proposal: https://claude.ai/artifact/347GFRV1oD9cY948w7X4Zm

**What it does.** Hint (or H) opens a small panel. Three officers each name one legal move and its cost. Point at a line and the land is ringed on the map; press it and the land's own card opens, where you play it. "What are they arguing about?" says what you can afford together and asks one question. "Just show me one move" is Vassalia's own hint. Nothing is played for you and it never opens by itself.

| File | What |
|---|---|
| `mind.js` | The officers' picks and every sentence. No screen code |
| `forecast.js` | The Far-sighted forecast: rivals' next turns, 160 times, in a worker |
| `panel.js`, `council.css` | The panel. Its place is found by `link/clear.js` |
| `link/vassalia.js` | `counsel()`: the level. One win in Agora up, two losses in a row down |

**Levels.** Plain is always there: moves, costs, odds, danger, trades. Clear adds what a move should earn and who could undo it. Far-sighted adds the forecast. The answer "The tablets" keeps it at Clear or better.

**Rules to keep.**
- Real thinkers never speak. The Under-Scribe asks "after" them. The officers are titles with signs, not Vassalia's named advisers.
- No officer names a move that can't be made now. One with nothing to say says so.
- Obeying one officer all game must be worse than the plain hint. Over 1,000 quick games as Ur: hint 61%, Treasurer 23%, Marshal 25%, Chancellor 50%. The Chancellor scored 56% to 59% until 1-point moves were taken from him early in the game.
- A forecast uses its own dice. In six real games it said 96% of lands would be kept, and 95% were.
- Quick games switch research and pacts off, so the Chancellor looks after the final score instead.

**Tests.** `node tests/council.mjs` (no screen, about 10 seconds) and `node tests/link/council.mjs` (the real game; PART=one,levels,forecast,old,sizes).

**Not checked.** A person playing, Safari, Will's Mac.

**To another match:** give `play/door.js` its map and `council()` in `link/vassalia.js` its number, and run the first test on that map. On Turkey's big map the first sketch of the Chancellor was too strong.
