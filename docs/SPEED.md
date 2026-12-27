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

The games that rest at 20 are held there on purpose by `link/calm.js`. The times to the first picture depend on what the browser had already kept.

Not settled: the Mac's own sharp screen with all three open. In that run everything sat at 30, with one game or three, with or without `calm.js`, and with work to spare. That looks like a limit set by the Mac or the browser, which was on battery, but it was not tracked down. One picture took 21 milliseconds for Turkey full screen there, and 15 for the map when all three were open.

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
