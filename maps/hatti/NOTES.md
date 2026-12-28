# Hatti for Vassalia (Turkey, encounter 2)

**State: first version, 28 December 2026. On a branch, not live. Will has not seen it yet.**
It opens at `play/?game=vassalia&map=hat`, or at `maps/hatti/index.html` on its own. It is not on the places list in `shell/places.js`, so no encounter opens it yet.

## What it is
33 lands, 6 regions, 8 houses. The player is the Hittites at Hattusa, inside the great bend of the Red River (the Marassantiya, now the Kızılırmak). Key lands: Hattusa, Kanesh and the spring at Eflatunpınar.

## To restyle it
- **Ground:** `BIOMES`, `PROV_LAND` and `paint()` in `look.js`.
- **Panels and frames:** the `--c`, `--gold` and `--acc` lines in `look.js`, and the colours at the foot of `build/ui-design.mjs`.
- **Models:** `PALETTE` at the top of `build/models/paint.py`, then bake again.
- **Light and movement:** the `hat` lines in `maps/light.js` and `maps/alive.js`.

## Bent on purpose
- **Lines between lands** are ours, drawn by nearness. They are not ancient borders.
- **Places nobody has fixed for certain:** Nerik, Zalpa, Purushanda, Tarhuntassa, Ankuwa, Samuha, Hapalla, Nenassa and Pitassa. They sit where one reasonable view puts them.
- **The salt lake** is drawn about half a degree west and a little north, so that it stays inside its own land.
- **Hattusa** is not highland in the rules, though it was a hill city. The game's own mountains hid the city when it was.
- **Different ages stand together:** Çatalhöyük is 5,000 years older than Hattusa. Gordion, Midas's monument, Karatepe and İvriz are centuries later. Perge's round towers and street are Greek and Roman. The dovecotes are recent.
- **Rivers and snow ridges** were placed by eye against well-known places.

## Fairness (`tests/iran/balance.mjs maps/hatti/map.js hat 1200`)
Normal game: the strongest house wins 1.15 times its share; Hittites 20% where even is 25%. Quick game following the hints: Hittites 61%. The head start is 0; at -1 it fell to 39%.

## Checked
- `tests/iran/check.mjs`: all sound. Smallest land Zalpa, 866 cells. `tests/footing.mjs hat`: everything stands on its own land.
- Every model was looked at close up, and tested for faces that point the wrong way, which the game does not draw.
- Weight in a cloud browser with no graphics card: about 720,000 triangles and 209 draws a picture, against 844,000 and 236 for Iran. Not timed on Will's Mac.
- **Not done:** nobody has played a whole match by hand. It uses the game's own Anatolian music.

## Rebuild
1. From `maps/`: `BOARD=hat.json python3 layouts/layout.py <countries-10m.json> <folder> tur`, then `node iran/build/make.mjs hatti/build/words.mjs hat.json hatti/map.js "..."`.
2. `build/models/make.py <out> <names> --look <folder>`, then `maps/iran/build/models/slim.py <out> maps/hatti/models`.
3. `node maps/iran/build/ui.mjs maps/hatti/build/ui-design.mjs maps/hatti/ui <scratch>`.
