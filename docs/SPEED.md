# Speed

Measured on Will's Mac on 27 December 2026: a MacBook Air with an M2 chip and 16 GB, high quality, a sharp screen. The figures are milliseconds for one whole picture, script and graphics card together. Under 17 keeps 60 pictures a second. Under 33 keeps 30.

| | Before | After | Faces drawn |
| --- | --- | --- | --- |
| Marshes map, whole map in view, 2520 x 1312 | 42 | 26 | 5.9 million, now 1.8 |
| Saudi map | 32 | 26 or less (taken before the last two savings) | |
| Iraq map, as it was before its own buildings | 26 | | |
| Iraq map, with its own buildings and movement | | 24 | 1.2 million |
| Turkey map, with its own buildings and movement | | 33 (21 at best) | 0.95 million |
| Yew, The Sundering | 17 | not changed | |
| Agora, a fight with 13 champions, at 1440 x 750 | about 20 | not changed | half a million |

The Iraq and Turkey figures were taken on the live site late the same evening, with the browser out of sight. The card's own speed went up and down by half as much again between readings, so read them as rough. Compare only figures taken side by side in one sitting:

- What moves on the maps (`maps/alive.js`) costs too little to tell from the noise. A picture that redraws the shadows costs about 3 to 9 more, about five times a round.
- Close up, Iraq took about 24 at best and 35 to 38 in the middle. The ground is the dearest part, 3 to 8 of that. It is the price of ground that stays sharp close by. If a machine can't keep up, Vassalia lowers its own sharpness by itself: at 1.4 dots instead of 1.75 a close view takes about a fifth less.
- On Iraq and Turkey the plainer far shapes made no difference that could be told from the noise. They earn their keep on the marshes and Saudi maps.

The Agora figure was taken while something else was also using the card, so the true one is likely lower. Loading times and frame rates are in the next section.

In cloud Chromium, whole map in view, the new Iraq map went from 1.5 million faces to 1.2, and Turkey from 1.6 million to 0.95.

## The live site, with the page in view

Will ran `lab/speed.html` on the same Mac later that evening. A few rows came back as zero because the page had been out of view for part of the time, so those four were run again.

| | Pictures a second | First picture |
| --- | --- | --- |
| Each of the six maps alone, 900 x 1305 | 59 to 60 | 2.1 to 2.8 seconds; Babylon 6.8, marshes 4.7 |
| Agora alone | 60 | 1.1 seconds |
| Each of the six Yew battles alone | 60 | 1.7 to 6.3 seconds; The Sundering was not caught in view |
| Two at once, side by side in a 2040 x 1200 window | 60 for the map, 20 for Agora | 2.3 and 5.4 seconds |
| All three at once, same window | 60 for the map, 20 each for the others | 2.7, 5.7 and 8.5 seconds |
| All three in a tall, narrow window, where the map's picture is twice as large | 40 for the map, 20 each for the others | 2.7, 5.4 and 7.2 seconds |

The games that rest at 20 were held there on purpose by `link/calm.js`. Since 28 December they rest at 30. The times to the first picture depend on what the browser had already kept.

Not settled: the Mac's own sharp screen with all three open. In that run everything sat at 30, with one game or three, with or without `calm.js`, and with work to spare. That looks like a limit set by the Mac or the browser, which was on battery, but it was not tracked down. One picture took 21 milliseconds for Turkey full screen there, and 15 for the map when all three were open.

## On a busy machine (28 December 2026)

Will found the game laggy in general and the Mac froze once, with a lot of other programs open. What was measured, in cloud Chromium with no graphics card:

- **Memory does not run away.** With two games open the whole browser takes about 2.1 to 2.4 GB (more than a real card would need, because the drawing is done in software too). After leaving a match, script memory falls to 4 MB and no game is left behind. The browser holds on to freed memory, about 190 MB more after each match, and gives it back when the machine asks. The version from before the shared flood behaves the same. `tests/speed/again.mjs` repeats this.
- **It is heavy, and it never eased off enough.** Vassalia's own watcher does not count a picture that takes over a quarter of a second, so on a choking machine it did nothing. And a game you only watched was held to 20 pictures a second, which looks like lag.
- **The long pauses were at the opening.** Vassalia built a board for its menu, a harbour behind the menu, and then the match's board twice, while Agora loaded beside it. The one loading picture (`link/straight.js`, `link/ready.js`) builds each thing once, one game after another.
- One pause is left: just before Agora's court falls it prepares the lower floor, 2.5 seconds here. It is in Agora's own code, and it was put there so that the fall itself runs smoothly.

`link/calm.js` now watches how often pictures really come, and does this by itself:

| What it sees | What it does |
| --- | --- |
| Under 46 a second for three seconds | paints the board with fewer dots, one step at a time, never under 1 |
| A step that did not help | undoes it (a battery saver that holds pages to 30, for one) |
| Room again | puts the dots back, and waits longer each time before it tries |
| Under 14 a second | 30 at most, fewest dots, and the other games all but stop |
| Your turn, and nobody has touched anything for 12 seconds | 30 a second |

The light on the maps is never taken away. `tests/speed/pressed.mjs` checks all of this with a made-up clock, in a second. None of it has been tried on a real busy Mac.

## What new art costs (28 December 2026)

Counted in cloud Chromium, not timed on a real graphics card. `node tests/speed/weigh.mjs file.glb` weighs one figure; `tests/speed/court.mjs` counts Agora's whole court with both philosophers seated.

| | Before | After |
| --- | --- | --- |
| Philosophers, all six (8f7ff7a), whole court | 111 draw calls, 295,000 faces, 265 MB of pictures | 106, 280,000, 273 MB |
| Kusarikku, second pass (0364057), five of him in the court | 80 draw calls, 318,000 faces; 13.7 MB of pictures a star | about 115, 333,000; 24.4 MB (the first pass was 31.7) |
| Humbaba (e733739), five of him in the court | 107 draw calls, 319,000 faces, 180 MB | 113, 336,000, 230 MB |
| Karkadann (e733739), five of him in the court | 116 draw calls, 293,000 faces, 223 MB | 102, 335,000, 245 MB |
| Tepegöz, ours (first figure, then e733739), five of him in the court | 60 draw calls, 225,000 faces, 188 MB | 96, 387,000, 194 MB |
| Simurgh and Girtablilu (ef8f33c), five of them in the court | 73 draw calls, 273,000 faces, 210 MB | 79, 304,000, 212 MB |
| Court at Susa (4b80ea3), draw calls | 107 | 106 |
| Court at Ur (2f1223a), dry half, with the same five Simurghs | 71 draw calls, 249,000 faces, 208 MB | 57, 125,000, 251 MB (both halves are kept ready) |
| Ur under the flood | 141 draw calls, 504,000 faces, 196 MB | 88, 128,000, 233 MB |
| The flood closing over it: shaders built on the way (FALL=1) | 67, all in the hold before the fall | 1, and no wait over 90 ms |
| All of it with the headwaters creatures, a whole match 1, most picture memory in the court | 465 MB | 628 MB (different champions were bought, so this is rough) |

In that joined match opening the two games took one wait of 2.3 seconds and a few shorter ones. After that no wait in either game passed a quarter of a second. Agora lets go of models that nobody has wanted for three minutes once its pictures pass 420 MB. The scripted match is over in a minute, so it hardly gets the chance: a real match should hold less.

A rough budget for a figure: up to 100,000 faces close up, because Agora makes lighter shapes for its own camera; about 8 separate pieces; about 20 MB of pictures a star, with the same picture shared between stars where it can be.

## What was done

1. **`link/calm.js`: the game you are in comes first.** Open together, three games fought over one graphics card. Worse, Vassalia answers a slow stretch by dropping its painted light for the rest of the visit, so another game could take the beauty off the map. Now the game you are using runs at full speed and the others draw 20 pictures a second (30 for a fight in Agora). A game that is held back does not lower its own sharpness because of it. `CONCORD.calm` says who is held. The session setting `calm: false` turns it off.
2. **`maps/far.js`: plainer shapes for far things.** From the whole-map view a house is twenty dots wide, and all of its thousands of faces were being drawn. Each kind of thing gets a few plainer copies, and the plainest whose edges stay within about a dot of the real shape is used. Move in and the full shape is back. Things outside the picture are not sent to the card. It works on every map with no list to keep.
3. **Two smoothings a dot, not four, on a sharp screen,** and none on the canvas under the lens, which smooths already.

Pictures of all six maps with and without this differ by less than half a step in 255 on average. They were also looked at side by side.

Things that move by their place in a list, such as the camels in `maps/alive.js`, are left alone. Mark a group with `userData.alive = true` to have it left alone too. Add `?far=0` to a map's address to turn the plainer shapes off.

The marshes' oil pump model was 2.7 MB and is now 1.0 MB. Its shape is the same and its pictures are smaller. Close up the two look alike.

## Measuring again

Open `lab/speed.html` and press the button. It takes about five minutes, uses a session of its own and tidies up after itself. Keep the page in view the whole time: a hidden page is slowed by the browser and the numbers mean nothing. Close other heavy programs. `lab/dig.js` finds the dearest thing in a picture, and its `calibrate()` shows whether something else is using the card (5 to 7 is quiet on that Mac, 10 is not).

`tests/speed/calm.mjs` checks who is held back, and that no game loses sharpness.

## Worth doing next

- Yew could also use two smoothings a dot on sharp screens (`samples` in `yew-short/render/finish.js`). It would save perhaps 2 or 3 milliseconds. This is an estimate.
