# Concord: the design

Concord plays three games side by side as one session. **Vassalia** is the land: you expand and attack. **Agora** is the argument: you attack and defend, and its Saga is the spine of the story. **Yew** is the line: you hold. The story is in [STORY.md](STORY.md).

One rule sits above the others. **A link may hand you something, or make a choice more interesting. It may never play a move for you, take a move away, or lie to you.**

Three kinds of number appear below. *Measured* means I ran bot games through the games' own rules on 27 December. *Read* means I took it from the code. *Target* means nobody has timed it yet, and play should correct it.

---

## 1. First session: Vassalia (Iraq) with The Sundering

You are the **Sumerians of Ur**, capital Dhi Qar, in the marsh country at the head of the Gulf. In Agora you stand in a court with water at your ankles. It is the same water.

### What each game brings

| | Vassalia, quick game | Agora, The Sundering |
|---|---|---|
| Length | 7 rounds (read) | About 19 rounds, ending near 4-2 (measured, 180 matches by a bot that plays sensibly and wins about 3 in 4). A weak player is knocked out sooner |
| Turning points | Rivals raid and a crown rises from round 5 (read) | The tide rises at 2-1, 3-1 and 4-1; a philosopher is offered at 2-1, 3-2 and 4-2 (read) |
| Time per beat | 2½ minutes a turn (target) | 22 seconds a fight at normal speed (measured), so about 6 minutes of fighting in a full match, plus about 45 seconds in the shop (target) |
| Will it wait for you? | Yes, on your turn | Yes, between fights. I found no planning clock in the code |

### The 45 minutes

**This is a target. No person has played it.** What has been measured: the seven Vassalia rounds take 95 seconds with nobody at the controls, and a linked session playing itself runs from title to ending in 6 minutes (the lead thread's runs, in STATUS.md). The rest of the 45 minutes is your thinking time. A weak match can end in a dozen rounds or fewer, so nothing important should wait for stage 4.

The two games fit together at about three Agora rounds to one Vassalia turn. This is a rhythm, not a lock. Either game can run ahead, and they meet each time the tide rises (section 7).

| Clock | Vassalia | Agora | What you feel |
|---|---|---|---|
| 0:00 | | | The title goes under water. The Under-Scribe says three sentences. |
| 0:01 | **Turn 1.** Settle beside Dhi Qar | | The board is quiet. No links yet. |
| 0:04 | | 1-1 to 1-3, wild fights | Pick a team while the marsh waits. |
| 0:07 | **Turn 2.** First market | | The falcon makes its first flight: a caravan reaches the court. |
| 0:10 | | 2-1 to 2-3. Tide: knee-deep. First philosopher | **Basra goes under.** |
| 0:14 | **Turn 3** | | Word of a victory: the first goods arrive. |
| 0:17 | | 2-4 to 2-7 | Win or lose, the advisers' lamp moves. |
| 0:21 | **Turn 4** | | **The question.** Both games wait while you answer. |
| 0:24 | | 3-1 to 3-3. Tide: waist-deep. Second philosopher | **Dhi Qar and Maysan go under.** Your own capital is wet. |
| 0:28 | **Turn 5.** The crown rises. Raids begin | | A province lost here puts something in your hand there. |
| 0:31 | | 3-4 to 3-7 | Keepers start to fall, and their guards join you. |
| 0:35 | **Turn 6** | | Hold the crown, or go and get it. |
| 0:38 | | 4-1 and on, to the end | The last fight. Three points of renown are riding on it. |
| 0:42 | **Turn 7.** Wasit, the last flood | | The silt feeds you once more. |
| 0:44 | Final score, with renown | | One ending of four, and what you carried. |

---

## 2. What crosses between the games

These are the links the build uses, by the names in `link/links.js`. Five go each way. The **Size** column is my recommendation; where the first build differs, the old number is in brackets.

| Link | Event | Effect in the other game | Size | Limit |
|---|---|---|---|---|
| **Word of a victory** (`spoils`) | *Agora:* a fight against a rival is won | Your scarcest good in Vassalia | 1 good a turn, 2 if you are behind and won twice (was 1 a win, 2 when behind) | Once a turn. Stops while you lead by 3 or more |
| **The advisers' lamp** (`sight`, `dimmed`) | *Agora:* a rival fight won or lost | Hints get clearer or vaguer. Section 4 | One step | Three levels |
| **Their guard joins you** (`volunteers`) | *Agora:* a keeper is knocked out | An army in your capital | 1 army | Once a turn. Held until round 5, when raids begin |
| **The tide** (`tide`) | *Agora:* a new stage begins | Low land floods for whoever holds it. The silt feeds them, and the water takes a little from the stores | Up to 2 Food in, 1 good out | Once a stage |
| **Renown** (`renown`) | *Agora:* the match ends | Points in Vassalia's final score | 1st 2, 2nd 1, 3rd 1 (was 3, 2, 1) | Once |
| **A caravan** (`caravan`) | *Vassalia:* you settle a province | Gold | 1, or 2 when behind | 2 a round |
| **Traders** (`market`) | *Vassalia:* you build a market | A free look at Agora's shop | 1 | Once a round |
| **Veterans** (`veterans`) | *Vassalia:* you take a province by force | Experience | 2, or 4 when behind | Once a round |
| **Saved from the fall** (`saved`) | *Vassalia:* a rival takes a province from you | An item part. People carry out what they can | 1 part | 3 a session |
| **The guest** (`guest`) | *Agora:* the first philosopher you invite | They also take a chair at your council in Vassalia, beside the three you have. Al-Farabi: 1 Gold every turn you hold two markets or more. Al-Ghazali: your capital and key lands defend at +1. Ibn Sina: after a turn when you lose armies, 1 comes back | One small gift, for the rest of the game | One guest a session |
| **People who flee** (`boats`) | *Vassalia:* a rival takes a province from you | A one-cost creature joins your bench, from that country's own if there is one. With no room, 1 gold | 1 | Once a round, 2 a session |
| **The crown** | *Vassalia:* you hold the crown | Every Agora shop opens with a free look, and still does if you held it when Vassalia ended | 1 a round | From round 5, when the crown appears |
| **The land stands as one** (`whole`) | *Vassalia:* you hold a whole region | Health in Agora | 5, or 8 when behind | Once a round |

**The flood should come from the sea.** The build uses Vassalia's own list, which runs down the Tigris from Nineveh to Maysan. For this match I would flood the south instead: **Basra** at stage 2, **Maysan and Dhi Qar** at stage 3, **Wasit** at stage 4. It walks up the map from the Gulf, so you learn the south of Iraq in order without being taught it, and it reaches your own capital in the middle of the session. It also fits the science: a 2025 study argues that tides once pushed far up the lower rivers and shaped early Sumer ([Woods Hole](https://www.whoi.edu/press-room/news-release/southernmesopotamia)).

**When a link lands.** Never in the middle of a move. Vassalia takes its links at the start of your turn, Agora at the start of planning.

**What to see and hear.** A gyrfalcon carries every link. The story explains why. It leaves the edge of the window where something happened and comes in over the edge of the other, and the slip of paper is what it was carrying. One wingbeat out, one bell on landing, under a second. With reduced motion there is only the slip and the bell.

### How big, and why

A quick game in Iraq is close. With no links, half of my runs ended within 3 points. So small numbers matter. When I gave a hint-following Babylonian 2 goods every turn, wins went from 49% to 74%, which lets one window decide the other.

Measured with 700 games a row: Sumerians of Ur, head start 0, two Agora rival fights between turns. Goods, armies and renown are counted. The tide, the hints and the question are not.

| How you do in Agora | Follows the Hint | Only settles and builds |
|---|---|---|
| No links | 59% | 38% |
| First build, about half the fights won | 72% | 45% |
| First build, 3 in 4 won | 83% | 54% |
| **Recommended**, about half won | **68%** | **43%** |
| **Recommended**, 3 in 4 won | **74%** | **49%** |

A strong Agora match should be worth 10 to 15 wins in 100. You feel it, and the land still decides.

Going the other way, 1 gold every third round and two item parts lifted a sensible bot in The Sundering from 76% wins to 83% (180 matches each). The five links above give more than that when you are losing, so watch them in play.

**In the real games.** The table above comes from a model. These are whole sessions of the two real games, joined by the finished link, with scripts choosing the moves:

| How you play Vassalia | Without the link | With it | Sessions |
|---|---|---|---|
| Settle and build only | 35% | 42% | 60 and 48 |
| Follow the Hint | 55% | 65% | 60 and 48 |
| Attack at good odds, aim for the key lands | 54% | 62% | 67 and 48 |

That is 7 to 10 wins in 100, a little under what was wanted. With this many sessions each number could be out by about 14 either way, so treat them as a guide. About half of them ended within 3 points, and the court's last points changed the winner in 11 of 144.

**With the guest, the meetings and the longer crown.** Measured again on the evening of 27 December, 144 fast sessions a row, half following the Hint and half only building. "Strong" and "weak" are how well a script played Agora.

| | Vassalia won |
|---|---|
| No link | 51% |
| Linked, all sessions | 50% |
| Linked, strong Agora | 58% |
| Linked, weak Agora | 42% |

The links no longer hand you the land: they pass on how Agora is going. The whole-row figures could be out by about 8 either way and the halves by about 12. The guest's first version (up to 2 Gold a turn, or +1 for all your land) took wins from 46% to 60% against the old links over 96 sessions a side, so it was cut.

**For the build:**
- Start Ur with a **head start of 0**, not Iraq's usual 3. That 3 was tuned for the Babylonians; with it Ur wins 67% with no links at all.
- Free armies before round 5 are risky. In my runs one extra army in the capital on rounds 2, 4 and 6 dropped a Babylonian builder's wins from 27% to 9%. I did not find out why.

### Links worth trying next

Add one at a time, and only if the session feels thin.

- **The guest, the boats and the crown are built.** They are in the table above. The guest has a chair of their own because most of Vassalia's chancellor gifts do nothing in a quick game, and swapping one out could cost you something.
- **The empty chair.** A keeper knocked out makes the nearest rival house miss its next attack.
- **A map that remembers.** Land you did not hold in match 1 belongs to your rival in match 6.

---

## 3. Stopping a runaway

1. **Help follows need.** Links grow when the game that receives them is losing, and goods stop when you lead by 5 or more.
2. **Every link has a ceiling.** A brilliant ten minutes cannot be banked.
3. **Losing sends something too.** A province lost puts an item part in your hand. Losing in one window is a reason to look at the other.
4. **Renown can settle a close game, never a lopsided one.** Three points is one key province. If it still decides too many sessions, cut it to 2, 1 and none first.
5. **Nothing compounds.** No link makes another link bigger.
6. **Each game keeps its own ending.** Winning Agora never ends Vassalia, or the other way round.

---

## 4. Hints

**Match 1 has the Hint Council instead of what follows** (`council/NOTES.md`). The lamp below still runs matches 2 to 6.

The hint is always worked out by Vassalia's own Hint button. Concord only decides how much of it you read.

| Lamp | You read | Example |
|---|---|---|
| **Bright** | The move and the reason | *Settle Maysan: it makes Materials, which none of your land makes yet* |
| **Steady** | The move, as the quick game gives it now | *Settle Maysan* |
| **Low** | The kind of move and the region | *The lamp is low. There is good empty land in Southern Iraq* |

- You start Steady, which is the hint you already know. One rival fight won is a step up, one lost is a step down.
- **It never lies.** All three come from the same answer.
- Three rules I would add. If your capital or the crown is in danger, the lamp is never Low. It is never Low for more than two turns running. A hint that needs a bank trade always says so, because that is the part people miss.

**My view on hints in Agora: leave them out for now.** Agora already has Socrates as a coach, and a second voice would crowd a small screen.

---

## 5. The question

Once a session, before the second tide, both games wait and you are asked one thing. You are never told that an answer was right. For The Sundering it is the Saga's own question, made plain:

> *The water is at the door. What do you carry out first?*

| You say | From now on |
|---|---|
| **The grain** | Each flood leaves you 2 more Food |
| **The tablets** | The advisers' lamp never goes Low |
| **The people** | Each flood sends you 1 army |

You will be fed, or know, or not be alone. At the end you are shown your answer beside what you did, and nothing is said about it.

**The Under-Scribe should ask it, not Ibn Sina.** Agora's Saga keeps a rule that no real thinker, ruler or god speaks, and Concord should keep it too. A small line can say whose idea a question comes from. Questions for the other matches are in [story/matches.json](story/matches.json).

---

## 6. Winning, losing, saving

**Vassalia is won** on its own score plus renown. **Agora is won** by its own rules. Together they give one of four endings:

| | Agora won | Agora lost |
|---|---|---|
| **Vassalia won** | **Concord.** The water leaves and the land is still there | **The land held.** Dry ground, and nobody left to argue with |
| **Vassalia lost** | **The court held.** You kept the argument and lost the ground | **The water.** What you carried is still in your hands |

Every ending opens the next match in Concord if you won either game. Agora still opens its own Saga matches by its own rule, which is an Agora win, and its lock stays exactly as it is.

- **If Vassalia finishes first,** its result waits under a seal until Agora ends. You can break the seal, and renown is then counted from your place in Agora at that moment.
- **If Agora finishes first,** the renown is shown at once and waits for the last turn.
- **Saving.** Concord keeps its session under keys starting `concord`: the match, the links already paid, the lamp, your answer and any waiting notes. Vassalia's quick game is saved each turn, in Concord's own slot so it never replaces yours. Agora does not save a match in play (read), so Concord cannot either.
- **If the Vassalia window closes,** reopen it and carry on from the last turn. Notes wait.
- **If the Agora window closes,** that match is gone. Concord says so plainly, keeps your links and your land, and offers The Sundering again from the start. Links already paid are not paid twice.
- **If Concord's own window closes,** both games play on as ordinary games. Reopening it picks up the thread.

**A victory of ideas, for the full game.** In a 20 round Vassalia campaign, Agora wins could be a real way to win, like Civilization's cultural victory: light six lamps, one for each match of a region, across a longer campaign. In a 7 round game it would end things before the land mattered, so there it stays as renown.

---

## 7. Attention

This makes or breaks the mode.

1. **One game asks at a time.** If both are waiting, nothing blinks. A thin gold line under one window says which would like you next.
2. **Vassalia waits on your turn, always.** It also holds its rivals while an Agora fight is on, so you never miss a raid. It has a pause for this in Watch mode (read); the link needs to reach the same thing in normal play.
3. **Agora waits in planning, always.** A fight is about 22 seconds and asks nothing of you, which is a good time to look at the map.
4. **While a Yew wave is running, nobody else may ask for anything.** Vassalia holds, Agora holds in planning, notes stay folded, no falcon, no bell.
5. **Every link can be ignored.** None needs an answer or runs out. Leave the strip alone for ten minutes and you have two good games.
6. **Sound follows your eyes.** The game you are in is at full volume, the others are low.
7. **The games meet when the tide rises.** A strict turn lock would leave you waiting every turn. Letting them drift for good would put Vassalia's last round in Agora's stage 2. So there are three meeting points at most:

| Agora reaches | Vassalia begins (7 rounds) | (10 rounds) |
|---|---|---|
| stage 2 | turn 3 | turn 4 |
| stage 3 | turn 5 | turn 7 |
| stage 4 | turn 7 | turn 10 |

Whichever arrives first waits. In Agora you can still shop and arrange your board, and only the fight waits. In Vassalia your last turn is over, the rivals have moved, and the dice wait. You are told only when you ask to go on, with one button to the other game and one that says you would rather not wait. Nothing starts by itself in the window you are not looking at. The wait ends on its own if the other game is over or its window is shut. In all other pairings there are no meetings.

---

## 8. The other three pairings

### Yew + Agora
Your archers hold the ground outside the court. Agora waits in planning while a wave runs, and Yew waits between waves (read: the next wave starts when you call it).

| Event | Effect | Size and limit |
|---|---|---|
| Agora: a rival fight won | Crowns for Yew's council | 10 each, 40 between waves: one load of arrows |
| Agora: a keeper knocked out | One company comes to the next wave fully rested in heart | 1 a wave |
| Agora: the tide rises | The field is wetter, which slows armour and horses | One step a stage |
| Yew: a wave beaten | Gold in Agora | 2 gold a wave |
| Yew: a wave beaten with no part of the line broken | An item part | 1 a wave, 2 a battle |
| Yew: a leader shot down | One free shop roll | 2 a wave |

About five Agora rounds to a wave. The battle ends at Agora's stage 4. For the Middle East the battle is the Ishtar Gate, with bricks laid in Agora showing on the wall.

### Vassalia + Yew
You choose where to grow, and pay for it on the wall. One wave after every second Vassalia turn.

| Event | Effect | Size and limit |
|---|---|---|
| Vassalia: Materials income | Stakes | 10 for each 3 Materials provinces, 30 a wave |
| Vassalia: markets | Crowns | 5 a market, 40 a wave |
| Vassalia: a crown or capital held | A leader arrives late | 1 a wave |
| Yew: a wave beaten | No raids on you next round | 1 round |
| Yew: a wave beaten with the line whole | An army in your capital, from round 5 | 1 a wave |
| Yew: the battle lost | The house nearest you gets 3 goods. Your capital is safe | Once |

### All three
Two decisions, then one storm. A cycle is **one Vassalia turn, three Agora rounds, and then, every second cycle, one Yew wave** with the other two held. That is seven turns, about nineteen rounds and three waves, for a target of 60 to 65 minutes.

- Only Agora and Vassalia keep the links above. Yew adds two: a wave beaten counts as word of a victory, and arrows come from markets. More than that is noise.
- You can skip any wave. A skipped wave counts as held with losses: no reward, no penalty.
- On a laptop, one game is large and two are small. A small window shows only its state. When a wave begins, Yew takes the large place by itself, and gives it back afterwards.

---

## 9. Matches and maps

One Vassalia map for each match in the Middle East. The reasons are in STORY.md.

| Match | Vassalia | You are | Yew |
|---|---|---|---|
| 1 The Sundering | Iraq | Sumerians of Ur, Dhi Qar | none tonight |
| 2 The Drowned Shrine | The headwaters, 8 rounds | Artuqids, Diyarbakır | none tonight |
| 3 The Buried Treasury | Saudi Arabia (new) | a caravan house of the north-west | none tonight |
| 4 The Sun Court | Iran (new) | a house of Fars or Khuzestan | none tonight |
| 5 The Ishtar Gate | Iraq | Babylonians, Babil | **the full battle** |
| 6 The Confluence | Iraq | see below | none tonight |

**Iraq three times is a strength if the third game remembers the first.** In match 6 the last rival, the Other You, starts holding the provinces you did not hold at the end of match 1. If you have no record of match 1, it holds Basra and Maysan. If you held the south, it starts with more men and a stretch of open marsh instead, so it is a real rival either way. You play whichever of Ur or Babylon did better for you.

**Does one map to a match hold up?** It fits Iraq: 7 turns against about 19 rounds. Turkey's quick game is 10 rounds, so match 2 runs near an hour. Try it before cutting anything; if it drags, 8 rounds would be my first trim.

**One Yew battle for each match, or one for the region?** The brief says one for the region. The owner first wanted one for each. My pick is the brief: build the Ishtar Gate properly, then add single waves of about four minutes to the other five if it is loved.

---

## 10. What to watch in play

1. Do you ever look for the strip and not find what changed? Then the falcon is landing in the wrong place.
2. Is any link never noticed? Cut it.
3. Does the question feel like a quiz? Then the answers are too tidy.
4. After a loss in Agora, do you want to go to Vassalia? That is the whole idea.
5. Does the tide make you say a province's name out loud? Good.
