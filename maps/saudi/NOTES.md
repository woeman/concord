# Saudi Arabia map: notes for the lead

Done and playable: `play/?game=vassalia&map=sau&s=<session>`, or add `&watch=1` to watch. Load `map.js` after `js/roster.js` and `look.js` after `js/easy-rules.js`; `play/door.js` already does.

## Makkah and Madinah
**No one can hold, attack or cross them.** They are cut out of the board: not a territory, no army, no points, not in the list of places. Each is a ring of pale ground with palms and its name, on both the living board and the flat one. No building is drawn. The provinces of Makkah and Madinah are played through their other cities. No companion of the Prophet is in the game, as a leader or otherwise.
One card has soldiers and one has pilgrims' wells, and neither happens in the two cities.
This is a careful guess at respect, not advice. Someone from the faith should look before it is public.

## Why this map goes with The Buried Treasury
One tablet and four keepers: the map gives you four houses round one desert, and what they fight over is water. The player opens as the **Nabataeans at AlUla**, the caravan house of the north-west. They hid cisterns in the desert that only they could find, and cut their tombs in the rock at Hegra. The nine history cards are about wells, roads, gold pits and incense.

## Fairness
4,000 games of the Iran thread's `tests/iran/balance.mjs`, four rival bots, full length, fair share 25%:

| Nabataeans | Kinda | Gerrhaeans | Al Rashid | Qedar | Najranites | Taymanites | Emirs of Asir |
|---|---|---|---|---|---|---|---|
| 23% | 24% | 21% | 25% | 31% | 23% | 26% | 27% |

- Our own `tests/saudi/balance.mjs`, 1,500 games: houses 21 to 27%, seats 21 to 27%.
- **The widest gap:** when a player picks the house and a bot plays it (750 games each), Qedar wins 37% and the Gerrhaeans 18%. The others win 22 to 30%.
- **Quick game** (8 rounds, head start 5): following every hint as the Nabataeans wins 53 to 55%. Iraq is 48% and China 57% by the same test. Building only, never attacking, wins 13%.
- In the quick game other houses are easier than the Nabataeans: 58 to 94% with hints. The link always opens as the Nabataeans, so the length and head start are set for them.

## Looked at in a real browser
Chromium, 1280×800 and 1440×900: board near and far, flat board, House, Market, Standings, Help, all nine history cards, win, loss, the full setup screen, and one watched game to the end. No page errors and no missing files. Values planted in Vassalia's own save slots were unchanged afterwards.
Not tested: a phone, Safari, Firefox, sound by ear, and a full 20-round game by hand.

## Decided here
- **30 territories, not 13.** 13 is too few for four houses. The new lines are ours: see SOURCES.md.
- **Three key places:** Riyadh, Dammam and Bisha.
- **The Gerrhaeans start at Jubail.** From Al Ahsa they won only 6 to 17%.
- **Dry mountains.** Vassalia caps highlands with snow, so on this map only its brown rock is used.
- **Sea on all sides** is Vassalia's style for every country. The flat board shows the neighbours in grey.
- **Egypt** is not a place in the game. It is named only in two people's lives.
- `look.js` swaps a few of Vassalia's functions (labels, sights, mountains, models). Each hands back to the original for other maps. If Vassalia changes them, look here first.

## Remake
    node maps/saudi/build/build.mjs <admin_1.geojson> <admin_0.geojson>    the map
    node maps/saudi/build/art.mjs                                          the pictures, about 4 minutes
    python3 maps/saudi/build/frames.py                                     the frames
    node tests/saudi/balance.mjs 1500                                      the bot games

## For ART-WANTED
The code-drawn pictures are good enough to ship. Painted ones would match Vassalia's other countries better. Keep the names and they drop in.

| File in `maps/saudi/art/` | Size | Picture |
|---|---|---|
| `title.webp` | 1920×1080 | Laden caravan passing a lone rock tomb at Hegra, low gold sun. Left third calm |
| `victory.webp` | 1920×1080 | The same place at a full well, camels drinking, dates ripe |
| `defeat.webp` | 1920×1080 | One camel and its driver in a sandstorm, the tomb fading |
| `cover.webp` | 1200×675 | As the title, closer |
| `well`, `caravan`, `raiders`, `flood`, `dates`, `stars`, `harbour`, `pearls`, `lava` (`.webp`) | 1200×675 | Tayma's great well; dune caravan; riders at dusk; flash flood in a gorge; date harvest; night camp by a pool; old Jeddah harbour; pearling boats; the fire of 1256. The card shows the middle, taller than wide |

Not drawn yet; an emblem stands in, and each needs a line in `look.js`:
- House scenes, 1920×1080: Nabataeans, Kinda, Gerrhaeans, Al Rashid, Qedar, Najranites, Taymanites, Emirs of Asir.
- Portraits, 512×512 with the face centred: Nabonidus, Ghaliyya al-Baqmiyya, Samsi, Imru' al-Qays ibn Amr, Mavia, Antarah ibn Shaddad, Hujr Akil al-Murar, Aelius Gallus, Al-Muqaddasi, Zubaydah, Al-Hamdani, Hatim al-Tai, Zuhayr ibn Abi Sulma, Al-Asma'i. Never the Prophet or his companions.
- Models for the board: a black goat-hair tent, a rock tomb, an Asir tower house, a well with camel-drawn wheels.
