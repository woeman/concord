# The eleven classes

A trial for Will to judge, on the branch only. Nothing in the live game has changed.
Every champion has its people (one of ten origins, see `BALANCE.md`) and two classes: its kind and its calling. The names and effects are ours.

Every class grows the same way, so a player learns it once. **Two** makes its own creatures better. **Three** gives the whole side a share. **Four** makes something new happen. **Five** is the rule you remember. The first two also grow stronger with each step.

| Class | With 2 | With 3, the whole side too | With 4 | With 5 |
|---|---|---|---|---|
| **Beasts** | Heal for 15% of the harm their blows do | Your side attacks 3% faster | Each time a Beast fells a rival, the whole pack attacks 10% faster | Beasts devour any rival they bring under 12% health |
| **Serpents** | Poison with every blow, 9 a second for 3 seconds | The rest of your side poisons for 2 a second | Poisoned rivals attack 10% slower | When a poisoned rival falls, its poison spreads to those beside it |
| **Winged** | Dodge 14% of blows | Your side dodges 3% more | After a dodge, their next blow hits twice as hard | Every dodge sends a storm of feathers back at the attacker |
| **Guardians** | Gain 20 armour | Your side gains 4 armour | Each Guardian once shields an ally who falls under 40% health | For the first 4 seconds, your whole side takes 30% less harm |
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
| Guardians | 68% | 80% | 92% | 88% |
| Tricksters | 66% | 77% | 91% | 99% |
| Deathless | 68% | 83% | 92% | 100% |
| Bulwarks | 67% | 78% | 88% | 93% |
| Warriors | 64% | 78% | 93% | 99% |
| Hunters | 67% | 78% | 87% | 94% |
| Binders | 54% | 71% | 87% | 99% |
| Conjurers | 61% | 73% | 85% | 96% |

Binders are the weakest at two. Guardians gain nothing measurable from four to five, so their fifth step is the first to look at again.

## Does it slow the game?

No sign of it. Working out one step of a nine against nine fight takes about 0.009 milliseconds, against 0.0075 today; the slowest step in a thousand takes 0.07. A frame at 60 a second has 16.7 milliseconds. A fight shows no more hits and effects a second than today (26 against 28). It lasts about 3 seconds longer (22 against 19). `trial/speed.mjs` repeats this.
This is the fight's own arithmetic, in the cloud. It has not been timed in a page or on Will's Mac, and new pictures for these effects do not exist yet.

## Whole matches

1,200 simulated matches each way, with a scripted player, before match 1's extra gold.

| | Today | Ten origins and new classes |
|---|---|---|
| You win | 21% | 34% |
| Three-star creatures a match | 0.13 | 0.17 |
| Classes lit at the end | 4.7 | 4.9 |
| of those, past the first step | 0.2 | 2.3 |

So the depth gets used, and the game is easier over all. By match, the new way: 60, 36, 27, 34, 25, 41, 28, 38, 22, 33% (each good to about 9 points).

**Match 1** fell to about 60%, against 72% today. You now begin it with 4 more gold (`FIRST_GOLD` in `rules.js`), and it is won 74% over 520 matches.

## Not done

- A person playing it, a real page, a saved match.
- Agora's panel of traits writes its own words for the kinds (`effect()` in `modes/js/agora/traits.js`), so it needs ours when this is joined to the page. The five callings need emblems.
- Matches 5 to 9 have no layer of their own yet and were played with match 2's rules.
