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

No person has played a whole match. Whether the tide feels slow needs one.

The check for all of this is `tests/link/shared.mjs`.

---

# All six in order, 28 December

Claude played the six matches one after another as one player, choosing every move and looking at each screen, then two of the Yew battles. Vassalia and Agora side by side, the Saga unlocked in a test browser only.

| Match | The land | The court | What it was like |
|---|---|---|---|
| 1 Ur | won 24 to 13 | won | Easy to start on |
| 2 Birkleyn | won 31 to 17 | won | The crown lost, and taken back on the last turn |
| 3 Hegra | won 27 to 18 | won with 7 health | Close at court |
| 4 Susa | won 29 to 19 | lost the last fight, 1 health to 5 | The crown at Kermanshah settled it |
| 5 Babylon | level on 18, won by the court's 2 points | won 14 fights to none | The gate missed its second course by one brick |
| 6 Qurna | 2 behind, drawn level by the court, won on more ground | won, after eight fights in a row | The best of the six |

Yew: Ur held all three waves, two easy and one hard. Qurna was lost in the third because the bows were lowered late. The intro explains it, so it is fair. Its test passes for both.

One careful player winning five courts of six says the matches are not too hard. It does not say how they feel to a person.

## Fixed

1. The answers to the big question were dark on dark in the carved look.
2. The last page missed the drama. It now says first what decided the match: a crown, the court's points, a last fight.
3. When two rivals took land in one round, one name stood for both.
4. Slips sat on Agora's own pages while they waited for an answer.
5. The ribbon said "Won" while the count was still sealed.
6. In half a window, Agora's trait counts stood on the names.
7. So did the gold held back for upkeep.
8. A place that changed hands three times was told as lost or won once.
9. "Pay nothing" for one place is now "Pays nothing for a round".

![The question, in four of the stones](playtest/after-question.jpg)

## The last match remembers the first

Will said yes on 28 December. If you did well in match 1 the Other You had nothing, and won 4 games in 100. It now has more men and a stretch of marsh, and wins 16. If you did badly it has the land you let go, and wins 18 to 25. The player wins 53 to 60 either way.

![Before the match](playtest/remember-before.jpg)

![At the end, with one result set up for the picture](playtest/remember-end.jpg)

## Seen, and left

- The land ends well before the court, so its count is sealed for a long time.

Fixed later the same night: carved buttons too small for their words, numbers on the philosopher plaques growing over the words beside them, and Vassalia's small map covering a corner of the flat map when all of it is already in view.
