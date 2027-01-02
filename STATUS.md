# Status

## 1 January 2027 — Fold and visual quality update

The seven-encounter campaign remains intact. This update combines the completed and tested visual refinements with fixes for the unfolded and narrow touch layouts.

- Hint Council opens as a compact summary on touch, preserves a province's action card when it fits, and restores the card after viewing longer details. The desktop layout retains the full council. Fresh linked Ur also has optional minister appointments, a free quick-hint/council switch and transparent affordability comparisons.
- Agora's invitation cards fit the unfolded touch screen. The table releases the ready hidden seat after the opening cover, so its controls are not left disabled. The philosopher desk fills its three existing seats; an optional read-only intellectual lens adds no new reward.
- Optional first-play guide and shared standing strip show the real two-game state. Combined outcome rules and existing saves remain unchanged. Pending council choices cannot duplicate their already-sent rewards; a sealed land result no longer sends the court back to a finished turn. Paired origin bonuses and attainable steps are shown more clearly.
- Native art includes richer ranked meshes, movement/contact choreography, map materials and atmosphere, a flush combat board with two local death treatments, and refined existing signatures. Inactive hidden seats avoid unnecessary rendering without pausing live combat or linked state. The launcher uses the new Winged Guardian icon; installation scope is unchanged.
- Regional house/council design drafts, unbuilt encounters and the nine heavier detail meshes remain outside this update. No new stats, damage, hitboxes or combat rules are introduced by the visual refinements.

Testing used Chromium with real touch interactions at Fold and narrow browser dimensions, a native WebGL linked Ur entry and first battle, lightweight linked campaign save/restore, and full desktop-width layout checks. The browser emulates the phone dimensions; actual handset frame rate has not been measured. Existing seven encounter locks and independent game repositories are unchanged.

---

Monday 28 December 2026, before dawn. All six Middle East matches play from the title to an ending. Tested hard by script and through the real screens. Will has looked at it, but nobody has yet played a whole match by hand.

## Playing it

On a computer with Node: put `woeman/Anatolia`, `woeman/agora` and `woeman/yew` (its `gh-pages` branch) in folders beside this one, run `node tools/serve.mjs`, then open http://127.0.0.1:8100/concord/. Or open https://woeman.github.io/concord/, which needs none of that.

## What is done

| Stage | State | How it was tested |
|---|---|---|
| 1. The link | Done. 20 links in both directions | Run in Chromium against copies of the games built with their own site builders. Those pages match the live sites byte for byte |
| 2. Design and story | Written: DESIGN.md, STORY.md, `story/` | Numbers from 600 to 700 bot games a row |
| 3. The shell | Title, three layouts, question, seal, ending, leaving and coming back | Looked at 1440 x 900 and 1280 x 800. Title also at 390 x 844 and 2560 x 1300 |
| 4. Vassalia (Iraq) with Agora (The Sundering) | Playable from start to ending | Six whole games clicked through the real screens, the last in 3D: won both, won only the land twice, won only the court, lost both twice. More than 300 fast sessions since. No page errors |
| 5. Iran | Playable, and linked | 4,000 bot games: houses win 20 to 29 percent, where 25 is even. 4 fast linked sessions |
| 6. Yew | A first Ishtar Gate battle of five waves, linked. Agincourt links as well | Whole battles to a defeat and to a victory, no page errors |
| 7. All three games | Works | Played through once, fast |
| 7. Saudi Arabia | Playable, and linked | 4,000 bot games: 21 to 31 percent. 9 fast linked sessions |
| 7. Watch mode, `?watch=1` | Works | Title to ending in 6 minutes, flat view |
| 7. The Red Sea crossing | Written, not built | |

A fast session is the real games and the real links, with scripts choosing the moves and the fights worked out at once.

## The six matches

| Match | Vassalia | Yew | Played from title to ending |
|---|---|---|---|
| 1 The Sundering, Ur | Iraq, Sumerians of Ur | The quay at Ur, short | Yes, many times. Open to everyone, with the tide and 60 health |
| 2 The Drowned Shrine, Birkleyn | The headwaters of the Tigris, Artuqids | The gorge at Birkleyn, short | Yes, won both |
| 3 The Buried Treasury, Hegra | Saudi Arabia, Nabataeans | The tombs at Hegra, short | Yes |
| 4 The Sun Court, Susa | Iran, Elamites | The palace at Susa, short | Yes |
| 5 The Ishtar Gate, Babylon | Babylon and its heartland, Babylonians | The Ishtar Gate, full | Yes |
| 6 The Confluence, Qurna | The southern marshes, Sumerians of Ur | The meeting of the rivers, short | Yes |

Matches 2 to 6 were played with `tests/link/table.mjs`: the real screens, with a script pressing the buttons. No page errors. Leaving in the middle of match 3 and coming back found both games where they were. Players open matches 2 to 6 in Agora, as they always have.

## Times

| What | Time | How it is known |
|---|---|---|
| Vassalia, Iraq, 7 rounds | 95 seconds | Measured with nobody at the controls |
| Agora, The Sundering | about 9 rounds, over 2 minutes of fighting | 24 matches by Agora's own simple bot, which nearly always loses |
| The same match with its Saga rules | about 15 rounds, or 19 for a bot that usually wins, and 5 to 6 minutes of fighting | The same, and the design thread's own runs |
| The other five Agora matches | 12 to 18 rounds, 3.5 to 6 minutes of fighting | The same, 20 or more matches each, without what a carried champion or a stage adds |
| Yew, Ishtar Gate | about 4.5 minutes of battle at its usual speed | Measured, without the planning between waves |
| A whole session, clicked by script without stopping to think | 3 to 4.5 minutes in three games | Measured on the real screens, flat view |
| A person's session | my estimate is 20 to 30 minutes, and longer the first time | Worked out, not measured: 7 land turns at about a minute, 9 to 13 Agora rounds at about 45 seconds in the shop, plus 2 to 4 minutes of fighting |

One map for each match looks right: an Iraq game is 7 rounds and a Sundering match runs from about 9 rounds to 19. It needs a real person to confirm it.

## What does not work, or has not been tried

- **Matches 2 to 6 are hard for the scripted player at court.** It wins about 1 in 6. On the land, a player who follows the hints wins about half: 5 of 8 at Susa, 4 of 8 at Qurna. A person should tell us whether that is right.
- **A player who only builds loses more than they win:** 42 percent of sessions, against 62 to 65 for one who attacks or follows the hint. The link adds 7 to 10 wins in 100. DESIGN.md has the numbers.
- Not tried: Safari, Firefox, a real phone, and sound by ear.
- Speed has been measured on Will's Mac, one, two and three games at once. The Mac's own sharp screen with all three open is not settled. See docs/SPEED.md.
- If you reload one game's window by hand, it loses the link. The table notices and offers to bring it back.
- A phone shows one game at a time and is not a good way to play.
- Three games side by side are tight on a laptop. One large and two small is better.
- Yew does not come back half way through a battle. Vassalia and Agora do.
- Vassalia on its own page has a bug at about 700 pixels wide: the turn panel fills the screen. Concord works round it. The fix is in `patches/`.
- Offline play is a plan only, in docs/OFFLINE.md.
- Many pictures are stand-ins. See ART-WANTED.md.
- Someone who knows each faith should look at the Arabia map and the Red Sea scene before they are widely shared.

## Next

1. A person plays one whole session, and the timing is set from that.
2. Matches 2 to 6 through the link, once Agora is unlocked in that browser.
3. The Red Sea crossing.
4. Short Yew waves for the other matches.

## Going back

Each release below was tested as a whole. To go back, `git revert` what came after it.

| When (Sydney) | Commit before it | What it added |
|---|---|---|
| 28 Dec, 1:33 am | `e2a7087` | The carved look and its five stones, the goal scenes and ribbons, the plain philosopher cards |
| 28 Dec, 2:47 am | `0011f00` | One set of camera keys, one loading picture, the speed work, and nine fixes from playing all six matches |
| 28 Dec, 3:39 am | `6cccb48` | The games rest behind the last page; room for words on carved buttons; no small map over a map you can see whole |
| 28 Dec, 6:53 am | `1a6e34d` | The first page's backdrop no longer waits for the mouse |
| 28 Dec, 10:07 am | `5819994` | The last match remembers the first, and Agora's courts at Birkleyn and Hegra |
| 28 Dec, 1:56 pm | `6de9326` | Six new philosophers beside Agora's board, one outfit for your side and one for the rival's |
| 28 Dec, 11:15 pm | `b676372` | The sea trade trial at `ten/letters/`, which nothing links to. Will said yes to it going online |
| 28 Dec, 11:40 pm | `2def863` | New bodies for the Simurgh and Girtablilu in Agora (`origins/again.*`). Will said yes to both |
| 29 Dec, 12:01 am | `c42c5c9` | No American Capitol beside the key towns: stepped temples in Iraq, small mosques in Saudi Arabia |
| 29 Dec, 12:24 am | `53fc770` | Agora's courts at Ur (match 1, with its flood) and Susa (match 4); your back row stays clear of the bench in every painted court |
| 29 Dec, 12:34 am | `c6a17bb` | New bodies for Kusarikku, Humbaba and the Karkadann in Agora (origins/again.*) |
| 29 Dec, 12:50 am | `894cf01` | Eleven deep classes in Agora (origins/ten/, the word deep in play/door.js) |
| 29 Dec, 1:00 am | `9403036` | Eight new champions in Agora (origins/finished.js lists them) |
| 29 Dec, 1:12 am | `b47c4d5` | Asag, Hannahanna's Bee, the Worm of Haftvad and the Lion of Al-Lat (origins/finished.js lists them) |
| 29 Dec, 1:32 am | `c1c3994` | Sheri and Hurri, the Face over the Door, the Goat in the Thicket, and a lighter Watcher (origins/finished.js lists them) |
| 29 Dec, 2:21 am | `881ae35` | Agora's traits list always in sight, fewer buttons (traits/, in play/door.js) |
| 29 Dec, 2:50 am | `05595bd` | Vassalia's music in every window, one at a time (link/score.js, swaps in play/door.js) |
| 29 Dec, 2:58 am | `b1ffb03` | Shared rivals for match 1 (`cast` in shell/places.js) |
| 29 Dec, 3:21 am | `342b1ba` | A harder match 1 (origins/fair.mjs, in play/door.js), a safer shop draw (origins/newcomers.js) and music that carries on in stricter browsers (link/score.js) |
| 29 Dec, 3:40 am | `dcf9758` | The Shamir, the Dog of Tyre, the Eagle of Baalshamin, the Phoenix, the Ziz, Og, the Copper Snake and the Warrior of Shihan (origins/finished.js lists them), with new numbers in origins/fair.mjs |
| 29 Dec, 3:58 am | `379e802` | Real combat sounds in Agora and Vassalia (sounds/, two entries in play/door.js) |
| 29 Dec, 4:16 am | `5cd694f` | Litan, the Caravan Camel, the Scorpion Bird-man and the Pataikos (origins/finished.js lists them), with new numbers in origins/fair.mjs |
| 29 Dec, 4:53 am | `5e17ebb` | The Fountain Leopard, the Ibex, the Re'em, the Masked Dancer and the Serpent of Bel's Temple (origins/finished.js lists them), with new numbers in origins/fair.mjs |
| 29 Dec, 5:44 am | `f9ffc58` | Lamashtu, the Twins of Ain Ghazal, Behemoth, Ashmedai and Kulullu (origins/finished.js lists them), with new numbers in origins/fair.mjs, and touch-ups to the Warrior of Shihan, Og and Asag |
| 29 Dec, 6:08 am | `e88fc42` | Ugallu and the Rat of the Dam (origins/finished.js lists them), with a new number in origins/fair.mjs, and touch-ups to Ashmedai, Kulullu and Behemoth |
| 29 Dec, 7:55 am | `c5550a5` | The Ginnaye and the Grinning Mask (origins/finished.js lists them), with a new number in origins/fair.mjs, and grey smoke for Ugallu |
| 29 Dec, 11:53 am | `56a1951` | The Wandering Rocks of Tyre (origins/finished.js lists them), with new numbers in origins/fair.mjs |
| 30 Dec, 10:35 pm | `41f8d22` | With a mouse, Agora's strip of items stays away until Armoury is pressed (traits/list.mjs and list.css) |
| 30 Dec, late evening | `d00e66d` | Match 1: rivals build Sumer and Babylon, and the shop always holds six of one and four or more of the other (origins/newcomers.js, origins/ten/iraq.js, link/cast.js, link/agora.js) |
| 30 Dec, 11:20 pm | `64aacec` | Match 1's Hint button opens the Hint Council (council/). `council = false` in play/door.js puts the old hint back |
| 31 Dec, after midnight | `f919ec0` | Marib opens three of the ten peoples (Sheba, the Nabataeans, Phoenicia) with their pair and trade gold; 60 health and rivals with items there. Take `marib` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `938e8fe` | Match 2 opens four of the ten peoples (Hittites, Phoenicia, Palmyra, Moab) with two pairs; its two gods favour Phoenicia and Palmyra. Take `saga2` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `d5e00ba` | Match 3 opens the Nabataeans, Sheba and Babylon with the Incense Road. Take `saga3` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `ae5db78` | Match 4 opens the Persians, Israel and Sumer with the Road Home. Take `saga4` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `7d2cbc3` | Match 5 opens Babylon, Sumer and Israel with the Epic of Gilgamesh. Take `saga5` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `0533ddc` | Match 6 opens Sumer, Babylon, Palmyra and Moab with two pairs. Take `saga6` out of SHOP in origins/ten/lands.js to undo it |
| 31 Dec, after midnight | `49d596d` | Match 1 opens Sumer, Babylon and the Persians, with 4 more gold at the start. Matches begun under the first Sumer and Babylon split keep it. Take `saga` out of SHOP in origins/ten/lands.js to undo it |
| 2 Jan, about midnight | `ea8c8e8` | Matches 8 to 10: Dhiban in Jordan (`maps/jordan`), Palmyra in Syria (`maps/palmyra`), Megiddo in Israel (`maps/israel`), each Vassalia with Agora, as Marib is. Will asked for them as they stand. The court is the plain one and the title pictures are stand-ins. To undo it, revert the commit that joined them |
| 3 Jan, about 12:30 am | `54be76e` | Dhiban, Palmyra and Megiddo as carved places in the storm behind the first page (shell/flood/east.js), with their signs, small chart and loading pictures. The camera sails to them as it does to the first five |
| 3 Jan, early morning | `bab39c8` | The round arenas: whole places for Dhiban, Palmyra and Megiddo with a camera that goes all the way round (`courts/round/NOTES.md`). To take one away, remove its name from `ROUND` in play/door.js |
| 3 Jan, 2 to 4 am | `c3e3fc7` | Israel map, second pass: all 46 models redrawn, real country all round the board, limestone beds on the hills, caravans and flocks on the roads. Only `maps/israel` and its line in `play/door.js` changed |
