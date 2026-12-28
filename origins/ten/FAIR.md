# How hard Agora's six matches are

A simple scripted player plays whole matches with Agora's own rules. A person who plays well wins more often; what matters is the change from one row to the next. 960 matches for match 1 and 2,000 to 3,000 for matches 2 to 6, so a figure can be off by about three points for match 1 and two for the others.

| | Match 1 | With the shared rivals | Matches 2 to 6 |
|---|---|---|---|
| Before the new champions | 71 to 75% | | |
| With the first fifteen (29 Dec, 01:33) | 82% | | 36% |
| With `origins/fair.mjs` | 68% | 70% | 38% |
| The same, with all 27 still to come | | 72% | 39% |

The aim is about 71% for match 1 with the shared rivals in. Nobody has played it at this setting yet.

## What changed

- **Match 1's rivals wear items.** They begin with one item part and find another about two wild rounds in five. Before, they had none. It is Agora's own rule for matches 2 to 6, at a smaller size: `FIRST` in `origins/fair.mjs`.
- **Four new champions are level with the rest.** Sheri and Hurri won 72 fights in a hundred against others of their cost, the Bull of Heaven 67, the Face over the Door 35 and the Sea-horse 37 to 42. Now they win 45 to 53: `EVEN` in `origins/fair.mjs`.
- **Rivals in matches 2 to 6 find a tenth fewer parts,** because evening out the champions had made those matches about four points harder: `LESS`.
- **Every match has somebody to hunt your champion.** In matches 2 to 6 rivals come hunting for the champion you carry, from a short list of Agora's own. With 27 more champions in the draw, that list was sometimes empty and the match could not begin. Counted on 1,500 draws, one of the three lists was empty in none with today's champions, 3% with 7 more and 24% with all 27; now in none. `draw` in `origins/newcomers.js`.

## When new champions arrive

From `origins/ten`:

    for p in 0 1 2 3; do PART=$p JOIN=live node --import ./trial/hook.mjs trial/strong.mjs & done; wait

A new champion below 40 or above 60 wants a line in `EVEN`. Then match 1, fifteen matches with one draw of the shop; try some thirty draws:

    DRAW=7 NEW=saga SHARED=1 JOIN=live node --import ./trial/hook.mjs ../trial/play.mjs --map 1 --star 0 --games 15 --seed 7

`SHARED=1` seats the shared rivals and takes the health land can cost them at the start, which is the most it can do. `LATER=27` adds champions who are not built yet, with estimated numbers. `FAIR=0` leaves `fair.mjs` out.

## Speed

Three sets of fights in the real page, each twice with `fair.mjs` and twice without, taking turns: the page needed 6.1 thousandths of a second a frame with it and 6.2 without (one last run without was not finished). A fourth set, against main, came out about one thousandth longer; there the evened champions ended the fights sooner, so more of what was timed was the crowded start. It adds nothing to draw. Not timed on a real computer.
