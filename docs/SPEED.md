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

The Agora figure was taken while something else was also using the card, so the true one is likely lower. The first loading times and the frame rates with several games open were taken with the browser out of sight, where it slows every page down, so they are not given here.

In cloud Chromium, whole map in view, the new Iraq map went from 1.5 million faces to 1.2, and Turkey from 1.6 million to 0.95.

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
