# The marshes of southern Iraq (match 6, The Confluence)

Map id `ahw`. 30 territories in Dhi Qar, Maysan and Basra, 6 regions, 8 houses, 10 rounds. You are the Sumerians of Ur.

- **Why this place.** The Tigris and the Euphrates meet at Al-Qurnah. Vassalia's Iraq has 18 provinces for the whole country; this board is only the south, up close. The rivers are the borders, and bridges of boats cross them.
- **The look.** Reed green, silver water and mist, pale salt by the Gulf, desert to the west. `board.js` lays it out. `beyond.js` is the real country round the edge, so Ur looks out on desert and only Basra on the sea.
- **The models.** 28 models and 6 plants, all sculpted in code in `models.js`. No credits spent. Three more are free community models from Meshy (CC0, in `models/`, credited in SOURCES.md): the grey heron, the water buffalo and the oil pump. Side by side with ours they were better, so they go in; ours stand in until they load, or if they cannot. See any of them close up at `build/models.html?one=mudhif`. Forts are Vassalia's own Iraq pieces. Its orange houses are swapped for three mud houses of ours, or reed huts in the marshes.
- **The desert round the board.** Dunes, dry stream beds, scrub and tracks are drawn by `beyond()` in `board.js`. The coast and rivers are real; the dunes, stream beds and tracks are made up.
- **The pictures.** `build/pictures.mjs` sets the same models on a small stage and brushes the result. 12 pictures and the reed hall on the End turn panel.
- **The frames.** `ui/` is the reed green and silver set made on the art styles branch (`look/qurna`), with our own reed hall as `w-statue`.
- **The Other You.** `other-you.js`. At the end of match 1 it notes which of Dhi Qar, Maysan and Basra you did not hold, what you carried out of Ur, and whether the land was yours. In this match the last rival is you, in your own arms with the colour gone. Each governorate you let go gives them a territory there. If you held Maysan or Basra they have an extra army at home for each, and one more always; if you held both they also start with a stretch of open marsh. With no note it is as if you let Maysan and Basra go, and nothing is claimed about you. It never takes a key territory. The page before the match tells both sides of the first time (`guide/guide.js`), a slip says why they stand where they do, another marks land taken back, and the last page compares the two matches (`shell/telling.js`).
- **Off the board.** The empty desert of Basra Governorate south of 29.86 N. Outside it: Iran, Kuwait and the rest of Iraq.

## Tests

- `node tests/iran/check.mjs maps/marshes/map.js ahw`: sound.
- `node tests/iran/balance.mjs maps/marshes/map.js ahw 4000`: with every seat a rival the houses win 17% to 29% (even is 25%). Muntafiq is the weakest. In quick games a player who follows the hints wins 64% as Ur, and 49% to 92% from the other houses.
- `node maps/marshes/build/other-you.test.mjs 300`: the same player, as Ur, wins 53 to 60% whatever happened in match 1, and the Other You wins 16 to 25%. Before 28 December it won 4% if you had held the whole south, so playing well took the last rival out of the last match.
- `node tests/link/remember.mjs`: the note, the slip, the lands and the way back.
- Browser: near, far, flat and political views, panels, two story cards, win, loss, a whole watched game, and match 1 into match 6 through `play/`. No console errors. Not tested: speed on a real graphics card, or a person playing it.

## To wire it in

- `play/door.js`: `ahw: ['marshes', 'other-you']` in `MAPS`, and `maps/marshes/other-you.js` after `js/easy-rules.js` for `irq` too, so match 1 is remembered.
- `shell/places.js`: match 6 gets `map: 'ahw'`, `house: 'Sumerians of Ur'`, no `head` (the map sets 2), and `'ahw'` in `MADE`.
- `link/asks.js`, `TIDES`: `ahw: { 2: ['Al-Faw'], 3: ['Basra', 'Abu al-Khasib'], 4: ['Al-Qurnah'] }`.

## Art wanted

House scenes for the eight houses, and portraits for Imran ibn Shahin, Hyspaosines, Eannatum, Shulgi, Gudea, Urukagina, Ea-nasir, Al-Jahiz, Al-Khalil and Rabia of Basra. They show emblems for now.

## To rebuild

`sh build/build.sh <folder of Natural Earth 10m GeoJSON>`, then `node build/pictures.mjs` with `tools/serve.mjs` running.
