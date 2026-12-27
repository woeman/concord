# Whole matches, played through

27 December 2026. What it is like to play a match from the first page to the last, what got in the way of the fun, and what was done.

## What was played

| Match | Games | How | How it went |
|---|---|---|---|
| 1, Ur, as a new player had it that afternoon (32 health, no tide) | Vassalia, Agora | Real clicks and real choices, start to finish | Second at court, out at 3-6 to a rival with 6 health left. Second on the land, 15 to 17. Close, and good |
| 1, Ur, with the real tide (60 health) | Vassalia, Agora | The land by the hint, the court by a sensible script | To 3-6, with the land leading and the crown held. Not played to the end |
| 4, Susa | Vassalia, Agora | The same | Out fourth at court. The land led 22 to 17 at turn 7 of 8. Not played to the end |
| 6, Qurna | Vassalia, Agora | The same | Out fourth at court at 4-4. The land won 33 to 21 |
| 1, Ur, at the wall | Vassalia, Yew | Set out by "Set them out for me", waves run at speed | Two waves held, the third under way. This checks the parts, not the feel |

The scripted court hardly ever rolls the shop, so its losses say nothing about whether matches 4 and 6 are fair.

## What got in the way, worst first

**1. "Invite" on the small panel did nothing useful.** Choose "See the board first", then "Invite Ibn Sina", and the three cards opened again. Agora's panel tells its two buttons apart by looking for the nearest thing marked `data-look`, and our shared look marks the whole page with that word. Fixed in `link/agora.js`. The third face also stood on the first words beside it. Fixed in `link/clear.css`.

![Before](playtest/before-panel.jpg) ![After](playtest/after-panel.jpg)

**2. The one flood could not be seen.** Two provinces were under water here, and the only signs were a small wave mark and a slip of text.

![Before: Dhi Qar and Maysan are under water](playtest/before-flood.jpg)

Now, when the tide lands, one wave crosses every window at once and drains away in about five seconds. It takes no clicks, and it stays out of a wave at the wall. It is in `link/flood.js`.

![After](playtest/after-flood.jpg)

**3. The land waits a long time, and nothing said how long.** The land has 7 turns and the court about 20 rounds, so the land can wait five or six court rounds at the later tides. A thin waterline along the strip now has a mark for each tide and a boat for each game, so you can see who is behind and how far off the tide is (`shell/tideline.js`). The wait itself is the same length. See "For Will".

![The wait at turn 7](playtest/long-wait.jpg)

**4. Two endings at once.** The court's last page and the land's last turn began in the same moment, side by side.

![Before](playtest/before-two-endings.jpg)

Now the land says "The court has risen" and waits for you. It begins when you press Begin or click into it, or by itself after 25 seconds.

![After](playtest/after-last-turn.jpg)

**5. The last page was flat.** It gave two results and sent you back to the map. It now tells what happened in up to three sentences, taken from the letters the games sent each other, and offers the next place when it is open to you (`shell/telling.js`).

![After](playtest/after-ending.jpg)

**6. Gifts did not say why they came.** "A lamp is lit, 1 Materials" is now "You beat Hana, 1 Materials". Sizes are the same. Slips no longer land on top of the question.

## What already works, and should be left alone

The fight for the crown. "Without Ibn Sina, you lose this." The boat that brings a creature after you lose a province. The question. The last round. The hint.

## For Will

Not built, because it changes the shape of a match: **more meetings between the tides**, so the land waits a little and often instead of rarely and long.

## Seen, and left

- In a half width window the three philosopher cards show one at a time, with no sign that there are more.
- An open province card covers half the map in a half width window, and can hide the province you want next.
- Armies given by a link always land in the capital, often far from the fighting.

## Still not known

No person has played a whole match. Whether the tide feels slow, and whether matches 2 to 6 are too hard at court, needs one.

The check for all of this is `tests/link/shared.mjs`.
