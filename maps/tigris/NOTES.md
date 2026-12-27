# The headwaters (match 2, the Drowned Shrine)

Map id `tig`. 22 provinces of eastern Turkey, 5 regions, 8 houses, 8 rounds. You are the Artuqids at Diyarbakır.

- **Why not all of Turkey.** Vassalia's own Turkey has 81 provinces. Beside Agora they are too small to press. This map keeps to the country the Tigris and Euphrates rise in, so the match's cave (Birkleyn) is on it, next to your capital.
- **The look.** Black basalt with bands of pale limestone (the walls of Diyarbakır), silver, slate blue, snow and meltwater. The rivers are painted along their real courses. Snow lies thick in the high provinces and thins toward the plain.
- **The models.** 25 landmarks and three kinds of highland house are built in `sights.js`, in code. No files, no licences. Castles, farms, villages and mines are Vassalia's own. Look at any of them close up with `node tests/close.mjs maps/tigris/sights.js tig /tmp/out.jpg [names]`.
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
