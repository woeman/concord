# The Israel map: notes

Ancient Israel and Judah, map 9. 33 lands, 7 regions, 8 houses, 40 landmarks. It is live as match 10 since 2 Jan 2027. To see it alone, run `node tools/serve.mjs` and open `/concord/maps/israel/?easy=isr` (or `?watch=isr` to watch rivals play).

Megiddo's tunnel is a sight only. There is no law-code rule and no tunnel rule. No god, prophet or holy figure is a piece, and there are no modern borders. Jerusalem is a name on the land, not a prize.

## What is here

- `map.js`, `dress.js`, `ui/`: the board, words, colours and frames. Written from `build/words.mjs` and the art scripts.
- `look.js`: light, land, plants, landmarks, towns, ships, birds, phone layout. `tales.js`: 13 dated moments and the advisers' lines. `SOURCES.md` says what is on record and what isn't.
- `land/`: the painted ground, heights, sea and plants. `models/`: the landmarks and town pieces.

## Making it again

1. `build/seats.py`, then `node build/join-seats.mjs`: where landmarks stand.
2. `python build/terrain.py <height tiles>`: about 6 minutes. Heights are Terrain Tiles (Mapzen, hosted on AWS Open Data), mostly SRTM. Needs a credit line when this goes live.
   Then `python build/finish.py` once, and `python build/border.py` once (keeps the hills off the cliff lines).
3. `python build/models/make.py <out> [names] --look <folder>`, then `maps/iran/build/models/slim.py`. `build/models/GUIDE.md` has the rules. `besor` and `copper` also need the free CC0 animals in the project's meshy-models folder.
   Then `python build/beyond.py <height tiles>` (2 to 3 minutes): the country round the board, drawn by `beyond.js`.
4. `python build/footing.py <out>`: does each landmark stand on its own land? The harbours reach over water on purpose.

## Where it is joined to the game (done 2 Jan; shared files)

- `play/door.js`: add `isr` to `campaignMaps`, and `isr: ['israel', 'dress', 'tales', 'beyond']` to `MAPS`.
- `shell/places.js`: the place, and `isr` in `MADE`. `story/matches.json` and `shell/ahead.json` (early loading).
- `link/views.js` (camera views), `link/asks.js`, `link/agora.js`, `link/score.js`, `link/tides-look.js`.
- `maps/light.js` and `maps/alive.js` need nothing: the map adds its own light and life.
- Title and loading pictures.
