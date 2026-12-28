# Phoenicia for Vassalia (Lebanon, encounter 5)

**State: first version, 28 December 2026. On a branch, not live. Will has not seen it yet.**
It opens at `play/?game=vassalia&map=phe`, or at `maps/phoenicia/index.html` on its own. It is not on the places list in `shell/places.js`, so no encounter opens it yet.

## What it is
29 lands, 6 regions, 8 houses. The player is the Tyrians. Ports by name: Arwad, Byblos, Berytus, Sidon, Sarepta, Tyre. The Cedars are inland under the snow. Sea roads run to Kition on Cyprus, and two more leave the board for Carthage and Gadir. Those two are drawn on the water only: the sea trade rules can use them, but nothing happens on them today.

## Bent on purpose
- **Tyre and Arwad** are drawn far larger than life and further out, so that they can be held and seen. The causeway of 332 BC is left out, because this is Tyre before Alexander.
- **The east of Cyprus** is brought nearer (0.8 degrees east, 0.4 south).
- **Lines between lands** are ours, drawn by nearness. They are not districts.
- **Rivers and snow ridges** were placed by eye against well-known towns, not traced from survey data.
- **Different ages stand together:** Baalbek and Berytus are Roman, Anjar is Umayyad, Beaufort and Sidon's sea castle are Crusader. The chronicle gives each its date.
- The game trims neighbours to a rim with sea beyond, which would put a sea at Damascus. `beyond()` in `look.js` carries the land on instead.

## Fairness (`tests/iran/balance.mjs maps/phoenicia/map.js phe 1500`)
Normal game: the strongest house wins 1.37 times its share (1.25 in an earlier run of 4,000). Tyrians 34% where even is 25%. Quick game following the hints: Tyrians 63%. The head start is already set at -1.

## Checked
- `tests/iran/check.mjs`: all sound. Smallest land Arwad, 89 cells.
- `tests/footing.mjs phe`: one mountain in Hermon leans over its edge. Sights are not covered by that test; they were looked at by eye, and the sea walls of Tyre and Arwad meet the shore on purpose.
- Weight, counted in a cloud browser with no graphics card: about 443,000 triangles and 181 draws a picture, against 844,000 and 236 for Iran. Not timed on Will's Mac.
- **Not done:** nobody has played a whole match by hand.

## Rebuild
1. `build/grid.py` with `build/places.json` (its first lines give the commands), then `node maps/iran/build/make.mjs maps/phoenicia/build/words.mjs out.json maps/phoenicia/map.js "..."`.
2. `build/models/make.py <out> <names> --look <folder>` sculpts the models with `bpy`, about a minute each. Then `maps/iran/build/models/slim.py <out> maps/phoenicia/models`.
3. `node maps/iran/build/ui.mjs maps/phoenicia/build/ui-design.mjs maps/phoenicia/ui` draws the frames.

Its light and movement are the `phe` lines in `maps/light.js` and `maps/alive.js`. `alive.js` can now sail a map's own ship model (`boats: ['trader', 7]`).
