# Moab, the Jordan map (id `jor`)

State, 3 Jan 2027: **live as match 8** (map `jor`, Agora mode `dhiban`), and playable by itself at `maps/jordan/index.html`. Refined the same night: see *Close up and far off* below.

33 lands in 7 regions, 8 houses (you play the Moabites from Dhiban), 9 rounds in the quick game. Sources and what is conjecture: [SOURCES.md](SOURCES.md). The plan: [build/BRIEF.md](build/BRIEF.md).

## What is where

- `map.js` the board and words, made by `build/rebuild.sh` from `build/words.mjs` and `build/board.json`. Don't edit it.
- `look.js` the land and light, edited by hand. It raises one continuous land and drapes the game's 33 lands over it, puts the landmarks in place (`PLACE`), melts each model's rim into the ground (`skin`), lays cliffs in beds (`grain`), and walks the camel caravans along the King's Highway (`caravans`).
- `dress.js`, `ui/` the frame, title picture and phone layout.
- `land/` heights, paint and where small things stand. `models/` 51 packed models.
- `build/` how it was all made. `models/` there holds the Blender builders; they use the kit in `maps/iran/build/models`.

## Rebuild

`bash build/rebuild.sh <scratch folder>` makes the land, in this order: board, terrain, finish, shore, paint, place. Each step has been run, but the one script has not been run from start to end since the shore step was added. `shore.py` must run once only on each new height map.
One model: `IRAN_TEX=<textures> python3 build/models/make.py <out> <names> --look <pictures>`, then `maps/iran/build/models/slim.py` (1024 pixels; the five great ones, Dhiban, Karak, Gerasa, Bostra and Petra, at 1536).

## Checks (2 Jan 2027)

- `node helpers/maps/check-words.mjs maps/jordan/build/words.mjs maps/jordan/build/board.json`: complete.
- `node tests/iran/check.mjs maps/jordan/map.js jor`: all sound.
- `node tests/iran/balance.mjs maps/jordan/map.js jor 4000`: fair, strongest house 1.11 times its share; a player who follows the hints wins 53%.
- `node build/held.mjs <out>`: menu, opening, every land held, phone. No page errors. About 2.18 million triangles and 263 draws at the opening; Iran, counted the same way, is 3.30 million and 364. Not timed on a real machine.
- `node build/look.mjs <out> --clean name=x,z,distance,tilt` takes pictures; `--hour 1` gives the last evening.
- `tests/footing.mjs` does not fit this map: it needs flat lands, and it opens the map through the door, which doesn't know it yet.

## Close up and far off

All of it is in `look.js`, and none of it touches the board, the words or the rules.
- `land/fine.webp` (made by `build/fine.py ../land`) is one repeating picture: soil in red, rock face in green, leaves in blue. `FINE` reads it. The ground, the landmarks (`skin`) and the trees (`leaves`) all use it, so nothing is soft from near by and no picture had to grow.
- `LOOK3D.lens` is wrapped to keep a quarter of the game's near and far blur, on this map only.
- `sprout` finds the smooth lumps that are the small trees on each landmark (by size, shape and colour, as the model loads) and grows leaves on them; `tuft` marks them for the shader.
- The rivers are paint; `grain` finds them by their colour and makes them run (`jorW`).
- Borders: `drape` takes the corners off the game's squares and builds the owner's ribbon from the same smooth line.
- Mountains round the board are added to the heights as they load (top of `readLand`); `beyond()` plants groves, villages and tents there; a flat plain runs on into the haze past the last hill.
- Counted at the opening in a cloud browser: 2.52 million triangles and 270 draws, against Iran's 3.31 million and 369. Not timed on a real Mac.

## How it was joined

- `play/door.js`: `jor: ['jordan', 'dress']` in `MAPS`, and `'jor'` in `campaignMaps`.
- `shell/places.js`: an entry for Dhiban, and `jor` in `MADE`.
- `link/score.js`: a line in `SETS`, or it plays Iraq's pieces.
- `link/views.js`: camera views. `link/agora.js`, `link/asks.js`, `link/tides-look.js`: home region, asks and tide colours, as the other maps have. `shell/ahead.json`: what to load early.
- `maps/light.js` and `maps/alive.js`: nothing. `look.js` adds its own entries when they are loaded.

## Known weak points

- Fine masonry is soft when the camera is very close. Kharana is taller than the real building. Lejjun's red roofs and part of Azraq's battlements are conjecture.
- Caravans shrink away at a landmark and come out on the other side; they do not cross the Arnon bridge.
- On the biggest crests the curtain covers the top. The Abbasids keep the game's own arms.
- The words ask for a second look: Toubias also sent enslaved people as gifts; Mesha's stone boasts of killing the people of two towns; the Ghassanids at Bostra are a game choice.
- Two faults in shared pieces were mended here only: the kit's two-sided sheets lose a side when baked, and the left slope of Phoenicia's `roof()` faces inward. Look for the second in the Lebanon map.
