# Syria: Palmyra under siege (id `syr`, folder `maps/palmyra`)

Encounter 8 of the ten. 31 lands, 6 regions, 8 houses; the player is the Palmyrenes. First light over a rose and gold desert, a city of columns,
an emerald oasis, black lava in the south and the cut trench of the Euphrates in the east. Accent colours: Tyrian purple, old gold, oasis turquoise.

**Live** as match 9 of the Saga since 2 January 2027 (Agora mode `palmyra`). On its own: `maps/palmyra/index.html?easy=syr` from a folder that holds `concord` and `Anatolia` side by side.

## What is in here
| file | what it is | how it is made |
|---|---|---|
| `map.js` | lands, houses, words | `node maps/iran/build/make.mjs maps/palmyra/build/words.mjs maps/palmyra/build/board.json maps/palmyra/map.js "Palmyra, for Vassalia"` |
| `look.js` | light, colours, ground, plants, what moves, where sights stand | by hand; the `/*seats*/` and `/*lines*/` parts are written by `terrain.py` |
| `build/board.py` → `board.json` | the shape of the lands | `python3 maps/palmyra/build/board.py` |
| `build/seats.json` | each sight: x, z, half its width in cells, turn | by hand |
| `build/lines.json` | rivers, roads, siege lines, gardens, salt pan, volcano cones, harbours, and the river basin under the four river forts (`reaches`, in the model's own measure) | by hand |
| `land/` | `ground.webp` (the painted ground) and `relief.bin` (heights) | `python3 maps/palmyra/build/terrain.py` (about 3 minutes; `DOTS=7` for a quick look) |
| `land/around.*` | the country beyond the board: its ground, hills, trees and, in `look.js` at `/*around*/`, its villages | `python3 maps/palmyra/build/around.py [preview.jpg]` (about 4 minutes) |
| `models/` | 43 models | `python3 maps/palmyra/build/models/make.py <out> <name> --size 1536 --nolook`, then `python3 maps/iran/build/models/slim.py <out> maps/palmyra/models 1024 82` |
| `ui/` | frames and the title picture | `node maps/iran/build/ui.mjs maps/palmyra/build/ui-design.mjs maps/palmyra/ui` |

Run `terrain.py` after changing models or seats: it takes each model's edge colour and lets it run out into the ground.
Every model was made here in Blender by script. No Meshy model was used and no credits were spent.

## Traps
- The game's own small scenery includes a domed tomb with a minaret (`shrine` in Vassalia's `world3d.js`). `TOWN.shrine` in `look.js` puts a market there instead. Keep it.
- The ground picture grows after it has been sent to the graphics card, so the texture is disposed once before it is used again.
- `make.py` must find this folder's `country.py`, not Iran's.
- Rivers are painted, not modelled. `RIVER=1` gives the four river forts their own water back, for looking at them alone.

- `soften()` in `look.js` bends the brightest light over, so that pale stone does not run to white. It changes three.js's last shader step for this page, before anything is drawn.
- The siege banks, stakes and watchmen are made in `plant()` from `LINES.siege`. Colours there need a strength as well (`C0(c, 1)`), or they turn white.
- The game's own sharp grey rocks are sunk out of sight; the stones you see are made in `plant()`.

## What is guessed or bent
- Times are mixed on purpose: Ebla and Mari (Bronze Age) stand beside Palmyra (3rd century) and the Hamdanids (10th century).
- The siege: Aurelian's siege of 272 is the idea. The camps, the lines and the siege works are imagined.
- Sizes and distances are for play, not to scale. Hills follow the real lie of the land only loosely.
- Palmyra is shown whole, as it may have looked about 260. It was badly damaged in 2015.
- Sources for the words are in `SOURCES.md`.

## Where it is joined
Shared files with a line for this map: `play/door.js`, `shell/places.js`, `shell/chart.js`, `look/places.js`, `link/score.js`, `link/asks.js`, `link/views.js`, `link/agora.js`, `guide/words.js`, `origins/ten/lands.js`. The siege is scenery: it is not a rule in Agora.

## Checks
`node tests/iran/check.mjs maps/palmyra/map.js syr` passes. `node tests/iran/balance.mjs maps/palmyra/map.js syr 1000`: fair, the strongest house (Mari)
wins 1.35 times its share; a player who follows the hints wins the quick game 59% of the time (66% as the Palmyrenes).
Counted in a cloud browser: about 1.56 million triangles with everything counted, seen or not (Iran 3.3 million counted the same way on 2 January). Not timed on a real Mac. Opens in about 30 seconds there, on a software renderer.
Looked at close up in the game: every sight, the noon light, and a phone-sized screen.
