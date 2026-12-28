# Ten origins: bonuses, pairs and numbers

A trial for Will to judge. Nothing loads this folder yet, so nothing in the game has changed, and leaving it out is how to go back to six.
The champions are in `list.json`, from the thread that wrote the list. The bonuses' effects are ours; what each is named after is history. The eleven classes that go with the origins are in `CLASSES.md`.

| Origin | Country | Bonus | With 2 | With 4 and 6 |
|---|---|---|---|---|
| Sumer | Iraq | Written Down | Each time a Sumerian uses its power, your whole side’s powers hit 20% harder for the rest of the fight | 28%, 36% |
| Hittites | Turkey | Chariot Charge | A Hittite’s first blow takes a further 6% of its target’s health and staggers it | 10%, 15% |
| Persia | Iran | The Ten Thousand | The first Persian to fall rises again at 35% health | 2 at 50%, 3 at 75% |
| Nabataeans | Saudi Arabia | Hidden Cisterns | Every 3 seconds, Nabataeans drink and heal 5% of their health | 8%, 12% |
| Phoenicia | Lebanon | Merchants of Tyre | After each fight with a rival, won or lost, gain 1 gold | 2, 4 |
| Sheba | Yemen | Frankincense | Smoke fills Sabaean creatures with 2.5 power a second | 4.5, 7 |
| Moab | Jordan | Mesha’s Rising | Once below half health, a Moabite hits 30% harder and can no longer be stunned | 50%, 75% |
| Palmyra | Syria | Zenobia’s Conquest | Each time a rival falls, every Palmyrene hits 12% harder for the rest of the fight and heals 6% of its health | 20%, 30% |
| Israel | Israel | Hezekiah’s Wall | They start each fight behind a shield of 14% of their health | 24%, 36% |
| Babylon | Iraq | Eye for an Eye | Whoever harms a Babylonian takes back 20% of the harm | 35%, 55% |

| Pair | Two from each of | What both peoples get |
|---|---|---|
| The Epic of Gilgamesh | Sumer and Babylon | Both peoples deal 12% more damage |
| The Karatepe Stone | Hittites and Phoenicia | Both peoples gain 12 armour |
| The Road Home | Persia and Israel | Both peoples attack 10% faster |
| The Incense Road | Nabataeans and Sheba | Both peoples start each fight with 40% of their power |
| The King’s Highway | Moab and Palmyra | Tolls: 1 gold after each fight with a rival |

## Where each comes from

- **Sumer**: the first writing. **Babylon**: Hammurabi's laws, "an eye for an eye". **Phoenicia**: Tyre's sea trade. **Sheba**: frankincense.
- **Hittites**: heavy chariots, as at Kadesh. **Persia**: Herodotus' Immortals, always ten thousand, each replaced as he fell. **Nabataeans**: rock-cut cisterns that kept a desert people in water.
- **Moab**: the stone King Mesha set up at Dibon, about 840 BC, says he freed his land ([Mesha Stele](https://en.wikipedia.org/wiki/Mesha_Stele)).
- **Palmyra**: Zenobia's conquests, about 270 AD.
- **Israel**: Jerusalem under Hezekiah in 701 BC. Sennacherib's own account claims the siege and not the city's capture ([siege of Jerusalem](https://en.wikipedia.org/wiki/Assyrian_siege_of_Jerusalem)). It rests on a wall and a siege, not on scripture or worship.
- **Epic of Gilgamesh**: Sumerian poems that Babylon made into one epic. **Karatepe Stone**: one text in Phoenician and in the hieroglyphs of the Hittites' heirs, which helped scholars read them ([Karatepe](https://en.wikipedia.org/wiki/Karatepe_bilingual)). **Road Home**: Cyrus of Persia let Judah's exiles return. **Incense Road**: from Yemen through Hegra to Petra. **King's Highway**: through Moab and on to Tadmor, which is Palmyra ([route](https://en.wikipedia.org/wiki/King%27s_Highway_(ancient))).

Looked up: Mesha, the siege, the highway. The rest is general knowledge and should be checked before the words are final.

## How many origins should a match open?

Measured before the new classes; `CLASSES.md` has the matches with them. 1,200 simulated matches each way: a scripted player against Agora's rivals, 120 for each of the ten matches.

| Shop | You win | Three-star creatures a match | Origins at four or more |
|---|---|---|---|
| Today, Agora's three lands | 28% | 0.15 | 0.54 |
| **Ten, three open** | **29%** | **0.20** | **0.53** |
| Ten, four open | 38% | 0.07 | 0.32 |
| Ten, five open | 41% | 0.02 | 0.19 |
| Ten, all open | 50% | 0.001 | 0.12 |

**Three open a match**: its own people, the other half of their pair, and a visitor (`OPEN` in `origins.js`). A win rate over 1,200 is good to about 3 points; over the 120 of one match, to about 9.

- The finale opens four. With three it was won 15%, against 31% today. With four, 26% of 270 matches.
- The first match was won 58%, against 71% today. Changing the visitor did not help (53 to 61%), and the rivals already get no items there. You now begin it with 4 more gold, and with the new classes it is won 74%.
- Matches 5 to 9 have no layer of their own in Agora yet. They were played with match 2's rules, so their numbers will move.

## How even are they?

- **Bonuses**: the same team against itself, one side with the bonus. With the new classes, nine of the ten win 57 to 69% with two, 72 to 87% with four, 88 to 98% with six. Sumer is the lowest at two and four. Agora's own three win 63 to 82, 72 to 98 and 89 to 100. Phoenicia gives gold and does nothing in a fight.
- **Pairs**: four win 71 to 78%. The King's Highway gives gold.
- **Champions**: `numbers.js` evens all 64 out against others of their cost, Agora's own included. Measured on fresh fights they win 41 to 56%.
- In whole matches a pair lights about once in six at the end. The scripted player does not aim for them; a person would.

## To repeat it

`trial/bonus.sh` (bonuses, 30 seconds), `python3 trial/even.py` (champions, 90 seconds), `SEEDS="21 22 23" GAMES=40 trial/matches.sh now 3 4 5 10` (matches, four minutes), `node --import ./trial/hook.mjs trial/check.mjs` (checks).

## To put it in the game

The classes, `data.js` and `battle.js` are in `play/door.js` already. For the origins, `join.js` runs before Agora's rules and `rules.js` stands in for its `rules.js` (the `swap` there). Still to do: figures, cards, icons and voices for the new champions; showing the pairs in Agora's list of traits; the Headwaters' healing, which `battle.js` leaves out.

Not tested: a person playing, a real page, a saved match.
