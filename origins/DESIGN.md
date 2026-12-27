# Six origins for the Middle East

A plan for Will to judge. Only Shahmaran is built. Nothing here changes Agora on its own page.

## The shape

One origin for each of the six matches. **Each match's shop opens three of the six**: the place you are in, and two others. The champion you carry is always kept in.

| Match | Home origin | Also open |
|---|---|---|
| 1 Sundering | Sumer | Marshes, Arabia |
| 2 Drowned Shrine | Headwaters | Babylon, Persia |
| 3 Buried Treasury | Arabia | Sumer, Babylon |
| 4 Sun Court | Persia | Headwaters, Arabia |
| 5 Ishtar Gate | Babylon | Headwaters, Sumer |
| 6 Confluence | Marshes | Persia, Arabia |

Why not all six at once: the shop gets too thin. See the numbers below.

## What each origin does

Steps at 2, 4 and 6 creatures. The numbers were good enough for a trial; they are not final.

| Origin | Bonus | Why it suits the place |
|---|---|---|
| Sumer | City Walls: they start with a shield, 10, 18 or 26% of health | The walls of Uruk open the Epic of Gilgamesh |
| Headwaters | The Spring: the first time one falls below half health it heals 18, 28 or 38% | The Tigris rises here |
| Arabia | As now: dodge | |
| Persia | As now: attack speed | |
| Babylon | As now: Code of Laws, rivals deal less | Hammurabi's laws are Babylonian, so it stays here |
| Marshes | Reed Islands: rivals beside them attack 10, 18 or 26% slower | Mud and reeds; the bonus itself is ours |

The bonuses are invention. The places and creatures are real tradition, except where marked.

## Who is new

**Headwaters** (Shahmaran moves here from Persia; five new)

| Creature | Coins | What it is | Source |
|---|---|---|---|
| Karakoncolos | 1 | Hairy winter spirit that stops you in the street and asks questions; every answer must contain "kara", black | Turkish folklore, recorded by Evliya Çelebi in the 1600s |
| Double-headed eagle | 2 | Carved on the walls of Diyarbakır, on the upper Tigris | Yedi Kardeş tower, 1208, built by the Artuqids. It is an emblem, not a story: how it fights is invention |
| Shahmaran | 2 | Queen of the snakes, betrayed for her wisdom | Told in Tarsus and Mardin. Done |
| Vishap | 3 | Water dragon of the highland springs | Armenian folklore, and the carved "dragon stones" set by springs |
| Tepegöz | 4 | One-eyed giant, son of a shepherd and a fairy | Book of Dede Korkut, the story of Basat |
| Ullikummi | 5 | A blind, deaf man of basalt who grows until he reaches the sky | Song of Ullikummi, a Hurrian song kept in Hittite (CTH 345) |

**Sumer** takes Anzu, Kusarikku and Humbaba from Mesopotamia, and gains Gallu (1, the underworld's officers in Inanna's Descent), and Asag (4, the demon with an army of stones, from Ninurta's Exploits, *Lugal-e*).

**Babylon** keeps Girtablilu, Mushussu, Lamassu, Pazuzu and Tiamat, and gains Urmahlullu (3, lion-man guard) and Ugallu (5, "big weather-beast", one of Tiamat's eleven).

**Marshes** are all new: Kulullu (1, fish-man), Suhurmashu (2, goat-fish), Bashmu (3, horned snake), Apkallu (4, fish-cloaked sage of Eridu), Afa (5, the great serpent of the Marsh Arabs, in Thesiger's *The Marsh Arabs*).

Where to read them: Asag and Gallu in Oxford's Electronic Text Corpus of Sumerian Literature ([Lugal-e](https://etcsl.orinst.ox.ac.uk/cgi-bin/etcsl.cgi?text=t.1.6.2)); the fish, goat-fish, snake, lion-man, weather-beast and sage figures in F. A. M. Wiggermann, [*Mesopotamian Protective Spirits*](https://archive.org/details/mesopotamian-protective-spirits), 1992. These books were found, not read right through. **Not confirmed:** that Afa is in Thesiger's book. If it isn't, the Marshes need another five-coin creature. Headwaters stories were looked up in short; Ullikummi and Tepegöz should be read in full translation before either is made.

That is 5 new creatures for Headwaters and 9 for the others: 14 in all.

## What the simulated matches said

6,000 matches, 1,200 for each way, spread evenly over the six maps. A scripted player against Agora's own bots, with a three-coin champion at two stars carried into maps 2 to 6. New creatures were stand-ins: numbers with no figure.

| Way | You win | Three-star creatures a match | Matches' origins at the second step or above |
|---|---|---|---|
| Today, three origins | 34% | 0.19 | 0.57 |
| Headwaters added, all four open | 37% | 0.08 | 0.24 |
| All six open | 44% | 0.02 | 0.17 |
| Six, four open a match | 37% | 0.08 | 0.29 |
| **Six, three open a match** | **35%** | **0.19** | **0.47** |

A win rate here is good to about 3 points either way. With all six open, you see a three-star creature once in about 50 matches instead of once in 5. With three open it is the same as today.

Not known yet: how it feels to a person, whether each new bonus is as strong as the others, and any match against saved games.

## To repeat it

`origins/trial/` holds the stand-ins and the runner. `bash origins/trial/run.sh` plays all 6,000 in about six minutes.
