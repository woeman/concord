# The headwaters (match 2, the Drowned Shrine)

Map id `tig`. 22 provinces of eastern Turkey, 5 regions, 8 houses, 8 rounds. You are the Artuqids at Diyarbakır.

- **Why not all of Turkey.** Vassalia's own Turkey has 81 provinces. Beside Agora they are too small to press. This map keeps to the country the Tigris and Euphrates rise in, so the match's cave (Birkleyn) is on it, next to your capital.
- **The look.** Black basalt with bands of pale limestone (the walls of Diyarbakır), silver, slate blue, snow and meltwater. The rivers are painted along their real courses. Snow lies thick in the high provinces and thins toward the plain.
- **The models.** 25 landmarks are built in `sights.js`, in code. The towns, villages, farms, houses, castles, mines, mills, stalls, tombs and gravestones are 13 painted models in `models/`, made by `build/models/tigris.py` and put on the board by `houses.js`: black basalt banded with pale limestone, slate, flat earth roofs, and last winter's snow. No downloads, no licences. If they can't be fetched, the houses in `sights.js` and Vassalia's own towns stand in. Look at a landmark close up with `node tests/close.mjs maps/tigris/sights.js tig /tmp/out.jpg [names]`.
- **Models all at once.** The game lays its board again when the models arrive only if no model stood on it before. So `houses.js` gives nothing out until every one is in.
- **Balance.** `node tests/iran/balance.mjs maps/tigris/map.js tig`: with every seat a rival, the strongest house wins 1.28 times its share. A player who follows the hints as the Artuqids wins 50% of quick games, so there is no head start.
- **Sources.** Provinces, borders, lakes and rivers: Natural Earth, public domain.

To rebuild (Natural Earth's 10m files in one folder, with `settings.json`):

```
python3 build/prepare.py cut settings.json east.geojson
python3 ../iran/build/grid.py settings.json out.json
python3 build/prepare.py rivers settings.json out.json rivers.json     # the lines in look.js
node ../iran/build/make.mjs build/words.mjs out.json map.js
node ../iran/build/ui.mjs build/ui-design.mjs ui && node build/statue.mjs ui
```

To remake the models (Blender as a Python module): `cd build/models && python3 tigris.py ../../models [names]`, or `--look out.png name turn height size` to see one. Town, village and farm are then thinned with `maps/iraq/build/lean.mjs` (0.6, 0.01).
