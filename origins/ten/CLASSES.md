# The eleven classes

In the live game since 29 December 2026, with today's champions and three homelands. They also work with the ten origins, which are still a trial.
Every champion has its people (a homeland, see `BALANCE.md` for the ten) and two classes: its kind and its calling. The names and effects are ours.

Every class grows the same way, so a player learns it once. **Two** makes its own creatures better. **Three** gives the whole side a share. **Four** makes something new happen. **Five** is the rule you remember. The first two also grow stronger with each step.

| Class | With 2 | With 3, the whole side too | With 4 | With 5 |
|---|---|---|---|---|
| **Beasts** | Heal for 15% of the harm their blows do | Your side attacks 3% faster | Each time a Beast fells a rival, the whole pack attacks 10% faster | Beasts devour any rival they bring under 12% health |
| **Serpents** | Poison with every blow, 9 a second for 3 seconds | The rest of your side poisons for 2 a second | Poisoned rivals attack 10% slower | When a poisoned rival falls, its poison spreads to those beside it |
| **Winged** | Dodge 14% of blows | Your side dodges 3% more | After a dodge, their next blow hits twice as hard | Every dodge sends a storm of feathers back at the attacker |
| **Guardians** | Gain 20 armour | Your side gains 4 armour | Each Guardian once shields an ally who falls under 40% health | For the first 4 seconds, your whole side takes 30% less harm. Then the gates open, and it hits 30% harder |
| **Tricksters** | Begin with 22% of their power | The rest of your side begins with 4% | After its first power, a Trickster gets half of it back | It gets all of it back, and acts again at once |
| **Deathless** | Rise once at 10% health | The first of the others to fall rises at 6% | Rising, they burn every rival beside them | They rise a second time, with half as much health |
| **Bulwarks** | Gain 15% health | Your side gains 2% health | Under half health, they take a fifth less harm | Under half health, each once bars the way: rivals near it must attack it, and it gains a shield |
| **Warriors** | Do 12% more harm | Your side does 3% more | A Warrior who fells a rival heals 15% of its health | The more hurt they are, the harder they hit, up to 40% more |
| **Hunters** | Have a 16% chance to hit twice as hard | Your side has a 3% chance | Their first blow always hits twice as hard, and those who fight hand to hand leap to the back row | Their hardest hits glance on to a second rival for half |
| **Binders** | Hold whoever their power hits for 0.45 seconds longer | Rivals gain power 6% more slowly | Held rivals lose 25 armour | The first two rivals ready to use their power lose it |
| **Conjurers** | Use powers 20% stronger, healing included | Your side’s powers are 4% stronger | A Conjurer keeps a fifth of its power after using it | Every third power a Conjurer uses gives your whole side 15% of theirs |

## Why eleven

Agora has six kinds and ten roles. Each role has only six or seven of the 64 champions, so with three origins open a shop holds one to three of it, and most roles can hardly be lit. The six kinds stay. The ten roles join in pairs into five callings, with three to six champions in every shop:

| Calling | Agora's roles |
|---|---|
| Bulwarks | bulwark, juggernaut |
| Warriors | brawler, devourer |
| Hunters | assassin, hunter |
| Binders | trapper, hexer |
| Conjurers | sorcerer, mystic |

No champion's kind, role, cost or reach was changed, so the list of 64 stands as it is.

## Next to TFT

TFT's Set 19 has 13 shared classes, with about seven champions each and two to four steps. Most make their own champions better, give the team a share, and add a new rule at the high steps ([traits](https://www.hexandroll.com/en/guides/tft-set-19-traits/), [guide](https://senseos.gg/guides/tft/set-19-traits/)). Ours have the same three parts and four steps each. Fewer champions are in the shop at once here, so our steps stop at five.

In a few matches one kind has too few champions in the shop to be lit: Tricksters in 1, 3 and 9, Deathless in 2 and 5, Serpents in 4 and 6. Every match can reach the fifth step of something.

## How even are they?

The same team fights itself, and only one side has the bonus. 50 would mean it does nothing. 600 fights each, good to about 4 points. Measured before the last small changes to single champions.

| Class | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| Beasts | 63% | 84% | 90% | 97% |
| Serpents | 69% | 81% | 97% | 99% |
| Winged | 62% | 76% | 90% | 98% |
| Guardians | 59% | 70% | 83% | 93% |
| Tricksters | 66% | 77% | 91% | 99% |
| Deathless | 68% | 83% | 92% | 100% |
| Bulwarks | 67% | 78% | 88% | 93% |
| Warriors | 64% | 78% | 93% | 99% |
| Hunters | 67% | 78% | 87% | 94% |
| Binders | 54% | 71% | 87% | 99% |
| Conjurers | 61% | 73% | 85% | 96% |

Binders are the weakest at two. Guardians' fifth step used to add only armour, and a quarter of those fights ran out of time as draws. Now the side hits harder once it has held for 4 seconds, and 7% do. The Guardians were measured again on 2,000 fights a step; a draw counts as no win for them.

## Does it slow the game?

No sign of it. Working out one step of a nine against nine fight takes about 0.009 milliseconds, against 0.0075 today; the slowest step in a thousand takes 0.07. A frame at 60 a second has 16.7 milliseconds. A fight shows no more hits and effects a second than today (26 against 28). It lasts about 3 seconds longer (22 against 19). `trial/speed.mjs` repeats this.

**In the real page** (`trial/page.mjs`): the same six fights, nine against nine with 11 or 12 class steps lit on each side, in Agora's own court in a cloud browser. All of the page's work in each frame, without the drawing itself, because a cloud machine has no graphics card:

| | Agora's classes | The new ones |
|---|---|---|
| Middle frame | 6.4 to 7.4 ms | 6.3 to 8.7 ms |
| Slowest 1 in 20 | 15.5 to 20.2 ms | 16.0 to 19.7 ms |
| Frames a second | 56 to 58 | 56 to 59 |
| Fight's sums, a step (20 a second) | 0.08 to 0.11 ms | 0.11 to 0.14 ms |
| Things to draw a frame | 157 to 174 | 160 to 179 |

The two are level within what the same page varies by. Not timed on Will's Mac. The effects use Agora's own hits, shields and numbers; they have no new pictures.

## Whole matches

1,200 simulated matches each way, with a scripted player, before match 1's extra gold.

| | Today | Ten origins and new classes |
|---|---|---|
| You win | 21% | 34% |
| Three-star creatures a match | 0.13 | 0.17 |
| Classes lit at the end | 4.7 | 4.9 |
| of those, past the first step | 0.2 | 2.3 |

So the depth gets used, and the game is easier over all. By match, the new way: 60, 36, 27, 34, 25, 41, 28, 38, 22, 33% (each good to about 9 points).

With the ten origins, **match 1** fell to about 60%, against 72% today, so it begins with 4 more gold (`rules.js`), and is won 74% over 520 matches.

### With the champions that are live today

720 simulated matches each way, 120 for each of the six.

| | Today | With the new classes |
|---|---|---|
| You win | 32% | 35% |
| Match 1 (540 matches) | 71% | 73% |
| Matches 2 to 6 | 22, 24, 22, 27, 21% | 29, 22, 31, 33, 28% |
| Three-star creatures a match | 0.19 | 0.12 |
| Classes past the first step | 0.2 | 2.4 |

Match 1 needs no extra gold here.

**With the twelve new champions that were live by 1 am on 29 December** (32 in all, 20 drawn for each match): 39% of 1,008 matches won, against 35% with Agora's own classes and the same champions. Match 1 is won 71%, matches 2 to 6 36, 27, 35, 27 and 36%. 0.15 three-star creatures a match.
Every class can now be lit, though not in every match, because each draws its own 20. Serpents have three champions and can be lit in 57% of matches; Deathless in 77%, Binders in 87%, the rest in 88% or more.

## In the page

`play/door.js` hands out `data.js`, `battle.js` and `traits.js` in place of Agora's own files, and adds `page.mjs`. **To switch it off, set `deep = false` there.** Each calling wears the crest of one of its two roles, so every class has a mark. `trial/words.mjs` opens the panel of traits, wide and on a phone, and checks that all eleven say what they do.

## Not done

- A person playing it. Will's Mac. Safari.
- Moments of their own on screen for the new effects.
- Matches 5 to 9 of the ten have no layer of their own yet and were played with match 2's rules.
