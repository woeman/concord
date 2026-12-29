# How hard Agora's six matches are

A simple scripted player plays whole matches with Agora's own rules. A person who plays well wins more often; what matters is the change from one row to the next. 960 matches for match 1 and 2,000 to 3,000 for matches 2 to 6, so a figure can be off by about three points for match 1 and two for the others.

| | Match 1 | With the shared rivals | Matches 2 to 6 |
|---|---|---|---|
| Before the new champions | 71 to 75% | | |
| With the first fifteen (29 Dec, 01:33) | 82% | | 36% |
| With `origins/fair.mjs` | 68% | 70% | 38% |
| The same, with all 27 still to come | | 72% | 39% |
| Eight more, 23 new champions in all, all evened out, with Agora's own parts in matches 2 to 6 | | | 40% |
| The same, `fair.mjs` set for 23 | | 70% | 36% |
| Four more, 27 in all, `fair.mjs` set for 27 | | 69% | 37% |
| Five more, 32 in all, `fair.mjs` set for 32 (42% for matches 2 to 6 before it was set) | | 70% | 37% |
| Five more, 37 in all, `fair.mjs` set for 37 (29% for matches 2 to 6 before it was set) | | 70% | 37% |
| Two more, 39 in all, `fair.mjs` set for 39 (33% for matches 2 to 6 before it was set) | | 70% | 37% |
| Two more, 41 in all, `fair.mjs` set for 41 (44% for matches 2 to 6 before it was set) | | 71% | 36% |
| All 42, `fair.mjs` as it is now (66% and 38% before it was set) | | 71% | 36 to 37% |

The aim is about 71% for match 1 with the shared rivals in. Nobody has played it at this setting yet.

## What changed

- **Match 1's rivals wear items.** They begin with one item part and find another in about one wild round in six (two in five until the 42nd champion came). Before, they had none. It is Agora's own rule for matches 2 to 6, at a smaller size: `FIRST` in `origins/fair.mjs`.
- **Sixteen new champions are level with the rest.** Sheri and Hurri won 72 fights in a hundred against others of their cost, the Bull of Heaven 67, the Face over the Door 35 and the Sea-horse 37 to 42. Now they win 43 to 55. Of the next eight, Og won 69 and the Tyrian dog 34 to 38; now 57 and 41. Litan won 66, now 51. The Fountain Leopard won 31 in mixed teams of five, now 41 (the builders' own test, with a different line-up, had it at 60). With 37 in, Behemoth won 72, now 56, and Ashmedai 38, now 46. The Re'em, the Gallu, the Camel, Illuyanka and the Masked Dancer had drifted a little and got small touches; they win 50 to 61. With all 42 in, Litan and the Phoenix came down again and the Sea-horse up; now 51, 53 and 47: `EVEN` in `origins/fair.mjs`.
- **Rivals in matches 2 to 6 find about as many parts as Agora gave them:** `MORE`, 1.02 with all 42 new champions. It was .9 with fifteen, 1.08 with 23, .92 with 27, 1.06 with 32, .87 with 37, .77 with 39 and .94 with 41. It moves up and down with who arrives, so measure with every group. MORE=1.2 in front of a trial tries another number.
- **Every match has somebody to hunt your champion.** In matches 2 to 6 rivals come hunting for the champion you carry, from a short list of Agora's own. With 27 more champions in the draw, that list was sometimes empty and the match could not begin. Counted on 1,500 draws, one of the three lists was empty in none with today's champions, 3% with 7 more and 24% with all 27; now in none. `draw` in `origins/newcomers.js`.

## When new champions arrive

From `origins/ten`:

    for p in 0 1 2 3; do PART=$p JOIN=live node --import ./trial/hook.mjs trial/strong.mjs & done; wait

A new champion below 40 or above 60 wants a line in `EVEN`. Then match 1, fifteen matches with one draw of the shop; try some thirty draws:

    DRAW=7 NEW=saga SHARED=1 JOIN=live node --import ./trial/hook.mjs ../trial/play.mjs --map 1 --star 0 --games 15 --seed 7

`SHARED=1` seats the shared rivals and takes the health land can cost them at the start, which is the most it can do. `LATER=27` adds champions who are not built yet, with estimated numbers. `FAIR=0` leaves `fair.mjs` out.

Each run draws one shop of twenty champions, and shops differ a lot. Use many draws with few matches each: eight draws of 20 matches once came out six points too high.

## Speed

Three sets of fights in the real page, each twice with `fair.mjs` and twice without, taking turns: the page needed 6.1 thousandths of a second a frame with it and 6.2 without. A fourth set, against main, came out about one thousandth longer; there the evened champions ended the fights sooner, so more of what was timed was the crowded start. It adds nothing to draw. Not timed on a real computer.
