# Saudi Arabia map: notes for the lead

Done and playable: `play/?game=vassalia&map=sau&s=<session>`, or add `&watch=1` to watch. Load `map.js` after `js/roster.js` and `look.js` after `js/easy-rules.js`; `play/door.js` already does.

## Makkah and Madinah
**No one can hold, attack or cross them.** They are cut out of the board: not a territory, no army, no points, not in the list of places. Each is a ring of pale ground with palms and its name, on both the living board and the flat one. No building is drawn. The provinces of Makkah and Madinah are played through their other cities. No companion of the Prophet is in the game, as a leader or otherwise.
One card has soldiers and one has pilgrims' wells, and neither happens in the two cities.

## Why this map goes with The Buried Treasury
One tablet and four keepers: the map gives you four houses round one desert, and what they fight over is water. The player opens as the **Nabataeans at AlUla**, the caravan house of the north-west. They hid cisterns in the desert that only they could find, and cut their tombs in the rock at Hegra. The nine history cards are about wells, roads, gold pits and incense.

## Fairness
4,000 games of the Iran thread's `tests/iran/balance.mjs`, four rival bots, full length, fair share 25%:

| Nabataeans | Kinda | Gerrhaeans | Al Rashid | Qedar | Najranites | Taymanites | Emirs of Asir |
|---|---|---|---|---|---|---|---|
| 24% | 22% | 22% | 24% | 31% | 22% | 26% | 28% |

- **When a player picks the house** and a bot plays it (300 games each), all eight win 22 to 32%. Vassalia's own Iraq runs from 29 to 56% on the same test, with a fair share of 33%.
- **Quick game** (8 rounds, head start 5): following every hint as the Nabataeans wins 54 to 57%. Building only, never attacking, wins 14%.
- In the quick game most other houses are easier than the Nabataeans, up to 95% with hints. The link always opens as the Nabataeans, so the length and head start are set for them.

## Looked at in a real browser
Chromium, 1280×800 and 1440×900: board near and far, flat board, House, Market, Standings, Help, all nine history cards, win, loss, the full setup screen, and one watched game to the end. No page errors and no missing files. Values planted in Vassalia's own save slots were unchanged afterwards.
On a phone-sized screen (390x844) the map sits off centre and the bars are cut, exactly as Vassalia's own Iraq does there. Not tested: Safari, Firefox, sound by ear, and a full 20-round game by hand.

## Decided here
- **30 territories, not 13.** 13 is too few for four houses. The new lines are ours: see SOURCES.md.
- **Three key places:** Riyadh, Dammam and Bisha.
- **The Gerrhaeans start at Jubail.** From Al Ahsa they won only 6 to 17%.
- **Its own land.** Red sandstone in the Hejaz, pale gold in Najd, grey-gold gravel in the north, terraces in the south and dunes in the east. Real land lies to the north, dimmed, and dhows sail the seas. No snow, windmills or barns.
- **Nothing hangs over a border.** `settle()` in `look.js` moves or shrinks every peak, landmark, camel and person until its whole footprint stands on its own territory. Trees go by their trunks, and dhows float. `tests/saudi/footing.mjs` checks all thirty on the real board, at the start and with every territory held.
- **The board waits for its models** (about 9 MB), then draws once, so half-loaded pieces never show.
- **Leaders are shown by their things, not their faces.** No faces are invented.
- **Egypt** is not a place in the game. It is named only in two people's lives.
- `look.js` swaps a few of Vassalia's functions (labels, sights, mountains, models). Each hands back to the original for other maps. If Vassalia changes them, look here first.

## Remake
    node maps/saudi/build/build.mjs <admin_1.geojson> <admin_0.geojson>    the map
    python maps/saudi/build/models/make.py all                             the models (needs `pip install bpy pillow numpy scipy`)
    python maps/saudi/build/models/meshy.py <folder>                       the two free camels, from their downloads
    python maps/saudi/build/models/bare.py <model>                         sharper buildings for the scenes, into /tmp/bare
    python maps/saudi/build/models/scenes.py <house>                       one house scene
    python maps/saudi/build/models/leaders.py <leader>                     one leader picture
    node maps/saudi/build/art.mjs                                          the other pictures, about 4 minutes
    python3 maps/saudi/build/frames.py                                     the frames
    node tests/saudi/footing.mjs                                           nothing stands over an edge
    node tests/saudi/balance.mjs 1500                                      the bot games

## For ART-WANTED
Nothing is missing. If painted pictures are ever made, keep the names in `art/` and they drop in: `title`, `victory`, `defeat` and `house-*` at 1920x1080, `cover` and the event pictures at 1200x675, `who-*` at 512x512.
