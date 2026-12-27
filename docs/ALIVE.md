# What moves on the maps

`maps/alive.js` does two things to the six Vassalia maps: it moves the light on as the rounds pass, and it adds life that belongs to each place. It changes no rule, place or piece, and the flat atlas is untouched. It loads straight after `maps/light.js` and needs it.

| Map | From the first round to the last | What moves |
| --- | --- | --- |
| Babylon (`bab`) | Late sun to dusk, with mist rising on the river | Round reed boats, storks turning over the city, doves at Borsippa, hearth smoke |
| The marshes (`ahw`) | Dawn mist burning off to clear morning | Canoes in the open water by the Gulf, a line of egrets, flocks of small birds, smoke from the reed houses |
| Turkey's headwaters (`tig`) | Cold morning to rose light on the snow | Snow blowing off the peaks, eagles, choughs, goats, chimney smoke |
| Iran (`irn`) | Sundown to the last of the sun | Camels, pigeons at Isfahan, eagles, dust whirls in the deserts, smoke |
| Saudi Arabia (`sau`) | Hot light to dusk, the towns lighting their lamps | A camel caravan, flamingos up the Red Sea coast, kites over AlUla, dust whirls, smoke |
| Iraq (`irq`) | Mid-morning to late afternoon | Camels in the west, storks over Baghdad, starlings over Babil, dust whirls, smoke |

The first round is always the map's own entry in `light.js`. `DAY` at the top of `alive.js` holds the last round, and everything between is worked out. `LIFE` holds what moves where. Take a map's entry out of either to turn that part off.

## Rules it keeps

- **Reduced motion.** Nothing moves, and nothing that moves is drawn. The light still changes, in one step at the start of a round. The game's own borders still ease to their resting colour, as they do without this file.
- **Political view and the flat atlas.** All of it is hidden.
- **Low quality.** None of it is added, because it is drawn with the game's lens, which Low does without.
- **Boats** keep clear of bridges, banks and moored boats. **Animals** stay inside one territory, clear of houses, hills, dunes, lakes and streams. Both work out their paths once for each board.
- Everything moves by the clock, not by the picture, so it keeps its pace when a window is drawing less.

## What it costs

One draw call for each kind of thing, 3 to 7 in all, with no extra pass over the picture. The sun moves in small steps, about five to a round, because each step draws the shadows again. Measured in cloud Chromium with no graphics card, high quality, whole map in view, with and without it about in one browser, middle of nine each: Turkey 1,469 ms against 1,474, Saudi Arabia 1,749 against 1,742. That is no difference the test can see. Not measured on a real graphics card.

## For pictures

`MAPALIVE.hour(0.5)` holds the light half way through the day. `MAPALIVE.hour(null)` lets it go.
