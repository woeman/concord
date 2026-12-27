# The light on the maps

`maps/light.js` changes how the 3D board is lit and coloured: a low sun with long shadows, haze with distance, mist on the water, washes of colour and low relief on the land, beds of silt in the river banks, and trees with real leaves. It changes no rule, place or piece. The flat atlas is untouched.

Each map has its own colours, in one entry of `LOOKS` at the top of the file, listed by map id. The comment above the list says what each value does. **A map with no entry looks exactly as the game made it**, so taking an entry out is the off switch.

| Map | Idea |
| --- | --- |
| Babylon (`bab`) | Late sun on a clay tablet. Lapis water, silt banks, date palms, fields along every canal, lamps in the towns. The night sky the Babylonians charted lies all round the tablet |
| The marshes (`ahw`) | Just after dawn. Sun low behind the reeds, silver water, mist in the channels |
| Turkey's headwaters (`tig`) | A clear cold morning. Slate, snow with blue shadows, meltwater |
| Iran (`irn`) | Sundown. Saffron land, violet haze, turquoise shallows |
| Saudi Arabia (`sau`) | The last hot light. Red sandstone, gold sand, a clear green sea |
| Iraq (`irq`) | Mid-morning. Wheat, date green, plain and warm |

## How it is loaded

It goes straight after `js/look3d.js`. Vassalia makes its lens while `js/ui.js` loads, so anything later is too late. A map's own page does this with `put('look3d', '../light.js')`. In linked play, `play/door.js` does it for every Vassalia map.

It adds to the game's own shaders by finding a line and building on it. If Vassalia changes that line, the addition is left out, the console says `Map light: not found`, and the board still draws.

## For a map's look.js

- `MAPLIGHT.stream()` gives moving water for canals and ponds. The mesh needs an attribute `run`: across from -1 to 1, and how far along.
- `MAPLIGHT.plant('palm')` gives a tree shape: palm, broad, oak, olive, poplar, cypress, reed or scrub.
- `MAPLIGHT.lamps(list)` gives lamps and hearths in one mesh, from a list of `[x, y, z, size]`. They go out in political colours.
- Check `MAPLIGHT` exists first, so the map still works without it.

## What it costs

Measured in cloud Chromium, which draws on the processor because it has no graphics card. Babylon at medium quality, old and new frame about in one browser, middle of eight frames each: 16% more time close up (680 ms against 588 ms) and 9% more from far (878 ms against 803 ms). Not measured on a real graphics card. Low quality skips the haze, mist and grade.
