# Babylon map: notes for the lead

Id `bab`, folder `babylon`. Load `map.js` after `js/roster.js` and `look.js` after `js/easy-rules.js`, as for Iran. The match opens as the **Babylonians at Babylon**. `index.html` plays it alone, with saves under `concord.babylon.`.

## The idea
The land is round because the oldest map of the world is. The Babylonian Map of the World, a clay tablet of about the 500s BC, draws the known earth as a disc with the Euphrates through it, a ring of "bitter river" round it, and triangles for the far regions beyond. Our disc holds the real country round Babylon in its real shape: 29 real places, the two rivers, and the clay of the tablet as the table it all lies on.

**It does not play like Iraq.** The rivers cut the land in four, and only **eleven crossings** join it. *Between the Branches* has five ways in, all bridges. *The Tigris Shore* has four. A wall is a promise to whoever is behind it, and here the rivers are the walls.

**It does not look like Iraq.** Lapis water, baked brick and palm green. Canals run from the rivers to every city, with long thin fields side on to them and palms along the banks. No mountains and no stone. Every model on the board was made for this map.

## Fairness
4,000 bot games, four rivals, fair share 25%:

| Babylonians | Seleucids | Sasanians | Isinites | Mazyadids | Chaldeans | Banu Junayd | Larsans |
|---|---|---|---|---|---|---|---|
| 21% | 19% | 24% | 31% | 21% | 21% | 28% | 21% |

- **Quick game** (8 rounds, head start −2): following every hint as the Babylonians wins 48% of 2,000 games. Iraq is also 48%.
- The Isinites are the strongest, at 1.24 times their share.
- Run it: `node tests/iran/balance.mjs maps/babylon/map.js bab 4000` and `node tests/iran/check.mjs maps/babylon/map.js bab`.

## Decided here
- **Karbala and Najaf are just outside the round**, so nobody can hold or attack them. No shrine or mosque is a playing piece.
- **Houses from different centuries share the board**, as on Vassalia's own maps: Isin about 2000 BC, the Mazyadids about AD 1100.
- **Borders between places are ours**, drawn by nearness. They are not official or ancient borders.
- **The wedges on the tablet spell nothing.** They are a pattern, and nobody should be told they are writing.
- **The Hanging Gardens** stand on the board although nobody has found them. One of the rumours in the game admits it.
- The seven colours of Borsippa's tower follow an old reading of the ruin, which is disputed.

## How the land is made
`look.js` waits for the game to build its board, then adds to it: it finds a way for each canal round what is already standing, and lays banks, water, fields, palms, bridges and the tablet. It takes about a third of a second. It works by wrapping `THREE.Group.prototype.add` and `THREE.CanvasTexture`, and does nothing on any other map. If Vassalia changes how it builds the board, look here first.

## Remake
    python3 build/grid.py build/places.json <ne_10m_rivers_lake_centerlines.geojson> out.json preview.png
    node ../iran/build/make.mjs build/words.mjs out.json map.js "Babylon and its heartland for Vassalia: 29 cities, two rivers, eleven crossings."
    node build/walls.mjs <walls folder>                          the glazed brick pictures (SVG; render to PNG)
    python3 build/models/models.py <walls folder> models         the 35 models (needs pip install bpy pillow numpy)
    python3 build/models/look.py <walls folder> out.png ishtar   a close look at one model
    python3 build/scenes.py <walls folder> art 1                 the pictures

## Looked at in a real browser
Chromium, without a graphics card. No page errors, and every model and picture loads.
- The board from far and near, with every landmark seen close up; political colours; the flat atlas; the corner map.
- House, Market, Standings and Help; all nine history cards with their pictures; a win and a loss.
- One game watched from start to end (8 rounds). Saves stay under `concord.babylon.`, apart from Vassalia's own.
- Put right after looking: slabs of water beside landmarks are now pools and streams with mud banks, in the colour of the canals; the game's default windmill is a shaduf, the lifting pole of the canals; pale stone ruins are mud brick; the flat atlas and corner map have clay round them, not grey.
- Not tested: speed on a real graphics card, and how long a person takes to play it.

## Art wanted
The pictures are rendered from the map's own models and are good enough to ship. Painted ones can replace them under the same names in `art/`: `title`, `victory`, `defeat` 1920×1080, `cover` 1200×675, the event cards 960×640. Portraits of the people are still emblems.

## The light (27 December 2026)

`maps/light.js` now lights this map; see `docs/LIGHT.md`. Canals have lower, softer banks with reeds and moving water. The palm groves are real trees in rows. The game's stock boulders, barns, watchtowers and ruins were blocky and Turkish, so they are taken off this map.

## The finale (match 10), on a branch, 28 December 2026
When the session says it is match 10, this map is played by night (`light.js` and `alive.js`, the `night` part) and the last rival is the Other You (`maps/marshes/other-you.js`). Each southern governorate let go in match 1 gives them a town: Dhi Qar gives Diwaniyah, Maysan gives Kut, Basra gives Numaniyah. If someone already stands there, they get another open town instead. As match 5 the map is unchanged.
In 500 games a case the player wins 54 to 67%, and the last rival 16 to 19% (`maps/marshes/build/other-you.test.mjs`). The light and mist change as the storm comes, but the water does not rise on the board. No match 10 is on the places list yet.
